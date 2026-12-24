# Porting Guide: Adapting KeyPinyin (`啟拼`) to Any IME Engine

`KeyPinyin` (`啟拼`) is deliberately designed as an **engine-agnostic open standard** (`MIT + Unicode-3.0 + CC0-1.0`). You do **not** need `KeyKeyWin` or `KeyKeyMac` to ship `KeyPinyin`. For the formal mathematical invariants and peer-reviewed academic methodology justifying each decoding parameter below, see [`RESEARCH_METHODOLOGY.md`](RESEARCH_METHODOLOGY.md).

Choose the integration tier that fits your target platform:
- **Path A (Zero-Code Table Import):** Load `KeyPinyin.cin` directly in any `.cin`-compatible IME host (single-character / 4-tier non-interleaved input with all `Class I` + `Class II` rescues pre-ranked).
- **Path B (Full Continuous Sentence / Viterbi Engine):** Ingest the 5 portable TSV files in `dist/` and implement the lightweight DAG + Viterbi contract demonstrated in [`keypinyin_ref.py`](../keypinyin_ref.py).

---

## 1. Direct `.cin` Hosts (macOS, Windows, OpenVanilla, LIME, gcin/hime)

`KeyPinyin.cin` adheres strictly to OpenVanilla `.cin` v1:
- UTF-8 (no BOM), LF line endings
- `%keyname` strictly lowercase `a`..`z` (26 keys)
- `%selkey 1234567890` (invariant digits; never repurpose `1–4` for tones)
- Pre-sorted 4-tier non-interleaved `%chardef` ordering (`Tier 0 < Tier 1 < Tier 2 < Tier 3`)

### Quick Steps
- **macOS (OpenVanilla / KeyKeyMac / native `.cin` importer):** Copy `KeyPinyin.cin` into the engine's `DataTables` or user table folder and reload input sources.
- **LIME HD (Android):** Import `KeyPinyin.cin` directly via *Manage IM -> Custom -> Import `.cin`*.
- **gcin / hime (Linux):** Compile with `gcin2tab KeyPinyin.cin` (or `hime-gtab-build`) to produce `KeyPinyin.gtab`.

---

## 2. Rime (`librime`: Weasel / Squirrel / fcitx5-rime / Trime)

Rime can consume `dist/keypinyin_characters.tsv`, `dist/keypinyin_phrases.tsv`, and `dist/keypinyin_syllables.tsv` cleanly without needing any GPL/LGPL `rime-ice` or `rime-essay` dependencies.

### Step 1: Convert `dist/` TSVs to a Rime Dictionary (`keypinyin.dict.yaml`)
- Combine `dist/keypinyin_characters.tsv` (`tier == 0`, `bucket in ("B1", "B2")`) and `dist/keypinyin_phrases.tsv`:
  - Emit `<text>\t<pinyin_key>\t<weight>` where `weight = max(1, int(round(10 ** (score + 7.5))))`.
  - Keep `dist/keypinyin_characters.tsv` `tier in (2, 3)` rows at low weight (`1..5`) so rare CJK Ext-A/Plane-2+ and Simplified-only characters never displace Traditional `Tier 0`.

### Step 2: Wire `speller/algebra` (`keypinyin.schema.yaml`)
```yaml
schema:
  schema_id: keypinyin
  name: 啟拼 KeyPinyin
  version: "1.0.1"

speller:
  alphabet: abcdefghijklmnopqrstuvwxyz
  delimiter: " '"
  algebra:
    # B2 unmarked ü (nu->nv, lu->lv)
    - derive/^([nl])v$/$1u/
    # B3 zero-collision un-contracted 1958 finals & v/yu variants
    - derive/^([dtgkhzcs]h?|r)ui$/$1uei/
    - derive/^([mdnljqx])iu$/$1iou/
    - derive/^([dtnlgkhzcs]h?|r)un$/$1uen/
    - derive/^([nl])ve$/$1ue/
    - derive/^([nl])v$/$1yu/
    - derive/^([nl])ve$/$1yue/
    - derive/^([jqxy])u(e|an|n)?$/$1v$2/
    # B4 empty palatal/sibilant & medial -u- drop -o slots
    - derive/^([dtngkhzcs]h?|r)uo$/$1o/
    - derive/^zh(.*)$/jh$1/
    # Layer A 1-hop colliding initial mergers (minimal excerpt; add f<->hu & bare -i if desired)
    - derive/^zh/z/
    - derive/^z([^h])/zh$1/
    - derive/^ch/c/
    - derive/^c([^h])/ch$1/
    - derive/^sh/s/
    - derive/^s([^h])/sh$1/
    - derive/^n/l/
    - derive/^l/n/
    - derive/^r/y/
    - derive/^y/r/
    # Layer A 1-hop coda mergers (note: librime evaluates derive rules sequentially,
    # so initial + coda rules above can chain inside Rime unless isolated via separate
    # translators or a Lua filter; for exact zero-chaining fidelity, load dist/keypinyin_syllables.tsv
    # directly as in Section 4. Also add -uan<-an if full Cantonese medial-drop coverage is needed.)
    - derive/in$/ing/
    - derive/ing$/in/
    - derive/en$/eng/
    - derive/eng$/en/
    - derive/an$/ang/
    - derive/ang$/an/
```

