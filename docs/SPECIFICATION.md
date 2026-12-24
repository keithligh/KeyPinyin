# KeyPinyin (`啟拼`) v1.0.1: Normative Specification

**Status:** Stable v1.0.1
**Author:** King Wah (Keith) Li · 李勁華 ([keithli.com](https://keithli.com) · [LinkedIn](https://www.linkedin.com/in/keithlihk/))
**License:** MIT License (with strictly permissive `MIT + Unicode-3.0 + CC0-1.0` data firewall)
**Research Methodology:** Formal proofs, theoretical foundations, and peer-reviewed bibliography live in [`docs/RESEARCH_METHODOLOGY.md`](RESEARCH_METHODOLOGY.md) (single-file complete edition combining overview, methodology, and specification: [`docs/COMPLETE_REFERENCE.md`](COMPLETE_REFERENCE.md)).

**Open Standard:** `啟拼` (`KeyPinyin`) is an independent open-source community input-method standard, forever free for any IME ecosystem to adopt.

---

## 1. Brand Identity & Scope

| Property | Canonical Value |
| :--- | :--- |
| Traditional Chinese Name (`zh-HK` / `zh-TW`) | **啟拼** |
| Simplified Chinese Name (`zh-CN`) | **启拼** |
| English & Technical Identifier | **KeyPinyin** |
| Taskbar / Language-Bar Badge | **`啟`** (`U+555F`) |
| Universal `.cin` Header Identity | `%ename KeyPinyin`, `%cname 啟拼`, `%tcname 啟拼`, `%scname 启拼` |
| Primary Script Target | Native **Traditional Chinese** with **Hong Kong Traditional** orthography priority and dual-standard (*Putonghua* & *Guoyu*) reading compatibility |

`KeyPinyin` is designed as a **lifelong, engine-agnostic Traditional Chinese Pinyin standard**, equally suitable for a first-time Pinyin learner and for a 100-WPM lifelong Traditional Chinese writer. It ships both a universal `.cin` table (`KeyPinyin.cin`) and five engine-neutral TSV datasets (`dist/keypinyin_*.tsv`) plus a zero-dependency reference decoder (`keypinyin_ref.py`).

---

## 2. Modeless Evidence-Based Design Principles

Every normative rule in `KeyPinyin` is derived from peer-reviewed HCI, cognitive psychology, phonological, and computational-linguistics research (see [`RESEARCH_METHODOLOGY.md`](RESEARCH_METHODOLOGY.md) for formal proofs and complete citations):

1. **Modelessness & Consistent Automatization (Raskin, 2000; Logan, 1988; Tesler, 2012):**
   - There is **no** "Beginner Mode vs. Advanced Mode" split and **no** digit `1–4` tone-filtering repurposing.
   - Keys `1–9, 0` remain invariant candidate-selection keys across every state, device, and skill level so memory-instance motor traces transfer seamlessly for life.
2. **Complementary-Distribution Zero-Entropy Partitioning (Chao, 1934, 1968; Shannon, 1948; Chen & Lee, 2000; Damerau, 1964):**
   - Standard Mandarin leaves large regions of the ASCII syllable space phonotactically unoccupied (`Class I`: un-contracted 1958 finals, empty palatal/sibilant combinations, medial-`-u-` drops, adjacent Damerau transposition slips, and Cantonese checked-tone/velar syllables).
   - Because `Class I ∩ CANONICAL_413 = ∅`, placing `Class I` rescues directly in `Tier 0` provides zero-friction error recovery with **`0.00%` conditional-entropy increase** on canonical Mandarin candidate lists.
3. **Empirically Bounded L1-Cantonese Interlanguage Mergers (`Class II`; Flege, 1995; Bauer & Benedict, 1997; To et al., 2015; Yang & Chen, 2026):**
   - Colliding 1-hop accent mergers (`zh↔z`, `ch↔c`, `sh↔s`, `n↔l`, `f↔hu`, `r↔y`, one-way *jian-yin* `zi→ji`, `ci→qi`, `si→xi`, and primary-only `in↔ing`, `en↔eng`, `an↔ang`, `-uan←-an`) are strictly isolated into `Tier 1` in `.cin` tables and carry a calibrated continuous `-1.75` penalty inside a dual-track exact/fuzzy beam Viterbi decoder (`exact` `Tier 0` beam and `fuzzy` `Tier 1+` beam kept separate). Exact `Tier 0` words and sentences outrank `Tier 1` fuzzy neighbors unless a single-hop fuzzy target's prior probability exceeds the exact sequence by more than the calibrated Bayesian noisy-channel margin ($\Delta_{\log_{10}} > 1.75$, approximately `56.2x` prior ratio), keeping everyday exact inputs `#1` (`dazi→打字 #1`, `yiben→一本 #1`, `fanying→反應 #1`, `qinai→親愛 #1`, `mingzhu→名著 #1`, `womenyiqixuezhongwen→我們一起學中文 #1`) while rescuing rare-neighbor learner slips (`laosi→老師 #1`, `yongyi→容易 #1`, `yuhe→如何 #1`).
4. **Effortless Orthogonal Homophone Narrowing (Salthouse, 1986):**
   - **`以詞定字` (`[` / `]`):** Type any familiar compound (`sikao -> 思考`), then press `[` to commit `思` or `]` to commit `考`.
   - **Optional `Tab` 5-Stroke Filter (`hspnz`):** Press `Tab` followed by 1–3 basic stroke keys (`h=一`, `s=丨`, `p=丿`, `n=丶`, `z=乛`; also accepts `wsadz` and `12345`) to narrow dense single-character homophone lists without remembering tones or Cangjie codes.
5. **Context-Deterministic Post-Digit Punctuation (Raskin, 2000):**
   - Following ASCII digits `0–9`, `.`, `:`, and `,` automatically remain half-width (`3.14`, `12:30`, `1,000`) while outputting full-width Chinese punctuation (`。`, `：`, `，`, `；`, `？`, `！`) in prose.
6. **Quiet Coach Contingent Feedback (Sweller, 1988; Kalyuga et al., 2003; Schmidt, 1990):**
   - Canonical `B1` typing emits **zero** coaching noise (`rescue_hint == ""`), preventing extraneous cognitive load and expertise-reversal interference.
   - Only when a non-canonical rescue (`B2`..`B6` or `Layer A`) fires does the engine expose a non-blocking `rescue_hint` containing the standard ASCII Pinyin spelling (e.g. typing `laosi -> 老師` quietly surfaces `標準拼音：lao shi`; typing `lip -> 𨋢` surfaces `標準拼音：li`) to support incidental noticing.

---

## 3. Canonical Mandarin Phonology (`CANONICAL_413`)

`KeyPinyin` defines **`CANONICAL_413`** as the exact closed set of **413** toneless ASCII Mandarin syllables:
- **409** plain ASCII syllables (`a` through `zuo`, covering *Xiandai Hanyu Cidian* and standard `McBopomofo` syllables including `chua`, `dei`, `den`, `dia`, `eng`, `fiao`, `kei`, `lo`, `nou`, `nun`, `sei`, `tei`, `yo`, `zhei`, `shei`, while excluding non-vocalic `m`, `n`, `ng`, `hm`, `hng`).
- **4** standard QWERTY ASCII representations of `ü` after `l`/`n`: **`lv`, `lve`, `nv`, `nve`** (representing phonological `lü`, `lüe`, `nü`, `nüe`). Because `v` is the universal QWERTY key for `ü`, typing `nv` or `lv` is canonical `B1` (`penalty = 0.00`, `rescue_hint = ""`).

---

## 4. Two-Class Syllable Routing Taxonomy

### 4.1 Class I: Zero-Collision Keys (`∉ CANONICAL_413`, `Tier 0`, `0.00%` Canonical Noise)

Every `Class I` input key is programmatically verified disjoint from `CANONICAL_413`.

| Bucket | Penalty | `dag_scope` | Coverage & Examples |
| :--- | :---: | :---: | :--- |
| **`B3`** | `0.00` | `continuous` | Un-contracted 1958 finals (`12` `-uei→-ui`, `7` `-iou→-iu`, `14` `-uen→-un`), `6` zero-initial forms (`iou/uei/uen/iang/uang/ueng`), `v`/`ue`/passport `yu` forms (`lue→lve`, `nue→nve`, `lyu→lv`, `nyu→nv`, `lyue→lve`, `nyue→nve`, `jv/qv/xv/yv` family) |
| **`B4`** | `-0.10` | `continuous` | Empty palatal/sibilant slots (`{z,c,s,zh,ch,sh}+{ia..yun}→{j,q,x}`; `{j,q,x}+{a..ong}→{zh,ch,sh}`), `13` empty medial-`-u-` drop `-o` slots (`{d,t,n,g,k,h,z,c,s,zh,ch,sh,r}o→-uo`), Tongyong (`jh*`, `-ih`, `-ung`) and non-colliding Wade-Giles (`ts*`, `tz*`, `hs*`, `-ien`, `yen`) |
| **`B5`** | `-0.15` | `continuous` | Dead-end transposition motor slips strictly outside `CANONICAL_413 ∪ B3 ∪ B4`: `-ign→-ing`, `-agn→-ang`, `-ogn→-ong`, `-egn→-eng`, `-ain→-ian`, `-aio→-iao`, `-aun→-uan`, `{j,q,x,y}iuan→-uan` |
| **`B6`** | `-0.20` | **`single_token_only`** | Non-Mandarin Cantonese escape hatches (`-p/-t/-k/-m`, `-aa*`, `-oe*`, `-eoi/-eon/-eot`, `gw*/kw*`, `ng*`, `m/mh`, plus non-colliding Yale aliases `yat/yut/kwok/kwan/yau/heung...`), e.g. `lip→𨋢`, `sik→食/識`, `keoi→佢`, `jat/yat→一/日`, `gwaan→關`, `m/mh/ng→唔` |

#### Mandatory `B6` Isolation Contract (`dag_scope == single_token_only`)
Any conformant continuous decoder **MUST** suppress all `B6` routes unless the route spans the **entire** input buffer with zero apostrophes (`start == 0 and end == len(input) and "'" not in raw_input`). This guarantees that:
- Typing standalone `sik` rescues `食` / `識` (with `rescue_hint = "shi"`).
- Typing continuous `sikao` NEVER splits as `sik + ao` and ALWAYS decodes `si + kao -> 思考`.

### 4.2 Class II: Colliding Canonical Keys (`∈ CANONICAL_413`)

| Bucket | `.cin` Tier | Viterbi Penalty | `dag_scope` | Coverage & Examples |
| :--- | :---: | :---: | :---: | :--- |
| **`B1`** | `Tier 0` (subtier 0) | `0.00` | `continuous` | Primary standard *Putonghua* & shared Traditional readings + HK colloquial characters under Mandarin readings (`啲 di`, `嘢 ye`, `喺 xi`, `唔 wu`, `冇 mao`, `𨋢 li`, `嘅 ge`, `嗰 ge/ke`, `邨 cun`, `埗 bu`). `rescue_hint = ""`. |
| **`B2`** | `Tier 0` (subtier 1) | `-0.25` (chars), `-0.20` (`nu→nv`), `-0.30` (`lu→lv`) | `continuous` | Secondary standard *Guoyu* variant readings (`xiao` 酵, `jiao` 角, `yi` 液, `han` 和, `pu` 曝/暴, `xi` 攜, `gua` 蝸, `zou` 驟, `zhan` 暫, `tun` 褪) and unmarked `nu→nv`, `lu→lv`. Sits strictly behind native `B1` in single-char `.cin` buckets while enabling natural phrase decoding (`nuren→女人`, `luxing→旅行`, `jiaose→角色`, `guaniu→蝸牛`). |
| **`LayerA_Init`** | `Tier 1` | `-0.18` (`.cin`) / **`-1.75`** (continuous DAG) | `continuous` | 1-hop colliding initial mergers (`181` routes): `zh↔z`, `ch↔c`, `sh↔s`, `n↔l`, `f↔hu`, `r↔y`, and one-way Cantonese *jian-yin* (`zi→ji`, `ci→qi`, `si→xi`). Non-phonological retroflex/palatal cross-links (`ji↔zhi`, `qi↔chi`, `xi↔shi`) are excluded. |
| **`LayerA_Coda`** | `Tier 1` | `-0.24` (`.cin`) / **`-1.75`** (continuous DAG) | `continuous` | Primary-only 1-hop coda mergers (`136` routes): `in↔ing`, `en↔eng`, `an↔ang` and Cantonese medial drop `-uan←-an` (`gan→guan`, `han→huan`, `san→suan`, etc.). **Zero chaining** with initial mergers. |
| **Rare / Archival** | `Tier 2` / `Tier 3` | N/A | N/A | CJK Ext-A (`U+3400..U+4DBF`), Plane-2+ (`≥ U+20000`) outside `COMMON_HK_HKSCS_CHARS`, and Simplified-only forms (`kTraditionalVariant` outside Big5/HKSCS) strictly isolated behind `Tier 0` and `Tier 1`. |

---

## 5. Hong Kong Traditional Orthography & Hygiene Rules

1. **Zero Private Use Area (PUA) Codepoints:** Every codepoint in `U+E000..U+F8FF` and `≥ U+F0000` is rejected at ingest and verified `0` across all artifacts.
2. **Simplified-Only Isolation:** Using Unicode 18.0.0 `Unihan_Variants.txt` (`kTraditionalVariant`) cross-checked against `McBopomofo` `big5` and `COMMON_HK_HKSCS_CHARS`, Simplified-only glyphs (`国`, `学`, `体`, `爱`, `这`, `为`, `点`, `个`, `发`, `启`) are demoted to `Tier 2` and excluded from Traditional phrase outputs, while valid co-existing Traditional characters (`后`, `面`, `干`, `台`, `只`, `里`, `回`, `着`) remain native `Tier 0`.
3. **Strict Hong Kong Traditional Preference (`peak → HK standard`, cap demoted variant at `peak - 1.25`, never boosting upward):**
   - `裏 > 裡`
   - `衞 > 衛`
   - `着 > 著` strictly on `zhe`, `zhuo`, and `zhao` (keeping literary chess terms intact, and leaving `著` unpenalized on `zhu`, e.g., `著名`, `著作`, `顯著`)
   - `污 > 汙`, `鈎 > 鉤`, `吃 > 喫`, `為 > 爲`, `偽 > 僞`, `眾 > 衆`, `床 > 牀`, `撐 > 撑`, `個 > 个` (including inside `B6` Cantonese escape keys, e.g., `ngau → 鈎 > 鉤`, `kwan → 群 > 羣`)
4. **Soft HK Preference & Co-Standard `0.05` Parity Pairs:**
   - Soft HK primary preference (`0.25` log10 cap): `群 > 羣` (`qun` `#1` vs `#3`, `kwan` `群 > 羣`).
   - Co-standard `0.05` parity pairs: `(啟, 啓)`, `(麪, 麵)`, `(綫, 線)`, `(恒, 恆)`, `(滙, 匯)`, `(峯, 峰)`, kept within `0.05` log10 of each other in the same tier across both single characters (`dist/keypinyin_characters.tsv`) and multi-character phrases (`dist/keypinyin_phrases.tsv`) so neither variant is buried.
5. **1-to-Many `kSimplifiedVariant` Guard & Linguistic Completeness vs. Unsolicited-Surface Hygiene (Halpern & Kerman, 1999; Trench, 1857; Landau, 2001):**
   - `inherited_pinlu` only inherits `kHanyuPinlu` frequency counts when `(simplified_char, syllable)` maps unambiguously to a single Traditional character (`|{t' in Trad(c_s) : s in Modern(t')}| == 1`, preventing cross-character distortion on `发→發/髮`, `干→乾/幹`, `脏→髒/臟`).
   - **Full Dictionary Integrity (Zero Lexicon Censorship):** All attested Unicode/HKSCS dictionary characters (including historical and colloquial Hong Kong glyphs such as `𨳍`, `𨳒`, `𨳊`, `𨶙`, `屌`, `撚`, `鳩`, `柒`, `閪`, `屄`, `膥`, `肏`) and monophonic `yuetyam` dictionary compounds MUST be preserved in full-spelling lookup (`KeyPinyin.cin`, `dist/keypinyin_characters.tsv`, `dist/keypinyin_phrases.tsv`, `dist/keypinyin_strokes.tsv`). Auto-imported `yuetyam` phrases are gated strictly on linguistic/orthographic validity (unambiguous single modern Mandarin reading, no Simplified-only forms, no Cantonese-only grammatical particles).
   - **Unsolicited-Surface Exclusion (`聯想字` & `首字母拼音` ONLY):** Vulgar/profane terms MUST be excluded **exclusively** from (a) **`聯想字`** (post-commit associated next-word / bigram suggestions in `dist/keypinyin_bigrams.tsv` and runtime prediction popups) and (b) **`首字母拼音`** (onset-initial abbreviation expansion such as 2–4 letter initials), while preserving legitimate classical/zoological (`斑鳩`, `鳩佔`) and financial-numeral (`柒拾`, `柒佰`) compounds.
6. **Core Candidate Usability Anchors:**
   - `回` ranks `#1` on single-char `hui`.
   - `幸` ranks on Page 1 (`<= #9`) of `xing`.
   - `麼` ranks `<= #6` on both `me` and `mo`.

---

## 6. Portable Artifact Formats (UTF-8 Without BOM, LF Line Endings)

All 6 compiled artifacts are byte-for-byte deterministic (`python build_keypinyin.py --verify`):

1. **`KeyPinyin.cin`**: Universal OpenVanilla `.cin` v1 table (`%keyname` strictly `a..z`, `%selkey 1234567890`, `< 250,000` pairs, strict `Tier 0 < Tier 1 < Tier 2 < Tier 3` ordering, `0` duplicates, `0` PUA).
2. **`dist/keypinyin_syllables.tsv`**: Columns: `input_key`, `canonical_syllable`, `bucket`, `tier`, `penalty`, `dag_scope`, `rescue_hint`.
3. **`dist/keypinyin_characters.tsv`**: Columns: `syllable`, `char`, `score`, `bucket`, `tier`, `source`, `rescue_hint`.
4. **`dist/keypinyin_phrases.tsv`**: Columns: `pinyin_key`, `phrase`, `score`, `variant`, `source`.
5. **`dist/keypinyin_bigrams.tsv`**: Columns: `prev_pinyin`, `prev_word`, `curr_pinyin`, `curr_word`, `log10_prob`, `source`.
6. **`dist/keypinyin_strokes.tsv`**: Columns: `char`, `strokes` (canonical `hspnz`: `h=一`, `s=丨`, `p=丿`, `n=丶`, `z=乛`).

---

## 7. Continuous Decoding & Conformance Verification

A conformant `KeyPinyin` continuous engine MUST:
1. Respect explicit `'` apostrophe **and whitespace** (`" "`, `"\t"`) syllable cuts (`xi'an` / `xi an -> 西安`, `fan ti zhong wen -> 繁體中文`, `fang'an -> 方案`; never cross an explicit boundary with a single syllable edge).
2. Use conservation-law segment boundary scoring (`SEGMENT_TRANSITION_PENALTY = -0.35`, `PHRASE_COHESION_BONUS_PER_EXTRA_SYL = +0.35`, yielding partition-shape-invariant structural weight `α(N + 1 - 2K)` for `α = 0.35`, eliminating `2+2` vs. `3+1` length bias; `MAX_CHAIN_PENALTY = -3.60`) and dual-track exact/fuzzy beam pruning (`BEAM_WIDTH = 12` per track) with continuous `LayerA_Init = LayerA_Coda = -1.75` (grounded in Viterbi, 1967; Sproat et al., 1996; Chen & Lee, 2000; Zheng et al., 2011; Jia & Zhao, 2014; full proof in [`RESEARCH_METHODOLOGY.md`](RESEARCH_METHODOLOGY.md)).
3. Enforce `B6` `single_token_only` scope (`sik -> 食/識`; `sikao -> 思考`).
4. Keep onset-abbreviation lookup (`srf -> 輸入法`, `hypy -> 漢語拼音`, `ftzw -> 繁體中文`) strictly subordinate to full-syllable paths, and enforce the unsolicited-surface guard (`is_unsolicited_excluded`) exclusively on `首字母拼音` (onset abbreviations) and `聯想字` (associated next-word suggestions) without censoring full-spelling dictionary lookup.
5. Preserve invariant `1–9, 0` selection keys, `[`/`]` phrase edge extraction, optional `Tab` `hspnz` stroke filtering, post-digit half-width punctuation, and Quiet Coach silence on canonical `B1` inputs.
6. Pass 100% of `tests/conformance_vectors.tsv` (`python keypinyin_ref.py --check-vectors tests/conformance_vectors.tsv`).
