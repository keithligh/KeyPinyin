<div align="center">

<img src="docs/assets/logo.png" alt="KeyPinyin (啟拼) Logo" width="108" height="108" />

# KeyPinyin (`啟拼`) `v1.0.1`

**Open, Modeless Traditional Chinese Hanyu Pinyin Standard with Full Hong Kong Character Support**

*Install and type Traditional Chinese anywhere · Full Hong Kong character & orthography support · Zero mode switching · Strict permissive firewall, forever free*

[![Release v1.0.1](docs/assets/badge-watch-en.svg)](https://github.com/keithligh/KeyPinyin/releases)
[![Orthography](docs/assets/badge-orthography-en.svg)](#hong-kong-orthography-and-1-to-many-disambiguation)
[![Lexicon](docs/assets/badge-coverage-en.svg)](#verified-artifacts-and-sha-256-checksums)
[![Clean-Room License](docs/assets/badge-firewall-en.svg)](THIRD_PARTY_NOTICES.md)
[![繁體中文](docs/assets/badge-lang-zh.svg)](README.md)

Created by **Keith Li**, follow me on [LinkedIn](https://www.linkedin.com/in/keithlihk/) or [keithli.com](https://keithli.com) · Sister projects: [KeyKeyWin (Windows 11)](https://github.com/keithligh/KeyKeyWin) · [KeyKeyMac (macOS)](https://github.com/keithligh/KeyKeyMac) · [NewYale (Hong Kong Cantonese)](https://github.com/keithligh/NewYale)

[Quick Install](#quick-install-keykeywin-keykeymac-and-other-imes) · [Methodology](#research-methodology-and-academic-foundations) · [Benchmarks](#verified-initial-rank-benchmarks) · [Daily Keys & Orthography](#daily-keys-and-modeless-helpers) · [Architecture](#open-architecture-and-4-tier-ranking) · [Checksums](#verified-artifacts-and-sha-256-checksums) · [Conclusion & Cite](#conclusion-and-research-contribution)

<br />
<img src="docs/assets/hero-showcase-en.png" alt="KeyPinyin live Traditional Chinese Pinyin showcase: zong wen resolves to 中文 (Std Pinyin: zhong wen), alongside HK orthography, ü-free rescue, and modeless full-sentence flow" width="100%" />

</div>

---

**KeyPinyin (`啟拼`)** is an independent, clean-room open-source Hanyu Pinyin standard and deterministic compiler built for Traditional Chinese Pinyin typists worldwide, with full Hong Kong Traditional orthography and HKSCS character support. It solves three long-standing pain points: **Windows hides Traditional Pinyin inside Bopomofo settings**, **Simplified-first corpora cause S2T conversion errors**, and **learners and Cantonese speakers hit silent walls on retroflexes, nasal codas, and `ü`**.

This repository ships the normative specification, deterministic compiler, zero-dependency reference decoder, 6 byte-exact artifacts, and porting guide so any IME ([KeyKeyWin](https://github.com/keithligh/KeyKeyWin), [KeyKeyMac](https://github.com/keithligh/KeyKeyMac), Rime, Fcitx5, IBus, macOS, or custom engines) can adopt it **forever free, with zero GPL/LGPL/MPL, zero CC-BY-SA, zero ODbL, and zero CC-BY-NC**.

**Open Standard:** KeyPinyin is an independent community open-source standard, forever free for any input method ecosystem to adopt ([GitHub Repository](https://github.com/keithligh/KeyPinyin)).

| Adoption Path | Best For | Quick Entry |
| :--- | :--- | :--- |
| **Path A: Zero-Code `.cin` Table** | Everyday typists (KeyKeyWin · KeyKeyMac · OpenVanilla · macOS · Fcitx5 · IBus) | Download **[`KeyPinyin.cin`](KeyPinyin.cin)** (`< 1 MB`) · See [1-Click Import Steps](#quick-install-keykeywin-keykeymac-and-other-imes) |
| **Path B: Continuous Lattice Datasets** | IME engine builders (KeyKey `.klm` · Rime · Custom Viterbi engines) | Grab **[5 Normalized TSVs & Checksums](#verified-artifacts-and-sha-256-checksums)** · Read **[`PORTING_GUIDE.md`](docs/PORTING_GUIDE.md)** |

---

## Design Principles: Modeless Ergonomics

A great input method stays out of your way instead of burying everyday typing behind visual gimmicks or mode switches. Every key binding, syllable tier, lattice penalty, and lexicographic rule in **KeyPinyin (`啟拼`)** is engineered from published findings in human-computer interaction, Chinese phonology, statistical language modeling, and descriptive lexicography, compiled deterministically from 8 SHA-256-pinned corpora, and locked by `214` conformance vectors and `16` automated test suites (see **[`docs/RESEARCH_METHODOLOGY.md`](docs/RESEARCH_METHODOLOGY.md)** for full mathematical derivations).

---

## Research Methodology and Academic Foundations

### Unchanging Muscle Memory Without Hidden Modes

Many learner-oriented Pinyin IMEs divide typing into a "Beginner Mode" that repurposes digits `1–4` for tone filtering and an "Advanced Mode" that reassigns `1–9, 0` back to candidate selection, while stateful punctuation switches routinely turn decimals and times into `3。14` or `12：30`.

Human-computer interaction research on single locus of attention shows that because a writer's conscious focus belongs to the text being composed rather than hidden system state, mode errors become inevitable whenever one key changes meaning across modes (Raskin, 2000; Tesler, 2012). Cognitive psychology's instance theory of automatization and transcription-typing studies further show that touch-typing speed comes from accumulating consistent key-to-action memory traces; changing what `1–4` do halfway through learning invalidates that muscle memory (Logan, 1988; Salthouse, 1986). KeyPinyin eliminates Beginner/Pro switches altogether: digits <kbd>1</kbd>–<kbd>9</kbd>, <kbd>0</kbd> select candidates from Day 1 to 100 WPM. When homophones are dense and you are unsure of the tone, non-colliding keys narrow the list cleanly: press <kbd>[</kbd> or <kbd>]</kbd> on a familiar compound to commit its first or last character (`sikao` 思考 + `[` → `思`), or tap <kbd>Tab</kbd> plus `hspnz` five-stroke keys (`shi` + `szh` → `是`). Following ASCII digits `0–9`, `.`, `:`, and `,` remain half-width automatically (`3.14`, `12:30`, `1,000`) while prose uses full-width Chinese punctuation.

### Zero-Noise Rescues in Mandarin's Empty Phonological Slots

Standard Mandarin uses only 413 toneless ASCII syllables, leaving wide regions of the alphabet completely unoccupied. As Yuen Ren Chao (趙元任, 1934, 1968) documented in Mandarin structural phonology, palatal initials (`j, q, x`) and dental/retroflex sibilants (`z, c, s, zh, ch, sh`) stand in strict complementary distribution, while the 1958 Pinyin contractions (`-iu, -ui, -un`) leave `-iou, -uei, -uen` vacant; likewise, common fast-typing letter swaps (`-ign, -agn, -ogn`; Damerau, 1964) and Cantonese checked-tone syllables (`lip, sik, keoi`) never collide with any valid Mandarin syllable.

Under noisy-channel Pinyin decoding (Shannon, 1948; Chen & Lee, ACL 2000), placing rescues strictly outside those 413 canonical syllables adds **0.00% candidate noise** to accurate typing. KeyPinyin's compiler places **845 strictly disjoint rescue routes** directly in `Tier 0` (`B3` un-contracted finals and `ü/v/yu` variants like `duei`, `liou`, `lyu`, `jv`; `B4` empty slots and Wade-Giles/Tongyong spellings like `siao`, `do`, `jhong`; `B5` adjacent transpositions like `tign`, `zhogn`; and `B6` Cantonese single-token escapes like `lip` 𨋢 and `sik` 食) and verifies zero overlap with `CANONICAL_413` on every build.

<div align="center">
<img src="docs/assets/phonological-slots-en.png" alt="Latin syllable space partition diagram showing 845 disjoint Class I zero-collision rescues (B3, B4, B5, B6) outside the 413 canonical Mandarin syllables in Tier 0 versus 317 colliding Layer A single-hop accent routes isolated in Tier 1" width="100%" />
</div>

### Hong Kong Accent Tolerance & Length-Neutral Dual-Track Decoding

The harder challenge arises when an accent slip collides with another legal Mandarin syllable, such as typing `zongwen` for 中文, `laosi` for 老師, or `dianyin` for 電影. Enabling blanket fuzzy Pinyin lets higher-frequency fuzzy neighbors override exact typing (`dazi` turns into 打擊 instead of 打字) and lets Cantonese `sik` (食) shred continuous Mandarin `sikao` (思考).

Instead of guessing, KeyPinyin constrains colliding fuzzy routes (`Layer A`, `Tier 1`) strictly to the single-step transfers documented in Cantonese speakers acquiring Mandarin (Flege, 1995; Bauer & Benedict, 1997; Zee, 1999; To, C. K. S., McLeod, & Cheung, 2015; Yang & Chen, 2026): retroflex/dental `zh↔z`, `ch↔c`, `sh↔s`, `n↔l`, `f↔hu`, `r↔y`, one-way *jian-yin* `zi→ji` / `ci→qi` / `si→xi`, alveolar/velar nasal codas `-n↔-ng`, and medial `-u-` drop (`gan→guan`, totaling `181` initial + `136` coda routes). Unattested cross-links (`ji↔zhi`) and two-step initial+coda chaining are forbidden, and Cantonese `B6` escapes are restricted to standalone single tokens (`sik` → 食/識, whereas `sikao` always decodes as 思考).

For continuous sentences (Viterbi, 1967; Sproat et al., 1996; Zheng, Li, & Sun, IJCAI 2011; Jia & Zhao, ACL 2014), penalizing single-character words causes bogus `2+2` splits (`小學 + 升學`) to outscore valid `3+1` splits (`小學生 + 學`), while a single shared beam lets combinatorial fuzzy paths crowd out exact multi-word sentences. KeyPinyin pairs a `+0.35` per-extra-syllable cohesion bonus with a `-0.35` inter-word boundary cost so structural weight depends only on word count $K$, putting `3+1` and `2+2` on equal footing for real lexical frequencies and OpenFormosa bigrams to decide. Separate 12-path `exact` and `fuzzy` beams with a `-1.75` continuous fuzzy penalty (Bayesian noisy-channel crossover $\Delta_{\log_{10}} > 1.75$, approximately `56.2x` prior ratio) keep everyday exact words and sentences `#1` (`dazi → 打字 #1`, `yiben → 一本 #1`, `qinai → 親愛 #1`, `womenyiqixuezhongwen → 我們一起學中文 #1`).

<div align="center">
<img src="docs/assets/dual-track-lattice-en.png" alt="Word-count conservation scoring and dual-track Viterbi beam diagram showing equal +0.35 structural weight for 3+1 and 2+2 splits on xiaoxueshengxue, and isolated 12-path Exact vs Fuzzy beams keeping dazi silent on 打字 #1 while rescuing zongwen to 中文 #1 with Quiet Coach" width="100%" />
</div>

### Quiet Coach: Invisible When You Are Right, Helpful When Rescued

Plastering phonetic hints beside every candidate slows down fluent writers with visual noise, a well-documented cognitive load phenomenon known as the *expertise reversal effect* (Sweller, 1988; Kalyuga et al., 2003). Conversely, second-language acquisition research shows learners internalize standard spellings most effectively when they briefly notice the discrepancy between their input and the target form at the moment of writing (Schmidt, 1990). Quiet Coach stays completely silent on canonical `B1` Pinyin, surfacing a subtle inline `標準拼音：zhong wen` (or `標準拼音：li` on `lip → 𨋢`) only when a rescue or accent rule stepped in.

### Native Traditional Corpora & Uncensored Dictionary Integrity

Because Simplified-to-Traditional conversion is structurally one-to-many (`发 → 發/髮`, `干 → 乾/幹/干`, `后 → 後/后`; Halpern & Kerman, 1999), converting a Simplified Pinyin dictionary produces persistent S2T typos (`頭發`, `皇後`, `幹淨`) and distorts polyphone frequencies. KeyPinyin compiles directly from native Traditional corpora (`McBopomofo`, Hong Kong `YuetYam`, `OpenFormosa` bigrams, and `Unicode 18.0.0 Unihan` / `HKSCS-2016`), inheriting `Unihan` syllable counts only when Traditional ownership is strictly one-to-one. Hong Kong standard preferences (`裏 > 裡`, `衞 > 衛`, `着 > 著` on `zhe/zhuo/zhao` while preserving `著` on `zhu`) use a monotone score cap so low-ranked `Tier 2` Simplified glyphs (`ge → 个`) are never pulled upward, while co-standard pairs (`麪/麵`, `啟/啓`, `綫/線`, `恒/恆`, `滙/匯`, `峯/峰`) stay aligned within `0.05` across both single characters and phrases.

Finally, following modern descriptive lexicography (Trench, 1857; Landau, 2001), an input method records the living language rather than censoring it. Every attested dictionary character and monophonic compound (including historical Hong Kong HKSCS glyphs such as `𨳍`, `𨳒`, `𨳊`, and `𨶙`) remains 100% typeable via explicit spelling; vulgarities are filtered exclusively from unsolicited predictive surfaces, namely post-commit **associated next-word suggestions (`聯想字`)** and high-collision **onset-initial abbreviations (`首字母拼音`)**, while whitelisting legitimate compounds such as `斑鳩` and `柒拾`.

For formal proofs, parameter derivations, and the full mechanism traceability matrix, see **[`docs/RESEARCH_METHODOLOGY.md`](docs/RESEARCH_METHODOLOGY.md)**.

---

## Verified Initial-Rank Benchmarks

Every rank below is generated live by `keypinyin_ref.py` against `dist/` and locked by `tests/test_keypinyin.py`:

### 1. Hong Kong Daily, Classroom & Full-Sentence Decoding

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

### 2. Exact-First vs. Cantonese-Accent Rescue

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

### 3. Standard Reading Variants, Zero-Collision Rescues & Cantonese Escapes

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

## Daily Keys and Modeless Helpers

All Pinyin entry stays strictly on standard lowercase `a–z` keys and permanent `1–9, 0` candidate-selection keys, with zero mode toggles to remember or relearn as speed increases. Every disambiguation helper (syllable boundaries, word-edge extraction, five-stroke filtering, and context-sensitive post-digit punctuation) lives on orthogonal non-colliding keys so touch-typing rhythm stays uninterrupted:

<div align="center">
<img src="docs/assets/modeless-helpers-en.png" alt="Three-column visual guide to KeyPinyin modeless helpers: [ / ] word-edge extraction, Tab + hspnz five-stroke filtering with h/s/p/n/z stroke legend, and automatic half-width punctuation after digits" width="100%" />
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

## Hong Kong Orthography and 1-to-Many Disambiguation

KeyPinyin maintains Hong Kong Traditional orthography across two coordinated layers instead of relying on post-hoc Simplified-to-Traditional conversion tables. At the character layer, monotone score caps place Hong Kong standard glyphs ahead of secondary variants without ever lifting low-ranked Simplified glyphs onto Page 1; at the phrase layer, native Traditional compound frequencies and word bigrams resolve 1-to-many lexical splits naturally during continuous typing:

<div align="center">
<img src="docs/assets/hk-orthography-specimen-en.png" alt="Hong Kong Traditional orthography specimen plate and cap-only demotion log-score axis comparing 裏>裡, 衞>衛, reading-conditioned 着/著, co-standard 炒麪/炒麵, native 頭髮/出發 splits, and ge key Tier 2 Simplified quarantine" width="100%" />
</div>

- **Hong Kong Traditional Standard Priority:** `裏 > 裡`, `衞 > 衛`, `着 > 著` (`zhe`, `zhuo`, `zhao`, while keeping `zhu` `著名`/`著作`/`顯著`), `污 > 汙`, `鈎 > 鉤`, `吃 > 喫`, `為 > 爲`, `偽 > 僞`, `眾 > 衆`, `床 > 牀`, `撐 > 撑`, and `群 > 羣` (`qun` `#1` vs `#3`).
- **Cap-Only Demotion:** Demoted forms are capped at `peak - 1.25` without ever inflating already-low `Tier 2` simplified forms (`ge` keeps `個` at `-2.0474` and `个` at `-10.0806`).
- **1-to-Many `kSimplifiedVariant` Guard:** `inherited_pinlu` only inherits `kHanyuPinlu` counts when a `(simplified_char, syllable)` pair belongs unambiguously to a single Traditional owner, eliminating cross-character distortion on `发→發/髮`, `干→乾/幹`, and `脏→髒/臟`.
- **Contextual Disambiguation Anchors:** `chufa`→出發 / `toufa`→頭髮, `zhihou`→之後 / `huanghou`→皇后, `mianbao`→麪包 / `biaomian`→表面, `ganjing`→乾淨 / `shugan`→樹幹 / `ganrao`→干擾, `shutai`→書檯 / `wutai`→舞台, `zhiyou`→只有, `zhunbei`→準備 / `zhunxu`→准許.

---

## Quick Install: KeyKeyWin, KeyKeyMac, and Other IMEs

### 1. [KeyKeyWin (Windows 11)](https://github.com/keithligh/KeyKeyWin) & [KeyKeyMac (macOS)](https://github.com/keithligh/KeyKeyMac)

- **One-Click `.cin` Import (Available Today):**
  1. Download [`KeyPinyin.cin`](KeyPinyin.cin) (UTF-8 LF, `< 1 MB`).
  2. In **KeyKeyWin**, open **Preferences → Generic → Import .cin...** (or the matching Generic table importer in **KeyKeyMac**) and select `KeyPinyin.cin`.
  3. **Quick Check (Path A Single-Syllable `.cin`):** Switch to KeyPinyin and type single syllables `hui`, `duei`, `lip`, or `sik` to verify `回`, `對`, `𨋢`, or `食` appears at `#1` (and `mian` shows `麪 #3` / `麵 #4`); KeyKeyWin enables live compose and dynamic frequency learning automatically via `%auto_compose true`. Continuous multi-syllable decoding (`zongwen → 中文 #1`, `chaomian → 炒麪 #1`) is provided by Path B continuous lattice engines below.
- **Native Stage-2 Viterbi Integration:** Cook `dist/keypinyin_*.tsv` directly into `KeyKeyLexicon.klm` for full dual-track sentence decoding, Quiet Coach hints, and 5-stroke homophone filtering.

### 2. External IME Ecosystems & Path Capability Matrix

| Capability | Path A: `KeyPinyin.cin` Zero-Code Table | Path B: 5 TSVs Continuous Sentence Lattice |
| :--- | :--- | :--- |
| **Target Engines** | KeyKey `.cin` · OpenVanilla · macOS · Fcitx5 · IBus · LIME | KeyKey `.klm` · Rime · Custom Rust / C++ / Swift / TS engines |
| **HK Orthography & 4-Tier Order** | Full (`Tier 0 < 1 < 2 < 3` pre-sorted, 0 inversions) | Full (native TC unigrams, phrases & OpenFormosa bigrams) |
| **Accent & Empty-Slot Rescues** | Full single-entry lookup (`Class I` + `Class II Layer A`) | Full continuous dual-track beams (`Exact` + `Fuzzy`) |
| **Interactive Helpers** | Host-dependent (live compose & frequency learning) | Full Quiet Coach hints, `Tab + hspnz` stroke filter & `[ / ]` pick |

- **Path A (`.cin` Native Compilers):** OpenVanilla, macOS native generic tables, and Android LIME HD load [`KeyPinyin.cin`](KeyPinyin.cin) directly; Linux users can compile natively using `gcin2tab` (gcin/hime), `libime_tabledict` (Fcitx5), or `ibus-table-createdb` (IBus).
- **Path B (Full Lattice Porting):** Rime deployments convert scores with `weight = max(1, round(10 ** (score + 7.5)))`, attach `speller/algebra` derivations, and isolate `B6` Cantonese escapes inside a whole-token translator; custom engines can follow [`keypinyin_ref.py`](keypinyin_ref.py) and certify full parity against `tests/conformance_vectors.tsv`.

See **[`docs/PORTING_GUIDE.md`](docs/PORTING_GUIDE.md)** for full schema details, the `librime` sequential-`derive` caveat, and OpenVanilla v1 `.cin` compliance, **[`docs/SPECIFICATION.md`](docs/SPECIFICATION.md)** for normative rules, or **[`docs/COMPLETE_REFERENCE.md`](docs/COMPLETE_REFERENCE.md)** for the single-file complete edition combining `README.en.md`, `RESEARCH_METHODOLOGY.md`, and `SPECIFICATION.md`.

<div align="center">
<a href="#keypinyin-啟拼-v101"><img src="docs/assets/star-banner-en.png" alt="KeyPinyin is forever free and clean-room open source: jump to top and click Star at the top-right to bookmark and support releases" width="100%" /></a>
</div>

---

## Open Architecture and 4-Tier Ranking

<div align="center">
<img src="docs/assets/architecture-overview-en.png" alt="KeyPinyin clean-room offline compiler pipeline and 4-tier non-interleaved architecture from 8 pinned permissive corpora through build_keypinyin.py to dual-track KeyPinyin.cin and 5 TSV datasets" width="100%" />
</div>

### Three-Stage Clean-Room Pipeline and Dual-Track Delivery

The diagram above illustrates KeyPinyin's offline build pipeline from raw open corpora to cross-platform IME deliverables. The entire standard is governed by a single zero-dependency compiler ([`build_keypinyin.py`](build_keypinyin.py)) and executable reference decoder ([`keypinyin_ref.py`](keypinyin_ref.py)), separated into three decoupled stages:

1. **Stage 01: Permissive Corpus Ingestion and Hong Kong Orthographic Hygiene.** The compiler reads 8 SHA-256-pinned upstream datasets strictly within a `MIT + Unicode-3.0 + CC0-1.0` whitelist firewall: `Unicode 18.0.0 Unihan` supplies canonical Mandarin readings (`kMandarin`, `kTGHZ2013`, `kXHC1983`), variant links, and injective 1-to-1 `kHanyuPinlu` reading counts; `McBopomofo` (`MIT`) supplies native Traditional character/phrase frequencies and Big5 coverage; `YuetYam` (`CC0`) supplies Hong Kong vocabulary and five-stroke sequences; and `OpenFormosa` (`CC0`) supplies Traditional word-bigram transitions. At ingest, all Private Use Area (`PUA`) codepoints are rejected, Hong Kong Traditional glyph caps and `0.05` co-standard parity pairs (`麪/麵`, `啟/啓`, `綫/線`) are enforced, and 100% of attested upstream dictionary characters and monophonic phrases are retained while restricting unsolicited predictive filtering strictly to `聯想字` (`keypinyin_bigrams.tsv`) and onset abbreviations (`首字母拼音`).
2. **Stage 02: Two-Class Phonological Routing and Dual-Track Viterbi Decoding.** All `1,577` syllable routes are partitioned formally into two disjoint classes. `Class I` holds `845` zero-collision rescue routes strictly outside the 413 canonical Mandarin syllables (`B3`: 61 un-contracted finals and `ü/v/yu` forms; `B4`: 227 empty phonological slots and Wade-Giles/Tongyong spellings; `B5`: 123 dead-end adjacent transposition slips; and `B6`: 434 Cantonese escapes restricted to `single_token_only`). `Class II` holds colliding canonical keys (`B1`: 413 canonical syllables; `B2`: secondary standard *Guoyu* variant readings and unmarked `nu/lu→ü`; and `Layer A`: `181` initial + `136` coda single-hop Hong Kong accent mergers with zero two-step chaining). During continuous sentence decoding, `keypinyin_ref.py` pairs conservation-law boundary scoring (`+0.35` per extra syllable, `-0.35` inter-word boundary cost) with separate 12-path `Exact` (`Tier 0`) and `Fuzzy` (`Tier 1+`, continuous penalty `-1.75`, chain floor `-3.60`) Viterbi beams so exact sentences are never crowded out by combinatorial fuzzy paths.
3. **Stage 03: Dual-Track Portable Output (`.cin` + 5 TSV Datasets).** To guarantee long-term independence from any single IME host, the compiler emits two byte-deterministic deliverables from the same source of truth: a `< 1 MB` OpenVanilla v1 single-file table [`KeyPinyin.cin`](KeyPinyin.cin) (`1,258` keys, `112,719` pairs) for zero-code table import, alongside five normalized UTF-8 tables (`dist/keypinyin_syllables.tsv`, `characters`, `phrases`, `bigrams`, `strokes`) for full continuous sentence engines across Windows, macOS, Linux, and mobile platforms.

### Strict Four-Tier Non-Interleaved Ranking (`Tier 0 < Tier 1 < Tier 2 < Tier 3`)

Mixing fuzzy accent neighbors, Simplified-only glyphs, or archival readings into a single flat frequency sort pushes unpredictable noise onto Page 1 of Traditional Chinese candidate lists. KeyPinyin enforces a **strict four-tier non-interleaved total order** across every one of the `1,258` keys in [`KeyPinyin.cin`](KeyPinyin.cin) and all `67,161` character rows in [`dist/keypinyin_characters.tsv`](dist/keypinyin_characters.tsv), locked to **0 tier inversions** on every build by `test_05` in `tests/test_keypinyin.py`:

| Tier | Scope & Included Buckets | Ranking & Decoding Rule | User-Facing Guarantee |
| :--- | :--- | :--- | :--- |
| **`Tier 0`** | Canonical syllables (`B1` `413` keys, `B2` variant readings & `nu/lu→ü`) plus `Class I` zero-collision rescues (`B3`/`B4`/`B5`/`B6`, `845` routes) | Native `B1` Traditional frequency (with HK glyph priority) ranks first, followed by `B2`; `Class I` keys occupy dedicated disjoint buckets carrying Quiet Coach `rescue_hint` metadata | Page 1 stays 100% native Traditional and zero-noise rescues (`0.00%` canonical entropy cost) |
| **`Tier 1`** | `Class II Layer A` single-hop Hong Kong accent rescues (`181` initial + `136` coda routes) | Strictly follows all `Tier 0` candidates per `.cin` key (`-0.18 / -0.24` sort penalty) and runs in the isolated `Fuzzy` Viterbi beam (`-1.75` continuous penalty) | Everyday exact typing leads (`> 1.75` Bayesian crossover); accent slips still recover rapidly with subtle standard Pinyin hints |
| **`Tier 2`** | Simplified-only glyphs (`国`, `学`, `体`, `个`, `发`, `启`) and rare CJK Ext-A (`U+3400..U+4DBF`) / Plane-2+ (`≥ U+20000`) characters | Quarantined strictly behind `Tier 0` and `Tier 1` under cap-only demotion and excluded from Traditional phrase output | Everyday candidate pages remain 100% free of Simplified pollution while preserving complete single-char lookup |
| **`Tier 3`** | Unattested classical and residual `Unihan` readings (`kHanyuPinyin`-only tail) | Placed strictly at the tail of each key bucket | Preserves full Unicode scholarly completeness without cluttering modern prose |

This tiering draws a clean orthographic boundary between living Hong Kong Traditional script and Simplified-only forms: everyday Hong Kong HKSCS characters (`COMMON_HK_HKSCS_CHARS`, including `𨋢`, `邨`, `埗`, `啲`, `嘢`, `喺`, and attested Hong Kong HKSCS dictionary glyphs) alongside valid shared Traditional characters (`后`, `面`, `干`, `台`, `只`, `里`, `回`, `着`) remain natively in **`Tier 0`**. Only Simplified-only glyphs (verified via `Unihan` `kTraditionalVariant` cross-checked against Big5/HKSCS) and rare extension or archival readings are isolated into `Tier 2` and `Tier 3`, keeping daily candidate pages clean without deleting a single attested character from the dictionary.

---

## Verified Artifacts and SHA-256 Checksums

Run `python build_keypinyin.py` to compile deterministically from 8 SHA-256-pinned upstream sources, and `python build_keypinyin.py --verify` to confirm byte-exact reproducibility:

| Artifact | Scale | Size | SHA-256 |
| :--- | :--- | ---: | :--- |
| [`KeyPinyin.cin`](KeyPinyin.cin) | `1,258` keys · `44,964` chars · `112,719` pairs | `964,811` bytes | `772148696560e7d73015c3d26f93e34dde362fbc3cb4c7b33e41264c4dfbedb4` |
| [`dist/keypinyin_syllables.tsv`](dist/keypinyin_syllables.tsv) | `1,577` routes (`Tier 0`: `1,260` / `Tier 1`: `317`) | `58,786` bytes | `061adfecbedf989500dcb43ec07123f15b38d31f7cdcb5507d546f6c2bfe2a40` |
| [`dist/keypinyin_characters.tsv`](dist/keypinyin_characters.tsv) | `67,161` rows | `2,745,449` bytes | `d5bda948af1e7371fa4f007c6f4100d36594729e760fdb7a29920b1d2b9fd7ed` |
| [`dist/keypinyin_phrases.tsv`](dist/keypinyin_phrases.tsv) | `154,644` rows | `7,117,652` bytes | `51bb30eba8d926d5b4110f67262c82c507319623a4ddac0e3ef6f16edd796872` |
| [`dist/keypinyin_bigrams.tsv`](dist/keypinyin_bigrams.tsv) | `434` rows | `22,966` bytes | `d85a5860ea667589d78d23306af81a4629fe4ec35cfd1a5e689d9becc7e5d8b7` |
| [`dist/keypinyin_strokes.tsv`](dist/keypinyin_strokes.tsv) | `74,512` rows | `1,473,965` bytes | `081c7ace953da037e1ed1113b1d94ee08cca87c65f3893af6c4ab189fc76cc7d` |

<details>
<summary><b>Expand: Syllable Routing Breakdown, License Firewall & Local Reproduction</b></summary>

<br>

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
  - Full notices and excluded-source ledger live in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md). Zero GPL/LGPL/MPL, zero CC-BY-SA, zero ODbL, zero CC-BY-NC, zero CC-BY-4.0, zero BSD-3-Clause.
- **Local Build, Determinism & Conformance Commands (Zero-dependency Python 3.8+):**

```bash
python build_keypinyin.py
python build_keypinyin.py --verify
python -m unittest discover -s tests -v
python keypinyin_ref.py --dist-dir dist --check-vectors tests/conformance_vectors.tsv
python keypinyin_ref.py "womenyiqixuezhongwen" "xiaoxueshengxuehanyupinyin" "fan ti zhong wen"
```

</details>

---

## Conclusion and Research Contribution

Chinese phonetic input engineering has historically treated learner error tolerance, high-speed touch-typing automaticity, cross-dialectal phonetic transfer, Traditional Chinese orthographic precision, and lexicographic completeness as competing zero-sum trade-offs: tolerating accent variation tends to pollute exact candidate lists or force users across hidden Beginner/Pro modes, while repurposing large Simplified corpora invites one-to-many conversion errors and opaque dictionary censorship. **KeyPinyin (`啟拼`)** demonstrates that grounding each layer in peer-reviewed domain scholarship reconciles these goals within one formal architecture: invariant modeless selection preserves long-term memory-instance automaticity (Raskin, 2000; Logan, 1988), Mandarin complementary-distribution empty slots absorb `845` spelling and single-token Cantonese rescues at strictly `0.00%` canonical entropy cost (Chao, 1934, 1968; Shannon, 1948; Chen & Lee, 2000), empirically bounded single-hop L1-Cantonese transfers paired with word-count-conserving dual-track Viterbi beams keep everyday exact typing in the lead while accent slips recover cleanly (Flege, 1995; To, C. K. S. et al., 2015; Viterbi, 1967; Jia & Zhao, 2014), and contingent *Quiet Coach* recasts, injective native Traditional corpus compilation, and descriptive lexicographic boundaries support incidental phonetic learning and clean predictive surfaces without interrupting fluent writers or censoring the living language (Kalyuga et al., 2003; Schmidt, 1990; Halpern & Kerman, 1999; Landau, 2001).

As a falsifiable open-science standard, KeyPinyin also states its methodological scope explicitly: it deliberately adopts a deterministic offline statistical lattice (Unigram + OpenFormosa Bigram) and auditable phonological rules rather than cloud telemetry, opaque user profiling, or non-reproducible neural weights, trading open-ended generative prediction for 100% local privacy, sub-millisecond latency, and byte-identical cross-engine behavior. All 8 SHA-256-pinned permissive upstream corpora, algebraic invariants, clean-room build code, zero-dependency reference decoder, `214` conformance vectors, and `16` automated test suites are released under a strict `MIT + Unicode-3.0 + CC0-1.0` license firewall. Researchers and engineers in computational linguistics, human-computer interaction, second-language acquisition, and input-method development are invited to replicate this baseline, conduct longitudinal typing-ergonomics and phonetic-acquisition evaluations, and adopt the standard across platforms (full formal derivations and traceability proofs live in **[`docs/RESEARCH_METHODOLOGY.md`](docs/RESEARCH_METHODOLOGY.md)**).

---

## How to Cite

If you reference **KeyPinyin (`啟拼`)**, its compiled lexicons, or its formal methodology monograph ([`docs/RESEARCH_METHODOLOGY.md`](docs/RESEARCH_METHODOLOGY.md)) in academic publications, corpus benchmarks, educational studies, or downstream IME documentation, please cite:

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

## Scholarly and Standards References

Full theoretical derivations and mathematical proofs live in **[`docs/RESEARCH_METHODOLOGY.md`](docs/RESEARCH_METHODOLOGY.md)**.

<details>
<summary><b>Expand all 24 peer-reviewed references and primary encoding standards</b></summary>

<br>

### Human-Computer Interaction, Skill Automaticity & Cognitive Load
- **Damerau, F. J. (1964).** A technique for computer detection and correction of spelling errors. *Communications of the ACM*, 7(3), 171–176.
- **Kalyuga, S., Ayres, P., Chandler, P., & Sweller, J. (2003).** The expertise reversal effect. *Educational Psychologist*, 38(1), 23–31.
- **Logan, G. D. (1988).** Toward an instance theory of automatization. *Psychological Review*, 95(4), 492–527.
- **Raskin, J. (2000).** *The Humane Interface: New Directions for Designing Interactive Systems*. Boston, MA: Addison-Wesley.
- **Salthouse, T. A. (1986).** Perceptual, cognitive, and motoric aspects of transcription typing. *Psychological Bulletin*, 99(3), 303–319.
- **Schmidt, R. W. (1990).** The role of consciousness in second language learning. *Applied Linguistics*, 11(2), 129–158.
- **Sweller, J. (1988).** Cognitive load during problem solving: Effects on learning. *Cognitive Science*, 12(2), 257–285.
- **Tesler, L. (2012).** A personal history of modeless text editing and cut/copy-paste. *interactions*, 19(4), 70–75.

### Computational Linguistics, Noisy-Channel Pinyin IMEs & Lattice Decoding
- **Chen, Z., & Lee, K.-F. (2000).** A new statistical approach to Chinese Pinyin input. *Proceedings of ACL 2000*, Hong Kong, 241–247.
- **Halpern, J., & Kerman, J. (1999).** The pitfalls and complexities of Chinese to Chinese conversion. *Proceedings of Machine Translation Summit VII*, 458–466 / *14th International Unicode Conference*.
- **Jia, Z., & Zhao, H. (2014).** A joint graph model for Pinyin-to-Chinese conversion with typo correction. *Proceedings of ACL 2014*, 1512–1523 (`P14-1142`).
- **Shannon, C. E. (1948).** A mathematical theory of communication. *Bell System Technical Journal*, 27(3), 379–423.
- **Sproat, R., Shih, C., Gale, W., & Chang, N. (1996).** A stochastic finite-state word-segmentation algorithm for Chinese. *Computational Linguistics*, 22(3), 377–404.
- **Viterbi, A. J. (1967).** Error bounds for convolutional codes and an asymptotically optimum decoding algorithm. *IEEE Transactions on Information Theory*, 13(2), 260–269.
- **Zheng, Y., Li, C., & Sun, M. (2011).** CHIME: An efficient error-tolerant Chinese Pinyin input method. *Proceedings of IJCAI 2011*, 2551–2555.

### Mandarin & Cantonese Phonology, Interlanguage Transfer & Descriptive Lexicography
- **Bauer, R. S., & Benedict, P. K. (1997).** *Modern Cantonese Phonology*. Berlin & New York: Mouton de Gruyter.
- **Chao, Y. R. (1934).** The non-uniqueness of phonemic solutions of phonetic systems. *Bulletin of the Institute of History and Philology, Academia Sinica*, 4(4), 363–397; **Chao, Y. R. (1968).** *A Grammar of Spoken Chinese*. University of California Press.
- **Flege, J. E. (1995).** Second language speech learning: Theory, findings, and problems. In W. Strange (Ed.), *Speech Perception and Linguistic Experience* (pp. 233–277). York Press.
- **Landau, S. I. (2001).** *Dictionaries: The Art and Craft of Lexicography* (2nd ed.). Cambridge University Press.
- **To, C. K. S., McLeod, S., & Cheung, P. S. P. (2015).** Phonetic variations and sound changes in Hong Kong Cantonese: Diachronic review, synchronic study and implications for speech sound assessment. *Clinical Linguistics & Phonetics*, 29(5), 333–353 (`doi:10.3109/02699206.2014.1003329`).
- **Trench, R. C. (1857).** *On Some Deficiencies in Our English Dictionaries* (*Transactions of the Philological Society*).
- **Yang, J., & Chen, Y. (2026).** Beyond orthography: A refined perceptual assimilation task paradigm for measuring cross-linguistic phonetic similarity. *Frontiers in Psychology*, 17:1859283 (`doi:10.3389/fpsyg.2026.1859283`).
- **Zee, E. (1999).** Chinese (Hong Kong Cantonese). In *Handbook of the International Phonetic Association* (pp. 58–60). Cambridge University Press.

### Orthographic, Phonetic & Character Encoding Standards
- *Hanyu Pinyin Fang'an* (`漢語拼音方案`, 1958) & `GB/T 16159-2012` *Basic Rules of the Hanyu Pinyin Orthography*
- *Table of General Standard Chinese Characters* (`通用規範漢字表`, 2013), Hong Kong `HKSCS-2016`, & Unicode Consortium `UAX #38` `Unihan` 18.0.0 (`kMandarin`, `kTGHZ2013`, `kXHC1983`, `kHanyuPinyin`, `kHanyuPinlu`, `kCantonese`)
- *Revised Mandarin Chinese Dictionary* (`重編國語辭典修訂本`) & *Pronunciation Table of Polyphonic Characters* (`國語一字多音審訂表`) (secondary `B2` variant reading reference)

</details>

---

## Author

**KeyPinyin (`啟拼`)** created by **King Wah (Keith) Li · 李勁華** (**Keith Li**), follow me on [LinkedIn](https://www.linkedin.com/in/keithlihk/) or [keithli.com](https://keithli.com) (`Copyright (c) 2026 Keith Li`, MIT License).

Sister projects: **[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)** (Windows 11) · **[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)** (macOS) · **[NewYale](https://github.com/keithligh/NewYale)** (multi-habit Hong Kong Cantonese input table).
