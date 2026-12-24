# Release Notes: KeyPinyin (`啟拼`)

## 啟拼 · KeyPinyin v1.0.1

本版本以繁體中文與英文雙語發佈版本說明。
KeyPinyin publishes bilingual Traditional Chinese and English release notes.

### 繁體中文

- **連續雙軌解碼精準度與靜默教練修正：**
  - 將連續整句解碼中的 `Layer A` 單步口音容錯罰分由 `-1.45` 校準至 `-1.75`（`MAX_CHAIN_PENALTY = -3.60`），明確界定貝氏雜訊通道跨越門檻（$\Delta_{\log_{10}} > 1.75$，約 `56.2×` 詞頻比），並補齊日常常用詞組基準權重，確保 `qinai → 親愛 #1`、`mingzhu → 名著 #1 / 明珠 #2`、`yuanjian → 元件 #1 / 遠見 #2`、`huiji → 滙集 #1 / 匯集 #2` 與 `fanan → 犯案 #1 / 翻案 #2` 穩居首位，同時完整保留 `laosi → 老師 #1`、`yongyi → 容易 #1`、`yuhe → 如何 #1`、`yiben → 一本 #1 / 日本 #2`、`fanying → 反應 #1 / 歡迎 #3` 與 `zongwenlaosi → 中文老師 #1` 等口音救援。
  - 修正多音節 Viterbi 解碼中 `B2` 單字候選的靜默教練拼音傳遞（例如 `haodiu` 的 `B1+B2` 候選正確標示 `標準拼音：hao diao`，不再誤回報 `hao diu`）。
- **詞組層香港雙標準字形並列（`0.05`）與五筆畫完整覆蓋：**
  - 將 `HK_COSTANDARD_PARITY_PAIRS`（`啟/啓`、`麪/麵`、`綫/線`、`恒/恆`、`滙/匯`、`峯/峰`）由單字層擴展至全部多字詞組，確保 `路綫/路線`、`拉麪/拉麵`、`麪粉/麵粉`、`啟動/啓動`、`滙集/匯集`、`高峯/高峰` 等雙標準寫法在詞組表一律於 `0.05` 差距內並列，並補齊 `方便麪/方便麵` 與 `即食麪/即食麵` 消除 `fangbianmian` 退化輸出「方便面」的情況（詞組表更新至 `154,644` 列）。
  - 放寬 `dist/keypinyin_strokes.tsv` 筆畫長度上限（由 `32` 提高至 `64`），補回 98 個超過 32 畫的複雜漢字，涵蓋全部 8 個 `33` 至 `48` 畫 `Tier 0` 漢字（「龘」「齉」「鱻」「靐」「麤」「龗」「齾」「爩」，總表增至 `74,512` 列，達成上游 `stroke.txt` `100%` 覆蓋與 `Tier 0` `99.97%` 覆蓋）。
- **文件、安裝指引與 GitHub 數學公式渲染修正：**
  - 修正路徑 A（`.cin` 單字碼表）快速安裝驗證步驟，明確區分單音節 `.cin` 驗證（`hui → 回 #1`、`duei → 對 #1`、`lip → 𨋢 #1`、`sik → 食 #1`）與路徑 B 連續整句解碼（`zongwen → 中文 #1`、`chaomian → 炒麪 #1`）。
  - 將 `docs/RESEARCH_METHODOLOGY.md` 與 `docs/COMPLETE_REFERENCE.md` 中的獨立數學公式改為標準 ```` ```math ```` 區塊，修正 GitHub CommonMark 解析器吞掉集合括號 `\{ \}` 與把 `\!` 轉成 `min!` 的渲染問題。
  - 同步實測首頁基準表第 3 表的即時實測排名（`duei/liou/luen` `#1/#2/#1`、`siao/do/jhong` `#1/#1/#1`、`tign/zhogn` `#1/#1`）、將一致性向量擴充並同步至 `214` 條，並修正研究方法論結語的領域編號（`Domains I through VII`）。

### English

- **Continuous Dual-Track Decoding Calibration & Quiet Coach Fix:**
  - Calibrated continuous `Layer A` single-hop accent penalties from `-1.45` to `-1.75` (`MAX_CHAIN_PENALTY = -3.60`), formalizing the Bayesian noisy-channel crossover bound ($\Delta_{\log_{10}} > 1.75$, approximately `56.2x` prior frequency ratio) and adding everyday collision anchors so `qinai → 親愛 #1`, `mingzhu → 名著 #1 / 明珠 #2`, `yuanjian → 元件 #1 / 遠見 #2`, `huiji → 滙集 #1 / 匯集 #2`, and `fanan → 犯案 #1 / 翻案 #2` stay `#1` while preserving 100% of intentional accent rescues (`laosi → 老師 #1`, `yongyi → 容易 #1`, `yuhe → 如何 #1`, `yiben → 一本 #1 / 日本 #2`, `fanying → 反應 #1 / 歡迎 #3`, `zongwenlaosi → 中文老師 #1`).
  - Fixed multi-syllable Viterbi `rescue_hint` propagation for `B2` single-character edges so Quiet Coach surfaces the canonical target syllable (e.g., `haodiu` `B1+B2` candidates emit `標準拼音：hao diao` rather than `hao diu`).
