#!/usr/bin/env python3
"""
test_keypinyin.py: 16-Suite Automated Verification Harness for KeyPinyin (啟拼) v1.0.1

Verifies:
  1. Strict License Firewall (MIT + Unicode-3.0 + CC0-1.0 only, 64-hex SHA-256 pins)
  2. Byte-exact reproducibility (--verify)
  3. Universal .cin specification compliance (<250k pairs, a..z %keyname, 0 dupes, 0 PUA)
  4. Zero Class I collision with Canonical 413 & B6 disjointness
  5. Strict 4-tier non-interleaving across every KeyPinyin.cin bucket (0 inversions)
  6. Hong Kong Traditional orthography & 0.05 parity & core usability anchors
  7. Dual-standard primary B1 + secondary B2 reading coverage
  8. HK learner, empty-slot, motor-slip, and B6 single_token_only isolation
  9. Continuous DAG + Viterbi, apostrophe cuts, onset abbreviations, & OpenFormosa bigrams
 10. Modeless UX helpers & 100% conformance_vectors.tsv pass rate (>=200 vectors)
 11. Strict KeyKeyWin cin.rs / CinHelper.cs parser + NFC & zero C* control/surrogate hygiene
 12. Cap-only demotion (ge->个), zhao 着>著, qun/kwan 群>羣, ngau 鈎>鉤 & 1-to-many pinlu guard
 13. Full dictionary completeness (𨳍/𨳒/HKSCS/phrases) & unsolicited-only guard (聯想字 & 首字母拼音)
 14. Whitespace delimiter parity & dual-track exact-over-fuzzy full-sentence decoding
 15. Bilingual flagship README integrity, SHA-256 sync, anchor slugs & positive showcase lock
 16. Studio badge SVGs (10 SVGs) & editorial RGBA PNGs (15 PNGs) XML, palette & pixel checks
"""

from __future__ import annotations

import hashlib
import pathlib
import re
import struct
import subprocess
import sys
import unicodedata
import unittest
import xml.etree.ElementTree as ET
import zlib
from collections import defaultdict

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "docs" / "assets"
sys.path.insert(0, str(REPO_ROOT))

import build_keypinyin as bk
import keypinyin_ref as kref

ASSET_REF_RE = re.compile(r'docs/assets/[A-Za-z0-9._-]+')
HREF_ANCHOR_RE = re.compile(r'href="#([^"]+)"')
MD_ANCHOR_RE = re.compile(r'\]\(#([^)]+)\)')
EXCLUDED_LICENSES = ("gpl-3.0", "lgpl-3.0", "cc-by-sa", "odbl-1.0", "mpl-2.0")


def github_heading_slugs(md_text: str) -> set[str]:
    """Generate GitHub-style heading anchor slugs for Markdown verification."""
    slugs: set[str] = set()
    counts: dict[str, int] = defaultdict(int)
    in_fence = False
    for line in md_text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if not m:
            continue
        heading = re.sub(r"`([^`]+)`", r"\1", m.group(2))
        heading = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading)
        heading = heading.lower().strip()
        # Preserve CJK, ASCII letters/digits, spaces, and hyphens; drop punctuation
        cleaned = "".join(
            ch for ch in heading
            if ch.isalnum() or ch in (" ", "-") or (0x4E00 <= ord(ch) <= 0x9FFF)
        )
        slug = re.sub(r"\s+", "-", cleaned.strip())
        slug = slug.replace("--", "-") if "--" in slug and "  " not in cleaned else slug
        # GitHub keeps double hyphen when " / " or " & " was dropped between spaces
        raw_slug = re.sub(r" ", "-", cleaned.strip())
        for candidate in (slug, raw_slug):
            if candidate:
                c = counts[candidate]
                counts[candidate] += 1
                slugs.add(candidate if c == 0 else f"{candidate}-{c}")
    return slugs


def parse_keykeywin_cin(raw_bytes: bytes) -> dict:
    """Byte-level parser mirroring KeyKeyWin EngineRust/src/cin.rs & CinHelper.cs."""
    assert not raw_bytes.startswith(b"\xef\xbb\xbf"), "UTF-8 BOM is forbidden in KeyPinyin.cin"
    assert b"\r" not in raw_bytes, "CRLF is forbidden in KeyPinyin.cin"
    text = raw_bytes.decode("utf-8")
    props: dict[str, str] = {}
    keynames: dict[str, str] = {}
    entries: dict[str, list[str]] = defaultdict(list)
    mode = ""
    for line in text.split("\n"):
        if not line or line.startswith("#"):
            continue
        if line == "%keyname begin":
            mode = "keyname"
            continue
        if line == "%keyname end":
            mode = ""
            continue
        if line == "%chardef begin":
            mode = "chardef"
            continue
        if line == "%chardef end":
            mode = ""
            continue
        if mode == "keyname":
            parts = line.split(None, 1)
            assert len(parts) == 2, f"Bad %keyname line: {line!r}"
            keynames[parts[0]] = parts[1]
        elif mode == "chardef":
            parts = line.split(None, 1)
            assert len(parts) == 2, f"Bad %chardef line: {line!r}"
            entries[parts[0]].append(parts[1])
        elif line.startswith("%"):
            parts = line.split(None, 1)
            props[parts[0]] = parts[1] if len(parts) > 1 else ""
    return {"props": props, "keynames": keynames, "entries": entries}


