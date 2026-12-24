<div align="center">

<img src="assets/logo.png" alt="KeyPinyin (啟拼) Logo" width="108" height="108" />

# KeyPinyin (`啟拼`) `v1.0.1`: Complete Reference Monograph

**Consolidated Single-Document Edition: Overview (`README.en.md`), Formal Research Methodology (`RESEARCH_METHODOLOGY.md`), and Normative Specification (`SPECIFICATION.md`)**

*Install and type Traditional Chinese anywhere · Full Hong Kong character & orthography support · Zero mode switching · Strict permissive firewall, forever free*

[![Release v1.0.1](assets/badge-watch-en.svg)](https://github.com/keithligh/KeyPinyin/releases)
[![Orthography](assets/badge-orthography-en.svg)](#hong-kong-orthography-and-1-to-many-disambiguation)
[![Lexicon](assets/badge-coverage-en.svg)](#verified-artifacts-and-sha-256-checksums)
[![Clean-Room License](assets/badge-firewall-en.svg)](../THIRD_PARTY_NOTICES.md)
[![繁體中文](assets/badge-lang-zh.svg)](../README.md)

**Status:** Stable `v1.0.1` · **Author:** King Wah (Keith) Li · 李勁華 ([keithli.com](https://keithli.com) · [LinkedIn](https://www.linkedin.com/in/keithlihk/)) · **License:** MIT License (`MIT + Unicode-3.0 + CC0-1.0` data firewall)

**Source Authorities Consolidated Here:** [`README.en.md`](../README.en.md) · [`docs/RESEARCH_METHODOLOGY.md`](RESEARCH_METHODOLOGY.md) · [`docs/SPECIFICATION.md`](SPECIFICATION.md) · **Related:** [`docs/PORTING_GUIDE.md`](PORTING_GUIDE.md) · [`README.md` (繁體中文)](../README.md)

<br />
<img src="assets/hero-showcase-en.png" alt="KeyPinyin live Traditional Chinese Pinyin showcase: zong wen resolves to 中文 (Std Pinyin: zhong wen), alongside HK orthography, ü-free rescue, and modeless full-sentence flow" width="100%" />

</div>

---

## Master Table of Contents

- **[Part I: System Overview, Benchmarks, Daily Usage and Four-Tier Architecture](#part-i-system-overview-benchmarks-daily-usage-and-four-tier-architecture)** *(from `README.en.md`)*
  - [Design Principles: Modeless Ergonomics](#design-principles-modeless-ergonomics)
  - [Research Methodology and Academic Foundations (Overview)](#research-methodology-and-academic-foundations-overview)
  - [Verified Initial-Rank Benchmarks](#verified-initial-rank-benchmarks)
  - [Daily Keys and Modeless Helpers](#daily-keys-and-modeless-helpers)
  - [Hong Kong Orthography and 1-to-Many Disambiguation](#hong-kong-orthography-and-1-to-many-disambiguation)
  - [Quick Install: KeyKeyWin, KeyKeyMac, and Other IMEs](#quick-install-keykeywin-keykeymac-and-other-imes)
  - [Open Architecture and 4-Tier Ranking](#open-architecture-and-4-tier-ranking)
  - [Verified Artifacts and SHA-256 Checksums](#verified-artifacts-and-sha-256-checksums)
- **[Part II: Formal Research Methodology and Mathematical Foundations](#part-ii-formal-research-methodology-and-mathematical-foundations)** *(from `docs/RESEARCH_METHODOLOGY.md`)*
  - [II.1 Epistemological Premise and Falsifiable Engineering Methodology](#ii1-epistemological-premise-and-falsifiable-engineering-methodology)
  - [II.2 Domain I: Cognitive-Motor Ergonomics and Modeless Interaction Theory](#ii2-domain-i-cognitive-motor-ergonomics-and-modeless-interaction-theory)
  - [II.3 Domain II: Structural Phonology, Complementary Distribution and Zero-Entropy Channel Partitioning](#ii3-domain-ii-structural-phonology-complementary-distribution-and-zero-entropy-channel-partitioning)
  - [II.4 Domain III: L1-Cantonese to L2-Mandarin Interlanguage Phonology](#ii4-domain-iii-l1-cantonese-to-l2-mandarin-interlanguage-phonology)
  - [II.5 Domain IV: Joint Word-Lattice Decoding, Partition-Length Conservation and Dual-Track Beam Search](#ii5-domain-iv-joint-word-lattice-decoding-partition-length-conservation-and-dual-track-beam-search)
  - [II.6 Domain V: Cognitive Load Theory, Expertise Reversal and Contingent Corrective Recasts ("Quiet Coach")](#ii6-domain-v-cognitive-load-theory-expertise-reversal-and-contingent-corrective-recasts-quiet-coach)
  - [II.7 Domain VI: Asymmetric S2T Divergence, Injective Frequency Inheritance and Cap-Only Variant Demotion](#ii7-domain-vi-asymmetric-s2t-divergence-injective-frequency-inheritance-and-cap-only-variant-demotion)
  - [II.8 Domain VII: Descriptive Lexicography vs. High-Entropy Predictive Surface Governance](#ii8-domain-vii-descriptive-lexicography-vs-high-entropy-predictive-surface-governance)
  - [II.9 Mechanism-to-Research Traceability Matrix](#ii9-mechanism-to-research-traceability-matrix)
- **[Part III: Normative Technical Specification](#part-iii-normative-technical-specification)** *(from `docs/SPECIFICATION.md`)*
  - [III.1 Brand Identity and Scope](#iii1-brand-identity-and-scope)
  - [III.2 Modeless Evidence-Based Design Principles](#iii2-modeless-evidence-based-design-principles)
  - [III.3 Canonical Mandarin Phonology (413 Syllables)](#iii3-canonical-mandarin-phonology-413-syllables)
  - [III.4 Two-Class Syllable Routing Taxonomy](#iii4-two-class-syllable-routing-taxonomy)
  - [III.5 Hong Kong Traditional Orthography and Hygiene Rules](#iii5-hong-kong-traditional-orthography-and-hygiene-rules)
  - [III.6 Portable Artifact Formats (UTF-8 Without BOM, LF Line Endings)](#iii6-portable-artifact-formats-utf-8-without-bom-lf-line-endings)
  - [III.7 Continuous Decoding and Conformance Verification](#iii7-continuous-decoding-and-conformance-verification)
- **[Part IV: Concluding Synthesis, Academic Citation and Verified Bibliography](#part-iv-concluding-synthesis-academic-citation-and-verified-bibliography)**
  - [IV.1 Unified Cross-Disciplinary Synthesis and Research Contribution](#iv1-unified-cross-disciplinary-synthesis-and-research-contribution)
  - [IV.2 Methodological Scope Boundaries and Open Empirical Horizons](#iv2-methodological-scope-boundaries-and-open-empirical-horizons)
  - [IV.3 How to Cite (APA, Chinese Academic and BibTeX)](#iv3-how-to-cite-apa-chinese-academic-and-bibtex)
  - [IV.4 Verified Academic Bibliography and Standards](#iv4-verified-academic-bibliography-and-standards)
  - [IV.5 Author and Ecosystem](#iv5-author-and-ecosystem)

---

## Part I: System Overview, Benchmarks, Daily Usage and Four-Tier Architecture

**KeyPinyin (`啟拼`)** is an independent, clean-room open-source Hanyu Pinyin standard and deterministic compiler built for Traditional Chinese Pinyin typists worldwide, with full Hong Kong Traditional orthography and HKSCS character support. It solves three long-standing pain points: **Windows hides Traditional Pinyin inside Bopomofo settings**, **Simplified-first corpora cause S2T conversion errors**, and **learners and Cantonese speakers hit silent walls on retroflexes, nasal codas, and `ü`**.

This repository ships the normative specification, deterministic compiler, zero-dependency reference decoder, 6 byte-exact artifacts, and porting guide so any IME ([KeyKeyWin](https://github.com/keithligh/KeyKeyWin), [KeyKeyMac](https://github.com/keithligh/KeyKeyMac), Rime, Fcitx5, IBus, macOS, or custom engines) can adopt it **forever free, with zero GPL/LGPL/MPL, zero CC-BY-SA, zero ODbL, and zero CC-BY-NC**.

**Open Standard:** KeyPinyin is an independent community open-source standard, forever free for any input method ecosystem to adopt ([GitHub Repository](https://github.com/keithligh/KeyPinyin)).

| Adoption Path | Best For | Quick Entry |
| :--- | :--- | :--- |
| **Path A: Zero-Code `.cin` Table** | Everyday typists (KeyKeyWin · KeyKeyMac · OpenVanilla · macOS · Fcitx5 · IBus) | Download **[`KeyPinyin.cin`](../KeyPinyin.cin)** (`< 1 MB`) · See [1-Click Import Steps](#quick-install-keykeywin-keykeymac-and-other-imes) |
| **Path B: Continuous Lattice Datasets** | IME engine builders (KeyKey `.klm` · Rime · Custom Viterbi engines) | Grab **[5 Normalized TSVs & Checksums](#verified-artifacts-and-sha-256-checksums)** · Read **[`PORTING_GUIDE.md`](PORTING_GUIDE.md)** |

---

### Design Principles: Modeless Ergonomics

A great input method stays out of your way instead of burying everyday typing behind visual gimmicks or mode switches. Every key binding, syllable tier, lattice penalty, and lexicographic rule in **KeyPinyin (`啟拼`)** is engineered from published findings in human-computer interaction, Chinese phonology, statistical language modeling, and descriptive lexicography, compiled deterministically from 8 SHA-256-pinned corpora, and locked by `214` conformance vectors and `16` automated test suites (detailed mathematically in [Part II](#part-ii-formal-research-methodology-and-mathematical-foundations) below).

---

### Research Methodology and Academic Foundations (Overview)

#### Unchanging Muscle Memory Without Hidden Modes

Many learner-oriented Pinyin IMEs divide typing into a "Beginner Mode" that repurposes digits `1–4` for tone filtering and an "Advanced Mode" that reassigns `1–9, 0` back to candidate selection, while stateful punctuation switches routinely turn decimals and times into `3。14` or `12：30`.

Human-computer interaction research on single locus of attention shows that because a writer's conscious focus belongs to the text being composed rather than hidden system state, mode errors become inevitable whenever one key changes meaning across modes (Raskin, 2000; Tesler, 2012). Cognitive psychology's instance theory of automatization and transcription-typing studies further show that touch-typing speed comes from accumulating consistent key-to-action memory traces; changing what `1–4` do halfway through learning invalidates that muscle memory (Logan, 1988; Salthouse, 1986). KeyPinyin eliminates Beginner/Pro switches altogether: digits <kbd>1</kbd>–<kbd>9</kbd>, <kbd>0</kbd> select candidates from Day 1 to 100 WPM. When homophones are dense and you are unsure of the tone, non-colliding keys narrow the list cleanly: press <kbd>[</kbd> or <kbd>]</kbd> on a familiar compound to commit its first or last character (`sikao` 思考 + `[` → `思`), or tap <kbd>Tab</kbd> plus `hspnz` five-stroke keys (`shi` + `szh` → `是`). Following ASCII digits `0–9`, `.`, `:`, and `,` remain half-width automatically (`3.14`, `12:30`, `1,000`) while prose uses full-width Chinese punctuation.

#### Zero-Noise Rescues in Mandarin's Empty Phonological Slots

Standard Mandarin uses only 413 toneless ASCII syllables, leaving wide regions of the alphabet completely unoccupied. As Yuen Ren Chao (趙元任, 1934, 1968) documented in Mandarin structural phonology, palatal initials (`j, q, x`) and dental/retroflex sibilants (`z, c, s, zh, ch, sh`) stand in strict complementary distribution, while the 1958 Pinyin contractions (`-iu, -ui, -un`) leave `-iou, -uei, -uen` vacant; likewise, common fast-typing letter swaps (`-ign, -agn, -ogn`; Damerau, 1964) and Cantonese checked-tone syllables (`lip, sik, keoi`) never collide with any valid Mandarin syllable.

Under noisy-channel Pinyin decoding (Shannon, 1948; Chen & Lee, ACL 2000), placing rescues strictly outside those 413 canonical syllables adds **0.00% candidate noise** to accurate typing. KeyPinyin's compiler places **845 strictly disjoint rescue routes** directly in `Tier 0` (`B3` un-contracted finals and `ü/v/yu` variants like `duei`, `liou`, `lyu`, `jv`; `B4` empty slots and Wade-Giles/Tongyong spellings like `siao`, `do`, `jhong`; `B5` adjacent transpositions like `tign`, `zhogn`; and `B6` Cantonese single-token escapes like `lip` 𨋢 and `sik` 食) and verifies zero overlap with `CANONICAL_413` on every build.

<div align="center">
<img src="assets/phonological-slots-en.png" alt="Latin syllable space partition diagram showing 845 disjoint Class I zero-collision rescues outside the 413 canonical Mandarin syllables in Tier 0 versus 317 colliding Layer A single-hop accent routes in Tier 1" width="100%" />
</div>

#### Hong Kong Accent Tolerance and Length-Neutral Dual-Track Decoding

The harder challenge arises when an accent slip collides with another legal Mandarin syllable, such as typing `zongwen` for 中文, `laosi` for 老師, or `dianyin` for 電影. Enabling blanket fuzzy Pinyin lets higher-frequency fuzzy neighbors override exact typing (`dazi` turns into 打擊 instead of 打字) and lets Cantonese `sik` (食) shred continuous Mandarin `sikao` (思考).

Instead of guessing, KeyPinyin constrains colliding fuzzy routes (`Layer A`, `Tier 1`) strictly to the single-step transfers documented in Cantonese speakers acquiring Mandarin (Flege, 1995; Bauer & Benedict, 1997; Zee, 1999; To, C. K. S., McLeod, & Cheung, 2015; Yang & Chen, 2026): retroflex/dental `zh↔z`, `ch↔c`, `sh↔s`, `n↔l`, `f↔hu`, `r↔y`, one-way *jian-yin* `zi→ji` / `ci→qi` / `si→xi`, alveolar/velar nasal codas `-n↔-ng`, and medial `-u-` drop (`gan→guan`, totaling `181` initial + `136` coda routes). Unattested cross-links (`ji↔zhi`) and two-step initial+coda chaining are forbidden, and Cantonese `B6` escapes are restricted to standalone single tokens (`sik` → 食/識, whereas `sikao` always decodes as 思考).

For continuous sentences (Viterbi, 1967; Sproat et al., 1996; Zheng, Li, & Sun, IJCAI 2011; Jia & Zhao, ACL 2014), penalizing single-character words causes bogus `2+2` splits (`小學 + 升學`) to outscore valid `3+1` splits (`小學生 + 學`), while a single shared beam lets combinatorial fuzzy paths crowd out exact multi-word sentences. KeyPinyin pairs a `+0.35` per-extra-syllable cohesion bonus with a `-0.35` inter-word boundary cost so structural weight depends only on word count $K$, putting `3+1` and `2+2` on equal footing for real lexical frequencies and OpenFormosa bigrams to decide. Separate 12-path `exact` and `fuzzy` beams with a `-1.75` continuous fuzzy penalty (Bayesian noisy-channel crossover $\Delta_{\log_{10}} > 1.75$, approximately `56.2x` prior ratio) keep everyday exact words and sentences `#1` (`dazi → 打字 #1`, `yiben → 一本 #1`, `qinai → 親愛 #1`, `womenyiqixuezhongwen → 我們一起學中文 #1`).

<div align="center">
<img src="assets/dual-track-lattice-en.png" alt="Word-count conservation scoring and dual-track Viterbi beam diagram showing equal +0.35 structural weight for 3+1 and 2+2 splits on xiaoxueshengxue, and isolated 12-path Exact vs Fuzzy beams" width="100%" />
</div>

#### Quiet Coach: Invisible When You Are Right, Helpful When Rescued

Plastering phonetic hints beside every candidate slows down fluent writers with visual noise, a well-documented cognitive load phenomenon known as the *expertise reversal effect* (Sweller, 1988; Kalyuga et al., 2003). Conversely, second-language acquisition research shows learners internalize standard spellings most effectively when they briefly notice the discrepancy between their input and the target form at the moment of writing (Schmidt, 1990). Quiet Coach stays completely silent on canonical `B1` Pinyin, surfacing a subtle inline `標準拼音：zhong wen` (or `標準拼音：li` on `lip → 𨋢`) only when a rescue or accent rule stepped in.

#### Native Traditional Corpora and Uncensored Dictionary Integrity

Because Simplified-to-Traditional conversion is structurally one-to-many (`发 → 發/髮`, `干 → 乾/幹/干`, `后 → 後/后`; Halpern & Kerman, 1999), converting a Simplified Pinyin dictionary produces persistent S2T typos (`頭發`, `皇後`, `幹淨`) and distorts polyphone frequencies. KeyPinyin compiles directly from native Traditional corpora (`McBopomofo`, Hong Kong `YuetYam`, `OpenFormosa` bigrams, and `Unicode 18.0.0 Unihan` / `HKSCS-2016`), inheriting `Unihan` syllable counts only when Traditional ownership is strictly one-to-one. Hong Kong standard preferences (`裏 > 裡`, `衞 > 衛`, `着 > 著` on `zhe/zhuo/zhao` while preserving `著` on `zhu`) use a monotone score cap so low-ranked `Tier 2` Simplified glyphs (`ge → 个`) are never pulled upward, while co-standard pairs (`麪/麵`, `啟/啓`, `綫/線`, `恒/恆`, `滙/匯`, `峯/峰`) stay aligned within `0.05` across both single characters and phrases.

Finally, following modern descriptive lexicography (Trench, 1857; Landau, 2001), an input method records the living language rather than censoring it. Every attested dictionary character and monophonic compound (including historical Hong Kong HKSCS glyphs such as `𨳍`, `𨳒`, `𨳊`, and `𨶙`) remains 100% typeable via explicit spelling; vulgarities are filtered exclusively from unsolicited predictive surfaces, namely post-commit **associated next-word suggestions (`聯想字`)** and high-collision **onset-initial abbreviations (`首字母拼音`)**, while whitelisting legitimate compounds such as `斑鳩` and `柒拾`.

---

### Verified Initial-Rank Benchmarks

Every rank below is generated live by [`keypinyin_ref.py`](../keypinyin_ref.py) against `dist/` and locked by [`tests/test_keypinyin.py`](../tests/test_keypinyin.py):

#### 1. Hong Kong Daily, Classroom and Full-Sentence Decoding

| Input | Target | Rank | Notes |
| :--- | :--- | :--- | :--- |
| <kbd>fantizhongwen</kbd> / <kbd>fan ti zhong wen</kbd> | 繁體中文 | **#1** | Continuous and space-delimited parity |
| <kbd>chaomian</kbd> | 炒麪 / 炒麵 | **#1** / **#2** | HK standard + co-standard parity (`0.05`) |
| <kbd>yuntunmian</kbd> | 雲吞麪 / 雲吞麵 | **#1** / **#2** | HK standard + co-standard parity |
| <kbd>daditie</kbd> | 搭地鐵 | **#1** | Polyphone `地` resolved to `di` |
| <kbd>dadishi</kbd> | 搭的士 | **#1** | Polyphone `的` resolved to `di` |
| <kbd>xi'an</kbd> / <kbd>xi an</kbd> | 西安 | **#1** | Explicit `'` and whitespace splits equivalent |
| <kbd>zhaoji</kbd> | 着急 | **#1** | HK standard `zhao` glyph (ahead of `著急` `#3`) |
| <kbd>mobuzhaotounao</kbd> | 摸不着頭腦 | **#1** | 5-char HK idiom (same rule for `睡着`, `着火`) |
| <kbd>zhuming</kbd> / <kbd>zhuzuo</kbd> | 著名 / 著作 | **#1** / **#1** | `zhu` keeps `著` intact |
| <kbd>womenyiqixuezhongwen</kbd> | 我們一起學中文 | **#1** | Conservation boundary + dual-track beam |
| <kbd>xiaoxueshengxuehanyupinyin</kbd> | 小學生學漢語拼音 | **#1** | `3+1+4` beats bogus `2+2+4` |
| <kbd>jintianlaoshijiaowomendazi</kbd> | 今天老師教我們打字 | **#1** | Exact `打字` beats fuzzy `打擊` |
| <kbd>qingwenweishengjianzainali</kbd> | 請問衞生間在哪裏 | **#1** | Full HK Traditional sentence in one pass |

#### 2. Exact-First vs. Cantonese-Accent Rescue

| Input | Target | Rank | Quiet Coach Hint |
| :--- | :--- | :--- | :--- |
| <kbd>dazi</kbd> | 打字 (`打擊` #3) | **#1** | Silent (exact wins) |
| <kbd>yiben</kbd> | 一本 (`日本` #2) | **#1** | Silent on `#1`; `#2` hints `ri ben` |
| <kbd>fanying</kbd> | 反應 (`歡迎` #3) | **#1** | Silent on `#1`; `#3` hints `huan ying` |
| <kbd>zongwen</kbd> | 中文 | **#1** | `標準拼音：zhong wen` |
| <kbd>laosi</kbd> | 老師 | **#1** | `標準拼音：lao shi` |
| <kbd>dianyin</kbd> | 電影 | **#1** | `標準拼音：dian ying` |
| <kbd>yongyi</kbd> | 容易 | **#1** | `標準拼音：rong yi` |
| <kbd>yuhe</kbd> | 如何 | **#1** | `標準拼音：ru he` |
| <kbd>zongwenlaosi</kbd> | 中文老師 | **#1** | `標準拼音：zhong wen lao shi` |
| <kbd>srf</kbd> / <kbd>hypy</kbd> / <kbd>ftzw</kbd> | 輸入法 / 漢語拼音 / 繁體中文 | **#1** | Subordinate onset abbreviations |

#### 3. Standard Reading Variants, Zero-Collision Rescues and Cantonese Escapes

| Class | Input | Target | Rank | Isolation Guarantee |
| :--- | :--- | :--- | :--- | :--- |
| Dual Readings | <kbd>juese</kbd> / <kbd>jiaose</kbd> | 角色 | **#1** / **#1** | Primary `B1` & secondary `B2` parity |
| Dual Readings | <kbd>woniu</kbd> / <kbd>guaniu</kbd> | 蝸牛 | **#1** / **#1** | Both standard readings rank `#1` |
| `ü` Mapping | <kbd>nvren</kbd> / <kbd>nuren</kbd> | 女人 | **#1** / **#1** | `v` silent; `nu` rescues with hint `nv ren` |
| `B3` Un-contracted | <kbd>duei</kbd> / <kbd>liou</kbd> / <kbd>luen</kbd> | 對 / 流 / 論 | **#1** / **#2** / **#1** | Continuous `hulue` → 忽略 **#1** |
| `B4` Empty Slots | <kbd>siao</kbd> / <kbd>do</kbd> / <kbd>jhong</kbd> | 小 / 多 / 中 | **#1** / **#1** / **#1** | Never overrides `shian` → 食安 **#1** |
| `B5` Motor Slips | <kbd>tign</kbd> / <kbd>zhogn</kbd> | 聽 / 中 | **#1** / **#1** | Dead-end transpositions only |
| `B6` Cantonese | <kbd>lip</kbd> / <kbd>sik</kbd> / <kbd>keoi</kbd> / <kbd>m</kbd> | 𨋢 / 食 / 佢 / 唔 | **#1** | Single-token only: `sikao` → 思考 **#1** |
| Multi-Syllable Priority | <kbd>shian</kbd> / <kbd>sikao</kbd> / <kbd>dimian</kbd> | 食安 / 思考 / 地面 | **#1** | Canonical multi-syllable words always win |

---

### Daily Keys and Modeless Helpers

All Pinyin entry stays strictly on standard lowercase `a–z` keys and permanent `1–9, 0` candidate-selection keys, with zero mode toggles to remember or relearn as speed increases. Every disambiguation helper (syllable boundaries, word-edge extraction, five-stroke filtering, and context-sensitive post-digit punctuation) lives on orthogonal non-colliding keys so touch-typing rhythm stays uninterrupted:

<div align="center">
<img src="assets/modeless-helpers-en.png" alt="Three-column visual guide to KeyPinyin modeless helpers: [ / ] word-edge extraction, Tab + hspnz five-stroke filtering with h/s/p/n/z stroke legend, and automatic half-width punctuation after digits" width="100%" />
</div>

| Key / Action | Behavior | UX Rationale |
| :--- | :--- | :--- |
| <kbd>1</kbd>–<kbd>9</kbd>, <kbd>0</kbd> | Select candidate | Unchanging muscle memory across skill levels |
| <kbd>v</kbd> for <kbd>ü</kbd> | `nv`, `lv`, `lve`, `nve` | Standard QWERTY habit; also rescues `nuren`, `luxing`, `lyu`, `nyu` |
| <kbd>'</kbd> or <kbd>Space</kbd> | Explicit syllable cut | <kbd>xi'an</kbd> / <kbd>xi an</kbd> → 西安, <kbd>fang'an</kbd> → 方案 |
| <kbd>[</kbd> / <kbd>]</kbd> | **Word-edge pick** (`以詞定字`) | Extract first or last char from a known phrase |
| <kbd>Tab</kbd> + `hspnz` | **5-stroke filter** (`一丨丿丶乛`) | Resolve dense homophones without memorizing codes (`shi` + `szh` → 是) |
| Digit + `.` `:` `,` | Smart half-width punctuation | `3.14`, `12:30`, `1,000` stay half-width; prose uses full-width `。` `：` `，` |

---

### Hong Kong Orthography and 1-to-Many Disambiguation

KeyPinyin maintains Hong Kong Traditional orthography across two coordinated layers instead of relying on post-hoc Simplified-to-Traditional conversion tables. At the character layer, monotone score caps place Hong Kong standard glyphs ahead of secondary variants without ever lifting low-ranked Simplified glyphs onto Page 1; at the phrase layer, native Traditional compound frequencies and word bigrams resolve 1-to-many lexical splits naturally during continuous typing:

<div align="center">
<img src="assets/hk-orthography-specimen-en.png" alt="Hong Kong Traditional orthography specimen plate and cap-only demotion log-score axis" width="100%" />
</div>

- **Hong Kong Traditional Standard Priority:** `裏 > 裡`, `衞 > 衛`, `着 > 著` (`zhe`, `zhuo`, `zhao`, while keeping `zhu` `著名`/`著作`/`顯著`), `污 > 汙`, `鈎 > 鉤`, `吃 > 喫`, `為 > 爲`, `偽 > 僞`, `眾 > 衆`, `床 > 牀`, `撐 > 撑`, and `群 > 羣` (`qun` `#1` vs `#3`).
- **Cap-Only Demotion:** Demoted forms are capped at `peak - 1.25` without ever inflating already-low `Tier 2` simplified forms (`ge` keeps `個` at `-2.0474` and `个` at `-10.0806`).
- **1-to-Many `kSimplifiedVariant` Guard:** `inherited_pinlu` only inherits `kHanyuPinlu` counts when a `(simplified_char, syllable)` pair belongs unambiguously to a single Traditional owner, eliminating cross-character distortion on `发→發/髮`, `干→乾/幹`, and `脏→髒/臟`.
- **Contextual Disambiguation Anchors:** `chufa`→出發 / `toufa`→頭髮, `zhihou`→之後 / `huanghou`→皇后, `mianbao`→麪包 / `biaomian`→表面, `ganjing`→乾淨 / `shugan`→樹幹 / `ganrao`→干擾, `shutai`→書檯 / `wutai`→舞台, `zhiyou`→只有, `zhunbei`→準備 / `zhunxu`→准許.

---

### Quick Install: KeyKeyWin, KeyKeyMac, and Other IMEs

#### 1. [KeyKeyWin (Windows 11)](https://github.com/keithligh/KeyKeyWin) and [KeyKeyMac (macOS)](https://github.com/keithligh/KeyKeyMac)

- **One-Click `.cin` Import (Available Today):**
  1. Download [`KeyPinyin.cin`](../KeyPinyin.cin) (UTF-8 LF, `< 1 MB`).
  2. In **KeyKeyWin**, open **Preferences → Generic → Import .cin...** (or the matching Generic table importer in **KeyKeyMac**) and select `KeyPinyin.cin`.
  3. **Quick Check (Path A Single-Syllable `.cin`):** Switch to KeyPinyin and type single syllables `hui`, `duei`, `lip`, or `sik` to verify `回`, `對`, `𨋢`, or `食` appears at `#1` (and `mian` shows `麪 #3` / `麵 #4`); KeyKeyWin enables live compose and dynamic frequency learning automatically via `%auto_compose true`. Continuous multi-syllable decoding (`zongwen → 中文 #1`, `chaomian → 炒麪 #1`) is provided by Path B continuous lattice engines below.
- **Native Stage-2 Viterbi Integration:** Cook `dist/keypinyin_*.tsv` directly into `KeyKeyLexicon.klm` for full dual-track sentence decoding, Quiet Coach hints, and 5-stroke homophone filtering.

#### 2. External IME Ecosystems and Path Capability Matrix

| Capability | Path A: `KeyPinyin.cin` Zero-Code Table | Path B: 5 TSVs Continuous Sentence Lattice |
| :--- | :--- | :--- |
| **Target Engines** | KeyKey `.cin` · OpenVanilla · macOS · Fcitx5 · IBus · LIME | KeyKey `.klm` · Rime · Custom Rust / C++ / Swift / TS engines |
| **HK Orthography & 4-Tier Order** | Full (`Tier 0 < 1 < 2 < 3` pre-sorted, 0 inversions) | Full (native TC unigrams, phrases & OpenFormosa bigrams) |
| **Accent & Empty-Slot Rescues** | Full single-entry lookup (`Class I` + `Class II Layer A`) | Full continuous dual-track beams (`Exact` + `Fuzzy`) |
| **Interactive Helpers** | Host-dependent (live compose & frequency learning) | Full Quiet Coach hints, `Tab + hspnz` stroke filter & `[ / ]` pick |

- **Path A (`.cin` Native Compilers):** OpenVanilla, macOS native generic tables, and Android LIME HD load [`KeyPinyin.cin`](../KeyPinyin.cin) directly; Linux users can compile natively using `gcin2tab` (gcin/hime), `libime_tabledict` (Fcitx5), or `ibus-table-createdb` (IBus).
- **Path B (Full Lattice Porting):** Rime deployments convert scores with `weight = max(1, round(10 ** (score + 7.5)))`, attach `speller/algebra` derivations, and isolate `B6` Cantonese escapes inside a whole-token translator; custom engines can follow [`keypinyin_ref.py`](../keypinyin_ref.py) and certify full parity against [`tests/conformance_vectors.tsv`](../tests/conformance_vectors.tsv).

See **[`docs/PORTING_GUIDE.md`](PORTING_GUIDE.md)** for full schema details, the `librime` sequential-`derive` caveat, and OpenVanilla v1 `.cin` compliance, plus [Part III](#part-iii-normative-technical-specification) below for normative rules.

<div align="center">
<a href="#keypinyin-啟拼-v101-complete-reference-monograph"><img src="assets/star-banner-en.png" alt="KeyPinyin is forever free and clean-room open source: jump to top and click Star at the top-right to bookmark and support releases" width="100%" /></a>
</div>

---

### Open Architecture and 4-Tier Ranking

<div align="center">
<img src="assets/architecture-overview-en.png" alt="KeyPinyin clean-room offline compiler pipeline and 4-tier non-interleaved architecture" width="100%" />
</div>

#### Three-Stage Clean-Room Pipeline and Dual-Track Delivery

The diagram above illustrates KeyPinyin's offline build pipeline from raw open corpora to cross-platform IME deliverables. The entire standard is governed by a single zero-dependency compiler ([`build_keypinyin.py`](../build_keypinyin.py)) and executable reference decoder ([`keypinyin_ref.py`](../keypinyin_ref.py)), separated into three decoupled stages:

1. **Stage 01: Permissive Corpus Ingestion and Hong Kong Orthographic Hygiene.** The compiler reads 8 SHA-256-pinned upstream datasets strictly within a `MIT + Unicode-3.0 + CC0-1.0` whitelist firewall: `Unicode 18.0.0 Unihan` supplies canonical Mandarin readings (`kMandarin`, `kTGHZ2013`, `kXHC1983`), variant links, and injective 1-to-1 `kHanyuPinlu` reading counts; `McBopomofo` (`MIT`) supplies native Traditional character/phrase frequencies and Big5 coverage; `YuetYam` (`CC0`) supplies Hong Kong vocabulary and five-stroke sequences; and `OpenFormosa` (`CC0`) supplies Traditional word-bigram transitions. At ingest, all Private Use Area (`PUA`) codepoints are rejected, Hong Kong Traditional glyph caps and `0.05` co-standard parity pairs (`麪/麵`, `啟/啓`, `綫/線`) are enforced, and 100% of attested upstream dictionary characters and monophonic phrases are retained while restricting unsolicited predictive filtering strictly to `聯想字` (`keypinyin_bigrams.tsv`) and onset abbreviations (`首字母拼音`).
2. **Stage 02: Two-Class Phonological Routing and Dual-Track Viterbi Decoding.** All `1,577` syllable routes are partitioned formally into two disjoint classes. `Class I` holds `845` zero-collision rescue routes strictly outside the 413 canonical Mandarin syllables (`B3`: 61 un-contracted finals and `ü/v/yu` forms; `B4`: 227 empty phonological slots and Wade-Giles/Tongyong spellings; `B5`: 123 dead-end adjacent transposition slips; and `B6`: 434 Cantonese escapes restricted to `single_token_only`). `Class II` holds colliding canonical keys (`B1`: 413 canonical syllables; `B2`: secondary standard *Guoyu* variant readings and unmarked `nu/lu→ü`; and `Layer A`: `181` initial + `136` coda single-hop Hong Kong accent mergers with zero two-step chaining). During continuous sentence decoding, `keypinyin_ref.py` pairs conservation-law boundary scoring (`+0.35` per extra syllable, `-0.35` inter-word boundary cost) with separate 12-path `Exact` (`Tier 0`) and `Fuzzy` (`Tier 1+`, continuous penalty `-1.75`, chain floor `-3.60`) Viterbi beams so exact sentences are never crowded out by combinatorial fuzzy paths.
3. **Stage 03: Dual-Track Portable Output (`.cin` + 5 TSV Datasets).** To guarantee long-term independence from any single IME host, the compiler emits two byte-deterministic deliverables from the same source of truth: a `< 1 MB` OpenVanilla v1 single-file table [`KeyPinyin.cin`](../KeyPinyin.cin) (`1,258` keys, `112,719` pairs) for zero-code table import, alongside five normalized UTF-8 tables (`dist/keypinyin_syllables.tsv`, `characters`, `phrases`, `bigrams`, `strokes`) for full continuous sentence engines across Windows, macOS, Linux, and mobile platforms.

#### Strict Four-Tier Non-Interleaved Ranking (`Tier 0 < Tier 1 < Tier 2 < Tier 3`)

Mixing fuzzy accent neighbors, Simplified-only glyphs, or archival readings into a single flat frequency sort pushes unpredictable noise onto Page 1 of Traditional Chinese candidate lists. KeyPinyin enforces a **strict four-tier non-interleaved total order** across every one of the `1,258` keys in [`KeyPinyin.cin`](../KeyPinyin.cin) and all `67,161` character rows in [`dist/keypinyin_characters.tsv`](../dist/keypinyin_characters.tsv), locked to **0 tier inversions** on every build by `test_05` in [`tests/test_keypinyin.py`](../tests/test_keypinyin.py):

| Tier | Scope & Included Buckets | Ranking & Decoding Rule | User-Facing Guarantee |
| :--- | :--- | :--- | :--- |
| **`Tier 0`** | Canonical syllables (`B1` `413` keys, `B2` variant readings & `nu/lu→ü`) plus `Class I` zero-collision rescues (`B3`/`B4`/`B5`/`B6`, `845` routes) | Native `B1` Traditional frequency (with HK glyph priority) ranks first, followed by `B2`; `Class I` keys occupy dedicated disjoint buckets carrying Quiet Coach `rescue_hint` metadata | Page 1 stays 100% native Traditional and zero-noise rescues (`0.00%` canonical entropy cost) |
| **`Tier 1`** | `Class II Layer A` single-hop Hong Kong accent rescues (`181` initial + `136` coda routes) | Strictly follows all `Tier 0` candidates per `.cin` key (`-0.18 / -0.24` sort penalty) and runs in the isolated `Fuzzy` Viterbi beam (`-1.75` continuous penalty) | Everyday exact typing leads (`> 1.75` Bayesian crossover); accent slips still recover rapidly with subtle standard Pinyin hints |
| **`Tier 2`** | Simplified-only glyphs (`国`, `学`, `体`, `个`, `发`, `启`) and rare CJK Ext-A (`U+3400..U+4DBF`) / Plane-2+ (`≥ U+20000`) characters | Quarantined strictly behind `Tier 0` and `Tier 1` under cap-only demotion and excluded from Traditional phrase output | Everyday candidate pages remain 100% free of Simplified pollution while preserving complete single-char lookup |
| **`Tier 3`** | Unattested classical and residual `Unihan` readings (`kHanyuPinyin`-only tail) | Placed strictly at the tail of each key bucket | Preserves full Unicode scholarly completeness without cluttering modern prose |

This tiering draws a clean orthographic boundary between living Hong Kong Traditional script and Simplified-only forms: everyday Hong Kong HKSCS characters (`COMMON_HK_HKSCS_CHARS`, including `𨋢`, `邨`, `埗`, `啲`, `嘢`, `喺`, and attested Hong Kong HKSCS dictionary glyphs) alongside valid shared Traditional characters (`后`, `面`, `干`, `台`, `只`, `里`, `回`, `着`) remain natively in **`Tier 0`**. Only Simplified-only glyphs (verified via `Unihan` `kTraditionalVariant` cross-checked against Big5/HKSCS) and rare extension or archival readings are isolated into `Tier 2` and `Tier 3`, keeping daily candidate pages clean without deleting a single attested character from the dictionary.

---

### Verified Artifacts and SHA-256 Checksums

Run `python build_keypinyin.py` to compile deterministically from 8 SHA-256-pinned upstream sources, and `python build_keypinyin.py --verify` to confirm byte-exact reproducibility:

| Artifact | Scale | Size | SHA-256 |
| :--- | :--- | ---: | :--- |
| [`KeyPinyin.cin`](../KeyPinyin.cin) | `1,258` keys · `44,964` chars · `112,719` pairs | `964,811` bytes | `772148696560e7d73015c3d26f93e34dde362fbc3cb4c7b33e41264c4dfbedb4` |
| [`dist/keypinyin_syllables.tsv`](../dist/keypinyin_syllables.tsv) | `1,577` routes (`Tier 0`: `1,260` / `Tier 1`: `317`) | `58,786` bytes | `061adfecbedf989500dcb43ec07123f15b38d31f7cdcb5507d546f6c2bfe2a40` |
| [`dist/keypinyin_characters.tsv`](../dist/keypinyin_characters.tsv) | `67,161` rows | `2,745,449` bytes | `d5bda948af1e7371fa4f007c6f4100d36594729e760fdb7a29920b1d2b9fd7ed` |
| [`dist/keypinyin_phrases.tsv`](../dist/keypinyin_phrases.tsv) | `154,644` rows | `7,117,652` bytes | `51bb30eba8d926d5b4110f67262c82c507319623a4ddac0e3ef6f16edd796872` |
| [`dist/keypinyin_bigrams.tsv`](../dist/keypinyin_bigrams.tsv) | `434` rows | `22,966` bytes | `d85a5860ea667589d78d23306af81a4629fe4ec35cfd1a5e689d9becc7e5d8b7` |
| [`dist/keypinyin_strokes.tsv`](../dist/keypinyin_strokes.tsv) | `74,512` rows | `1,473,965` bytes | `081c7ace953da037e1ed1113b1d94ee08cca87c65f3893af6c4ab189fc76cc7d` |

- **Syllable Routing Breakdown (`1,577` total):**
  - `B1` canonical Mandarin syllables: `413`
  - `B2` colliding unmarked `ü` (`nu→nv`, `lu→lv`): `2`
  - `B3` zero-collision un-contracted finals & `ü/v/yu` variants: `61`
  - `B4` empty slots & Wade-Giles / Tongyong: `227`
  - `B5` dead-end motor transposition slips: `123`
  - `B6` Cantonese single-token escapes: `434`
  - `LayerA_Init` accent initial mergers & one-way *jian-yin*: `181`
  - `LayerA_Coda` nasal coda mergers & `-u-` drop: `136`
- **Strict Permissive Whitelist (`MIT`, `Unicode-3.0`, `CC0-1.0` only):**
  - Full notices and excluded-source ledger live in [`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md). Zero GPL/LGPL/MPL, zero CC-BY-SA, zero ODbL, zero CC-BY-NC, zero CC-BY-4.0, zero BSD-3-Clause.
- **Local Build, Determinism and Conformance Commands (Zero-dependency Python 3.8+):**

```bash
python build_keypinyin.py
python build_keypinyin.py --verify
python -m unittest discover -s tests -v
python keypinyin_ref.py --dist-dir dist --check-vectors tests/conformance_vectors.tsv
python keypinyin_ref.py "womenyiqixuezhongwen" "xiaoxueshengxuehanyupinyin" "fan ti zhong wen"
```

---

## Part II: Formal Research Methodology and Mathematical Foundations

*(Full formal derivation corresponding to [`docs/RESEARCH_METHODOLOGY.md`](RESEARCH_METHODOLOGY.md).)*

### II.1 Epistemological Premise and Falsifiable Engineering Methodology

**`KeyPinyin` (`啟拼`) is not a "gut-feeling invention" or an ad-hoc table of intuition-driven shortcuts.** Every syllable bucket, numerical penalty, beam-pruning structure, orthographic guard, user-interaction rule, and lexicographic boundary in this standard is derived from peer-reviewed scholarship across five scientific disciplines:

1. **Human-Computer Interaction & Cognitive-Motor Skill Acquisition** (mode-error elimination, memory-instance automaticity, transcription-typing motor ergonomics)
2. **Structural Phonology & L1-Cantonese to L2-Mandarin Interlanguage Phonology** (complementary distribution, Speech Learning Model equivalence classification, empirical Hong Kong Cantonese sound changes)
3. **Statistical Natural Language Processing & Information Theory** (noisy-channel Pinyin-to-character decoding, joint typo-conversion word lattices, partition-length conservation, dual-track beam search)
4. **Cognitive Load & Second Language Acquisition Theory** (expertise reversal, redundancy elimination, contingent corrective noticing)
5. **Descriptive Lexicography & Unicode Orthographic Engineering** (one-to-many Simplified-to-Traditional conversion asymmetry, injective frequency inheritance, descriptive completeness vs. unsolicited predictive surface hygiene)

#### Four-Stage Formal Research-to-Implementation Pipeline

No rule enters [`build_keypinyin.py`](../build_keypinyin.py) or [`keypinyin_ref.py`](../keypinyin_ref.py) unless it passes all four methodological stages:

| Stage | Methodological Question | Formal Output in `KeyPinyin` |
| :--- | :--- | :--- |
| **1. Theoretical Derivation** | What empirical cognitive, phonological, or statistical mechanism causes the observed failure in existing Traditional Chinese Pinyin IMEs? | Explicit citation of the governing scientific principle (Sections II.2 to II.8 below). |
| **2. Mathematical Invariant & Noise Floor** | What formal constraint guarantees the fix solves the target failure **without** degrading canonical accuracy or causing silent corruption? | Closed-form algebraic bounds (`Class I ∩ C_413 = ∅`, conservation-law score `α(N + 1 - 2K)`, injective `kHanyuPinlu` cardinality `= 1`, monotone cap-only demotion `min(w, peak - Δ)`). |
| **3. Deterministic Corpus Synthesis** | Can the complete lexicon be compiled offline from content-addressed, permissively licensed primary datasets with zero manual binary drift? | 8 SHA-256-pinned upstream sources (`MIT + Unicode-3.0 + CC0-1.0`) compiled deterministically into 6 UTF-8 LF artifacts (`python build_keypinyin.py --verify`). |
| **4. Falsifiable Verification** | What executable counterexample would disprove our claim if the invariant broke? | `214` executable conformance vectors ([`tests/conformance_vectors.tsv`](../tests/conformance_vectors.tsv)) and `16` automated verification suites ([`tests/test_keypinyin.py`](../tests/test_keypinyin.py)) locking zero tier inversions, zero canonical collisions, and zero unsolicited leaks. |

---

### II.2 Domain I: Cognitive-Motor Ergonomics and Modeless Interaction Theory

#### Scientific Foundation
- **Singular Locus of Attention & Mode Errors (Raskin, 2000):** Jef Raskin's *The Humane Interface* formalizes a **mode** as any hidden system state in which the same physical action produces a different semantic outcome. Because human conscious processing maintains a singular locus of attention anchored on the user's message rather than interface state, habituated motor actions inevitably trigger **mode errors** whenever key semantics vary by mode.
- **Modeless Text Entry (Tesler, 2012):** Larry Tesler's foundational work on modeless text editing established that eliminating preemptive modes removes whole classes of cognitive interruption without reducing expressive power.
- **Instance Theory of Automaticity (Logan, 1988):** Gordon D. Logan's *Instance Theory of Automatization* (*Psychological Review*, 95(4), 492–527) demonstrates that fast, effortless performance emerges from retrieving accumulated stimulus-to-response memory traces ("instances"), and **critically depends on mapping consistency**. When an IME ships a "Beginner Mode" where digits `1–4` filter Mandarin tones and an "Advanced Mode" where digits `1–9, 0` select candidates, previously encoded motor instances become invalid upon transition, actively blocking power-law automatization.
- **Four-Component Transcription Typing Model (Salthouse, 1986):** Timothy A. Salthouse (*Psychological Bulletin*, 99(3), 303–319) demonstrated that skilled typing pipelines four overlapping stages (input, parsing, translation, execution), and that speed differences stem primarily from consistent cognitive-to-motor translation and look-ahead chunking rather than raw finger speed.

#### Formal Realization in `KeyPinyin`
1. **Strict Modelessness (`%selkey 1234567890`):** Digits `1–9, 0` maintain invariant candidate-selection semantics for first-time learners and 100-WPM writers alike. Zero Beginner/Pro toggles exist in the specification.
2. **Context-Deterministic Punctuation (`resolve_post_digit_punct`):** Rather than requiring a stateful English/Chinese punctuation mode switch, `.`, `:`, and `,` resolve deterministically from the immediately preceding character (`[0-9]` yields half-width `3.14`, `12:30`, `1,000`; prose yields full-width `。`, `：`, `，`).
3. **Orthogonal Non-Colliding Homophone Narrowing:** Both `以詞定字` (`[` and `]`, `extract_phrase_edge_char`) and optional 5-stroke homophone filtering (`Tab` + `hspnz` / `wsadz` / `12345`, `filter_candidates_by_stroke`) occupy keys completely disjoint from `[a-z0-9]`, preserving alphabetic and numeric muscle memory.

---

### II.3 Domain II: Structural Phonology, Complementary Distribution and Zero-Entropy Channel Partitioning

#### Scientific Foundation
- **Complementary Distribution in Mandarin Phonology (Chao, 1934, 1968):** Yuen Ren Chao (*Bulletin of the Institute of History and Philology*, 4(4), 363–397; *A Grammar of Spoken Chinese*, 1968) documented the structural complementary distribution of Mandarin syllable onsets and rimes: the alveolo-palatal series `[tɕ, tɕʰ, ɕ]` (`j, q, x`) occurs exclusively before high-front `[i, y]` finals, whereas dental sibilants `[ts, tsʰ, s]` (`z, c, s`) and retroflexes `[tʂ, tʂʰ, ʂ]` (`zh, ch, sh`) never occur before palatalized `[i, y]` finals. Likewise, the 1958 *Hanyu Pinyin Fang'an* orthographic contractions (`-iou -> -iu`, `-uei -> -ui`, `-uen -> -un`) leave the un-contracted sequences phonotactically empty in canonical ASCII Pinyin.
- **Noisy-Channel Pinyin Conversion (Shannon, 1948; Chen & Lee, 2000):** Under Shannon's noisy-channel model adapted to Chinese Pinyin by Zheng Chen and Kai-Fu Lee (*ACL 2000*, pp. 241–247), optimal conversion maximizes posterior probability:

```math
\hat{W} = \arg\max_{W} P(W) \cdot P(S \mid W)
```

  where $P(W)$ is the Chinese language model and $P(S \mid W)$ is the input channel model capturing spelling variants and typing errors.
- **Damerau Single-Error Transposition Typology (Damerau, 1964; Salthouse, 1986):** Fred J. Damerau (*Communications of the ACM*, 7(3), 171–176) established that adjacent-character transpositions constitute one of four core single-error classes responsible for over 80% of human typing errors, and Salthouse (1986) traced them to parallel motor execution during typing translation.

#### Two-Class Orthogonality Property (Zero-Entropy Rescue Theorem)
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

### II.4 Domain III: L1-Cantonese to L2-Mandarin Interlanguage Phonology

#### Scientific Foundation
- **Speech Learning Model (Flege, 1995):** James Emil Flege's Speech Learning Model (*SLM*) predicts that L2 sounds acoustically and articulatorily similar to an existing L1 category undergo **equivalence classification**, causing systematic bidirectional or directional substitution until new phonetic categories stabilize.
- **Hong Kong Cantonese Phonological Inventory & Ongoing Mergers (Bauer & Benedict, 1997; Zee, 1999; To, McLeod, & Cheung, 2015):**
  - Robert S. Bauer and Paul K. Benedict (*Modern Cantonese Phonology*, 1997) and Eric Zee (*Handbook of the IPA*, 1999, pp. 58–60) document that Cantonese lacks the Mandarin retroflex series `[tʂ, tʂʰ, ʂ, ʐ]`, while retaining checked stop codas `/-p, -t, -k/`, labial nasal coda `/-m/`, long `/aa/`, rounded front vowels `/œ, ɵ/`, and labiovelars `/kʷ, kʷʰ/`.
  - Carol K. S. To, Sharynne McLeod, and Pamela S. P. Cheung (*Clinical Linguistics & Phonetics*, 2015, 29(5), 333–353) provide diachronic and synchronic empirical evidence of widespread community mergers in Hong Kong Cantonese, including syllable-initial `/n-/ -> [l-]`, labiovelar/labiodental alternations, and alveolar-velar nasal coda mergers (`/-n/ <-> /-ŋ/`).
- **Perceptual Assimilation of Mandarin Sibilants by Cantonese Speakers (Yang & Chen, 2026):** Jing Yang and Yufeng Chen (*Frontiers in Psychology*, 2026) empirically confirm persistent cross-linguistic assimilation between Mandarin dental/alveolar and retroflex sibilants among native Cantonese speakers.

#### Formal Phonological Scope and Noise-Floor Restrictions
Rather than shipping an unprincipled global fuzzy table that floods candidate lists with noise, `KeyPinyin` constrains `Class II Layer A` (`Tier 1`, `317` routes) strictly to empirically documented L1-Cantonese to L2-Mandarin equivalence classes:

1. **Attested 1-Hop Initial Mergers (`LayerA_Init`, `181` routes):** `zh <-> z`, `ch <-> c`, `sh <-> s` (missing retroflex series), `n <-> l` (HK Cantonese onset merger), `f <-> hu` (labiodental/labiovelar transfer on `fa/fan/fang/fei/fen/fu`), `r <-> y` (`[ʐ] <-> [j]` approximant transfer), and one-way Cantonese *jian-yin* palatalization (`zi -> ji`, `ci -> qi`, `si -> xi`).
2. **Explicit Exclusion of Non-Phonological Cross-Links:** Unattested retroflex-palatal cross-links (`ji <-> zhi`, `qi <-> chi`, `xi <-> shi`) are explicitly excluded and locked by regression assertion in `test_12`.
3. **Primary-Only 1-Hop Coda Mergers (`LayerA_Coda`, `136` routes):** `in <-> ing`, `en <-> eng`, `an <-> ang`, and Cantonese medial `-u-` drop (`-uan <- -an`, e.g., `gan -> guan`, `han -> huan`, `san -> suan`), with **strict prohibition of 2-hop initial+coda chaining** to prevent $O(k^2)$ combinatorial candidate explosion.
4. **`B6` Single-Token Lattice Isolation (`dag_scope == single_token_only`):** Checked/non-Mandarin Cantonese escape keys (`434` routes, e.g., `lip -> 𨋢`, `sik -> 食/識`, `keoi -> 佢`, `cat -> 柒/𨳍`) are permitted **only** when spanning the entire buffer with zero apostrophes or spaces (`start == 0 and end == total_len`), preventing Cantonese syllables from fragmenting continuous Mandarin phrases (`sikao -> si + kao 思考`, never `sik + ao`).

---

### II.5 Domain IV: Joint Word-Lattice Decoding, Partition-Length Conservation and Dual-Track Beam Search

#### Scientific Foundation
- **Viterbi Maximum-A-Posteriori Decoding & Stochastic Word Lattices (Viterbi, 1967; Sproat et al., 1996):** Andrew J. Viterbi (*IEEE Trans. Info. Theory*, 13(2), 260–269) established optimal dynamic-programming sequence decoding; Richard Sproat, Chilin Shih, William Gale, and Nancy Chang (*Computational Linguistics*, 1996, 22(3), 377–404) established weighted finite-state word-lattice segmentation for unspaced Chinese.
- **Joint Error-Tolerant Pinyin Graph Decoding (Zheng, Li, & Sun, 2011; Jia & Zhao, 2014):** Yabin Zheng, Chen Li, and Maosong Sun (*CHIME*, *IJCAI 2011*, pp. 2551–2555) and Zhongye Jia and Hai Zhao (*ACL 2014*, pp. 1512–1523, `P14-1142`) proved that joint graph decoding over exact and error-tolerant Pinyin edges prevents cascading error propagation compared with decoupled pipeline correction, provided typo edge penalties and beam search are rigorously calibrated against language-model log-probabilities.

#### Partition-Shape Conservation Theorem (Eliminating `2+2` vs. `3+1` Segmentation Bias)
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

#### Dual-Track Beam Partitioning and Calibrated Continuous Penalties
In single-beam error-tolerant decoding, a high-branching sentence containing multiple `Layer A` syllables can generate dozens of fuzzy paths that crowd out the sole exact `Tier 0` trajectory before reaching the final syllable. `KeyPinyin` resolves this mathematically via:
1. **Dual-Track Beam Pruning (`BEAM_WIDTH = 12` per track):** Every lattice position maintains two separate pruned beams (`exact` where `max_tier == 0`, and `fuzzy` where `max_tier > 0`), mathematically guaranteeing that fuzzy paths can **never** evict an exact canonical sentence from the search frontier.
2. **Symmetric Continuous `Layer A` Calibration (`-1.75`):** While single-character `.cin` sorting keeps `Layer A` in `Tier 1` (`-0.18` / `-0.24`), continuous sentence decoding applies `CONTINUOUS_LAYER_A_INIT_PENALTY = CONTINUOUS_LAYER_A_CODA_PENALTY = -1.75` with `MAX_CHAIN_PENALTY = -3.60`. Under the noisy-channel posterior, a single-hop fuzzy candidate can outrank an exact `Tier 0` phrase only when its prior log10 probability advantage exceeds $\Delta_{\log_{10}} > 1.75$ (approximately `56.2x` frequency ratio). This calibrated margin keeps everyday exact canonical words at `#1` (`dazi -> 打字 #1` over `打擊`, `yiben -> 一本 #1` over `日本`, `fanying -> 反應 #1` over `歡迎`, `qinai -> 親愛 #1` over `起來`, `mingzhu -> 名著 #1 / 明珠 #2` over `民主`, `yuanjian -> 元件 #1` over `軟件`, `huiji -> 滙集 #1` over `飛機`, `fanan -> 犯案 #1` over `方案`) while still rescuing learner misspellings over rare or non-lexical neighbors (`zongwen -> 中文 #1`, `laosi -> 老師 #1`, `yongyi -> 容易 #1`, `yuhe -> 如何 #1`, `zongwenlaosi -> 中文老師 #1`, `rengongzineng -> 人工智能 #1`).

---

### II.6 Domain V: Cognitive Load Theory, Expertise Reversal and Contingent Corrective Recasts ("Quiet Coach")

#### Scientific Foundation
- **Cognitive Load Theory & the Expertise Reversal Effect (Sweller, 1988; Kalyuga, Ayres, Chandler, & Sweller, 2003):** John Sweller (*Cognitive Science*, 12(2), 257–285) and Kalyuga et al. (*Educational Psychologist*, 38(1), 23–31) proved that instructional scaffolding helpful to novices becomes **extraneous cognitive load** that actively degrades fluent performance once schemas are automated (the *expertise reversal* and *redundancy* effects). Always-on Pinyin banners or phonetic rubies slow down proficient writers and clutter visual search.
- **The Noticing Hypothesis (Schmidt, 1990):** Richard W. Schmidt (*Applied Linguistics*, 11(2), 129–158) established that incidental second-language form acquisition during meaningful communication requires brief conscious **noticing** of the discrepancy between produced form and target form.

#### Formal Realization in `KeyPinyin`
`format_quiet_coach_hint` implements a **zero-redundancy contingent recast rule**:
- When `bucket == "B1"` (canonical input): `rescue_hint == ""` (**100% silent**, zero visual clutter, zero expertise-reversal penalty).
- When any non-canonical rescue fires (`B2..B6` or `Layer A`): the candidate carries a concise non-blocking recast (`標準拼音：<canonical_pinyin>`, e.g., `laosi -> 老師 [標準拼音：lao shi]`, `lip -> 𨋢 [標準拼音：li]`), triggering form noticing in context without interrupting text composition.

---

### II.7 Domain VI: Asymmetric S2T Divergence, Injective Frequency Inheritance and Cap-Only Variant Demotion

#### Scientific Foundation
- **One-to-Many Chinese-to-Chinese Conversion Pitfalls (Halpern & Kerman, 1999):** Jack Halpern and Jouni Kerman (*MT Summit VII* / *14th International Unicode Conference*, 1999) proved that Simplified-to-Traditional (`S2T`) conversion is structurally one-to-many across orthographic and lexical levels (`发 -> 發/髮`, `干 -> 乾/幹/干`, `后 -> 後/后`, `里 -> 裏/裡/里`, `面 -> 麪/麵/面`). Naive frequency projection from Simplified corpora corrupts conditional Traditional reading priors $P(\text{reading} \mid \text{char})$.
- **Unicode Han Database & Regional Encoding Standards (`UAX #38` Unicode 18.0.0; `HKSCS-2016`):** Official character-variant graphs (`kTraditionalVariant`, `kSimplifiedVariant`, `kHanyuPinlu`, `kMandarin`, `kCantonese`) combined with native Traditional corpora (`McBopomofo` MIT, `YuetYam` CC0-1.0, `OpenFormosa` CC0-1.0) enable native Traditional frequency modeling with zero `S2T` corruption.

#### Two Formal Lexicon-Hygiene Invariants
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

### II.8 Domain VII: Descriptive Lexicography vs. High-Entropy Predictive Surface Governance

#### Scientific Foundation
- **Descriptive Lexicography Principle (Trench, 1857; Landau, 2001):** Since Richard Chenevix Trench's foundational philological address (*On Some Deficiencies in Our English Dictionaries*, 1857) established that a lexicographer is *"an historian of [the language], not a critic"*, modern scientific lexicography (codified in Sidney I. Landau, *Dictionaries: The Art and Craft of Lexicography*, 2nd ed., Cambridge University Press, 2001) maintains that a language reference must record the attested lexicon completely rather than expunging centuries-old vernacular, anatomical, or taboo words. In Cantonese lexicography and Unicode encoding, historical Hong Kong vernacular characters such as `𨳍` (`U+28CCD`), `𨳒` (`U+28CD2`), `𨳊` (`U+28CCA`), `𨶙` (`U+28D99`), `屌`, `撚`, `鳩`, `柒`, `閪`, `屄`, `膥`, and `肏` are attested dictionary headwords documented in Unicode `Unihan`, `HKSCS`, and Bauer & Benedict (1997).
- **Information-Theoretic Asymmetry Between Intentional Retrieval and Unsolicited Prediction:**
  - **Explicit Full-Spelling Lookup (`KeyPinyin.cin`, `characters.tsv`, `phrases.tsv`):** Typing full syllables or an explicit Cantonese code (`cat`, `qi`, `diao`, `diu`, `gau`, `zheng yin nian`, `cun dai`) exhibits low posterior entropy and clear user intent. Censoring entries here tampers with the language and breaks expressive completeness.
  - **Unsolicited Predictive Surfaces (`聯想字` & `首字母拼音`):** Post-commit next-word prediction (`聯想字`, zero user keystrokes for the next word) and 2-to-4-letter initial-only abbreviations (`首字母拼音`, branching factor $\sim 20^k$ across homophonic initials) are high-entropy, under-specified predictive surfaces where accidental collisions can inject unrequested vulgar suggestions into ordinary prose.

#### Formal Separation Rule (`is_unsolicited_excluded`)
`KeyPinyin` codifies this distinction via a single SSOT predicate [`is_unsolicited_excluded`](../keypinyin_ref.py):
1. **Full-Spelling Tables (100% Uncensored):** Every attested Unicode/HKSCS character (including all `COMMON_HK_HKSCS_CHARS` retained via `select_b6_candidates`) and monophonic dictionary compound remains fully retrievable in `KeyPinyin.cin`, `dist/keypinyin_characters.tsv`, and `dist/keypinyin_phrases.tsv`.
2. **Unsolicited-Only Suppression (`聯想字` & `首字母拼音`):** `is_unsolicited_excluded` is applied **exclusively** to `dist/keypinyin_bigrams.tsv` + `KeyPinyinEngine.suggest_associated_words` (`聯想字`) and `KeyPinyinEngine.phrases_by_initials` (`首字母拼音`), with precision compound whitelisting (`UNSOLICITED_SAFE_COMPOUNDS`) so legitimate zoological/classical (`斑鳩`, `鳩佔`) and financial-numeral (`柒拾`, `柒佰`) compounds are never over-filtered (locked by `test_13`).

---

### II.9 Mechanism-to-Research Traceability Matrix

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

## Part III: Normative Technical Specification

*(Full normative specification corresponding to [`docs/SPECIFICATION.md`](SPECIFICATION.md).)*

### III.1 Brand Identity and Scope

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

### III.2 Modeless Evidence-Based Design Principles

Every normative rule in `KeyPinyin` is derived from peer-reviewed HCI, cognitive psychology, phonological, and computational-linguistics research (proven formally in [Part II](#part-ii-formal-research-methodology-and-mathematical-foundations)):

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

### III.3 Canonical Mandarin Phonology (413 Syllables)

`KeyPinyin` defines **`CANONICAL_413`** as the exact closed set of **413** toneless ASCII Mandarin syllables:
- **409** plain ASCII syllables (`a` through `zuo`, covering *Xiandai Hanyu Cidian* and standard `McBopomofo` syllables including `chua`, `dei`, `den`, `dia`, `eng`, `fiao`, `kei`, `lo`, `nou`, `nun`, `sei`, `tei`, `yo`, `zhei`, `shei`, while excluding non-vocalic `m`, `n`, `ng`, `hm`, `hng`).
- **4** standard QWERTY ASCII representations of `ü` after `l`/`n`: **`lv`, `lve`, `nv`, `nve`** (representing phonological `lü`, `lüe`, `nü`, `nüe`). Because `v` is the universal QWERTY key for `ü`, typing `nv` or `lv` is canonical `B1` (`penalty = 0.00`, `rescue_hint = ""`).

---

### III.4 Two-Class Syllable Routing Taxonomy

#### Class I: Zero-Collision Keys (`∉ CANONICAL_413`, `Tier 0`, `0.00%` Canonical Noise)

Every `Class I` input key is programmatically verified disjoint from `CANONICAL_413`.

| Bucket | Penalty | `dag_scope` | Coverage & Examples |
| :--- | :---: | :---: | :--- |
| **`B3`** | `0.00` | `continuous` | Un-contracted 1958 finals (`12` `-uei→-ui`, `7` `-iou→-iu`, `14` `-uen→-un`), `6` zero-initial forms (`iou/uei/uen/iang/uang/ueng`), `v`/`ue`/passport `yu` forms (`lue→lve`, `nue→nve`, `lyu→lv`, `nyu→nv`, `lyue→lve`, `nyue→nve`, `jv/qv/xv/yv` family) |
| **`B4`** | `-0.10` | `continuous` | Empty palatal/sibilant slots (`{z,c,s,zh,ch,sh}+{ia..yun}→{j,q,x}`; `{j,q,x}+{a..ong}→{zh,ch,sh}`), `13` empty medial-`-u-` drop `-o` slots (`{d,t,n,g,k,h,z,c,s,zh,ch,sh,r}o→-uo`), Tongyong (`jh*`, `-ih`, `-ung`) and non-colliding Wade-Giles (`ts*`, `tz*`, `hs*`, `-ien`, `yen`) |
| **`B5`** | `-0.15` | `continuous` | Dead-end transposition motor slips strictly outside `CANONICAL_413 ∪ B3 ∪ B4`: `-ign→-ing`, `-agn→-ang`, `-ogn→-ong`, `-egn→-eng`, `-ain→-ian`, `-aio→-iao`, `-aun→-uan`, `{j,q,x,y}iuan→-uan` |
| **`B6`** | `-0.20` | **`single_token_only`** | Non-Mandarin Cantonese escape hatches (`-p/-t/-k/-m`, `-aa*`, `-oe*`, `-eoi/-eon/-eot`, `gw*/kw*`, `ng*`, `m/mh`, plus non-colliding Yale aliases `yat/yut/kwok/kwan/yau/heung...`), e.g. `lip→𨋢`, `sik→食/識`, `keoi→佢`, `jat/yat→一/日`, `gwaan→關`, `m/mh/ng→唔` |

**Mandatory `B6` Isolation Contract (`dag_scope == single_token_only`):**
Any conformant continuous decoder **MUST** suppress all `B6` routes unless the route spans the **entire** input buffer with zero apostrophes (`start == 0 and end == len(input) and "'" not in raw_input`). This guarantees that:
- Typing standalone `sik` rescues `食` / `識` (with `rescue_hint = "shi"`).
- Typing continuous `sikao` NEVER splits as `sik + ao` and ALWAYS decodes `si + kao -> 思考`.

#### Class II: Colliding Canonical Keys (`∈ CANONICAL_413`)

| Bucket | `.cin` Tier | Viterbi Penalty | `dag_scope` | Coverage & Examples |
| :--- | :---: | :---: | :---: | :--- |
| **`B1`** | `Tier 0` (subtier 0) | `0.00` | `continuous` | Primary standard *Putonghua* & shared Traditional readings + HK colloquial characters under Mandarin readings (`啲 di`, `嘢 ye`, `喺 xi`, `唔 wu`, `冇 mao`, `𨋢 li`, `嘅 ge`, `嗰 ge/ke`, `邨 cun`, `埗 bu`). `rescue_hint = ""`. |
| **`B2`** | `Tier 0` (subtier 1) | `-0.25` (chars), `-0.20` (`nu→nv`), `-0.30` (`lu→lv`) | `continuous` | Secondary standard *Guoyu* variant readings (`xiao` 酵, `jiao` 角, `yi` 液, `han` 和, `pu` 曝/暴, `xi` 攜, `gua` 蝸, `zou` 驟, `zhan` 暫, `tun` 褪) and unmarked `nu→nv`, `lu→lv`. Sits strictly behind native `B1` in single-char `.cin` buckets while enabling natural phrase decoding (`nuren→女人`, `luxing→旅行`, `jiaose→角色`, `guaniu→蝸牛`). |
| **`LayerA_Init`** | `Tier 1` | `-0.18` (`.cin`) / **`-1.75`** (continuous DAG) | `continuous` | 1-hop colliding initial mergers (`181` routes): `zh↔z`, `ch↔c`, `sh↔s`, `n↔l`, `f↔hu`, `r↔y`, and one-way Cantonese *jian-yin* (`zi→ji`, `ci→qi`, `si→xi`). Non-phonological retroflex/palatal cross-links (`ji↔zhi`, `qi↔chi`, `xi↔shi`) are excluded. |
| **`LayerA_Coda`** | `Tier 1` | `-0.24` (`.cin`) / **`-1.75`** (continuous DAG) | `continuous` | Primary-only 1-hop coda mergers (`136` routes): `in↔ing`, `en↔eng`, `an↔ang` and Cantonese medial drop `-uan←-an` (`gan→guan`, `han→huan`, `san→suan`, etc.). **Zero chaining** with initial mergers. |
| **Rare / Archival** | `Tier 2` / `Tier 3` | N/A | N/A | CJK Ext-A (`U+3400..U+4DBF`), Plane-2+ (`≥ U+20000`) outside `COMMON_HK_HKSCS_CHARS`, and Simplified-only forms (`kTraditionalVariant` outside Big5/HKSCS) strictly isolated behind `Tier 0` and `Tier 1`. |

---

### III.5 Hong Kong Traditional Orthography and Hygiene Rules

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

### III.6 Portable Artifact Formats (UTF-8 Without BOM, LF Line Endings)

All 6 compiled artifacts are byte-for-byte deterministic (`python build_keypinyin.py --verify`):

1. **`KeyPinyin.cin`**: Universal OpenVanilla `.cin` v1 table (`%keyname` strictly `a..z`, `%selkey 1234567890`, `< 250,000` pairs, strict `Tier 0 < Tier 1 < Tier 2 < Tier 3` ordering, `0` duplicates, `0` PUA).
2. **`dist/keypinyin_syllables.tsv`**: Columns: `input_key`, `canonical_syllable`, `bucket`, `tier`, `penalty`, `dag_scope`, `rescue_hint`.
3. **`dist/keypinyin_characters.tsv`**: Columns: `syllable`, `char`, `score`, `bucket`, `tier`, `source`, `rescue_hint`.
4. **`dist/keypinyin_phrases.tsv`**: Columns: `pinyin_key`, `phrase`, `score`, `variant`, `source`.
5. **`dist/keypinyin_bigrams.tsv`**: Columns: `prev_pinyin`, `prev_word`, `curr_pinyin`, `curr_word`, `log10_prob`, `source`.
6. **`dist/keypinyin_strokes.tsv`**: Columns: `char`, `strokes` (canonical `hspnz`: `h=一`, `s=丨`, `p=丿`, `n=丶`, `z=乛`).

---

### III.7 Continuous Decoding and Conformance Verification

A conformant `KeyPinyin` continuous engine MUST:
1. Respect explicit `'` apostrophe **and whitespace** (`" "`, `"\t"`) syllable cuts (`xi'an` / `xi an -> 西安`, `fan ti zhong wen -> 繁體中文`, `fang'an -> 方案`; never cross an explicit boundary with a single syllable edge).
2. Use conservation-law segment boundary scoring (`SEGMENT_TRANSITION_PENALTY = -0.35`, `PHRASE_COHESION_BONUS_PER_EXTRA_SYL = +0.35`, yielding partition-shape-invariant structural weight `α(N + 1 - 2K)` for `α = 0.35`, eliminating `2+2` vs. `3+1` length bias; `MAX_CHAIN_PENALTY = -3.60`) and dual-track exact/fuzzy beam pruning (`BEAM_WIDTH = 12` per track) with continuous `LayerA_Init = LayerA_Coda = -1.75` (grounded in Viterbi, 1967; Sproat et al., 1996; Chen & Lee, 2000; Zheng et al., 2011; Jia & Zhao, 2014; full proof in [Section II.5](#ii5-domain-iv-joint-word-lattice-decoding-partition-length-conservation-and-dual-track-beam-search)).
3. Enforce `B6` `single_token_only` scope (`sik -> 食/識`; `sikao -> 思考`).
4. Keep onset-abbreviation lookup (`srf -> 輸入法`, `hypy -> 漢語拼音`, `ftzw -> 繁體中文`) strictly subordinate to full-syllable paths, and enforce the unsolicited-surface guard (`is_unsolicited_excluded`) exclusively on `首字母拼音` (onset abbreviations) and `聯想字` (associated next-word suggestions) without censoring full-spelling dictionary lookup.
5. Preserve invariant `1–9, 0` selection keys, `[`/`]` phrase edge extraction, optional `Tab` `hspnz` stroke filtering, post-digit half-width punctuation, and Quiet Coach silence on canonical `B1` inputs.
6. Pass 100% of [`tests/conformance_vectors.tsv`](../tests/conformance_vectors.tsv) (`python keypinyin_ref.py --check-vectors tests/conformance_vectors.tsv`).

---

## Part IV: Concluding Synthesis, Academic Citation and Verified Bibliography

### IV.1 Unified Cross-Disciplinary Synthesis and Research Contribution

Chinese phonetic input engineering has historically treated learner error tolerance, high-speed touch-typing automaticity, cross-dialectal phonetic transfer, Traditional Chinese orthographic precision, and lexicographic completeness as competing zero-sum trade-offs: tolerating accent variation tends to pollute exact candidate lists or force users across hidden Beginner/Pro modes, while repurposing large Simplified corpora invites one-to-many conversion errors and opaque dictionary censorship.

Taken together, Domains I through VII establish that these recurring pathologies are not unavoidable usability compromises, but symptoms of uncoupled heuristics. By binding invariant modeless interaction (Raskin, 2000; Logan, 1988), zero-entropy complementary-distribution rescues absorbing `845` routes at `0.00%` canonical entropy cost (Chao, 1934, 1968; Shannon, 1948), empirically attested single-hop L1-Cantonese interlanguage transfers (Flege, 1995; Bauer & Benedict, 1997; To, C. K. S. et al., 2015), partition-shape-conserving dual-track Viterbi decoding (Viterbi, 1967; Chen & Lee, 2000; Jia & Zhao, 2014), contingent *Quiet Coach* recasts (Kalyuga et al., 2003; Schmidt, 1990), injective native Traditional corpus synthesis (Halpern & Kerman, 1999), and descriptive lexicographic completeness (Trench, 1857; Landau, 2001) under one deterministic compiler and strict four-tier ordering invariant (`Tier 0 < Tier 1 < Tier 2 < Tier 3`), **KeyPinyin (`啟拼`)** delivers a verifiable, engine-agnostic baseline that scales seamlessly from a user's first Pinyin keystroke to fluent high-speed Traditional Chinese composition.

### IV.2 Methodological Scope Boundaries and Open Empirical Horizons

Every falsifiable open-science standard must state its scope boundaries explicitly. First, `KeyPinyin v1.0.1` intentionally relies on a deterministic offline Unigram + OpenFormosa Bigram lattice and auditable phonological rules rather than cloud telemetry, opaque user profiling, or non-reproducible neural weights: while large contextual neural decoders can exploit long-range discourse context beyond bigram span, they sacrifice 100% local privacy, sub-millisecond cold-start latency, transparent error attribution, and byte-exact cross-engine reproducibility. Second, `Layer A` intentionally caps accent tolerance at single-hop empirically attested L1-Cantonese transfers without two-step initial+coda chaining; typists exhibiting simultaneous multi-feature departures rely on explicit syllable cuts or downstream host-level dynamic user-frequency adaptation (such as SQLite WAL learning). Third, while all 8 SHA-256-pinned permissive upstream corpora, algebraic invariants, `214` conformance vectors, and `16` automated test suites are mechanically locked today under a strict `MIT + Unicode-3.0 + CC0-1.0` license firewall, longitudinal human-subject benchmarks (measuring keystroke-per-character efficiency, error-recovery latency, and incidental Pinyin acquisition under *Quiet Coach* across Traditional Chinese typists and learners worldwide) remain open empirical directions that this reproducible reference baseline is designed to support directly.

### IV.3 How to Cite (APA, Chinese Academic and BibTeX)

If you reference **KeyPinyin (`啟拼`)**, its compiled lexicons, its normative specification, or this complete research monograph in academic publications, corpus benchmarks, educational studies, or downstream IME documentation, please cite:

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

### IV.4 Verified Academic Bibliography and Standards

#### Human-Computer Interaction, Skill Automaticity and Cognitive Load
- **Damerau, F. J. (1964).** A technique for computer detection and correction of spelling errors. *Communications of the ACM*, 7(3), 171–176.
- **Kalyuga, S., Ayres, P., Chandler, P., & Sweller, J. (2003).** The expertise reversal effect. *Educational Psychologist*, 38(1), 23–31.
- **Logan, G. D. (1988).** Toward an instance theory of automatization. *Psychological Review*, 95(4), 492–527.
- **Raskin, J. (2000).** *The Humane Interface: New Directions for Designing Interactive Systems*. Boston, MA: Addison-Wesley.
- **Salthouse, T. A. (1986).** Perceptual, cognitive, and motoric aspects of transcription typing. *Psychological Bulletin*, 99(3), 303–319.
- **Schmidt, R. W. (1990).** The role of consciousness in second language learning. *Applied Linguistics*, 11(2), 129–158.
- **Sweller, J. (1988).** Cognitive load during problem solving: Effects on learning. *Cognitive Science*, 12(2), 257–285.
- **Tesler, L. (2012).** A personal history of modeless text editing and cut/copy-paste. *interactions*, 19(4), 70–75.

#### Computational Linguistics, Noisy-Channel Pinyin IMEs and Lattice Decoding
- **Chen, Z., & Lee, K.-F. (2000).** A new statistical approach to Chinese Pinyin input. *Proceedings of the 38th Annual Meeting of the Association for Computational Linguistics (ACL 2000)*, Hong Kong, 241–247.
- **Halpern, J., & Kerman, J. (1999).** The pitfalls and complexities of Chinese to Chinese conversion. *Proceedings of Machine Translation Summit VII*, 458–466 / *14th International Unicode Conference*.
- **Jia, Z., & Zhao, H. (2014).** A joint graph model for Pinyin-to-Chinese conversion with typo correction. *Proceedings of the 52nd Annual Meeting of the Association for Computational Linguistics (ACL 2014, Vol. 1: Long Papers)*, 1512–1523 (`P14-1142`).
- **Shannon, C. E. (1948).** A mathematical theory of communication. *Bell System Technical Journal*, 27(3), 379–423.
- **Sproat, R., Shih, C., Gale, W., & Chang, N. (1996).** A stochastic finite-state word-segmentation algorithm for Chinese. *Computational Linguistics*, 22(3), 377–404.
- **Viterbi, A. J. (1967).** Error bounds for convolutional codes and an asymptotically optimum decoding algorithm. *IEEE Transactions on Information Theory*, 13(2), 260–269.
- **Zheng, Y., Li, C., & Sun, M. (2011).** CHIME: An efficient error-tolerant Chinese Pinyin input method. *Proceedings of the Twenty-Second International Joint Conference on Artificial Intelligence (IJCAI 2011)*, 2551–2555.

#### Mandarin and Cantonese Phonology, Interlanguage Transfer and Descriptive Lexicography
- **Bauer, R. S., & Benedict, P. K. (1997).** *Modern Cantonese Phonology* (*Trends in Linguistics: Studies and Monographs*, Vol. 102). Berlin & New York: Mouton de Gruyter.
- **Chao, Y. R. [趙元任] (1934).** The non-uniqueness of phonemic solutions of phonetic systems. *Bulletin of the Institute of History and Philology, Academia Sinica*, 4(4), 363–397.
- **Chao, Y. R. [趙元任] (1968).** *A Grammar of Spoken Chinese*. Berkeley, CA: University of California Press.
- **Flege, J. E. (1995).** Second language speech learning: Theory, findings, and problems. In W. Strange (Ed.), *Speech Perception and Linguistic Experience: Issues in Cross-Language Research* (pp. 233–277). Timonium, MD: York Press.
- **Landau, S. I. (2001).** *Dictionaries: The Art and Craft of Lexicography* (2nd ed.). Cambridge: Cambridge University Press.
- **To, C. K. S., McLeod, S., & Cheung, P. S. P. (2015).** Phonetic variations and sound changes in Hong Kong Cantonese: Diachronic review, synchronic study and implications for speech sound assessment. *Clinical Linguistics & Phonetics*, 29(5), 333–353 (`doi:10.3109/02699206.2014.1003329`).
- **Trench, R. C. (1857).** *On Some Deficiencies in Our English Dictionaries* (*Transactions of the Philological Society*). London: John W. Parker & Son.
- **Yang, J., & Chen, Y. (2026).** Beyond orthography: A refined perceptual assimilation task paradigm for measuring cross-linguistic phonetic similarity. *Frontiers in Psychology*, 17:1859283 (`doi:10.3389/fpsyg.2026.1859283`).
- **Zee, E. (1999).** Chinese (Hong Kong Cantonese). In *Handbook of the International Phonetic Association: A Guide to the Use of the International Phonetic Alphabet* (pp. 58–60). Cambridge: Cambridge University Press.

#### Orthographic, Phonetic and Character Encoding Standards
- *Hanyu Pinyin Fang'an* (`漢語拼音方案`, 1958) & National Standard `GB/T 16159-2012` (*Basic Rules of the Hanyu Pinyin Orthography*).
- *Table of General Standard Chinese Characters* (`通用規範漢字表`, 2013).
- Unicode Consortium, *Unicode Standard Annex #38: Unicode Han Database (`Unihan`)*, Version 18.0.0 (`kMandarin`, `kTGHZ2013`, `kXHC1983`, `kHanyuPinyin`, `kHanyuPinlu`, `kCantonese`, `kTraditionalVariant`, `kSimplifiedVariant`).
- Hong Kong *Supplementary Character Set* (`HKSCS-2016`).
- *Revised Mandarin Chinese Dictionary* (`重編國語辭典修訂本`) & *Pronunciation Table of Polyphonic Characters* (`國語一字多音審訂表`) (secondary `B2` variant reading reference).

### IV.5 Author and Ecosystem

**KeyPinyin (`啟拼`)** created by **King Wah (Keith) Li · 李勁華** (**Keith Li**), follow me on [LinkedIn](https://www.linkedin.com/in/keithlihk/) or [keithli.com](https://keithli.com) (`Copyright (c) 2026 Keith Li`, MIT License).

Sister projects: **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** (Windows 11) · **[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)** (macOS) · **[NewYale](https://github.com/keithligh/NewYale)** (multi-habit Hong Kong Cantonese input table).