### Step 3: Isolate `B6` Cantonese Escape Hatches (`single_token_only`)
To honor the normative `B6` isolation contract (`sik -> 食/識`, while `sikao -> 思考` never splits as `sik + ao`):
- Load `bucket == "B6"` rows from `dist/keypinyin_characters.tsv` into a secondary `table_translator` (or Lua translator) gated on exact whole-input match (`#input == seg_len` with no spaces/apostrophes), returning each candidate's `rescue_hint` in `cand.comment` (`標準拼音：<hint>`).

### Step 4: Wire `dist/keypinyin_strokes.tsv` for `Tab` Filter
Load `dist/keypinyin_strokes.tsv` (`h/s/p/n/z`) in a Rime Lua filter triggered after `Tab` to filter active candidates by stroke prefix without changing numeric `1–9, 0` selection keys.

---

## 3. Fcitx5 & IBus (Linux)

### Fcitx5 (`fcitx5-table` / `libime`)
1. Convert `KeyPinyin.cin` `%chardef` rows directly into a `libime_tabledict` source file (preserving exact row order so `Tier 0 < Tier 1 < Tier 2 < Tier 3` remains strictly monotonic).
2. Compile with `libime_tabledict keypinyin.txt keypinyin.main.dict`.
3. For continuous sentence decoding in `fcitx5-pinyin` custom dictionaries, convert `dist/keypinyin_phrases.tsv` to `libime_pinyindict` (`phrase\tpinyin\t0` with `v` mapped to `ü` where required by `libime`).

### IBus (`ibus-table`)
1. Convert `KeyPinyin.cin` `%chardef` entries into an `ibus-table` source file (`KEY\tCHAR\tFREQ`, assigning descending frequency bands by Tier: `Tier 0: 100000..50000`, `Tier 1: 40000..20000`, `Tier 2: 10000..1000`, `Tier 3: 500..1`).
2. Compile with `ibus-table-createdb -s keypinyin.txt -n keypinyin.db`.

---

## 4. Custom Engines (Rust / C++ / Swift / TypeScript / KeyKeyWin / KeyKeyMac)

Use [`keypinyin_ref.py`](../keypinyin_ref.py) as the executable blueprint alongside `dist/keypinyin_*.tsv`:

1. **Syllable DAG Construction:**
   - Load `dist/keypinyin_syllables.tsv` into a prefix trie or hash map keyed by `input_key` (`max_len = 6`).
   - Split raw input on explicit `'` apostrophes **and whitespace** (`re.split(r"['\s]+", cleaned)`); never emit a syllable edge crossing an explicit boundary.
   - Enforce `if route.dag_scope == "single_token_only": require(start == 0 and end == total_len and not has_explicit_boundary)`.
2. **Word-Lattice, Conservation-Law Boundary Scoring & Dual-Track Viterbi (see [`RESEARCH_METHODOLOGY.md`](RESEARCH_METHODOLOGY.md) §5 for mathematical proofs):**
   - Apply continuous `LayerA_Init = -1.75` and `LayerA_Coda = -1.75` penalties (separate from `.cin` single-char table sorting penalties) with `MAX_CHAIN_PENALTY = -3.60` so multi-merger learner phrases are never prematurely pruned.
   - Expand continuous syllable chains (`len 2..6`) against `dist/keypinyin_phrases.tsv`, adding a per-extra-syllable cohesion bonus `+0.35 * (depth - 1)`.
   - Add single-character edges from `dist/keypinyin_characters.tsv` without an extra split penalty; apply `SEGMENT_TRANSITION_PENALTY = -0.35` on every non-initial segment transition (so `3+1` and `2+2` partitions of the same length carry identical structural cost `0.35 * (N + 1 - 2K)` rather than ad-hoc length bias).
   - Maintain **dual-track beams** (`exact` `tier == 0` and `fuzzy` `tier > 0`, `BEAM_WIDTH = 12` each) so fuzzy paths never crowd out exact canonical sentences.
   - Score transitions with `dist/keypinyin_bigrams.tsv` (`max(0.15, min(1.80, 3.20 + log10_prob))` added to the transition) and apply `is_unsolicited_excluded` to all post-commit `聯想字` (associated next-word suggestions, static or dynamic).
   - Index top phrases (`score >= -3.6`) by initial-letter signatures (`srf -> 輸入法`, `hypy -> 漢語拼音`, `ftzw -> 繁體中文`) with a `-2.20` onset penalty so full-syllable paths always win, applying `is_unsolicited_excluded` to exclude vulgar/profane entries from `首字母拼音` while keeping 100% of attested dictionary words accessible via full-syllable Pinyin and single-token lookup.
3. **Modeless Interactive UX Layer:**
   - **Digits `1–9, 0`:** Invariant candidate commit keys (zero tone-key repurposing).
   - **`[` / `]` (`以詞定字`):** Commit `candidate.text[0]` or `candidate.text[-1]` on the highlighted multi-character candidate.
   - **`Tab` + `h/s/p/n/z`:** Filter current candidates via `dist/keypinyin_strokes.tsv` (`w/s/a/d/z` and `1–5` accepted as aliases).
   - **Post-Digit Punctuation:** Keep `.`, `:`, `,` half-width immediately after ASCII `0–9` (`3.14`, `12:30`, `1,000`).
   - **Quiet Coach:** Display `rescue_hint` ONLY when `candidate.rescue_hint != ""` (guaranteed silent on canonical `B1`).
4. **Automated Conformance Certification:**
   - Run your engine against every row of [`tests/conformance_vectors.tsv`](../tests/conformance_vectors.tsv). A 100% pass rate certifies full `KeyPinyin v1.0.1` conformance.
