# KeyPinyin (`啟拼`) v1.0.1: Formal Research Methodology & Academic Foundations

**Status:** Stable v1.0.1
**Author:** King Wah (Keith) Li · 李勁華 ([keithli.com](https://keithli.com) · [LinkedIn](https://www.linkedin.com/in/keithlihk/))
**License:** MIT License (with strictly permissive `MIT + Unicode-3.0 + CC0-1.0` data firewall)
**Companion Documents:** [`COMPLETE_REFERENCE.md`](COMPLETE_REFERENCE.md) (Single-File Complete Edition) · [`SPECIFICATION.md`](SPECIFICATION.md) · [`PORTING_GUIDE.md`](PORTING_GUIDE.md) · [`README.md`](../README.md) · [`README.en.md`](../README.en.md)

---

## 1. Epistemological Premise & Falsifiable Engineering Methodology

**`KeyPinyin` (`啟拼`) is not a "gut-feeling invention" or an ad-hoc table of intuition-driven shortcuts.** Every syllable bucket, numerical penalty, beam-pruning structure, orthographic guard, user-interaction rule, and lexicographic boundary in this standard is derived from peer-reviewed scholarship across five scientific disciplines:

1. **Human-Computer Interaction & Cognitive-Motor Skill Acquisition** (mode-error elimination, memory-instance automaticity, transcription-typing motor ergonomics)
2. **Structural Phonology & L1-Cantonese to L2-Mandarin Interlanguage Phonology** (complementary distribution, Speech Learning Model equivalence classification, empirical Hong Kong Cantonese sound changes)
3. **Statistical Natural Language Processing & Information Theory** (noisy-channel Pinyin-to-character decoding, joint typo-conversion word lattices, partition-length conservation, dual-track beam search)
4. **Cognitive Load & Second Language Acquisition Theory** (expertise reversal, redundancy elimination, contingent corrective noticing)
5. **Descriptive Lexicography & Unicode Orthographic Engineering** (one-to-many Simplified-to-Traditional conversion asymmetry, injective frequency inheritance, descriptive completeness vs. unsolicited predictive surface hygiene)

### Four-Stage Formal Research-to-Implementation Pipeline

No rule enters [`build_keypinyin.py`](../build_keypinyin.py) or [`keypinyin_ref.py`](../keypinyin_ref.py) unless it passes all four methodological stages:

| Stage | Methodological Question | Formal Output in `KeyPinyin` |
| :--- | :--- | :--- |
| **1. Theoretical Derivation** | What empirical cognitive, phonological, or statistical mechanism causes the observed failure in existing Traditional Chinese Pinyin IMEs? | Explicit citation of the governing scientific principle (Sections 2 to 8 below). |
| **2. Mathematical Invariant & Noise Floor** | What formal constraint guarantees the fix solves the target failure **without** degrading canonical accuracy or causing silent corruption? | Closed-form algebraic bounds (`Class I ∩ C_413 = ∅`, conservation-law score `α(N + 1 - 2K)`, injective `kHanyuPinlu` cardinality `= 1`, monotone cap-only demotion `min(w, peak - Δ)`). |
| **3. Deterministic Corpus Synthesis** | Can the complete lexicon be compiled offline from content-addressed, permissively licensed primary datasets with zero manual binary drift? | 8 SHA-256-pinned upstream sources (`MIT + Unicode-3.0 + CC0-1.0`) compiled deterministically into 6 UTF-8 LF artifacts (`python build_keypinyin.py --verify`). |
| **4. Falsifiable Verification** | What executable counterexample would disprove our claim if the invariant broke? | `214` executable conformance vectors ([`tests/conformance_vectors.tsv`](../tests/conformance_vectors.tsv)) and `16` automated verification suites ([`tests/test_keypinyin.py`](../tests/test_keypinyin.py)) locking zero tier inversions, zero canonical collisions, and zero unsolicited leaks. |

---

## 2. Domain I: Cognitive-Motor Ergonomics & Modeless Interaction Theory

### 2.1 Scientific Foundation
- **Singular Locus of Attention & Mode Errors (Raskin, 2000):** Jef Raskin's *The Humane Interface* formalizes a **mode** as any hidden system state in which the same physical action produces a different semantic outcome. Because human conscious processing maintains a singular locus of attention anchored on the user's message rather than interface state, habituated motor actions inevitably trigger **mode errors** whenever key semantics vary by mode.
- **Modeless Text Entry (Tesler, 2012):** Larry Tesler's foundational work on modeless text editing established that eliminating preemptive modes removes whole classes of cognitive interruption without reducing expressive power.
- **Instance Theory of Automaticity (Logan, 1988):** Gordon D. Logan's *Instance Theory of Automatization* (*Psychological Review*, 95(4), 492–527) demonstrates that fast, effortless performance emerges from retrieving accumulated stimulus-to-response memory traces ("instances"), and **critically depends on mapping consistency**. When an IME ships a "Beginner Mode" where digits `1–4` filter Mandarin tones and an "Advanced Mode" where digits `1–9, 0` select candidates, previously encoded motor instances become invalid upon transition, actively blocking power-law automatization.
- **Four-Component Transcription Typing Model (Salthouse, 1986):** Timothy A. Salthouse (*Psychological Bulletin*, 99(3), 303–319) demonstrated that skilled typing pipelines four overlapping stages (input, parsing, translation, execution), and that speed differences stem primarily from consistent cognitive-to-motor translation and look-ahead chunking rather than raw finger speed.

### 2.2 Formal Realization in `KeyPinyin`
1. **Strict Modelessness (`%selkey 1234567890`):** Digits `1–9, 0` maintain invariant candidate-selection semantics for first-time learners and 100-WPM writers alike. Zero Beginner/Pro toggles exist in the specification.
2. **Context-Deterministic Punctuation (`resolve_post_digit_punct`):** Rather than requiring a stateful English/Chinese punctuation mode switch, `.`, `:`, and `,` resolve deterministically from the immediately preceding character (`[0-9]` yields half-width `3.14`, `12:30`, `1,000`; prose yields full-width `。`, `：`, `，`).
3. **Orthogonal Non-Colliding Homophone Narrowing:** Both `以詞定字` (`[` and `]`, `extract_phrase_edge_char`) and optional 5-stroke homophone filtering (`Tab` + `hspnz` / `wsadz` / `12345`, `filter_candidates_by_stroke`) occupy keys completely disjoint from `[a-z0-9]`, preserving alphabetic and numeric muscle memory.

---

## 3. Domain II: Structural Phonology, Complementary Distribution & Zero-Entropy Channel Partitioning

### 3.1 Scientific Foundation
- **Complementary Distribution in Mandarin Phonology (Chao, 1934, 1968):** Yuen Ren Chao (*Bulletin of the Institute of History and Philology*, 4(4), 363–397; *A Grammar of Spoken Chinese*, 1968) documented the structural complementary distribution of Mandarin syllable onsets and rimes: the alveolo-palatal series `[tɕ, tɕʰ, ɕ]` (`j, q, x`) occurs exclusively before high-front `[i, y]` finals, whereas dental sibilants `[ts, tsʰ, s]` (`z, c, s`) and retroflexes `[tʂ, tʂʰ, ʂ]` (`zh, ch, sh`) never occur before palatalized `[i, y]` finals. Likewise, the 1958 *Hanyu Pinyin Fang'an* orthographic contractions (`-iou -> -iu`, `-uei -> -ui`, `-uen -> -un`) leave the un-contracted sequences phonotactically empty in canonical ASCII Pinyin.
- **Noisy-Channel Pinyin Conversion (Shannon, 1948; Chen & Lee, 2000):** Under Shannon's noisy-channel model adapted to Chinese Pinyin by Zheng Chen and Kai-Fu Lee (*ACL 2000*, pp. 241–247), optimal conversion maximizes posterior probability:

```math
\hat{W} = \arg\max_{W} P(W) \cdot P(S \mid W)
```

  where $P(W)$ is the Chinese language model and $P(S \mid W)$ is the input channel model capturing spelling variants and typing errors.
- **Damerau Single-Error Transposition Typology (Damerau, 1964; Salthouse, 1986):** Fred J. Damerau (*Communications of the ACM*, 7(3), 171–176) established that adjacent-character transpositions constitute one of four core single-error classes responsible for over 80% of human typing errors, and Salthouse (1986) traced them to parallel motor execution during typing translation.

### 3.2 Two-Class Orthogonality Property (Zero-Entropy Rescue Theorem)
Let $C_{413}$ denote the closed set of 413 canonical toneless Mandarin ASCII syllables (`409` plain syllables plus QWERTY `lv`, `lve`, `nv`, `nve`). `KeyPinyin` partitions all syllable routes (`1,577` total in `dist/keypinyin_syllables.tsv`) into two formally disjoint classes:

- **Class I (`845` routes, strictly outside $C_{413}$):**
  - `B3` (`61` routes): Un-contracted 1958 finals (`-uei`, `-iou`, `-uen`, zero-initial `iou/uei/uen/iang/uang/ueng`) and non-colliding `ü/v/yu` variants (`lue`, `nue`, `lyu`, `nyu`, `jv*`, `qv*`, `xv*`, `yv*`).
  - `B4` (`227` routes): Unoccupied complementary palatal/sibilant slots (`{z,c,s,zh,ch,sh}+{ia..yun} -> {j,q,x}`; `{j,q,x}+{a..ong} -> {zh,ch,sh}`), `13` empty medial-`-u-` drop `-o` slots (`{d,t,n,g,k,h,z,c,s,zh,ch,sh,r}o -> -uo`), and non-colliding Tongyong/Wade-Giles spellings.
  - `B5` (`123` routes): Dead-end Damerau adjacent motor transpositions strictly outside $C_{413} \cup B_3 \cup B_4$ (`-ign -> -ing`, `-agn -> -ang`, `-ogn -> -ong`, `-egn -> -eng`, `-ain -> -ian`, `-aio -> -iao`, `-aun -> -uan`, `{j,q,x,y}iuan -> -uan`).
  - `B6` (`434` routes): Non-Mandarin Cantonese phonotactic escape keys (`-p/-t/-k/-m`, `-aa*`, `-oe*`, `-eo*`, `-au*`, `-oi*`, `gw*/kw*/ng*`, `m/mh`, `ziu`-series).
- **Class II (`732` routes, strictly inside $C_{413}$):**
  - `B1` (`413` canonical exact routes), `B2` (`2` colliding unmarked `ü` routes `nu -> nv`, `lu -> lv` in `Tier 0` subtier 1), plus `LayerA_Init` (`181`) and `LayerA_Coda` (`136`) strictly isolated into `Tier 1`.

**Zero-Collision Invariant:**

```math
\text{Class I} \cap C_{413} = \emptyset \quad \text{and} \quad B_6 \cap (B_3 \cup B_4 \cup B_5) = \emptyset
```

Because no Class I key can ever be entered by a typist intending a canonical `B1` syllable, placing all `845` Class I rescues directly in `Tier 0` increases conditional candidate-list entropy on every canonical syllable by **exactly `0.00%`**. This set-theoretic disjointness is asserted programmatically on every compile in [`build_keypinyin.py`](../build_keypinyin.py) and locked in `test_04_zero_class1_canonical_collision`.

---

## 4. Domain III: L1-Cantonese to L2-Mandarin Interlanguage Phonology

### 4.1 Scientific Foundation
- **Speech Learning Model (Flege, 1995):** James Emil Flege's Speech Learning Model (*SLM*) predicts that L2 sounds acoustically and articulatorily similar to an existing L1 category undergo **equivalence classification**, causing systematic bidirectional or directional substitution until new phonetic categories stabilize.
- **Hong Kong Cantonese Phonological Inventory & Ongoing Mergers (Bauer & Benedict, 1997; Zee, 1999; To, McLeod, & Cheung, 2015):**
  - Robert S. Bauer and Paul K. Benedict (*Modern Cantonese Phonology*, 1997) and Eric Zee (*Handbook of the IPA*, 1999, pp. 58–60) document that Cantonese lacks the Mandarin retroflex series `[tʂ, tʂʰ, ʂ, ʐ]`, while retaining checked stop codas `/-p, -t, -k/`, labial nasal coda `/-m/`, long `/aa/`, rounded front vowels `/œ, ɵ/`, and labiovelars `/kʷ, kʷʰ/`.
  - Carol K. S. To, Sharynne McLeod, and Pamela S. P. Cheung (*Clinical Linguistics & Phonetics*, 2015, 29(5), 333–353) provide diachronic and synchronic empirical evidence of widespread community mergers in Hong Kong Cantonese, including syllable-initial `/n-/ -> [l-]`, labiovelar/labiodental alternations, and alveolar-velar nasal coda mergers (`/-n/ <-> /-ŋ/`).
- **Perceptual Assimilation of Mandarin Sibilants by Cantonese Speakers (Yang & Chen, 2026):** Jing Yang and Yufeng Chen (*Frontiers in Psychology*, 2026) empirically confirm persistent cross-linguistic assimilation between Mandarin dental/alveolar and retroflex sibilants among native Cantonese speakers.

### 4.2 Formal Phonological Scope & Noise-Floor Restrictions
Rather than shipping an unprincipled global fuzzy table that floods candidate lists with noise, `KeyPinyin` constrains `Class II Layer A` (`Tier 1`, `317` routes) strictly to empirically documented L1-Cantonese to L2-Mandarin equivalence classes:

1. **Attested 1-Hop Initial Mergers (`LayerA_Init`, `181` routes):** `zh <-> z`, `ch <-> c`, `sh <-> s` (missing retroflex series), `n <-> l` (HK Cantonese onset merger), `f <-> hu` (labiodental/labiovelar transfer on `fa/fan/fang/fei/fen/fu`), `r <-> y` (`[ʐ] <-> [j]` approximant transfer), and one-way Cantonese *jian-yin* palatalization (`zi -> ji`, `ci -> qi`, `si -> xi`).
2. **Explicit Exclusion of Non-Phonological Cross-Links:** Unattested retroflex-palatal cross-links (`ji <-> zhi`, `qi <-> chi`, `xi <-> shi`) are explicitly excluded and locked by regression assertion in `test_12`.
3. **Primary-Only 1-Hop Coda Mergers (`LayerA_Coda`, `136` routes):** `in <-> ing`, `en <-> eng`, `an <-> ang`, and Cantonese medial `-u-` drop (`-uan <- -an`, e.g., `gan -> guan`, `han -> huan`, `san -> suan`), with **strict prohibition of 2-hop initial+coda chaining** to prevent $O(k^2)$ combinatorial candidate explosion.
4. **`B6` Single-Token Lattice Isolation (`dag_scope == single_token_only`):** Checked/non-Mandarin Cantonese escape keys (`434` routes, e.g., `lip -> 𨋢`, `sik -> 食/識`, `keoi -> 佢`, `cat -> 柒/𨳍`) are permitted **only** when spanning the entire buffer with zero apostrophes or spaces (`start == 0 and end == total_len`), preventing Cantonese syllables from fragmenting continuous Mandarin phrases (`sikao -> si + kao 思考`, never `sik + ao`).

---

## 5. Domain IV: Joint Word-Lattice Decoding, Partition-Length Conservation & Dual-Track Beam Search

### 5.1 Scientific Foundation
- **Viterbi Maximum-A-Posteriori Decoding & Stochastic Word Lattices (Viterbi, 1967; Sproat et al., 1996):** Andrew J. Viterbi (*IEEE Trans. Info. Theory*, 13(2), 260–269) established optimal dynamic-programming sequence decoding; Richard Sproat, Chilin Shih, William Gale, and Nancy Chang (*Computational Linguistics*, 1996, 22(3), 377–404) established weighted finite-state word-lattice segmentation for unspaced Chinese.
- **Joint Error-Tolerant Pinyin Graph Decoding (Zheng, Li, & Sun, 2011; Jia & Zhao, 2014):** Yabin Zheng, Chen Li, and Maosong Sun (*CHIME*, *IJCAI 2011*, pp. 2551–2555) and Zhongye Jia and Hai Zhao (*ACL 2014*, pp. 1512–1523, `P14-1142`) proved that joint graph decoding over exact and error-tolerant Pinyin edges prevents cascading error propagation compared with decoupled pipeline correction, provided typo edge penalties and beam search are rigorously calibrated against language-model log-probabilities.

### 5.2 Partition-Shape Conservation Theorem (Eliminating `2+2` vs. `3+1` Segmentation Bias)
A classic failure mode in naive Pinyin Viterbi decoders is charging an uncompensated single-character split penalty (e.g., `-0.95` per 1-char word). Under an uncompensated single-char penalty, a bogus `2+2` partition (`小學 + 升學`) receives zero split penalties and beats the true `3+1` partition (`小學生 + 學`), even though both partition $N = 4$ syllables into $K = 2$ lexical words.

**Theorem (Partition-Shape Invariance in `KeyPinyin`):**
Let an $N$-syllable input be segmented into $K$ lexical spans of syllable lengths $l_1, l_2, \dots, l_K$ ($\sum_{i=1}^K l_i = N$). Define:
- `PHRASE_COHESION_BONUS_PER_EXTRA_SYL` $= +\alpha$ applied $(l_i - 1)$ times per span $i$
- `SEGMENT_TRANSITION_PENALTY` $= -\alpha$ applied once on each of the $(K - 1)$ inter-segment transitions
- Zero extra single-character split penalty

Then the total structural score $S_{\text{struct}}$ across the entire path is:

```math
S_{\text{struct}} = \sum_{i=1}^{K} \alpha (l_i - 1) - \alpha (K - 1) = \alpha \left(\sum_{i=1}^{K} l_i - K\right) - \alpha (K - 1) = \alpha (N + 1 - 2K)
```

**Consequence:** With $\alpha = 0.35$ in [`keypinyin_ref.py`](../keypinyin_ref.py), $S_{\text{struct}}$ depends **solely** on $(N, K)$ and is **algebraically invariant** across every partition shape having the same segment count $K$:
- Every single-word span ($K = 1$) receives $+\alpha(N - 1)$.
- Every 2-segment split ($K = 2$: `3+1`, `1+3`, or `2+2`) receives the exact same structural score $+\alpha(N - 3)$, allowing genuine lexical log-likelihood plus bounded OpenFormosa bigram transition bonuses ($\max(0.15, \min(1.80, 3.20 + \log_{10} P(w_t \mid w_{t-1})))$) to select `小學生 + 學 + 漢語拼音` cleanly.

### 5.3 Dual-Track Beam Partitioning & Calibrated Continuous Penalties
In single-beam error-tolerant decoding, a high-branching sentence containing multiple `Layer A` syllables can generate dozens of fuzzy paths that crowd out the sole exact `Tier 0` trajectory before reaching the final syllable. `KeyPinyin` resolves this mathematically via:
1. **Dual-Track Beam Pruning (`BEAM_WIDTH = 12` per track):** Every lattice position maintains two separate pruned beams (`exact` where `max_tier == 0`, and `fuzzy` where `max_tier > 0`), mathematically guaranteeing that fuzzy paths can **never** evict an exact canonical sentence from the search frontier.
2. **Symmetric Continuous `Layer A` Calibration (`-1.75`):** While single-character `.cin` sorting keeps `Layer A` in `Tier 1` (`-0.18` / `-0.24`), continuous sentence decoding applies `CONTINUOUS_LAYER_A_INIT_PENALTY = CONTINUOUS_LAYER_A_CODA_PENALTY = -1.75` with `MAX_CHAIN_PENALTY = -3.60`. Under the noisy-channel posterior, a single-hop fuzzy candidate can outrank an exact `Tier 0` phrase only when its prior log10 probability advantage exceeds $\Delta_{\log_{10}} > 1.75$ (approximately `56.2x` frequency ratio). This calibrated margin keeps everyday exact canonical words at `#1` (`dazi -> 打字 #1` over `打擊`, `yiben -> 一本 #1` over `日本`, `fanying -> 反應 #1` over `歡迎`, `qinai -> 親愛 #1` over `起來`, `mingzhu -> 名著 #1 / 明珠 #2` over `民主`, `yuanjian -> 元件 #1` over `軟件`, `huiji -> 滙集 #1` over `飛機`, `fanan -> 犯案 #1` over `方案`) while still rescuing learner misspellings over rare or non-lexical neighbors (`zongwen -> 中文 #1`, `laosi -> 老師 #1`, `yongyi -> 容易 #1`, `yuhe -> 如何 #1`, `zongwenlaosi -> 中文老師 #1`, `rengongzineng -> 人工智能 #1`).

---

## 6. Domain V: Cognitive Load Theory, Expertise Reversal & Contingent Corrective Recasts ("Quiet Coach")

### 6.1 Scientific Foundation
- **Cognitive Load Theory & the Expertise Reversal Effect (Sweller, 1988; Kalyuga, Ayres, Chandler, & Sweller, 2003):** John Sweller (*Cognitive Science*, 12(2), 257–285) and Kalyuga et al. (*Educational Psychologist*, 38(1), 23–31) proved that instructional scaffolding helpful to novices becomes **extraneous cognitive load** that actively degrades fluent performance once schemas are automated (the *expertise reversal* and *redundancy* effects). Always-on Pinyin banners or phonetic rubies slow down proficient writers and clutter visual search.
- **The Noticing Hypothesis (Schmidt, 1990):** Richard W. Schmidt (*Applied Linguistics*, 11(2), 129–158) established that incidental second-language form acquisition during meaningful communication requires brief conscious **noticing** of the discrepancy between produced form and target form.

### 6.2 Formal Realization in `KeyPinyin`
`format_quiet_coach_hint` implements a **zero-redundancy contingent recast rule**:
- When `bucket == "B1"` (canonical input): `rescue_hint == ""` (**100% silent**, zero visual clutter, zero expertise-reversal penalty).
- When any non-canonical rescue fires (`B2..B6` or `Layer A`): the candidate carries a concise non-blocking recast (`標準拼音：<canonical_pinyin>`, e.g., `laosi -> 老師 [標準拼音：lao shi]`, `lip -> 𨋢 [標準拼音：li]`), triggering form noticing in context without interrupting text composition.

---

## 7. Domain VI: Asymmetric `S2T` Divergence, Injective Frequency Inheritance & Cap-Only Variant Demotion

### 7.1 Scientific Foundation
- **One-to-Many Chinese-to-Chinese Conversion Pitfalls (Halpern & Kerman, 1999):** Jack Halpern and Jouni Kerman (*MT Summit VII* / *14th International Unicode Conference*, 1999) proved that Simplified-to-Traditional (`S2T`) conversion is structurally one-to-many across orthographic and lexical levels (`发 -> 發/髮`, `干 -> 乾/幹/干`, `后 -> 後/后`, `里 -> 裏/裡/里`, `面 -> 麪/麵/面`). Naive frequency projection from Simplified corpora corrupts conditional Traditional reading priors $P(\text{reading} \mid \text{char})$.
- **Unicode Han Database & Regional Encoding Standards (`UAX #38` Unicode 18.0.0; `HKSCS-2016`):** Official character-variant graphs (`kTraditionalVariant`, `kSimplifiedVariant`, `kHanyuPinlu`, `kMandarin`, `kCantonese`) combined with native Traditional corpora (`McBopomofo` MIT, `YuetYam` CC0-1.0, `OpenFormosa` CC0-1.0) enable native Traditional frequency modeling with zero `S2T` corruption.

### 7.2 Two Formal Lexicon-Hygiene Invariants
1. **Injective-Ownership `kHanyuPinlu` Criterion:** In [`build_keypinyin.py`](../build_keypinyin.py), a Simplified character $c_s$'s `kHanyuPinlu` frequency count for syllable $s$ is inherited by a Traditional character $t$ **if and only if** $s$ belongs to $t$'s attested modern readings AND no other distinct Traditional owner of $c_s$ shares modern reading $s$:

```math
|\{t' \in \text{Trad}(c_s) : s \in \text{Modern}(t')\}| = 1
```

   This eliminates cross-character reading contamination across `發/髮`, `乾/幹`, and `髒/臟`.
2. **Monotone Cap-Only Variant Demotion & Co-Standard Parity Equalization:** Two distinct operators govern regional orthographic variants in [`build_keypinyin.py`](../build_keypinyin.py):
   - **Strict (`Δ = 1.25`) & Soft (`Δ = 0.25`) Cap-Only Demotion:** For Hong Kong Traditional priority pairs (`裏 > 裡`, `衞 > 衛`, `着 > 著` on `zhe/zhuo/zhao` while preserving `著` on `zhu`, `污 > 汙`, `鈎 > 鉤`, `吃 > 喫`, `為 > 爲`, `偽 > 僞`, `眾 > 衆`, `床 > 牀`, `撐 > 撑`, `個 > 个`, and soft `群 > 羣`), the primary form receives $w_{\text{peak}}$ while the demoted variant is strictly **capped** (never raised upward) with a `-9.5` floor:

```math
w_{\text{dem}} \leftarrow \min\bigl(w_{\text{dem}},\ \max(-9.5,\ w_{\text{peak}} - \Delta)\bigr)
```

     Monotonicity guarantees that already-demoted `Tier 2` Simplified forms (e.g., `ge -> 个` at `-10.0806`) can never be inflated upward (locked by `test_12`).
   - **Co-Standard Parity Equalization (`Δ = 0.05`):** For Hong Kong co-standard pairs (`啟/啓`, `麪/麵`, `綫/線`, `恒/恆`, `滙/匯`, `峯/峰`), both forms are unconditionally aligned across both single characters (`Step 4b`) and multi-character phrases (`Step 6d`) via $w_1 \leftarrow w_{\text{peak}},\ w_2 \leftarrow w_{\text{peak}} - 0.05$ so neither accepted variant is buried behind unrelated homophones (locked by `test_06`).

---

## 8. Domain VII: Descriptive Lexicography vs. High-Entropy Predictive Surface Governance

### 8.1 Scientific Foundation
- **Descriptive Lexicography Principle (Trench, 1857; Landau, 2001):** Since Richard Chenevix Trench's foundational philological address (*On Some Deficiencies in Our English Dictionaries*, 1857) established that a lexicographer is *"an historian of [the language], not a critic"*, modern scientific lexicography (codified in Sidney I. Landau, *Dictionaries: The Art and Craft of Lexicography*, 2nd ed., Cambridge University Press, 2001) maintains that a language reference must record the attested lexicon completely rather than expunging centuries-old vernacular, anatomical, or taboo words. In Cantonese lexicography and Unicode encoding, historical Hong Kong vernacular characters such as `𨳍` (`U+28CCD`), `𨳒` (`U+28CD2`), `𨳊` (`U+28CCA`), `𨶙` (`U+28D99`), `屌`, `撚`, `鳩`, `柒`, `閪`, `屄`, `膥`, and `肏` are attested dictionary headwords documented in Unicode `Unihan`, `HKSCS`, and Bauer & Benedict (1997).
- **Information-Theoretic Asymmetry Between Intentional Retrieval and Unsolicited Prediction:**
  - **Explicit Full-Spelling Lookup (`KeyPinyin.cin`, `characters.tsv`, `phrases.tsv`):** Typing full syllables or an explicit Cantonese code (`cat`, `qi`, `diao`, `diu`, `gau`, `zheng yin nian`, `cun dai`) exhibits low posterior entropy and clear user intent. Censoring entries here tampers with the language and breaks expressive completeness.
  - **Unsolicited Predictive Surfaces (`聯想字` & `首字母拼音`):** Post-commit next-word prediction (`聯想字`, zero user keystrokes for the next word) and 2-to-4-letter initial-only abbreviations (`首字母拼音`, branching factor $\sim 20^k$ across homophonic initials) are high-entropy, under-specified predictive surfaces where accidental collisions can inject unrequested vulgar suggestions into ordinary prose.

### 8.2 Formal Separation Rule (`is_unsolicited_excluded`)
`KeyPinyin` codifies this distinction via a single SSOT predicate [`is_unsolicited_excluded`](../keypinyin_ref.py):
1. **Full-Spelling Tables (100% Uncensored):** Every attested Unicode/HKSCS character (including all `COMMON_HK_HKSCS_CHARS` retained via `select_b6_candidates`) and monophonic dictionary compound remains fully retrievable in `KeyPinyin.cin`, `dist/keypinyin_characters.tsv`, and `dist/keypinyin_phrases.tsv`.
2. **Unsolicited-Only Suppression (`聯想字` & `首字母拼音`):** `is_unsolicited_excluded` is applied **exclusively** to `dist/keypinyin_bigrams.tsv` + `KeyPinyinEngine.suggest_associated_words` (`聯想字`) and `KeyPinyinEngine.phrases_by_initials` (`首字母拼音`), with precision compound whitelisting (`UNSOLICITED_SAFE_COMPOUNDS`) so legitimate zoological/classical (`斑鳩`, `鳩佔`) and financial-numeral (`柒拾`, `柒佰`) compounds are never over-filtered (locked by `test_13`).

---

## 9. Mechanism-to-Research Traceability Matrix

| `KeyPinyin` Mechanism | Formal Rule / Parameter | Academic Backing | Code Owner & Verification Lock |
| :--- | :--- | :--- | :--- |
| Modeless selection & punctuation | Invariant `%selkey 1234567890`; deterministic `resolve_post_digit_punct` | Raskin (2000); Logan (1988); Tesler (2012); Salthouse (1986) | `keypinyin_ref.py`; `test_03`, `test_10` |
| Zero-collision `Class I` rescues (`B3`–`B6`) | `Class I ∩ C_413 = ∅` (`845` routes in `Tier 0`, `0.00%` canonical entropy cost) | Chao (1934, 1968); Shannon (1948); Chen & Lee (2000); Damerau (1964) | `build_keypinyin.py` (`build_syllable_routing`); `test_04`, `test_05` |
| `Class II Layer A` HK accent mergers | `181` Init + `136` Coda 1-hop routes (`Tier 1`, no 2-hop chaining, no `ji↔zhi`); `B6` `single_token_only` | Flege (1995); Bauer & Benedict (1997); Zee (1999); To et al. (2015); Yang & Chen (2026) | `build_keypinyin.py`; `test_08`, `test_12` |
| Conservation-law dual-track Viterbi | `α = 0.35` (`S = α(N+1-2K)`); `BEAM_WIDTH = 12+12`; continuous `Layer A = -1.75`; `MAX_CHAIN = -3.60` | Viterbi (1967); Sproat et al. (1996); Zheng et al. (2011); Jia & Zhao (2014) | `keypinyin_ref.py` (`KeyPinyinEngine.decode`); `test_09`, `test_14`, `214` vectors |
| Quiet Coach contingent recast | `rescue_hint == ""` on `B1`; inline hint strictly on non-canonical rescues | Sweller (1988); Kalyuga et al. (2003); Schmidt (1990) | `keypinyin_ref.py` (`format_quiet_coach_hint`); `test_10`, `test_14` |
| Native Traditional & cap-only orthography | Injective `kHanyuPinlu` cardinality `= 1`; cap `min(w, max(-9.5, peak - Δ))` (`1.25 / 0.25`); parity `w_2 = peak - 0.05` | Halpern & Kerman (1999); Unicode `UAX #38` (18.0.0); `HKSCS-2016` | `build_keypinyin.py`; `test_06`, `test_12` |
| Uncensored lexicon vs. unsolicited guard | Full dictionary retention in `.cin`/TSVs; `is_unsolicited_excluded` strictly on `聯想字` & `首字母拼音` | Trench (1857); Landau (2001); Bauer & Benedict (1997) | `keypinyin_ref.py` (`is_unsolicited_excluded`, `suggest_associated_words`); `test_06`, `test_13` |

---

## 10. Concluding Synthesis, Methodological Scope & Academic Citation

### 10.1 Unified Cross-Disciplinary Synthesis
Taken together, Domains I through VII establish that the recurring pathologies of Traditional Chinese Pinyin input methods (mode-switch motor regression, fuzzy-rule overriding of canonical words, length-biased segmentation splits, Simplified-to-Traditional conversion typos, and ad-hoc lexicon censorship) are not unavoidable usability trade-offs, but symptoms of uncoupled heuristics. By binding invariant modeless interaction (Raskin, 2000; Logan, 1988), zero-entropy complementary-distribution rescues (Chao, 1934, 1968; Shannon, 1948), empirically attested single-hop L1-Cantonese interlanguage transfers (Flege, 1995; Bauer & Benedict, 1997; To, C. K. S. et al., 2015), partition-shape-conserving dual-track Viterbi decoding (Viterbi, 1967; Chen & Lee, 2000; Jia & Zhao, 2014), contingent *Quiet Coach* recasts (Kalyuga et al., 2003; Schmidt, 1990), injective native Traditional corpus synthesis (Halpern & Kerman, 1999), and descriptive lexicographic completeness (Trench, 1857; Landau, 2001) under one deterministic compiler and strict four-tier ordering invariant (`Tier 0 < Tier 1 < Tier 2 < Tier 3`), `KeyPinyin` delivers a verifiable, engine-agnostic baseline that scales seamlessly from a user's first Pinyin keystroke to fluent high-speed Traditional Chinese composition.

### 10.2 Methodological Scope Boundaries & Open Empirical Horizons
Every falsifiable engineering standard must state its scope boundaries explicitly. First, `KeyPinyin v1.0.1` intentionally relies on a deterministic offline Unigram + OpenFormosa Bigram lattice and explicit phonological rules rather than neural or cloud-hosted language models: while large contextual neural decoders can exploit long-range discourse context beyond bigram span, they sacrifice zero-telemetry offline privacy, sub-millisecond cold-start latency, transparent error attribution, and byte-exact cross-engine reproducibility. Second, `Layer A` intentionally caps accent tolerance at single-hop empirically attested L1-Cantonese transfers without two-step initial+coda chaining; typists exhibiting simultaneous multi-feature departures rely on explicit syllable cuts or downstream host-level dynamic user-frequency adaptation (such as SQLite WAL learning). Third, while all algebraic invariants, ranking guarantees, and `214` conformance vectors are mechanically locked today, longitudinal human-subject benchmarks (measuring keystroke-per-character efficiency, error-recovery latency, and incidental Pinyin acquisition under *Quiet Coach* across Traditional Chinese typists and learners worldwide) remain open empirical directions that this reproducible `MIT + Unicode-3.0 + CC0-1.0` corpus and reference decoder are designed to support directly.

### 10.3 Academic Citation (APA & BibTeX)
Researchers, educators, and IME implementers referencing `KeyPinyin` (`啟拼`) or this methodology monograph may cite:

```text
Li, King Wah (Keith). (2026). KeyPinyin (啟拼): An Open, Modeless Traditional Chinese Hanyu Pinyin Standard and Deterministic Noisy-Channel Lexicon (Version 1.0.1) [Computer software and specification]. https://github.com/keithligh/KeyPinyin

李勁華（2026）。《啟拼（KeyPinyin）：開放式無模式繁體中文漢語拼音標準與確定性雜訊通道詞庫》（1.0.1 版）［電腦軟件與技術規範］。https://github.com/keithligh/KeyPinyin
```

```bibtex
@misc{li2026keypinyin,
  author       = {Li, King Wah (Keith)},
  title        = {{KeyPinyin} (啟拼): An Open, Modeless Traditional Chinese Hanyu Pinyin Standard and Deterministic Noisy-Channel Lexicon},
  year         = {2026},
  howpublished = {\url{https://github.com/keithligh/KeyPinyin}},
  note         = {Version 1.0.1. Open phonological specification, deterministic clean-room compiler, and reference lattice decoder (MIT, Unicode-3.0, and CC0-1.0)}
}
```

---

## 11. Verified Academic Bibliography & Standards

### 11.1 Human-Computer Interaction, Skill Automaticity & Cognitive Load
- **Damerau, F. J. (1964).** A technique for computer detection and correction of spelling errors. *Communications of the ACM*, 7(3), 171–176.
- **Kalyuga, S., Ayres, P., Chandler, P., & Sweller, J. (2003).** The expertise reversal effect. *Educational Psychologist*, 38(1), 23–31.
- **Logan, G. D. (1988).** Toward an instance theory of automatization. *Psychological Review*, 95(4), 492–527.
- **Raskin, J. (2000).** *The Humane Interface: New Directions for Designing Interactive Systems*. Boston, MA: Addison-Wesley.
- **Salthouse, T. A. (1986).** Perceptual, cognitive, and motoric aspects of transcription typing. *Psychological Bulletin*, 99(3), 303–319.
- **Schmidt, R. W. (1990).** The role of consciousness in second language learning. *Applied Linguistics*, 11(2), 129–158.
- **Sweller, J. (1988).** Cognitive load during problem solving: Effects on learning. *Cognitive Science*, 12(2), 257–285.
- **Tesler, L. (2012).** A personal history of modeless text editing and cut/copy-paste. *interactions*, 19(4), 70–75.

### 11.2 Computational Linguistics, Noisy-Channel Pinyin IMEs & Lattice Decoding
- **Chen, Z., & Lee, K.-F. (2000).** A new statistical approach to Chinese Pinyin input. *Proceedings of the 38th Annual Meeting of the Association for Computational Linguistics (ACL 2000)*, Hong Kong, 241–247.
- **Halpern, J., & Kerman, J. (1999).** The pitfalls and complexities of Chinese to Chinese conversion. *Proceedings of Machine Translation Summit VII*, 458–466 / *14th International Unicode Conference*.
- **Jia, Z., & Zhao, H. (2014).** A joint graph model for Pinyin-to-Chinese conversion with typo correction. *Proceedings of the 52nd Annual Meeting of the Association for Computational Linguistics (ACL 2014, Vol. 1: Long Papers)*, 1512–1523 (`P14-1142`).
- **Shannon, C. E. (1948).** A mathematical theory of communication. *Bell System Technical Journal*, 27(3), 379–423.
- **Sproat, R., Shih, C., Gale, W., & Chang, N. (1996).** A stochastic finite-state word-segmentation algorithm for Chinese. *Computational Linguistics*, 22(3), 377–404.
- **Viterbi, A. J. (1967).** Error bounds for convolutional codes and an asymptotically optimum decoding algorithm. *IEEE Transactions on Information Theory*, 13(2), 260–269.
- **Zheng, Y., Li, C., & Sun, M. (2011).** CHIME: An efficient error-tolerant Chinese Pinyin input method. *Proceedings of the Twenty-Second International Joint Conference on Artificial Intelligence (IJCAI 2011)*, 2551–2555.

### 11.3 Mandarin & Cantonese Phonology, Interlanguage Transfer & Descriptive Lexicography
- **Bauer, R. S., & Benedict, P. K. (1997).** *Modern Cantonese Phonology* (*Trends in Linguistics: Studies and Monographs*, Vol. 102). Berlin & New York: Mouton de Gruyter.
- **Chao, Y. R. [趙元任] (1934).** The non-uniqueness of phonemic solutions of phonetic systems. *Bulletin of the Institute of History and Philology, Academia Sinica*, 4(4), 363–397.
- **Chao, Y. R. [趙元任] (1968).** *A Grammar of Spoken Chinese*. Berkeley, CA: University of California Press.
- **Flege, J. E. (1995).** Second language speech learning: Theory, findings, and problems. In W. Strange (Ed.), *Speech Perception and Linguistic Experience: Issues in Cross-Language Research* (pp. 233–277). Timonium, MD: York Press.
- **Landau, S. I. (2001).** *Dictionaries: The Art and Craft of Lexicography* (2nd ed.). Cambridge: Cambridge University Press.
- **To, C. K. S., McLeod, S., & Cheung, P. S. P. (2015).** Phonetic variations and sound changes in Hong Kong Cantonese: Diachronic review, synchronic study and implications for speech sound assessment. *Clinical Linguistics & Phonetics*, 29(5), 333–353 (`doi:10.3109/02699206.2014.1003329`).
- **Trench, R. C. (1857).** *On Some Deficiencies in Our English Dictionaries* (*Transactions of the Philological Society*). London: John W. Parker & Son.
- **Yang, J., & Chen, Y. (2026).** Beyond orthography: A refined perceptual assimilation task paradigm for measuring cross-linguistic phonetic similarity. *Frontiers in Psychology*, 17:1859283 (`doi:10.3389/fpsyg.2026.1859283`).
- **Zee, E. (1999).** Chinese (Hong Kong Cantonese). In *Handbook of the International Phonetic Association: A Guide to the Use of the International Phonetic Alphabet* (pp. 58–60). Cambridge: Cambridge University Press.

### 11.4 Orthographic, Phonetic & Character Encoding Standards
- *Hanyu Pinyin Fang'an* (`漢語拼音方案`, 1958) & National Standard `GB/T 16159-2012` (*Basic Rules of the Hanyu Pinyin Orthography*).
- *Table of General Standard Chinese Characters* (`通用規範漢字表`, 2013).
- Unicode Consortium, *Unicode Standard Annex #38: Unicode Han Database (`Unihan`)*, Version 18.0.0 (`kMandarin`, `kTGHZ2013`, `kXHC1983`, `kHanyuPinyin`, `kHanyuPinlu`, `kCantonese`, `kTraditionalVariant`, `kSimplifiedVariant`).
- Hong Kong *Supplementary Character Set* (`HKSCS-2016`).
- *Revised Mandarin Chinese Dictionary* (`重編國語辭典修訂本`) & *Pronunciation Table of Polyphonic Characters* (`國語一字多音審訂表`) (secondary `B2` variant reading reference).
