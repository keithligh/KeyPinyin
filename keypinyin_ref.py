#!/usr/bin/env python3
"""
keypinyin_ref.py: Zero-Dependency Reference DAG + Viterbi Decoder for KeyPinyin (啟拼) v1.0.1

Reads the portable dist/keypinyin_*.tsv tables and demonstrates:
  - Continuous multi-syllable DAG + Viterbi sentence/phrase decoding with OpenFormosa bigrams
  - Explicit apostrophe (') syllable boundary cutting (e.g. xi'an -> 西安, fang'an -> 方案)
  - Strict B6 single_token_only isolation (sik -> 食/識, sikao -> 思考 never sik+ao)
  - Class I zero-collision rescues (B3 un-contracted/v, B4 empty slots, B5 motor slips)
  - Class II Layer A 1-hop accent mergers (zh<->z, sh<->s, n<->l, f<->hu, r<->y, in<->ing, etc.)
  - Subordinate onset-abbreviation lookup (e.g. srf -> 輸入法, hypy -> 漢語拼音, ftzw -> 繁體中文)
  - Modeless UX primitives:
      * extract_phrase_edge_char (以詞定字 '[' / ']')
      * filter_candidates_by_stroke (optional Tab 5-stroke hspnz filter)
      * resolve_post_digit_punct (3.14 / 12:30 half-width auto-resolution)
      * format_quiet_coach_hint (strictly silent on canonical B1; concise hint on rescues)

Author: Keith Li (https://keithli.com, https://www.linkedin.com/in/keithlihk/)
License: MIT
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys
from collections import defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class SyllableRoute:
    input_key: str
    canonical_syllable: str
    bucket: str
    tier: int
    penalty: float
    dag_scope: str
    rescue_hint: str


@dataclass(frozen=True)
class CharEntry:
    syllable: str
    char: str
    score: float
    bucket: str
    tier: int
    source: str
    rescue_hint: str


@dataclass(frozen=True)
class PhraseEntry:
    pinyin_key: str
    phrase: str
    score: float
    variant: str
    source: str


@dataclass(frozen=True)
class Candidate:
    text: str
    score: float
    tier: int
    bucket: str
    canonical_pinyin: str
    rescue_hint: str


# ---------------------------------------------------------------------------
# Modeless UX Primitives
# ---------------------------------------------------------------------------

STROKE_NORMALIZE_MAP = {
    "w": "h", "h": "h", "1": "h",
    "s": "s", "2": "s",
    "a": "p", "p": "p", "3": "p",
    "d": "n", "n": "n", "4": "n",
    "z": "z", "5": "z",
}

FULLWIDTH_PUNCT_MAP = {
    ".": "。",
    ",": "，",
    ":": "：",
    ";": "；",
    "?": "？",
    "!": "！",
}


def normalize_stroke_prefix(raw: str) -> str:
    """Normalize user stroke input (hspnz, wsadz, or 12345) into canonical hspnz."""
    out: list[str] = []
    for ch in raw.strip().lower():
        mapped = STROKE_NORMALIZE_MAP.get(ch)
        if mapped is None:
            raise ValueError(f"Invalid stroke key: {ch!r} (expected h/s/p/n/z, w/s/a/d/z, or 1-5)")
        out.append(mapped)
    return "".join(out)


def extract_phrase_edge_char(phrase: str, key: str) -> str:
    """
    Modeless '以詞定字' (phrase-to-character extraction):
      '[' selects the first character of a candidate phrase.
      ']' selects the last character of a candidate phrase.
    """
    if not phrase:
        raise ValueError("Cannot extract edge character from empty phrase")
    if key == "[":
        return phrase[0]
    if key == "]":
        return phrase[-1]
    raise ValueError(f"Unsupported edge-selection key: {key!r} (expected '[' or ']')")


def filter_candidates_by_stroke(
    candidates: list[Candidate],
    stroke_prefix: str,
    strokes_by_char: dict[str, str],
) -> list[Candidate]:
    """
    Optional Tab 5-stroke filter: filters candidates whose target character (or first
    character for multi-character phrases) starts with the given hspnz stroke prefix,
    preserving original ranking order.
    """
    if not stroke_prefix:
        return list(candidates)
    norm = normalize_stroke_prefix(stroke_prefix)
    filtered: list[Candidate] = []
    for cand in candidates:
        if not cand.text:
            continue
        code = strokes_by_char.get(cand.text[0], "")
        if code.startswith(norm):
            filtered.append(cand)
    return filtered


def resolve_post_digit_punct(prev_char: str, key: str) -> str:
    """
    Modeless punctuation disambiguation eliminating decimal/time mode errors:
      - After ASCII digits '0'..'9': '.', ':', ',' stay half-width (3.14, 12:30, 1,000).
      - Otherwise: full-width Chinese punctuation (。，：；？！).
    """
    if len(prev_char) == 1 and "0" <= prev_char <= "9":
        if key in (".", ":", ","):
            return key
    return FULLWIDTH_PUNCT_MAP.get(key, key)


def format_quiet_coach_hint(candidate: Candidate) -> str:
    """
    Quiet Coach feedback: strictly silent ('') on canonical B1 typing; displays a
    non-blocking standard Pinyin hint ONLY when a non-canonical rescue fired.
    """
    if not candidate.rescue_hint:
        return ""
    return f"標準拼音：{candidate.rescue_hint}"


# ---------------------------------------------------------------------------
# Unsolicited-Surface Guard (Applies ONLY to 聯想字 & 首字母拼音)
# Full-syllable Pinyin and single-token dictionary lookup MUST NEVER censor
# attested dictionary characters or phrases.
# ---------------------------------------------------------------------------

UNSOLICITED_EXCLUDED_CHARS = frozenset({
    "屌", "撚", "閪", "屄", "膥", "肏", "尻", "𨳍", "𨳒", "𨳊", "𨶙",
})

UNSOLICITED_CONTEXTUAL_VULGAR_CHARS = frozenset({"鳩", "柒"})

# Attested zoological, classical, and financial-numeral compounds containing 鳩/柒
# that remain allowed in unsolicited onset/associated lookup.
UNSOLICITED_SAFE_COMPOUNDS = (
    "斑鳩", "鳩佔", "鳩集", "鳩摩", "雎鳩",
    "柒拾", "柒佰", "柒仟", "柒萬", "陸柒", "柒捌",
)

UNSOLICITED_EXCLUDED_SUBSTRINGS = (
    "仆街", "冚家", "頂你個肺", "你老母", "老母",
    "他媽", "媽的", "操你", "幹你", "雞巴", "雞掰",
    "靠北", "靠腰", "傻逼", "牛逼", "裝逼", "食屎", "吃屎",
)


def is_unsolicited_excluded(text: str) -> bool:
    """
    Return True iff text should be suppressed from unsolicited surfaces ONLY:
      1. 聯想字 (associated next-word / bigram suggestions)
      2. 首字母拼音 (onset-initial abbreviation expansion)
    Never call this predicate to drop entries from full-spelling IME dictionaries.
    """
    if not text:
        return False
    if any(ch in UNSOLICITED_EXCLUDED_CHARS for ch in text):
        return True
    if any(sub in text for sub in UNSOLICITED_EXCLUDED_SUBSTRINGS):
        return True
    if any(ch in UNSOLICITED_CONTEXTUAL_VULGAR_CHARS for ch in text):
        if not any(safe in text for safe in UNSOLICITED_SAFE_COMPOUNDS):
            return True
    return False


# ---------------------------------------------------------------------------
# Reference DAG + Viterbi Engine
# ---------------------------------------------------------------------------


class KeyPinyinEngine:
    """Zero-dependency reference decoder operating directly on dist/keypinyin_*.tsv."""

    MAX_SYL_KEY_LEN = 6
    MAX_PHRASE_SYLS = 6
    MAX_CHAIN_PENALTY = -3.60
    BEAM_WIDTH = 12
    SEGMENT_TRANSITION_PENALTY = -0.35
    PHRASE_COHESION_BONUS_PER_EXTRA_SYL = 0.35
    CONTINUOUS_LAYER_A_INIT_PENALTY = -1.75
    CONTINUOUS_LAYER_A_CODA_PENALTY = -1.75
    ONSET_PHRASE_PENALTY = -2.20

    @classmethod
    def continuous_route_penalty(cls, route: SyllableRoute) -> float:
        """Continuous multi-syllable DAG penalty keeping exact Tier 0 ahead of fuzzy Tier 1."""
        if route.bucket == "LayerA_Init":
            return cls.CONTINUOUS_LAYER_A_INIT_PENALTY
        if route.bucket == "LayerA_Coda":
            return cls.CONTINUOUS_LAYER_A_CODA_PENALTY
        return route.penalty

    def __init__(self, dist_dir: pathlib.Path | str) -> None:
        self.dist_dir = pathlib.Path(dist_dir)
        self.routes_by_input: dict[str, list[SyllableRoute]] = defaultdict(list)
        self.chars_by_syl: dict[str, list[CharEntry]] = defaultdict(list)
        self.phrases_by_key: dict[str, list[PhraseEntry]] = defaultdict(list)
        self.bigrams: dict[tuple[str, str], float] = {}
        self.associated_by_prev: dict[str, list[tuple[str, float]]] = defaultdict(list)
        self.strokes_by_char: dict[str, str] = {}
        self.phrases_by_initials: dict[str, list[PhraseEntry]] = defaultdict(list)
        self._load_all()

    def _load_all(self) -> None:
        # 1. Syllables
        with open(self.dist_dir / "keypinyin_syllables.tsv", "r", encoding="utf-8") as f:
            for line in f:
                s = line.rstrip("\n")
                if not s or s.startswith("#") or s.startswith("input_key\t"):
                    continue
                parts = s.split("\t")
                inp, canon, bkt, tier_s, pen_s, scope = parts[:6]
                hint = parts[6] if len(parts) > 6 else ""
                route = SyllableRoute(
                    input_key=inp,
                    canonical_syllable=canon,
                    bucket=bkt,
                    tier=int(tier_s),
                    penalty=float(pen_s),
                    dag_scope=scope,
                    rescue_hint=hint,
                )
                self.routes_by_input[inp].append(route)

        # 2. Characters
        with open(self.dist_dir / "keypinyin_characters.tsv", "r", encoding="utf-8") as f:
            for line in f:
                s = line.rstrip("\n")
                if not s or s.startswith("#") or s.startswith("syllable\t"):
                    continue
                parts = s.split("\t")
                syl, ch, sc_s, bkt, tier_s, src = parts[:6]
                hint = parts[6] if len(parts) > 6 else ""
                self.chars_by_syl[syl].append(
                    CharEntry(
                        syllable=syl,
                        char=ch,
                        score=float(sc_s),
                        bucket=bkt,
                        tier=int(tier_s),
                        source=src,
                        rescue_hint=hint,
                    )
                )

        # 3. Phrases
        init_buckets: dict[str, list[PhraseEntry]] = defaultdict(list)
        with open(self.dist_dir / "keypinyin_phrases.tsv", "r", encoding="utf-8") as f:
            for line in f:
                s = line.rstrip("\n")
                if not s or s.startswith("#") or s.startswith("pinyin_key\t"):
                    continue
                parts = s.split("\t")
                pkey, phrase, sc_s, variant, src = parts[:5]
                entry = PhraseEntry(
                    pinyin_key=pkey,
                    phrase=phrase,
                    score=float(sc_s),
                    variant=variant,
                    source=src,
                )
                self.phrases_by_key[pkey].append(entry)
                syls = pkey.split(" ")
                if 2 <= len(syls) <= 4 and entry.score >= -3.6 and not is_unsolicited_excluded(entry.phrase):
                    first_sig = "".join(sy[0] for sy in syls)
                    init_buckets[first_sig].append(entry)
                    # Also index digraph-preserving signature if any syllable starts with zh/ch/sh
                    if any(sy.startswith(("zh", "ch", "sh")) for sy in syls):
                        digraph_sig = "".join(
                            sy[:2] if sy.startswith(("zh", "ch", "sh")) else sy[0]
                            for sy in syls
                        )
                        if digraph_sig != first_sig:
                            init_buckets[digraph_sig].append(entry)

        for sig, entries in init_buckets.items():
            entries.sort(key=lambda e: (-e.score, e.phrase))
            dedup: list[PhraseEntry] = []
            seen: set[str] = set()
            for e in entries:
                if e.phrase not in seen:
                    seen.add(e.phrase)
                    dedup.append(e)
                    if len(dedup) >= 12:
                        break
            self.phrases_by_initials[sig] = dedup

        # 4. Bigrams & 聯想字 (Associated next-word suggestions)
        assoc_map: dict[str, dict[str, float]] = defaultdict(dict)
        with open(self.dist_dir / "keypinyin_bigrams.tsv", "r", encoding="utf-8") as f:
            for line in f:
                s = line.rstrip("\n")
                if not s or s.startswith("#") or s.startswith("prev_pinyin\t"):
                    continue
                parts = s.split("\t")
                _pp, prev_w, _cp, curr_w, prob_s = parts[:5]
                key = (prev_w, curr_w)
                prob = float(prob_s)
                if key not in self.bigrams or prob > self.bigrams[key]:
                    self.bigrams[key] = prob
                if not is_unsolicited_excluded(prev_w) and not is_unsolicited_excluded(curr_w):
                    prev_p = assoc_map[prev_w].get(curr_w)
                    if prev_p is None or prob > prev_p:
                        assoc_map[prev_w][curr_w] = prob
        for prev_w, cmap in assoc_map.items():
            self.associated_by_prev[prev_w] = sorted(
                cmap.items(), key=lambda kv: (-kv[1], kv[0])
            )

        # 5. Strokes
        with open(self.dist_dir / "keypinyin_strokes.tsv", "r", encoding="utf-8") as f:
            for line in f:
                s = line.rstrip("\n")
                if not s or s.startswith("#") or s.startswith("char\t"):
                    continue
                parts = s.split("\t")
                if len(parts) >= 2:
                    self.strokes_by_char[parts[0]] = parts[1]

    def suggest_associated_words(self, prev_word: str, top_k: int = 9) -> list[str]:
        """
        Return 聯想字 (post-commit associated next-word suggestions) for prev_word,
        strictly excluding vulgar/profane unsolicited completions.
        """
        if not prev_word or is_unsolicited_excluded(prev_word):
            return []
        return [
            w for w, _p in self.associated_by_prev.get(prev_word, ())
            if not is_unsolicited_excluded(w)
        ][:top_k]

    def decode_single_token(self, token: str, top_k: int = 20) -> list[Candidate]:
        """Decode a single whole-buffer syllable token with strict 4-tier non-interleaved ordering."""
        routes = self.routes_by_input.get(token)
        if not routes:
            return []

        best_by_char: dict[str, tuple[int, int, float, Candidate]] = {}
        for r in routes:
            if r.bucket == "B6":
                for entry in self.chars_by_syl.get(r.input_key, ()):
                    cand = Candidate(
                        text=entry.char,
                        score=round(entry.score + r.penalty, 4),
                        tier=0,
                        bucket="B6",
                        canonical_pinyin=entry.rescue_hint or r.input_key,
                        rescue_hint=entry.rescue_hint,
                    )
                    rank_key = (0, 0, -cand.score)
                    prev = best_by_char.get(entry.char)
                    if prev is None or rank_key < prev[:3]:
                        best_by_char[entry.char] = (rank_key[0], rank_key[1], rank_key[2], cand)
                continue

            for entry in self.chars_by_syl.get(r.canonical_syllable, ()):
                if r.bucket in ("LayerA_Init", "LayerA_Coda"):
                    if entry.tier != 0 or entry.bucket != "B1":
                        continue
                    eff_tier = 1
                    subtier = 0
                elif r.bucket == "B2":
                    if entry.tier != 0 or entry.bucket != "B1":
                        continue
                    eff_tier = 0
                    subtier = 1
                else:
                    eff_tier = entry.tier
                    subtier = 0 if entry.bucket != "B2" else 1

                eff_score = round(entry.score + r.penalty, 4)
                eff_hint = r.rescue_hint if r.rescue_hint else entry.rescue_hint
                eff_bucket = r.bucket if r.bucket != "B1" else entry.bucket
                cand = Candidate(
                    text=entry.char,
                    score=eff_score,
                    tier=eff_tier,
                    bucket=eff_bucket,
                    canonical_pinyin=r.canonical_syllable,
                    rescue_hint=eff_hint,
                )
                rank_key = (eff_tier, subtier, -eff_score)
                prev = best_by_char.get(entry.char)
                if prev is None or rank_key < prev[:3]:
                    best_by_char[entry.char] = (rank_key[0], rank_key[1], rank_key[2], cand)

        ranked = sorted(
            best_by_char.values(),
            key=lambda x: (x[0], x[1], x[2], ord(x[3].text)),
        )
        return [item[3] for item in ranked[:top_k]]

    def decode(self, raw_input: str, top_k: int = 10) -> list[Candidate]:
        """
        Decode arbitrary lowercase Pinyin input (single syllable, continuous multi-syllable
        string, apostrophe-delimited string, or onset abbreviation) into top-K Candidates.
        """
        cleaned = raw_input.strip().lower()
        if not cleaned:
            return []

        has_explicit_boundary = ("'" in cleaned) or any(ch.isspace() for ch in cleaned)
        segments = [seg for seg in re.split(r"['\s]+", cleaned) if seg]
        if not segments:
            return []

        # Distinguish canonical B1 single syllables (e.g. 'xian' -> 先/線; 'xi'an' / 'xi an' -> 西安)
        # from non-canonical Class I rescue keys (B3..B6) which MUST NOT override exact
        # canonical multi-syllable Mandarin phrases (e.g. shian->食安, sikao->思考, dimian->地面).
        joined = "".join(segments)
        total_len = len(joined)
        whole_routes = self.routes_by_input.get(joined, ()) if not has_explicit_boundary else ()
        is_whole_single_route = bool(whole_routes)
        is_canonical_b1_token = any(r.bucket == "B1" for r in whole_routes)

        # Map segment boundaries so syllable edges never cross explicit apostrophes
        seg_bounds: list[tuple[int, int]] = []
        offset = 0
        for seg in segments:
            seg_bounds.append((offset, offset + len(seg)))
            offset += len(seg)

        # 1. Build syllable DAG edges (strictly enforcing B6 single_token_only)
        syl_edges: dict[int, list[tuple[int, SyllableRoute]]] = defaultdict(list)
        for seg_start, seg_end in seg_bounds:
            seg_len = seg_end - seg_start
            for rel_i in range(seg_len):
                abs_i = seg_start + rel_i
                max_l = min(self.MAX_SYL_KEY_LEN, seg_end - abs_i)
                for L in range(1, max_l + 1):
                    sub = joined[abs_i : abs_i + L]
                    rlist = self.routes_by_input.get(sub)
                    if not rlist:
                        continue
                    for r in rlist:
                        if r.dag_scope == "single_token_only":
                            # Hard guard: B6 fires ONLY when matching the entire raw buffer
                            if not (not has_explicit_boundary and abs_i == 0 and L == total_len):
                                continue
                        syl_edges[abs_i].append((abs_i + L, r))

        # 2. If single whole token and NO multi-syllable phrase splits it cleanly,
        # return exact 4-tier single-token candidates immediately.
        single_token_cands: list[Candidate] = []
        if is_whole_single_route:
            single_token_cands = self.decode_single_token(joined, top_k=top_k)

        # 3. Build word-level lattice edges (phrases of 2..MAX_PHRASE_SYLS + single chars)
        # Edge: (end_pos, text, base_score, tier, bucket, canonical_pinyin, rescue_hint)
        word_edges: dict[int, list[tuple[int, str, float, int, str, str, str]]] = defaultdict(list)

        def collect_chains(
            start_pos: int,
            cur_pos: int,
            chain: list[SyllableRoute],
            cum_pen: float,
        ) -> None:
            depth = len(chain)
            if depth >= 2:
                pkey = " ".join(r.canonical_syllable for r in chain)
                plist = self.phrases_by_key.get(pkey)
                if plist:
                    has_rescue = any(r.rescue_hint != "" for r in chain)
                    hint = pkey if has_rescue else ""
                    worst_tier = max(r.tier for r in chain)
                    bkt_label = "+".join(dict.fromkeys(r.bucket for r in chain))
                    cohesion = self.PHRASE_COHESION_BONUS_PER_EXTRA_SYL * (depth - 1)
                    for pe in plist[:6]:
                        word_edges[start_pos].append((
                            cur_pos,
                            pe.phrase,
                            round(pe.score + cum_pen + cohesion, 4),
                            worst_tier,
                            bkt_label,
                            pkey,
                            hint,
                        ))
            if depth >= self.MAX_PHRASE_SYLS or cur_pos >= total_len:
                return
            for nxt_pos, route in syl_edges.get(cur_pos, ()):
                if route.bucket == "B6":
                    continue
                nxt_pen = cum_pen + self.continuous_route_penalty(route)
                if nxt_pen < self.MAX_CHAIN_PENALTY:
                    continue
                chain.append(route)
                collect_chains(start_pos, nxt_pos, chain, nxt_pen)
                chain.pop()

        for pos in range(total_len):
            if pos not in syl_edges:
                continue
            # Single-syllable word edges
            for end_pos, route in syl_edges[pos]:
                r_pen = self.continuous_route_penalty(route)
                if route.bucket == "B6":
                    for entry in self.chars_by_syl.get(route.input_key, ())[:6]:
                        word_edges[pos].append((
                            end_pos,
                            entry.char,
                            round(entry.score + r_pen, 4),
                            0,
                            "B6",
                            entry.rescue_hint or route.input_key,
                            entry.rescue_hint,
                        ))
                else:
                    # Take top active characters for this syllable
                    taken = 0
                    for entry in self.chars_by_syl.get(route.canonical_syllable, ()):
                        if entry.tier > 0 and taken >= 3:
                            break
                        if route.bucket in ("LayerA_Init", "LayerA_Coda") and (
                            entry.tier != 0 or entry.bucket != "B1"
                        ):
                            continue
                        hint = route.rescue_hint if route.rescue_hint else entry.rescue_hint
                        bkt = route.bucket if route.bucket != "B1" else entry.bucket
                        target_py = (
                            entry.rescue_hint
                            if (not route.rescue_hint and entry.rescue_hint)
                            else route.canonical_syllable
                        )
                        word_edges[pos].append((
                            end_pos,
                            entry.char,
                            round(entry.score + r_pen, 4),
                            max(route.tier, entry.tier),
                            bkt,
                            target_py,
                            hint,
                        ))
                        taken += 1
                        if taken >= 6:
                            break
            # Multi-syllable phrase edges starting at pos
            for end_pos, route in syl_edges[pos]:
                if route.bucket == "B6":
                    continue
                r_pen = self.continuous_route_penalty(route)
                if r_pen < self.MAX_CHAIN_PENALTY:
                    continue
                collect_chains(pos, end_pos, [route], r_pen)

        # 4. Run Dual-Track Beam Viterbi DP from 0 to total_len
        # Exact Tier 0 paths and fuzzy Tier 1+ paths maintain separate beams so fuzzy
        # neighbors never crowd out exact canonical sentences.
        dp: dict[int, list[tuple[float, str, str, int, str, str, str]]] = defaultdict(list)
        dp[0] = [(0.0, "", "", 0, "", "", "")]

        for pos in range(total_len):
            states = dp.get(pos)
            if not states:
                continue
            exact_states = sorted((st for st in states if st[3] == 0), key=lambda st: (-st[0], st[1]))
            fuzzy_states = sorted((st for st in states if st[3] > 0), key=lambda st: (-st[0], st[1]))
            pruned = exact_states[: self.BEAM_WIDTH] + fuzzy_states[: self.BEAM_WIDTH]

            edges = word_edges.get(pos, ())
            if not edges:
                continue
            for st_score, st_text, prev_word, st_tier, st_bkt, st_py, st_hint in pruned:
                for end_pos, w_text, w_score, w_tier, w_bkt, w_py, w_hint in edges:
                    trans_bonus = 0.0
                    if prev_word:
                        trans_bonus = self.SEGMENT_TRANSITION_PENALTY
                        bg_val = self.bigrams.get((prev_word, w_text))
                        if bg_val is not None:
                            # Positive bounded bonus for observed OpenFormosa bigrams (-1.20..-2.24+)
                            trans_bonus += max(0.15, min(1.80, 3.20 + bg_val))
                    nxt_score = round(st_score + w_score + trans_bonus, 4)
                    nxt_text = st_text + w_text
                    nxt_tier = max(st_tier, w_tier)
                    nxt_bkt = w_bkt if not st_bkt else f"{st_bkt}+{w_bkt}"
                    nxt_py = w_py if not st_py else f"{st_py} {w_py}"
                    # Propagate quiet rescue hint if ANY segment needed rescue
                    if st_hint or w_hint:
                        nxt_hint = nxt_py
                    else:
                        nxt_hint = ""
                    dp[end_pos].append((
                        nxt_score, nxt_text, w_text, nxt_tier, nxt_bkt, nxt_py, nxt_hint
                    ))

        # Deduplicate full-span Viterbi results
        viterbi_best: dict[str, Candidate] = {}
        for sc, txt, _lw, tr, bkt, py, hnt in dp.get(total_len, ()):
            cand = Candidate(
                text=txt,
                score=sc,
                tier=tr,
                bucket=bkt,
                canonical_pinyin=py,
                rescue_hint=hnt,
            )
            prev = viterbi_best.get(txt)
            if prev is None or cand.score > prev.score:
                viterbi_best[txt] = cand

        viterbi_cands = sorted(viterbi_best.values(), key=lambda c: (-c.score, c.text))

        # 5. Merge single-token 4-tier view vs multi-syllable Viterbi view
        if is_canonical_b1_token:
            # Canonical B1 single syllable (e.g. 'hui', 'li', 'xing', 'xian'):
            # keep exact 4-tier single-token ranking primary ('xi'an' uses apostrophe for 西安).
            return single_token_cands[:top_k]

        if is_whole_single_route:
            # Non-canonical Class I route (B3/B4/B5/B6): NEVER override genuine common canonical
            # B1+ lexicon phrases (e.g. shian->食安, sikao->思考, dimian->地面),
            # while keeping obscure tail phrases (e.g. 力偶/盧恩 at -6.8) behind B3 rescues (liou/luen).
            canonical_multi = [
                c for c in viterbi_cands
                if len(c.text) >= 2
                and c.rescue_hint == ""
                and c.tier == 0
                and c.score >= -4.50
                and any(pe.phrase == c.text for pe in self.phrases_by_key.get(c.canonical_pinyin, ()))
            ]
            if canonical_multi:
                combined: list[Candidate] = []
                seen_texts: set[str] = set()
                for c in canonical_multi + single_token_cands + viterbi_cands:
                    if c.text not in seen_texts:
                        seen_texts.add(c.text)
                        combined.append(c)
                return combined[:top_k]
            return single_token_cands[:top_k]

        # 6. Subordinate Onset-Abbreviation support (e.g., srf -> 輸入法, hypy -> 漢語拼音, ftzw -> 繁體中文)
        onset_cands: list[Candidate] = []
        if not has_explicit_boundary and joined in self.phrases_by_initials:
            for pe in self.phrases_by_initials[joined]:
                onset_cands.append(
                    Candidate(
                        text=pe.phrase,
                        score=round(pe.score + self.ONSET_PHRASE_PENALTY, 4),
                        tier=1,
                        bucket="Onset",
                        canonical_pinyin=pe.pinyin_key,
                        rescue_hint=pe.pinyin_key,
                    )
                )

        merged: dict[str, Candidate] = {}
        for c in viterbi_cands:
            merged[c.text] = c
        for c in onset_cands:
            if c.text not in merged or c.score > merged[c.text].score:
                merged[c.text] = c

        final = sorted(merged.values(), key=lambda c: (-c.score, c.tier, c.text))
        return final[:top_k]

    def check_conformance_vectors(self, vectors_path: pathlib.Path) -> tuple[int, int, list[str]]:
        """
        Execute all vectors in tests/conformance_vectors.tsv.
        Columns: id, mode, input, expected, max_rank, expect_hint, notes
        Modes:
          - decode         : expected text must appear within rank <= max_rank (1-based)
          - not_top1       : top-1 decoded text must NOT equal expected
          - edge_left      : extract_phrase_edge_char(input, '[') == expected
          - edge_right     : extract_phrase_edge_char(input, ']') == expected
          - stroke_filter  : input is 'syllable|stroke_prefix', expected within max_rank
          - punct_after    : input is 'prev_char|key', resolve_post_digit_punct == expected
        """
        passed = 0
        failed = 0
        failures: list[str] = []

        with open(vectors_path, "r", encoding="utf-8") as f:
            for lineno, line in enumerate(f, start=1):
                s = line.rstrip("\n")
                if not s or s.startswith("#") or s.startswith("id\t"):
                    continue
                parts = s.split("\t")
                if len(parts) < 6:
                    failures.append(f"Line {lineno}: malformed vector row: {s!r}")
                    failed += 1
                    continue
                vid, mode, inp, expected, max_rank_s, expect_hint = parts[:6]
                max_rank = int(max_rank_s) if max_rank_s else 1

                if mode == "decode":
                    cands = self.decode(inp, top_k=max(20, max_rank + 5))
                    texts = [c.text for c in cands]
                    if expected in texts and (texts.index(expected) + 1) <= max_rank:
                        matched = cands[texts.index(expected)]
                        hint_ok = True
                        if expect_hint == "NONE" and matched.rescue_hint != "":
                            hint_ok = False
                            failures.append(
                                f"[{vid}] input={inp!r} expected={expected!r}: "
                                f"expected empty rescue_hint, got {matched.rescue_hint!r}"
                            )
                        elif expect_hint == "ANY" and matched.rescue_hint == "":
                            hint_ok = False
                            failures.append(
                                f"[{vid}] input={inp!r} expected={expected!r}: "
                                f"expected non-empty rescue_hint, got ''"
                            )
                        elif expect_hint not in ("", "NONE", "ANY") and matched.rescue_hint != expect_hint:
                            hint_ok = False
                            failures.append(
                                f"[{vid}] input={inp!r} expected={expected!r}: "
                                f"expected rescue_hint={expect_hint!r}, got {matched.rescue_hint!r}"
                            )
                        if hint_ok:
                            passed += 1
                        else:
                            failed += 1
                    else:
                        actual_rank = (texts.index(expected) + 1) if expected in texts else None
                        failures.append(
                            f"[{vid}] input={inp!r} expected={expected!r} (<=#{max_rank}): "
                            f"actual_rank={actual_rank}, top5={texts[:5]}"
                        )
                        failed += 1
                elif mode == "not_top1":
                    cands = self.decode(inp, top_k=5)
                    top1 = cands[0].text if cands else ""
                    if top1 != expected:
                        passed += 1
                    else:
                        failures.append(f"[{vid}] input={inp!r}: forbidden top1 {expected!r} appeared")
                        failed += 1
                elif mode == "edge_left":
                    actual = extract_phrase_edge_char(inp, "[")
                    if actual == expected:
                        passed += 1
                    else:
                        failures.append(f"[{vid}] edge_left({inp!r})={actual!r} != {expected!r}")
                        failed += 1
                elif mode == "edge_right":
                    actual = extract_phrase_edge_char(inp, "]")
                    if actual == expected:
                        passed += 1
                    else:
                        failures.append(f"[{vid}] edge_right({inp!r})={actual!r} != {expected!r}")
                        failed += 1
                elif mode == "stroke_filter":
                    syl, sprefix = inp.split("|", 1)
                    base_cands = self.decode(syl, top_k=200)
                    filtered = filter_candidates_by_stroke(base_cands, sprefix, self.strokes_by_char)
                    texts = [c.text for c in filtered]
                    if expected in texts and (texts.index(expected) + 1) <= max_rank:
                        passed += 1
                    else:
                        failures.append(
                            f"[{vid}] stroke_filter({inp!r}) expected={expected!r} (<=#{max_rank}), got {texts[:5]}"
                        )
                        failed += 1
                elif mode == "punct_after":
                    prev_ch, key = inp.split("|", 1)
                    actual = resolve_post_digit_punct(prev_ch, key)
                    if actual == expected:
                        passed += 1
                    else:
                        failures.append(f"[{vid}] punct_after({inp!r})={actual!r} != {expected!r}")
                        failed += 1
                else:
                    failures.append(f"[{vid}] unknown mode {mode!r}")
                    failed += 1

        return passed, failed, failures


def main() -> int:
    repo_root = pathlib.Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(
        description="KeyPinyin (啟拼) v1.0.1 Zero-Dependency Reference Decoder"
    )
    parser.add_argument(
        "--dist-dir",
        type=pathlib.Path,
        default=repo_root / "dist",
        help="Path to dist/ directory containing keypinyin_*.tsv files",
    )
    parser.add_argument(
        "--check-vectors",
        type=pathlib.Path,
        default=None,
        help="Run conformance test vectors from TSV file",
    )
    parser.add_argument(
        "--top-k",
        type=int,
        default=10,
        help="Maximum candidates to display",
    )
    parser.add_argument(
        "queries",
        nargs="*",
        help="One or more Pinyin query strings to decode",
    )
    args = parser.parse_args()

    engine = KeyPinyinEngine(args.dist_dir)

    if args.check_vectors is not None:
        passed, failed, failures = engine.check_conformance_vectors(args.check_vectors)
        print(f"[KeyPinyin Conformance] {passed} passed, {failed} failed ({passed + failed} total)")
        for msg in failures:
            print(f"  FAIL: {msg}", file=sys.stderr)
        return 0 if failed == 0 else 1

    if args.queries:
        for q_idx, q in enumerate(args.queries):
            if len(args.queries) > 1:
                if q_idx > 0:
                    print()
                print(f">>> QUERY: [{q}]")
            cands = engine.decode(q, top_k=args.top_k)
            for idx, c in enumerate(cands, start=1):
                hint_str = f"  [{format_quiet_coach_hint(c)}]" if c.rescue_hint else ""
                print(f"{idx:2d}. {c.text}  (score={c.score:.4f}, tier={c.tier}, bucket={c.bucket}, py={c.canonical_pinyin}){hint_str}")
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