- **Phrase-Layer Hong Kong Co-Standard Parity (`0.05`) & Full Upstream Five-Stroke Coverage:**
  - Extended `HK_COSTANDARD_PARITY_PAIRS` (`啟/啓`, `麪/麵`, `綫/線`, `恒/恆`, `滙/匯`, `峯/峰`) systematically across all compiled phrases in `dist/keypinyin_phrases.tsv` (`154,644` rows), aligning `路綫/路線`, `拉麪/拉麵`, `麪粉/麵粉`, `啟動/啓動`, `滙集/匯集`, and `高峯/高峰` within `0.05` log10, and added generic `方便麪/方便麵` and `即食麪/即食麵` so `fangbianmian` resolves to `方便麪 #1 / 方便麵 #2` instead of the `方便面` S2T fallback.
  - Raised the `normalize_stroke_code` length cap from `32` to `64`, restoring 98 high-stroke ideographs including all 8 `33–48`-stroke `Tier 0` characters (`龘`, `齉`, `鱻`, `靐`, `麤`, `龗`, `齾`, `爩`) into `dist/keypinyin_strokes.tsv` (`74,512` rows, `100%` of upstream `stroke.txt` coverage and `99.97%` of `Tier 0`).
- **Onboarding, Benchmark & Live GitHub Math Rendering Fixes:**
  - Separated Path A single-syllable `.cin` quick-check probes (`hui → 回 #1`, `duei → 對 #1`, `lip → 𨋢 #1`, `sik → 食 #1`) from Path B continuous sentence checks (`zongwen → 中文 #1`, `chaomian → 炒麪 #1`) in `README.md`, `README.en.md`, and `docs/COMPLETE_REFERENCE.md`.
  - Converted display equations in `docs/RESEARCH_METHODOLOGY.md` and `docs/COMPLETE_REFERENCE.md` to fenced ```` ```math ```` blocks so GitHub renders centered display math with intact `\{ \}` set braces and clean `\min(...)` spacing.
  - Updated Benchmark Table 3 to exact live `keypinyin_ref.py` ranks (`#1/#2/#1`, `#1/#1/#1`, `#1/#1`), expanded `tests/conformance_vectors.tsv` to `214` passing vectors, and fixed the `Domains I through VII` summary reference in `docs/RESEARCH_METHODOLOGY.md`.

### 產物與校驗碼 / Verified Artifacts & SHA-256 Checksums

| Artifact | Scale | Size | SHA-256 |
| :--- | :--- | ---: | :--- |
| `KeyPinyin.cin` | `1,258` keys · `44,964` chars · `112,719` pairs | `964,811` bytes | `772148696560e7d73015c3d26f93e34dde362fbc3cb4c7b33e41264c4dfbedb4` |
| `dist/keypinyin_syllables.tsv` | `1,577` routes (`Tier 0`: `1,260` / `Tier 1`: `317`) | `58,786` bytes | `061adfecbedf989500dcb43ec07123f15b38d31f7cdcb5507d546f6c2bfe2a40` |
| `dist/keypinyin_characters.tsv` | `67,161` rows | `2,745,449` bytes | `d5bda948af1e7371fa4f007c6f4100d36594729e760fdb7a29920b1d2b9fd7ed` |
| `dist/keypinyin_phrases.tsv` | `154,644` rows | `7,117,652` bytes | `51bb30eba8d926d5b4110f67262c82c507319623a4ddac0e3ef6f16edd796872` |
| `dist/keypinyin_bigrams.tsv` | `434` rows | `22,966` bytes | `d85a5860ea667589d78d23306af81a4629fe4ec35cfd1a5e689d9becc7e5d8b7` |
| `dist/keypinyin_strokes.tsv` | `74,512` rows | `1,473,965` bytes | `081c7ace953da037e1ed1113b1d94ee08cca87c65f3893af6c4ab189fc76cc7d` |

---

## 啟拼 · KeyPinyin v1.0.0

Initial clean-room open Traditional Chinese Hanyu Pinyin standard release (`MIT + Unicode-3.0 + CC0-1.0`): universal `KeyPinyin.cin` table, five normalized TSV datasets, deterministic compiler `build_keypinyin.py`, zero-dependency reference Viterbi decoder `keypinyin_ref.py`, formal research methodology monograph, and complete conformance test suite.