class KeyPinyinTestSuite(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.cin_path = REPO_ROOT / "KeyPinyin.cin"
        cls.dist_dir = REPO_ROOT / "dist"
        cls.vectors_path = REPO_ROOT / "tests" / "conformance_vectors.tsv"
        assert cls.cin_path.is_file(), f"Missing {cls.cin_path}; run build_keypinyin.py first"
        assert (cls.dist_dir / "keypinyin_syllables.tsv").is_file(), "Missing dist/ tables"

        cls.engine = kref.KeyPinyinEngine(cls.dist_dir)

        # Parse KeyPinyin.cin once for structural & tier audits
        cls.cin_headers: dict[str, str] = {}
        cls.cin_keynames: list[tuple[str, str]] = []
        cls.cin_buckets: dict[str, list[str]] = defaultdict(list)
        cls.cin_pair_count = 0
        cls.cin_unique_chars: set[str] = set()
        in_keyname = False
        in_chardef = False

        with open(cls.cin_path, "r", encoding="utf-8") as f:
            for line in f:
                s = line.rstrip("\n")
                if not s or s.startswith("#"):
                    continue
                if s == "%keyname begin":
                    in_keyname = True
                    continue
                if s == "%keyname end":
                    in_keyname = False
                    continue
                if s == "%chardef begin":
                    in_chardef = True
                    continue
                if s == "%chardef end":
                    in_chardef = False
                    continue
                if in_keyname:
                    k, v = s.split(" ", 1)
                    cls.cin_keynames.append((k, v))
                elif in_chardef:
                    k, ch = s.split(" ", 1)
                    cls.cin_buckets[k].append(ch)
                    cls.cin_pair_count += 1
                    cls.cin_unique_chars.add(ch)
                elif s.startswith("%"):
                    parts = s.split(" ", 1)
                    cls.cin_headers[parts[0]] = parts[1] if len(parts) > 1 else ""

    # 1. Strict License Firewall
    def test_01_license_firewall(self) -> None:
        bk.assert_license_firewall()
        self.assertEqual(bk.ALLOWED_LICENSES, frozenset({"MIT", "Unicode-3.0", "CC0-1.0"}))
        self.assertEqual(len(bk.PINNED_SOURCES), 8)
        for name, spec in bk.PINNED_SOURCES.items():
            self.assertIn(spec["license"], bk.ALLOWED_LICENSES, f"Bad license on {name}")
            self.assertRegex(spec["sha256"], r"^[0-9a-f]{64}$", f"Bad SHA-256 on {name}")
            self.assertTrue(spec["url"].startswith("https://"), f"Non-HTTPS URL on {name}")

    # 2. Byte-Exact Determinism (--verify)
    def test_02_byte_exact_determinism(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "build_keypinyin.py"), "--verify"],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(
            proc.returncode,
            0,
            f"--verify failed:\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}",
        )

    # 3. Universal .cin Specification Compliance & Hygiene
    def test_03_cin_spec_and_hygiene(self) -> None:
        self.assertEqual(self.cin_headers.get("%ename"), "KeyPinyin")
        self.assertEqual(self.cin_headers.get("%cname"), "啟拼")
        self.assertEqual(self.cin_headers.get("%tcname"), "啟拼")
        self.assertEqual(self.cin_headers.get("%scname"), "启拼")
        self.assertEqual(self.cin_headers.get("%encoding"), "UTF-8")
        self.assertEqual(self.cin_headers.get("%selkey"), "1234567890")

        expected_az = [(chr(c), chr(c)) for c in range(ord("a"), ord("z") + 1)]
        self.assertEqual(self.cin_keynames, expected_az)

        # Size bounds & coverage
        self.assertLess(self.cin_pair_count, 250_000, "KeyPinyin.cin exceeded 250k pairs")
        self.assertGreater(self.cin_pair_count, 50_000, "KeyPinyin.cin unexpectedly small")
        self.assertGreater(len(self.cin_unique_chars), 20_000, "Expected >20k Unicode chars")

        # Zero duplicate (key, char) pairs & zero PUA codepoints
        for key, chars in self.cin_buckets.items():
            self.assertRegex(key, r"^[a-z]+$", f"Non-ASCII key in .cin: {key!r}")
            self.assertEqual(len(chars), len(set(chars)), f"Duplicate chars in .cin key {key!r}")
            for ch in chars:
                self.assertEqual(len(ch), 1, f"Multi-char entry in .cin key {key!r}: {ch!r}")
                self.assertFalse(bk.is_pua_char(ch), f"PUA char U+{ord(ch):X} in key {key!r}")

        # Zero PUA across all 5 TSV files
        for tsv in sorted(self.dist_dir.glob("keypinyin_*.tsv")):
            raw = tsv.read_text(encoding="utf-8")
            self.assertNotIn("\r", raw, f"CRLF detected in {tsv.name}")
            self.assertFalse(bk.has_pua(raw), f"PUA char leaked into {tsv.name}")

    # 4. Zero Class I Collision & B6 Isolation
    def test_04_zero_class1_canonical_collision(self) -> None:
        self.assertEqual(len(bk.CANONICAL_413), 413)
        b1_keys = set()
        class1_keys = set()
        b345_keys = set()
        b6_keys = set()
        for inp, rlist in self.engine.routes_by_input.items():
            for r in rlist:
                if r.bucket == "B1":
                    b1_keys.add(inp)
                elif r.bucket in ("B3", "B4", "B5"):
                    class1_keys.add(inp)
                    b345_keys.add(inp)
                elif r.bucket == "B6":
                    class1_keys.add(inp)
                    b6_keys.add(inp)
                    self.assertEqual(
                        r.dag_scope,
                        "single_token_only",
                        f"B6 route {inp!r} must have dag_scope=single_token_only",
                    )

        self.assertEqual(b1_keys, bk.CANONICAL_413)
        self.assertEqual(len(class1_keys & bk.CANONICAL_413), 0, "Class I collided with CANONICAL_413")
        self.assertEqual(len(b6_keys & b345_keys), 0, "B6 collided with B3..B5")
        self.assertGreater(len(b345_keys), 200)
        self.assertGreater(len(b6_keys), 50)

    # 5. Strict 4-Tier Non-Interleaving in KeyPinyin.cin
    def test_05_strict_4_tier_non_interleaving(self) -> None:
        # Build canonical (key, char) -> expected tier map from dist/keypinyin_characters.tsv + routes
        char_tier_by_syl: dict[str, dict[str, tuple[int, str]]] = defaultdict(dict)
        for syl, entries in self.engine.chars_by_syl.items():
            for e in entries:
                prev = char_tier_by_syl[syl].get(e.char)
                if prev is None or e.tier < prev[0]:
                    char_tier_by_syl[syl][e.char] = (e.tier, e.bucket)

        inversions = 0
        for key, chars in self.cin_buckets.items():
            routes = self.engine.routes_by_input.get(key, [])
            max_seen_tier = -1
            for ch in chars:
                # Resolve minimum tier via any route of this key
                best_t = 99
                for r in routes:
                    if r.bucket == "B6":
                        if ch in char_tier_by_syl.get(r.input_key, {}):
                            best_t = min(best_t, 0)
                    elif r.bucket in ("LayerA_Init", "LayerA_Coda"):
                        info = char_tier_by_syl.get(r.canonical_syllable, {}).get(ch)
                        if info and info[0] == 0 and info[1] == "B1":
                            best_t = min(best_t, 1)
                    elif r.bucket == "B2":
                        info = char_tier_by_syl.get(r.canonical_syllable, {}).get(ch)
                        if info and info[0] == 0 and info[1] == "B1":
                            best_t = min(best_t, 0)
                    else:
                        info = char_tier_by_syl.get(r.canonical_syllable, {}).get(ch)
                        if info:
                            best_t = min(best_t, info[0])
                self.assertIn(best_t, (0, 1, 2, 3), f"Unresolved tier for ({key!r}, {ch!r})")
                if best_t < max_seen_tier:
                    inversions += 1
                else:
                    max_seen_tier = best_t

        self.assertEqual(inversions, 0, f"Detected {inversions} tier inversions in KeyPinyin.cin")

    # 6. HK Traditional Orthography, Parity & Core Usability Anchors
    def test_06_hk_orthography_and_anchors(self) -> None:
        def idx_in_cin(syl: str, ch: str) -> int:
            lst = self.cin_buckets[syl]
            self.assertIn(ch, lst, f"{ch} missing from .cin bucket {syl}")
            return lst.index(ch)

        # Strict HK preference: 裏 > 裡, 衞 > 衛, 着 > 著 on zhe/zhuo, 污 > 汙, 鈎 > 鉤
        self.assertLess(idx_in_cin("li", "裏"), idx_in_cin("li", "裡"))
        self.assertLess(idx_in_cin("wei", "衞"), idx_in_cin("wei", "衛"))
        self.assertLess(idx_in_cin("zhe", "着"), idx_in_cin("zhe", "著"))
        self.assertLess(idx_in_cin("zhuo", "着"), idx_in_cin("zhuo", "著"))
        self.assertLess(idx_in_cin("wu", "污"), idx_in_cin("wu", "汙"))
        self.assertLess(idx_in_cin("gou", "鈎"), idx_in_cin("gou", "鉤"))

        # 著 unpenalized on zhu (stays high on Page 1/2, ahead of archaic variants)
        self.assertLess(idx_in_cin("zhu", "著"), 12)

        # Core anchors: 回 #1 on hui, 幸 <= #9 (index < 9) on xing, 麼 <= #6 (index < 6) on me/mo
        self.assertEqual(self.cin_buckets["hui"][0], "回")
        self.assertLess(idx_in_cin("xing", "幸"), 9)
        self.assertLess(idx_in_cin("me", "麼"), 6)
        self.assertLess(idx_in_cin("mo", "麼"), 6)

        # Co-standard 0.05 parity pairs
        score_map: dict[tuple[str, str], float] = {}
        for syl, entries in self.engine.chars_by_syl.items():
            for e in entries:
                score_map[(syl, e.char)] = e.score

        parity_checks = [
            ("qi", "啟", "啓"),
            ("mian", "麪", "麵"),
            ("xian", "綫", "線"),
            ("heng", "恒", "恆"),
            ("hui", "滙", "匯"),
            ("feng", "峯", "峰"),
        ]
        for syl, a, b in parity_checks:
            self.assertIn((syl, a), score_map)
            self.assertIn((syl, b), score_map)
            gap = abs(score_map[(syl, a)] - score_map[(syl, b)])
            self.assertLessEqual(gap, 0.0501, f"Parity gap exceeded for ({syl}, {a}/{b}): {gap}")

        # Corpus-wide phrase-level co-standard 0.05 parity across all 6 HK_COSTANDARD_PARITY_PAIRS
        phrase_scores = {
            (pkey, pe.phrase): pe.score
            for pkey, plist in self.engine.phrases_by_key.items()
            for pe in plist
        }
        for primary_ch, secondary_ch in bk.HK_COSTANDARD_PARITY_PAIRS:
            checked = 0
            for (pkey, word), sc in phrase_scores.items():
                if primary_ch in word:
                    twin = word.replace(primary_ch, secondary_ch)
                    if twin == word:
                        continue
                    checked += 1
                    self.assertIn(
                        (pkey, twin),
                        phrase_scores,
                        f"Missing co-standard phrase twin ({pkey!r}, {twin!r}) for {word!r}",
                    )
                    gap = sc - phrase_scores[(pkey, twin)]
                    self.assertGreaterEqual(gap, 0.0, f"Primary {word} fell behind {twin} on {pkey}")
                    self.assertLessEqual(gap, 0.0501, f"Phrase parity gap exceeded for {word}/{twin}: {gap}")
                elif secondary_ch in word:
                    pri = word.replace(secondary_ch, primary_ch)
                    if pri != word:
                        self.assertIn(
                            (pkey, pri),
                            phrase_scores,
                            f"Missing co-standard primary phrase ({pkey!r}, {pri!r}) for {word!r}",
                        )
            self.assertGreater(checked, 0, f"Expected phrases for co-standard pair {primary_ch}/{secondary_ch}")

        # Generic instant noodles resolve to HK co-standard 麪/麵 (never S2T fallback 方便面)
        fbm = [c.text for c in self.engine.decode("fangbianmian", top_k=3)]
        self.assertEqual(fbm[:2], ["方便麪", "方便麵"])

        # All 33..48-stroke Tier 0 ideographs restored (only 6 Unicode 14.0 U+9FFx BMP tail chars absent upstream)
        tier0_chars_all = {
            e.char for entries in self.engine.chars_by_syl.values() for e in entries if e.tier == 0
        }
        missing_t0_strokes = sorted(ch for ch in tier0_chars_all if ch not in self.engine.strokes_by_char)
        self.assertTrue(
            all(0x9FF0 <= ord(ch) <= 0x9FFF for ch in missing_t0_strokes),
            f"Unexpected Tier 0 chars missing from strokes table: {missing_t0_strokes[:10]}",
        )
        for complex_ch in ("龘", "齉", "鱻", "靐", "麤", "龗", "齾", "爩"):
            self.assertIn(complex_ch, self.engine.strokes_by_char)

        # Soft HK primary preference: 群 > 羣 on qun
        self.assertLess(idx_in_cin("qun", "群"), idx_in_cin("qun", "羣"))
        self.assertGreater(score_map[("qun", "群")], score_map[("qun", "羣")])

        # Simplified-only glyphs strictly demoted to Tier 2 & excluded from Traditional phrases
        spec_simplified_10 = ("国", "学", "体", "爱", "这", "为", "点", "个", "发", "启")
        for sch in spec_simplified_10:
            found_tiers = [
                e.tier
                for entries in self.engine.chars_by_syl.values()
                for e in entries
                if e.char == sch
            ]
            self.assertTrue(found_tiers, f"Missing expected simplified char {sch}")
            self.assertTrue(
                all(t >= 2 for t in found_tiers),
                f"Simplified-only char {sch} leaked into Tier <2: {found_tiers}",
            )

        self.assertLess(idx_in_cin("guo", "國"), idx_in_cin("guo", "国"))
        self.assertLess(idx_in_cin("xue", "學"), idx_in_cin("xue", "学"))
        self.assertLess(idx_in_cin("zhe", "這"), idx_in_cin("zhe", "这"))
        self.assertLess(idx_in_cin("ti", "體"), idx_in_cin("ti", "体"))

        # Archaic unihan_rare readings MUST NOT pollute Tier 0 Page 1
        self.assertEqual(self.cin_buckets["kuo"][0], "括")
        self.assertNotIn("會", self.cin_buckets["kuo"][:15])
        self.assertNotIn("是", self.cin_buckets["ti"][:15])
        self.assertNotIn("隊", self.cin_buckets["zhui"][:15])
        self.assertNotIn("受", self.cin_buckets["dao"][:15])
        self.assertNotIn("太", self.cin_buckets["ta"][:15])
        self.assertNotIn("果", self.cin_buckets["guan"][:15])

        # Core polyphone di: 地 ranks top-3 strictly ahead of 提
        self.assertLess(idx_in_cin("di", "地"), 3)
        self.assertLess(idx_in_cin("di", "地"), idx_in_cin("di", "提"))

        # Zero Simplified-only leaks; attested dictionary compounds remain preserved
        all_phrases = {
            pe.phrase for plist in self.engine.phrases_by_key.values() for pe in plist
        }
        self.assertNotIn("肢体", all_phrases)
        for dict_word in ("膥袋", "正音撚", "正字撚"):
            self.assertIn(dict_word, all_phrases, f"Attested dictionary phrase {dict_word} must not be censored")
        # Zero corrupted yuetyam polyphone misreadings
        self.assertNotIn("搭地鐵", [pe.phrase for pe in self.engine.phrases_by_key.get("da de tie", ())])
        self.assertNotIn("發達地區", [pe.phrase for pe in self.engine.phrases_by_key.get("fa da de qu", ())])
        self.assertNotIn("搭的士", [pe.phrase for pe in self.engine.phrases_by_key.get("da de shi", ())])
        self.assertNotIn("大埔墟", [pe.phrase for pe in self.engine.phrases_by_key.get("da bu xu", ())])

    # 7. Dual-Standard Primary B1 + Secondary B2 Readings
    def test_07_dual_standard_readings(self) -> None:
        pairs = [
            ("fajiao", "faxiao", "發酵"),
            ("juese", "jiaose", "角色"),
            ("xueye", "xueyi", "血液"),
            ("baoguang", "puguang", "曝光"),
            ("xiedai", "xidai", "攜帶"),
            ("woniu", "guaniu", "蝸牛"),
            ("buzhou", "buzou", "步驟"),
            ("tuise", "tunse", "褪色"),
            ("nvren", "nuren", "女人"),
            ("lvxing", "luxing", "旅行"),
        ]
        for primary_in, variant_in, word in pairs:
            c1 = self.engine.decode(primary_in, top_k=5)
            c2 = self.engine.decode(variant_in, top_k=5)
            self.assertTrue(c1 and c1[0].text == word, f"{primary_in} expected #1 {word}, got {c1[:3]}")
            self.assertTrue(c2 and c2[0].text == word, f"{variant_in} expected #1 {word}, got {c2[:3]}")

    # 8. HK Learner, Empty Slot, Motor Slip & B6 Single-Token-Only Isolation
    def test_08_rescues_and_b6_isolation(self) -> None:
        # B6 standalone works
        self.assertEqual(self.engine.decode("lip", top_k=3)[0].text, "𨋢")
        self.assertEqual(self.engine.decode("lip", top_k=3)[0].rescue_hint, "li")
        self.assertEqual(self.engine.decode("keoi", top_k=3)[0].text, "佢")
        self.assertEqual(self.engine.decode("m", top_k=3)[0].text, "唔")
        self.assertEqual(self.engine.decode("mh", top_k=3)[0].text, "唔")
        sik_top = [c.text for c in self.engine.decode("sik", top_k=5)]
        self.assertIn("食", sik_top)
        self.assertIn("識", sik_top)

        # B6 MUST NOT fire inside multi-syllable Mandarin input
        sikao = self.engine.decode("sikao", top_k=5)
        self.assertEqual(sikao[0].text, "思考")
        self.assertEqual(sikao[0].rescue_hint, "")

        # Class I (B3/B4/B6) MUST NOT override exact canonical B1+B1 Mandarin phrases
        for query, expected_phrase in (
            ("shian", "食安"),
            ("sikao", "思考"),
            ("dimian", "地面"),
            ("fangan", "方案"),
        ):
            res = self.engine.decode(query, top_k=5)
            self.assertEqual(res[0].text, expected_phrase, f"{query} overridden: got {res[:3]}")
            self.assertEqual(res[0].rescue_hint, "", f"{query} should be canonical B1+B1 without hint")

    # 9. Continuous DAG, Apostrophe Cuts, Onset Abbr & Bigrams
    def test_09_continuous_dag_and_bigrams(self) -> None:
        self.assertGreater(len(self.engine.bigrams), 350, "Expected decoded OpenFormosa bigrams")
        # Verify OpenFormosa baseline (-2.24) bigrams produce positive bounded bonus (not 0.0)
        baseline_probs = [p for p in self.engine.bigrams.values() if p <= -2.20]
        self.assertGreater(len(baseline_probs), 100)
        for p in baseline_probs:
            self.assertGreater(max(0.15, min(1.80, 3.20 + p)), 0.5)
        # Verify live bigram-boosted decoding (e.g. OpenFormosa bigram 查詢 + 碼, 語音 + 辨識)
        self.assertEqual(self.engine.decode("yuyinbianshi", top_k=3)[0].text, "語音辨識")
        self.assertEqual(self.engine.decode("chaxunma", top_k=3)[0].text, "查詢碼")

        self.assertEqual(self.engine.decode("zongwen", top_k=3)[0].text, "中文")
        self.assertEqual(self.engine.decode("zongwen", top_k=3)[0].rescue_hint, "zhong wen")
        self.assertEqual(self.engine.decode("laosi", top_k=3)[0].text, "老師")
        self.assertEqual(self.engine.decode("dianyin", top_k=3)[0].text, "電影")
        self.assertEqual(self.engine.decode("mintian", top_k=3)[0].text, "明天")
        self.assertEqual(self.engine.decode("fangan", top_k=3)[0].text, "方案")
        self.assertEqual(self.engine.decode("xi'an", top_k=3)[0].text, "西安")
        self.assertNotEqual(self.engine.decode("xian", top_k=3)[0].text, "西安")
        self.assertEqual(self.engine.decode("fantizhongwen", top_k=3)[0].text, "繁體中文")
        self.assertEqual(self.engine.decode("chacanting", top_k=3)[0].text, "茶餐廳")
        self.assertEqual(self.engine.decode("moshu", top_k=3)[0].text, "默書")
        self.assertEqual(self.engine.decode("daditie", top_k=3)[0].text, "搭地鐵")
        self.assertEqual(self.engine.decode("fadadiqu", top_k=3)[0].text, "發達地區")

        # Verify Python 3.8+ compatibility header across all repository Python modules
        for py_file in (
            REPO_ROOT / "build_keypinyin.py",
            REPO_ROOT / "keypinyin_ref.py",
            REPO_ROOT / "tests" / "test_keypinyin.py",
        ):
            src = py_file.read_text(encoding="utf-8")
            self.assertIn(
                "from __future__ import annotations",
                src[:2500],
                f"{py_file.name} missing Python 3.8+ annotations future import",
            )

    # 10. Modeless UX Primitives & Full Conformance Vector Suite (>= 200 vectors)
    def test_10_modeless_ux_and_conformance_vectors(self) -> None:
        # Quiet Coach strictly silent on B1 canonical input, active on rescues
        b1_cand = self.engine.decode("fantizhongwen", top_k=1)[0]
        self.assertEqual(kref.format_quiet_coach_hint(b1_cand), "")
        la_cand = self.engine.decode("laosi", top_k=1)[0]
        self.assertEqual(kref.format_quiet_coach_hint(la_cand), "標準拼音：lao shi")

        # Edge extraction error handling
        with self.assertRaises(ValueError):
            kref.extract_phrase_edge_char("", "[")
        with self.assertRaises(ValueError):
            kref.extract_phrase_edge_char("思考", "x")

        # Stroke normalization accepts both hspnz, wsadz, and 12345
        self.assertEqual(kref.normalize_stroke_prefix("wsadz"), "hspnz")
        self.assertEqual(kref.normalize_stroke_prefix("12345"), "hspnz")

        # Full conformance_vectors.tsv (>= 200 vectors, 100% pass)
        passed, failed, failures = self.engine.check_conformance_vectors(self.vectors_path)
        self.assertGreaterEqual(passed + failed, 200, "Expected at least 200 conformance vectors")
        self.assertEqual(failed, 0, f"Conformance failures:\n" + "\n".join(failures))

    # 11. Byte-Level KeyKeyWin cin.rs Parser, NFC & Zero Control/Surrogate Hygiene
    def test_11_keykeywin_cin_parser_and_unicode_hygiene(self) -> None:
        raw_bytes = self.cin_path.read_bytes()
        parsed = parse_keykeywin_cin(raw_bytes)
        self.assertEqual(parsed["props"].get("%ename"), "KeyPinyin")
        self.assertEqual(parsed["props"].get("%auto_compose"), "true")
        self.assertEqual(parsed["props"].get("%max_keystroke"), "12")
        self.assertEqual(len(parsed["keynames"]), 26)
        self.assertEqual(parsed["entries"]["hui"][0], "回")
        self.assertEqual(sum(len(v) for v in parsed["entries"].values()), self.cin_pair_count)

        # Verify NFC normalization & version-independent control/format/surrogate/PUA/nonchar hygiene
        self.assertTrue(bk.is_cjk_ideograph("\U00031350"))
        for bad in ("\x00", "\x1f", "\x7f", "\u00ad", "\u200b", "\ufeff", "\ud800", "\ue000", "\ufdd0", "\ufffe"):
            self.assertTrue(bk.is_rejected_char(bad), f"Must reject U+{ord(bad):X}")
        for p in [self.cin_path, *sorted(self.dist_dir.glob("keypinyin_*.tsv"))]:
            txt = p.read_text(encoding="utf-8")
            self.assertEqual(txt, unicodedata.normalize("NFC", txt), f"Non-NFC text in {p.name}")
            for ch in txt:
                if ch in ("\n", "\t"):
                    continue
                self.assertFalse(
                    bk.is_rejected_char(ch),
                    f"Control/format/PUA/surrogate/nonchar U+{ord(ch):X} in {p.name}",
                )

    # 12. Cap-Only Demotion, zhao 着>著, qun/kwan 群>羣, ngau 鈎>鉤 & 1-to-Many pinlu Guard
    def test_12_cap_only_demotion_zhao_b6_and_variant_hygiene(self) -> None:
        score_map: dict[tuple[str, str], tuple[float, int, str]] = {}
        for syl, entries in self.engine.chars_by_syl.items():
            for e in entries:
                score_map[(syl, e.char)] = (e.score, e.tier, e.bucket)

        # Cap-only demotion: Tier-2 simplified 个 MUST NOT be inflated upward by HK_STRICT_PREFERENCE_PAIRS
        self.assertLessEqual(score_map[("ge", "个")][0], -4.5)
        self.assertEqual(score_map[("ge", "个")][1], 2)
        self.assertGreater(score_map[("ge", "個")][0], score_map[("ge", "个")][0] + 5.0)

        # HK Traditional zhao 着 > 著 while zhu keeps 著 > 着
        self.assertGreater(score_map[("zhao", "着")][0], score_map[("zhao", "著")][0])
        self.assertLess(self.cin_buckets["zhao"].index("着"), self.cin_buckets["zhao"].index("著"))
        self.assertGreater(score_map[("zhu", "著")][0], score_map[("zhu", "着")][0])

        # B6 preference caps: kwan 群 > 羣, ngau 鈎 > 鉤
        self.assertGreater(score_map[("kwan", "群")][0], score_map[("kwan", "羣")][0])
        self.assertGreater(score_map[("ngau", "鈎")][0], score_map[("ngau", "鉤")][0])

        # Ensure non-phonological retroflex<->palatal bare-i cross-links are gone
        ji_targets = {r.canonical_syllable for r in self.engine.routes_by_input.get("ji", ())}
        self.assertNotIn("zi", ji_targets)
        self.assertNotIn("zhi", ji_targets)
        self.assertIn("ji", {r.canonical_syllable for r in self.engine.routes_by_input.get("zi", ())})

        # Ensure TLS CA helper & atomic write helper exist in build_keypinyin.py
        self.assertTrue(callable(bk.build_ssl_context))
        self.assertTrue(callable(bk.atomic_write_text))
        self.assertTrue(callable(bk.is_rejected_char))

        # Verify 1-to-many kSimplifiedVariant characters retain healthy B1 readings (no crash/inversion)
        for syl, ch in (("fa", "髮"), ("fa", "發"), ("zang", "臟"), ("zang", "髒"), ("gan", "乾"), ("gan", "幹")):
            self.assertIn((syl, ch), score_map)
            self.assertEqual(score_map[(syl, ch)][1], 0)

    # 13. Full Dictionary Completeness & Unsolicited-Surface-Only Guard (聯想字 & 首字母拼音)
    def test_13_dictionary_completeness_and_unsolicited_surface_guard(self) -> None:
        # 1. Every attested character in COMMON_HK_HKSCS_CHARS (including 𨳍, 𨳒, 𨳊, 𨶙) and BMP
        #    dictionary characters MUST exist in KeyPinyin.cin and Tier 0 of keypinyin_characters.tsv.
        tier0_chars = {
            e.char
            for entries in self.engine.chars_by_syl.values()
            for e in entries
            if e.tier == 0
        }
        required_dict_chars = bk.COMMON_HK_HKSCS_CHARS | {
            "𨳍", "𨳒", "𨳊", "𨶙", "屌", "撚", "鳩", "柒", "尻", "閪", "屄", "膥", "肏",
        }
        for ch in sorted(required_dict_chars):
            self.assertIn(ch, self.cin_unique_chars, f"Dictionary char {ch} (U+{ord(ch):X}) missing from KeyPinyin.cin")
            self.assertIn(ch, tier0_chars, f"Dictionary char {ch} (U+{ord(ch):X}) missing from Tier 0")

        # 2. Live full-spelling & single-token lookups return attested dictionary characters & phrases.
        self.assertIn("𨳍", [c.text for c in self.engine.decode("cat", top_k=20)])
        self.assertIn("𨳍", [c.text for c in self.engine.decode("qi", top_k=60)])
        self.assertIn("𨳒", [c.text for c in self.engine.decode("diao", top_k=30)])
        self.assertIn("屌", [c.text for c in self.engine.decode("diao", top_k=30)])
        diu_cands = [c.text for c in self.engine.decode("diu", top_k=20)]
        self.assertEqual(diu_cands[0], "丟", "Native Mandarin B1 丟 must stay #1 on diu")
        self.assertIn("𨳒", diu_cands)
        self.assertIn("屌", diu_cands)
        gau_cands = [c.text for c in self.engine.decode("gau", top_k=20)]
        self.assertIn("𨳊", gau_cands)
        self.assertIn("鳩", gau_cands)
        self.assertIn("𨳊", [c.text for c in self.engine.decode("jiu", top_k=50)])
        self.assertIn("𨶙", [c.text for c in self.engine.decode("neng", top_k=30)])
        self.assertIn("𨶙", [c.text for c in self.engine.decode("nian", top_k=40)])

        for full_py, expected_word in (
            ("zheng yin nian", "正音撚"),
            ("zheng zi nian", "正字撚"),
            ("cun dai", "膥袋"),
        ):
            decoded = [c.text for c in self.engine.decode(full_py, top_k=10)]
            self.assertIn(expected_word, decoded, f"Full Pinyin {full_py!r} must decode {expected_word}")

        # 3. Unsolicited-surface exclusion applies ONLY to 首字母拼音 (phrases_by_initials) and 聯想字 (bigrams).
        onset_leaks = [
            (sig, pe.phrase)
            for sig, plist in self.engine.phrases_by_initials.items()
            for pe in plist
            if kref.is_unsolicited_excluded(pe.phrase)
        ]
        self.assertEqual(onset_leaks, [], f"Vulgar terms leaked into 首字母拼音: {onset_leaks}")
        for abbr in ("zyn", "zzn", "cd", "dngf", "tmd", "pj"):
            for cand in self.engine.decode(abbr, top_k=20):
                if cand.bucket == "Onset":
                    self.assertFalse(
                        kref.is_unsolicited_excluded(cand.text),
                        f"首字母拼音 {abbr!r} returned excluded candidate {cand.text!r}",
                    )

        bigram_path = self.dist_dir / "keypinyin_bigrams.tsv"
        bigram_leaks: list[tuple[str, str]] = []
        for line in bigram_path.read_text(encoding="utf-8").splitlines():
            if not line or line.startswith("#") or line.startswith("prev_pinyin\t"):
                continue
            parts = line.split("\t")
            prev_w, curr_w = parts[1], parts[3]
            if kref.is_unsolicited_excluded(prev_w) or kref.is_unsolicited_excluded(curr_w):
                bigram_leaks.append((prev_w, curr_w))
        self.assertEqual(bigram_leaks, [], f"Vulgar terms leaked into 聯想字 bigrams: {bigram_leaks}")

        for prev_w in self.engine.associated_by_prev:
            for sugg in self.engine.suggest_associated_words(prev_w, top_k=20):
                self.assertFalse(
                    kref.is_unsolicited_excluded(sugg),
                    f"聯想字 suggest_associated_words({prev_w!r}) leaked {sugg!r}",
                )
        # Verify legitimate associated suggestions still work & precision guard preserves classical/financial terms
        self.assertIn("辨識", self.engine.suggest_associated_words("語音"))
        self.assertIn("碼", self.engine.suggest_associated_words("查詢"))
        self.assertFalse(kref.is_unsolicited_excluded("斑鳩"))
        self.assertFalse(kref.is_unsolicited_excluded("柒拾"))
        self.assertTrue(kref.is_unsolicited_excluded("𨳍"))
        self.assertTrue(kref.is_unsolicited_excluded("𨳒"))
        self.assertTrue(kref.is_unsolicited_excluded("正音撚"))
        self.assertTrue(kref.is_unsolicited_excluded("他媽的"))

    # 14. Whitespace Parity & Exact-Over-Fuzzy Dual-Track Viterbi
    def test_14_whitespace_and_dual_track_sentences(self) -> None:
        self.assertEqual(self.engine.decode("fan ti zhong wen", top_k=1)[0].text, "繁體中文")
        self.assertEqual(self.engine.decode("xi an", top_k=1)[0].text, "西安")
        self.assertEqual(self.engine.decode("fan\tti\tzhong\twen", top_k=1)[0].text, "繁體中文")

        # Lock every single live composition example shown in docs/assets/hero-showcase-{zh,en}.png
        hero_checks = (
            ("zong wen", "中文", "zhong wen"),
            ("tou fa", "頭髮", ""),
            ("zhao ji", "着急", ""),
            ("li mian", "裏面", ""),
            ("lu xing", "旅行", "lv xing"),
            ("lao si", "老師", "lao shi"),
            ("jintianlaoshijiaowomendazi", "今天老師教我們打字", ""),
        )
        for query, expected_text, expected_hint in hero_checks:
            top = self.engine.decode(query, top_k=3)[0]
            self.assertEqual(top.text, expected_text, f"Hero showcase query {query!r} must rank {expected_text} #1")
            self.assertEqual(top.rescue_hint, expected_hint, f"Hero showcase hint mismatch on {query!r}")

        # Exact Tier 0 beats fuzzy Tier 1 while keeping fuzzy rescue subordinate with Quiet Coach
        dazi = self.engine.decode("dazi", top_k=5)
        self.assertEqual(dazi[0].text, "打字")
        self.assertEqual(dazi[0].rescue_hint, "")
        yiben = self.engine.decode("yiben", top_k=5)
        self.assertEqual(yiben[0].text, "一本")
        self.assertEqual(yiben[1].text, "日本")
        self.assertEqual(yiben[1].rescue_hint, "ri ben")
        fanying = self.engine.decode("fanying", top_k=5)
        self.assertEqual(fanying[0].text, "反應")
        self.assertIn("歡迎", [c.text for c in fanying[:3]])

        # v1.0.1 calibrated mid-frequency exact-over-fuzzy anchors (-1.75 continuous Layer A)
        for exact_q, exact_w in (
            ("qinai", "親愛"),
            ("mingzhu", "名著"),
            ("yuanjian", "元件"),
            ("huiji", "滙集"),
            ("fanan", "犯案"),
        ):
            res = self.engine.decode(exact_q, top_k=5)
            self.assertEqual(res[0].text, exact_w, f"{exact_q} expected exact #1 {exact_w}, got {res[:3]}")
            self.assertEqual(res[0].rescue_hint, "")

        # v1.0.1 B2 character rescue_hint propagation in multi-syllable Viterbi
        haodiu_b2 = [c for c in self.engine.decode("haodiu", top_k=5) if "B2" in c.bucket]
        self.assertTrue(haodiu_b2, "Expected B1+B2 candidates for haodiu")
        for cand in haodiu_b2:
            self.assertEqual(cand.rescue_hint, "hao diao", f"Corrupted B2 Viterbi hint on {cand}")

    # 15. Bilingual Flagship READMEs, SHA-256 Sync, Anchor Slugs & Attribution
    def test_15_bilingual_readmes_sha_sync_and_anchors(self) -> None:
        self.assertFalse((ASSETS_DIR / "architecture.svg").exists(), "Retired architecture.svg must be deleted")
        artifacts = {
            "KeyPinyin.cin": self.cin_path,
            "dist/keypinyin_syllables.tsv": self.dist_dir / "keypinyin_syllables.tsv",
            "dist/keypinyin_characters.tsv": self.dist_dir / "keypinyin_characters.tsv",
            "dist/keypinyin_phrases.tsv": self.dist_dir / "keypinyin_phrases.tsv",
            "dist/keypinyin_bigrams.tsv": self.dist_dir / "keypinyin_bigrams.tsv",
            "dist/keypinyin_strokes.tsv": self.dist_dir / "keypinyin_strokes.tsv",
        }
        digests = {k: hashlib.sha256(p.read_bytes()).hexdigest() for k, p in artifacts.items()}
        sizes = {k: len(p.read_bytes()) for k, p in artifacts.items()}

        specs = (
            (
                "README.md",
                REPO_ROOT / "README.md",
                "## 作者",
                "README.en.md",
                {
                    "docs/assets/logo.png",
                    "docs/assets/hero-showcase-zh.png",
                    "docs/assets/phonological-slots-zh.png",
                    "docs/assets/dual-track-lattice-zh.png",
                    "docs/assets/modeless-helpers-zh.png",
                    "docs/assets/hk-orthography-specimen-zh.png",
                    "docs/assets/star-banner-zh.png",
                    "docs/assets/architecture-overview-zh.png",
                    "docs/assets/badge-watch-zh.svg",
                    "docs/assets/badge-orthography-zh.svg",
                    "docs/assets/badge-coverage-zh.svg",
                    "docs/assets/badge-firewall-zh.svg",
                    "docs/assets/badge-lang-en.svg",
                },
            ),
            (
                "README.en.md",
                REPO_ROOT / "README.en.md",
                "## Author",
                "README.md",
                {
                    "docs/assets/logo.png",
                    "docs/assets/hero-showcase-en.png",
                    "docs/assets/phonological-slots-en.png",
                    "docs/assets/dual-track-lattice-en.png",
                    "docs/assets/modeless-helpers-en.png",
                    "docs/assets/hk-orthography-specimen-en.png",
                    "docs/assets/star-banner-en.png",
                    "docs/assets/architecture-overview-en.png",
                    "docs/assets/badge-watch-en.svg",
                    "docs/assets/badge-orthography-en.svg",
                    "docs/assets/badge-coverage-en.svg",
                    "docs/assets/badge-firewall-en.svg",
                    "docs/assets/badge-lang-zh.svg",
                },
            ),
        )

        referenced_assets: set[str] = set()
        for label, path, author_heading, sibling, required_assets in specs:
            text = path.read_text(encoding="utf-8")
            low = text.lower()
            with self.subTest(readme=label):
                for name, sha in digests.items():
                    self.assertIn(sha, text, f"Missing/stale SHA-256 for {name} in {label}")
                    self.assertIn(f"{sizes[name]:,}", text, f"Missing/stale byte size for {name} in {label}")
                self.assertIn(f"]({sibling})", text, f"Missing sibling link {sibling} in {label}")
                for repo_url in (
                    "https://github.com/keithligh/KeyPinyin",
                    "https://github.com/keithligh/KeyKeyWin",
                    "https://github.com/keithligh/KeyKeyMac",
                    "https://github.com/keithligh/NewYale",
                ):
                    self.assertIn(repo_url, text, f"Missing ecosystem link {repo_url} in {label}")
                self.assertIn("<details>", text)
                self.assertIn("<kbd>", text)
                self.assertNotIn("```mermaid", low)
                self.assertNotIn("shields.io", low)
                self.assertNotIn("badgen.net", low)
                # Creator attribution above first --- and in Author section
                top_block = text.split("\n---\n", 1)[0]
                self.assertIn(author_heading, text)
                author_block = text.split(author_heading, 1)[1].split("\n---\n", 1)[0]
                for sec in (top_block, author_block):
                    self.assertIn("created by", sec.lower())
                    self.assertIn("Keith Li", sec)
                    self.assertIn("keithli.com", sec)
                    self.assertIn("linkedin.com/in/keithlihk", sec)
                # Zero > blockquote accent bars outside fences
                in_fence = False
                for lineno, line in enumerate(text.splitlines(), 1):
                    if line.strip().startswith("```"):
                        in_fence = not in_fence
                        continue
                    if not in_fence:
                        self.assertFalse(
                            line.lstrip().startswith(">"),
                            f"Blockquote line in {label}:{lineno}: {line!r}",
                        )
                # Exact asset set match
                found_assets = set(ASSET_REF_RE.findall(text))
                self.assertEqual(found_assets, required_assets)
                referenced_assets.update(found_assets)
                # Every internal #anchor resolves to a valid GitHub heading slug
                slugs = github_heading_slugs(text)
                anchors = set(HREF_ANCHOR_RE.findall(text)) | set(MD_ANCHOR_RE.findall(text))
                self.assertTrue(anchors)
                for anc in anchors:
                    self.assertIn(anc, slugs, f"Broken anchor #{anc} in {label}; valid={sorted(slugs)}")

        disk_assets = {f"docs/assets/{p.name}" for p in ASSETS_DIR.iterdir() if p.is_file()}
        self.assertEqual(disk_assets, referenced_assets, "Orphan or missing files in docs/assets/")

        # Complete consolidated monograph anchor & asset parity
        complete_path = REPO_ROOT / "docs" / "COMPLETE_REFERENCE.md"
        self.assertTrue(complete_path.is_file(), "Missing docs/COMPLETE_REFERENCE.md")
        complete_text = complete_path.read_text(encoding="utf-8")
        complete_slugs = github_heading_slugs(complete_text)
        complete_anchors = set(HREF_ANCHOR_RE.findall(complete_text)) | set(MD_ANCHOR_RE.findall(complete_text))
        self.assertTrue(complete_anchors)
        for anc in complete_anchors:
            self.assertIn(anc, complete_slugs, f"Broken anchor #{anc} in COMPLETE_REFERENCE.md")
        for expected_plate in (
            "assets/logo.png",
            "assets/hero-showcase-en.png",
            "assets/phonological-slots-en.png",
            "assets/dual-track-lattice-en.png",
            "assets/modeless-helpers-en.png",
            "assets/hk-orthography-specimen-en.png",
            "assets/star-banner-en.png",
            "assets/architecture-overview-en.png",
        ):
            self.assertIn(expected_plate, complete_text, f"Missing {expected_plate} in COMPLETE_REFERENCE.md")

        # Formal academic research methodology monograph, cross-links & peer-reviewed citations
        research_path = REPO_ROOT / "docs" / "RESEARCH_METHODOLOGY.md"
        self.assertTrue(research_path.is_file(), "Missing docs/RESEARCH_METHODOLOGY.md")
        research_text = research_path.read_text(encoding="utf-8")
        readme_zh_text = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        readme_en_text = (REPO_ROOT / "README.en.md").read_text(encoding="utf-8")
        spec_text = (REPO_ROOT / "docs" / "SPECIFICATION.md").read_text(encoding="utf-8")
        port_text = (REPO_ROOT / "docs" / "PORTING_GUIDE.md").read_text(encoding="utf-8")
        self.assertIn("docs/RESEARCH_METHODOLOGY.md", readme_zh_text)
        self.assertIn("docs/RESEARCH_METHODOLOGY.md", readme_en_text)
        self.assertIn("RESEARCH_METHODOLOGY.md", spec_text)
        self.assertIn("RESEARCH_METHODOLOGY.md", port_text)
        self.assertIn("## 研究方法論與學術基礎", readme_zh_text)
        self.assertIn("## Research Methodology and Academic Foundations", readme_en_text)
        for scholar in (
            "Raskin", "Logan", "Chao", "Chen", "Jia", "Flege",
            "Bauer", "To, C. K. S.", "Kalyuga", "Schmidt", "Halpern", "Landau",
        ):
            self.assertIn(scholar, research_text, f"Missing verified citation {scholar} in RESEARCH_METHODOLOGY.md")
            self.assertIn(scholar, readme_zh_text, f"Missing verified citation {scholar} in README.md")
            self.assertIn(scholar, readme_en_text, f"Missing verified citation {scholar} in README.en.md")

        # Exact conformance vector count sync & GitHub-safe fenced ```math blocks
        actual_vec_count = sum(
            1
            for line in self.vectors_path.read_text(encoding="utf-8").splitlines()
            if line and not line.startswith("#") and not line.startswith("id\t")
        )
        for doc_label, doc_text in (
            ("README.md", readme_zh_text),
            ("README.en.md", readme_en_text),
            ("RESEARCH_METHODOLOGY.md", research_text),
            ("COMPLETE_REFERENCE.md", complete_text),
        ):
            self.assertIn(str(actual_vec_count), doc_text, f"Stale vector count in {doc_label} (expected {actual_vec_count})")
        for math_label, math_text in (
            ("RESEARCH_METHODOLOGY.md", research_text),
            ("COMPLETE_REFERENCE.md", complete_text),
        ):
            self.assertGreaterEqual(math_text.count("```math"), 5, f"Missing fenced ```math blocks in {math_label}")
            self.assertNotIn("\\min\\!", math_text, f"Unescaped \\min\\! breaks GitHub MathJax in {math_label}")
        self.assertIn("Domains I through VII", research_text)
        self.assertNotIn("Domains I through V ", research_text)

        # Public privacy guard (Unicode escapes so this file itself carries zero literal matches)
        forbidden_re = re.compile(
            "|".join((
                "\u6559\u80b2\u5c40",
                "Education " + "Bureau",
                r"\bE" + r"DB\b",
                "Nor" + "man",
                "Everyday " + "Things",
                "\u8a2d\u8a08\u7684\u5fc3\u7406\u5b78",
                "\u5e38\u7528\u5b57\u5b57\u5f62\u8868",
                "\u9999\u6e2f\u5c0f\u5b78\u5b78\u7fd2\u5b57\u8a5e\u8868",
                "Primary " + "2",
                "\u516b\u9054\u901a",
                "\u6e2f\u9435",
                "\u516c\u4ed4\u9eb5",
                "\u516c\u4ed4\u9762",
                "\u8cc7\u8a0a\u8207\u5275\u65b0\u79d1\u6280",
            )),
            re.IGNORECASE,
        )
        tracked_out = subprocess.check_output(["git", "ls-files"], cwd=REPO_ROOT, text=True)
        for rel in tracked_out.splitlines():
            if rel == "dist/keypinyin_phrases.tsv" or rel.endswith(".png"):
                continue
            p = REPO_ROOT / rel
            if not p.is_file():
                continue
            txt = p.read_text(encoding="utf-8")
            self.assertIsNone(
                forbidden_re.search(txt),
                f"Forbidden internal-note reference leaked into public file: {rel}",
            )
            if rel.endswith((".md", ".svg")) or rel == "KeyPinyin.cin":
                self.assertNotIn("\u2014", txt, f"Em-dash found in public file: {rel}")
                self.assertNotIn(" -- ", txt, f"Double-dash found in public prose: {rel}")

        # Positive canonical showcase lock across public READMEs & consolidated monograph
        positive_showcase = (
            ("zhuming", "著名"),
            ("zhuzuo", "著作"),
            ("womenyiqixuezhongwen", "我們一起學中文"),
            ("dianyin", "電影"),
            ("zongwenlaosi", "中文老師"),
            ("juese", "角色"),
            ("jiaose", "角色"),
            ("woniu", "蝸牛"),
            ("guaniu", "蝸牛"),
            ("shian", "食安"),
            ("sikao", "思考"),
            ("dimian", "地面"),
        )
        for query, expected_word in positive_showcase:
            top = self.engine.decode(query, top_k=3)
            self.assertTrue(top and top[0].text == expected_word, f"{query} must rank {expected_word} #1")
            for doc_label, doc_text in (
                ("README.md", readme_zh_text),
                ("README.en.md", readme_en_text),
                ("COMPLETE_REFERENCE.md", complete_text),
            ):
                self.assertIn(expected_word, doc_text, f"Missing verified showcase {expected_word} in {doc_label}")

    # 16. Studio SVG XML, Amber-Brass Palette, PNG IHDR Transparency & Badge Checks
    def test_16_studio_svgs_xml_and_badge_metrics(self) -> None:
        svg_ns = "{http://www.w3.org/2000/svg}"
        allowed_right = {"#b45309", "#92400e", "#1e3a8a", "#334155"}
        forbidden_palette = (
            "#2d1b4e", "#3b1f68", "#7c3aed", "#4c2882", "#5b21b6",
            "#ff5a36", "#ff4d38", "#0066ff", "#00b8ff", "#e11d48",
        )
        svgs = sorted(ASSETS_DIR.glob("*.svg"))
        self.assertEqual(len(svgs), 10, f"Expected 10 studio badge SVGs, found {len(svgs)}")
        for svg_path in svgs:
            text = svg_path.read_text(encoding="utf-8")
            low = text.lower()
            with self.subTest(svg=svg_path.name):
                for bad_hex in forbidden_palette:
                    self.assertNotIn(bad_hex, low, f"Forbidden color {bad_hex} in {svg_path.name}")
                for lic in EXCLUDED_LICENSES:
                    self.assertNotIn(lic, low, f"Excluded license string {lic} in {svg_path.name}")
                root = ET.fromstring(text)
                self.assertEqual(root.tag, f"{svg_ns}svg")
                title_el = root.find(f"{svg_ns}title")
                self.assertIsNotNone(title_el)
                self.assertTrue((title_el.text or "").strip())
                if svg_path.name.startswith("badge-"):
                    total_w = float(root.attrib["width"])
                    self.assertEqual(root.attrib.get("height"), "24")
                    self.assertEqual(root.attrib.get("viewBox"), f"0 0 {int(total_w)} 24")
                    g_clip = root.find(f"{svg_ns}g[@clip-path]")
                    self.assertIsNotNone(g_clip)
                    rects = g_clip.findall(f"{svg_ns}rect")
                    self.assertEqual(len(rects), 3)
                    self.assertEqual(rects[0].attrib.get("fill", "").lower(), "#0f172a")
                    self.assertIn(rects[1].attrib.get("fill", "").lower(), allowed_right)
                    lw = float(rects[0].attrib["width"])
                    rw = float(rects[1].attrib["width"])
                    self.assertAlmostEqual(lw + rw, total_w, places=1)
                    texts = [(t.text or "").strip() for t in root.findall(f".//{svg_ns}text") if (t.text or "").strip()]
                    self.assertEqual(len(texts), 2)
                    for seg_label, seg_w in ((texts[0], lw), (texts[1], rw)):
                        est_w = sum(11.5 if ord(ch) > 0x2E80 else (7.1 if ch.isupper() else 5.9) for ch in seg_label)
                        self.assertLessEqual(
                            est_w,
                            seg_w - 8.0,
                            f"Badge {svg_path.name} label {seg_label!r} too tight: est={est_w:.1f} vs {seg_w:.1f}",
                        )
                else:
                    self.fail(f"Unexpected SVG file: {svg_path.name}")

        # Validate all 15 editorial RGBA 32-bit PNGs (transparent outer corners for GitHub Dark)
        expected_pngs = (
            ("logo.png", 256, 256),
            ("hero-showcase-zh.png", 1788, 800),
            ("hero-showcase-en.png", 1788, 800),
            ("phonological-slots-zh.png", 1788, 680),
            ("phonological-slots-en.png", 1788, 680),
            ("dual-track-lattice-zh.png", 1788, 680),
            ("dual-track-lattice-en.png", 1788, 680),
            ("modeless-helpers-zh.png", 1788, 512),
            ("modeless-helpers-en.png", 1788, 512),
            ("hk-orthography-specimen-zh.png", 1788, 704),
            ("hk-orthography-specimen-en.png", 1788, 704),
            ("architecture-overview-zh.png", 1788, 792),
            ("architecture-overview-en.png", 1788, 792),
            ("star-banner-zh.png", 1788, 208),
            ("star-banner-en.png", 1788, 208),
        )
        pngs_on_disk = sorted(p.name for p in ASSETS_DIR.glob("*.png"))
        self.assertEqual(pngs_on_disk, sorted(name for name, _, _ in expected_pngs))
        for png_name, exp_w, exp_h in expected_pngs:
            png_bytes = (ASSETS_DIR / png_name).read_bytes()
            self.assertEqual(png_bytes[:8], b"\x89PNG\r\n\x1a\n", f"Bad PNG header: {png_name}")
            w, h, bit_depth, color_type = struct.unpack(">IIBB", png_bytes[16:26])
            self.assertEqual((w, h, bit_depth, color_type), (exp_w, exp_h, 8, 6), png_name)
            # Concatenate IDAT chunks and verify corner pixel (0,0) alpha == 0
            idat = bytearray()
            pos = 8
            while pos < len(png_bytes):
                chunk_len = struct.unpack(">I", png_bytes[pos : pos + 4])[0]
                chunk_type = png_bytes[pos + 4 : pos + 8]
                if chunk_type == b"IDAT":
                    idat.extend(png_bytes[pos + 8 : pos + 8 + chunk_len])
                elif chunk_type == b"IEND":
                    break
                pos += 12 + chunk_len
            raw = zlib.decompress(bytes(idat))
            self.assertEqual(raw[4], 0, f"{png_name} corner (0,0) alpha must be 0 for dark-mode corners")


if __name__ == "__main__":
    unittest.main(verbosity=2)
