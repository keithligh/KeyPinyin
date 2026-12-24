<div align="center">

<img src="docs/assets/logo.png" alt="啟拼（KeyPinyin）標誌" width="108" height="108" />

# 啟拼 KeyPinyin `v1.0.1`

**專注繁體中文、完整支援香港字形的開放式漢語拼音標準**

*裝完即打繁體中文 · 完整支援香港常用字形 · 零模式切換 · 嚴格淨室寬鬆授權（永久免費）*

[![最新版本 v1.0.1](docs/assets/badge-watch-zh.svg)](https://github.com/keithligh/KeyPinyin/releases)
[![字形標準](docs/assets/badge-orthography-zh.svg)](#香港繁體字形與一簡對多繁消歧)
[![詞庫規模](docs/assets/badge-coverage-zh.svg)](#實測產物與校驗碼)
[![淨室授權](docs/assets/badge-firewall-zh.svg)](THIRD_PARTY_NOTICES.md)
[![English](docs/assets/badge-lang-en.svg)](README.en.md)

Created by **Keith Li**, follow me on [LinkedIn](https://www.linkedin.com/in/keithlihk/) or [keithli.com](https://keithli.com) · 姊妹專案：[KeyKeyWin（Windows 11）](https://github.com/keithligh/KeyKeyWin) · [KeyKeyMac（macOS）](https://github.com/keithligh/KeyKeyMac) · [NewYale（新耶魯粵語）](https://github.com/keithligh/NewYale)

[快速安裝](#快速安裝keykeywin--keykeymac-與其他引擎) · [研究方法](#研究方法論與學術基礎) · [實測基準](#實測首頁排序基準) · [按鍵與字形](#日常按鍵與零切換輔助) · [架構與四層排序](#開放架構與四層排序) · [產物校驗](#實測產物與校驗碼) · [引用與文獻](#結語與學術貢獻)

<br />
<img src="docs/assets/hero-showcase-zh.png" alt="啟拼 KeyPinyin 即時繁體漢語拼音示範：zong wen 即出「中文」（標準拼音：zhong wen），兼顧香港正字、免記 ü 鍵與整句連打" width="100%" />

</div>

---

**啟拼（KeyPinyin）** 是獨立開發的開源漢語拼音標準與可重現編譯工具，面向全球各地的繁體中文用家、學生與日常拼音打字者，並完整支援香港常用繁體字形與增補字符（HKSCS），專注解決三大長期痛點：**繁體漢語拼音藏在注音設定內難以開啟**、**簡體詞庫主導導致簡轉繁錯字頻出**，以及 **初學者與粵語母語者在平翹舌、前後鼻音及 `ü` 鍵位上反覆撞牆**。

本倉庫提供完整的開放規範、確定性淨室編譯器、零依賴參考解碼器、6 份標準化產物與跨引擎移植指南。任何輸入法軟件（[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)、[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)、Rime、Fcitx5、IBus、macOS 或自訂引擎）皆可自由整合，**永久保持免費，零 GPL/LGPL/MPL、零 CC-BY-SA、零 ODbL、零 CC-BY-NC**。

**開放標準：** 啟拼為獨立社群開源標準，永久免費開放予所有輸入法生態自由採用（[GitHub 倉庫](https://github.com/keithligh/KeyPinyin)）。

| 使用路徑 | 適用對象 | 快速入口 |
| :--- | :--- | :--- |
| **路徑 A：單表零程式碼即用** | 日常用家（KeyKeyWin · KeyKeyMac · OpenVanilla · macOS · Fcitx5 · IBus） | 直接下載 **[`KeyPinyin.cin`](KeyPinyin.cin)**（`< 1 MB`）· 查看 [一鍵匯入步驟](#快速安裝keykeywin--keykeymac-與其他引擎) |
| **路徑 B：整句雙軌解碼整合** | 輸入法開發者（KeyKey `.klm` · Rime · 自訂 Viterbi 引擎） | 取得 **[5 份標準 TSV 與校驗碼](#實測產物與校驗碼)** · 閱讀 **[`PORTING_GUIDE.md`](docs/PORTING_GUIDE.md)** |

---

## 設計理念：零切換直覺體驗

好的輸入法不靠花巧特效或繁瑣的設定開關，而是減少用家在日常打字時反覆撞牆的瞬間。**啟拼（KeyPinyin）** 的每一項鍵位配置、音節分層、解碼權重與詞庫邊界，都不是憑直覺拼湊的臨時規則，而是結合人機互動、漢粵音韻學、統計語言模型與描述詞典學的研究成果設計而成，並透過 8 份釘選 SHA-256 語料離線編譯、214 條實測向量與 16 組自動化測試鎖定行為（完整數學推導與實驗細節見 **[`docs/RESEARCH_METHODOLOGY.md`](docs/RESEARCH_METHODOLOGY.md)**）。

---

## 研究方法論與學術基礎

### 固定心智模型與無模式按鍵

很多面向初學者的拼音輸入法會把介面拆成「入門模式」和「進階模式」：入門時用數字鍵 `1–4` 打四聲篩字，等熟練後才把 `1–9, 0` 改回選字鍵；中英文標點也往往要手動切換全形與半形，結果打 `3.14` 或 `12:30` 時頻頻變成 `3。14` 和 `12：30`。

人機互動研究對「單一注意力焦點」早有定論：人寫字時意識集中在句子內容本身，不可能時刻記住輸入法藏在背景裡的模式狀態，只要同一個鍵在不同模式下產生不同行為，模式錯誤就必然反覆出現（Raskin, 2000；Tesler, 2012）。認知心理學的技能自動化實例理論與抄打研究也指出，高速盲打仰賴大腦長期累積一致的「按鍵 → 結果」記憶實例，中途改變數字鍵用途只會令先前建立的肌肉記憶全部作廢（Logan, 1988；Salthouse, 1986）。因此啟拼徹底取消入門／進階模式，數字鍵 <kbd>1</kbd>–<kbd>9</kbd>、<kbd>0</kbd> 從第一天起就永遠只負責選字；遇到不確定聲調的同音字時，改用不與字母和數字衝突的輔助鍵解決：打熟詞按 <kbd>[</kbd> 或 <kbd>]</kbd> 直接取首字或尾字（例如打 `sikao`「思考」按 `[` 得「思」），或按 <kbd>Tab</kbd> 加 `hspnz` 五筆畫即時篩選（例如 `shi` + `szh` 得「是」）。標點則依前一個字元自動判斷，阿拉伯數字後的 `.` `:` `,` 自動維持半形，回到中文句末即出全形。

### 利用普通話音系空位的零污染救援

標準普通話只使用 413 個無調 ASCII 音節，拉丁字母的組合空間其實留有大量空位。趙元任在漢語結構音韻學中指出，普通話舌面音 `j, q, x` 與舌尖音 `z, c, s`、`zh, ch, sh` 呈嚴格互補分佈（例如 `z/c/s` 和 `zh/ch/sh` 絕不拼 `ia, ie, iao, iu, ü`）；1958 年《漢語拼音方案》將韻母省寫為 `-iu, -ui, -un` 後，原本完整的 `-iou, -uei, -uen` 在標準音節表裡同樣完全閒置（Chao, 1934, 1968）。此外，快速打字時常見的相鄰字母對調（如 `-ing → -ign`、`-ong → -ogn`；Damerau, 1964）以及粵語特有的入聲韻尾（`lip`、`sik`、`keoi`），全都落在標準 413 音節之外。

依照拼音雜訊通道模型（Shannon, 1948；Chen & Lee, ACL 2000），只要救援鍵與標準 413 音節完全互斥，把它們直接放進首層 `Tier 0` 不會替標準拼寫增加任何多餘候選字，對準確打字的用家造成 **0.00% 噪音**。啟拼編譯器據此把 **845 條零重疊救援路由**直接放入 `Tier 0`：涵蓋未省寫韻母與 `ü/v/yu` 變體（`B3` 如 `duei` 對、`liou` 流、`lyu` 綠、`jv` 居）、空音節與威妥瑪／通用拼音（`B4` 如 `siao` 小、`do` 多、`jhong` 中）、常見錯鍵對調（`B5` 如 `tign` 聽、`zhogn` 中）及粵語逃生鍵（`B6` 如 `lip` 𨋢、`sik` 食、`keoi` 佢），並在每次建置時以程式驗證與標準音節零碰撞。

<div align="center">
<img src="docs/assets/phonological-slots-zh.png" alt="拉丁音節空間分區圖：Class I 845 條零碰撞救援（B3、B4、B5、B6）與標準 413 音節完全互斥直入 Tier 0，Class II Layer A 317 條口音容錯嚴格置於 Tier 1" width="100%" />
</div>

### 貼合香港口音、但不干擾精準詞的雙軌整句解碼

真正棘手的情況是「打錯之後剛好撞上另一個合法普通話音節」，例如把「中文 `zhongwen`」打成 `zongwen`、把「老師 `laoshi`」打成 `laosi`，或把「電影 `dianying`」打成 `dianyin`。如果直接開啟傳統的全域模糊音，高頻模糊詞便會反客為主，把精準輸入的 `dazi`（打字）覆蓋成「打擊」，甚至讓粵語 `sik`（食）拆壞普通話 `sikao`（思考）。

啟拼沒有採用粗放的全域模糊表，而是依據二語語音等價歸類理論（Flege, 1995）與香港粵語音系實證研究（Bauer & Benedict, 1997；Zee, 1999；To, C. K. S., McLeod, & Cheung, 2015；Yang & Chen, 2026），只納入試驗與語料中確鑿存在的單步遷移：粵語缺少捲舌音導致的 `zh↔z`、`ch↔c`、`sh↔s`、`r↔y`，當代香港粵語的聲母 `n↔l`、`f↔hu` 與前後鼻音 `in↔ing`、`en↔eng`、`an↔ang` 合流、單向尖音 `zi→ji` / `ci→qi` / `si→xi`，以及漏介音 `-uan←-an`（`Layer A` 共 `181` 聲母 + `136` 韻尾）。我們明確禁止無音韻根據的跨類連線（如 `ji↔zhi`）與聲母＋韻尾二步連鎖，同時將粵語 `B6` 逃生嚴格鎖定為單音節專用（單打 `sik` 出「食／識」，連打 `sikao` 必出「思考」）。

在整句連續解碼方面（Viterbi, 1967；Sproat et al., 1996；Zheng, Li, & Sun, IJCAI 2011；Jia & Zhao, ACL 2014），傳統解碼器常因對單字額外扣分而令 `2+2` 誤切（`小學 + 升學`）壓過正確的 `3+1`（`小學生 + 學`），或因單一搜尋束被大量模糊路徑塞滿而把精準長句擠掉。啟拼將多字詞凝聚加分（`+0.35`）與跨詞轉移扣分（`-0.35`）設計成守恆配對，令同詞數切分的結構分完全相等，把勝負公正交回詞頻與 OpenFormosa 雙詞機率；同時維護「精準 `Tier 0`」與「容錯 `Tier 1+`」兩條各 12 條路徑的獨立搜尋束，搭配 `-1.75` 連續容錯罰分（貝氏雜訊通道跨越門檻 $\Delta_{\log_{10}} > 1.75$，約 `56.2×` 詞頻比），確保 `dazi → 打字`、`yiben → 一本`、`qinai → 親愛` 與 `womenyiqixuezhongwen → 我們一起學中文` 穩坐首位。

<div align="center">
<img src="docs/assets/dual-track-lattice-zh.png" alt="詞數守恆邊界評分與雙軌獨立搜尋束示意圖：小學生+學（3+1）與小學+升學（2+2）結構淨分同為 +0.35，Exact 與 Fuzzy 各 12 路搜尋束確保 dazi 精準出打字且 zongwen 救回中文並顯示靜默提示" width="100%" />
</div>

### 對則靜默、錯才輕提的「靜默教練」

教學型輸入法經常在每個候選字旁都掛滿拼音註解，但認知負荷與專業反轉研究已證實，對已經掌握的內容持續顯示教學提示會製造多餘視覺負擔，反而拖慢熟手速度（Sweller, 1988；Kalyuga et al., 2003）。另一方面，二語習得的「注意假說」指出，學習者正是在實際書寫當下短暫注意到「自己打的拼法」與「標準拼法」之間的差異，才會自然內化正確讀音（Schmidt, 1990）。啟拼的靜默教練因此在標準 `B1` 輸入時保持完全靜音，只有在觸發口音容錯或零碰撞救援時，才在候選旁低調標示 `標準拼音：zhong wen` 或 `標準拼音：li`，既不打擾熟手，也讓初學者邊打邊自然校正。

### 原生繁體語料與完整語言詞典

簡體轉繁體在字形與詞彙上本質是一對多映射（如 `发 → 發/髮`、`干 → 乾/幹/干`、`后 → 後/后`），機械轉碼必然產生「頭發」「皇後」「幹淨」這類錯字並扭曲多音字機率（Halpern & Kerman, 1999）。啟拼直接由原生繁體語料編譯（`McBopomofo`、香港 `YuetYam`、`OpenFormosa` 雙詞語料與 `Unicode 18.0.0 Unihan`／`HKSCS-2016`），借用 `Unihan` 讀音頻率前先確認繁簡歸屬是否唯一一對一；在調整香港常用字形時（`裏 > 裡`、`衞 > 衛`、`zhe/zhuo/zhao` 下 `着 > 著` 同時保留 `zhu` 讀音的「著名／著作／顯著」），只對次選字形設分數上限而不往上拉抬，確保原本在 `Tier 2` 的簡體字（例如 `ge → 个`）絕不被推上首頁，而香港雙標準並用字（`麪/麵`、`啟/啓`、`綫/線`、`恒/恆`、`滙/匯`、`峯/峰`）則在單字與詞組層皆以 `0.05` 差距並列呈現。

在收字原則上，啟拼遵循現代描述詞典學的基本精神：詞典與輸入法應如實紀錄活生生的語言，而不是擅自刪改語言（Trench, 1857；Landau, 2001）。所有收錄於上游字典的漢字與單義詞組（包含歷史悠久的香港粵語本字如 `𨳍`、`𨳒`、`𨳊`、`𨶙` 等）在全拼與單字查詢中皆 100% 完整保留；粗俗詞彙只會在沒有明確輸入全拼的兩個主動預測介面被過濾，亦即打完前詞後的**聯想字**與高碰撞率的**首字母拼音**，同時白名單保留「斑鳩」「柒拾」等正常詞彙。

如需查閱各條數學證明、參數推導與測試對照表，請參閱 **[`docs/RESEARCH_METHODOLOGY.md`](docs/RESEARCH_METHODOLOGY.md)**。

---

## 實測首頁排序基準

以下每一個排序數字均直接取自 `keypinyin_ref.py` 對本倉庫 `dist/` 產物的實測輸出，並由 `tests/test_keypinyin.py` 自動鎖定驗證：

### 1. 香港日常、課堂與整句解碼

| 輸入鍵序 | 目標詞句 | 實測排名 | 說明 |
| :--- | :--- | :--- | :--- |
| <kbd>fantizhongwen</kbd> / <kbd>fan ti zhong wen</kbd> | 繁體中文 | **#1** | 連續與空白分隔皆可精準識別 |
| <kbd>chaomian</kbd> | 炒麪 / 炒麵 | **#1** / **#2** | 港式主形與雙標準並列（差距 `0.05`） |
| <kbd>yuntunmian</kbd> | 雲吞麪 / 雲吞麵 | **#1** / **#2** | 港式主形與雙標準並列 |
| <kbd>daditie</kbd> | 搭地鐵 | **#1** | 多音字「地」精準讀 `di` |
| <kbd>dadishi</kbd> | 搭的士 | **#1** | 避免多音字誤讀 `de shi` |
| <kbd>xi'an</kbd> / <kbd>xi an</kbd> | 西安 | **#1** | 隔音符與空白切詞等效 |
| <kbd>zhaoji</kbd> | 着急 | **#1** | 港式標準 `zhao` 字形（優於「著急」`#3`） |
| <kbd>mobuzhaotounao</kbd> | 摸不着頭腦 | **#1** | 五字港式字形規範成語（亦涵蓋「睡着」「着火」） |
| <kbd>zhuming</kbd> / <kbd>zhuzuo</kbd> | 著名 / 著作 | **#1** / **#1** | `zhu` 讀音完整保留「著」 |
| <kbd>womenyiqixuezhongwen</kbd> | 我們一起學中文 | **#1** | 守恆邊界評分 + 雙軌束搜尋 |
| <kbd>xiaoxueshengxuehanyupinyin</kbd> | 小學生學漢語拼音 | **#1** | `3+1+4` 切分不再輸給 `2+2+4` |
| <kbd>jintianlaoshijiaowomendazi</kbd> | 今天老師教我們打字 | **#1** | 精準「打字」不被模糊「打擊」壓過 |
| <kbd>qingwenweishengjianzainali</kbd> | 請問衞生間在哪裏 | **#1** | 全句港式標準字形一次出字 |

### 2. 精準優先與港式口音容錯

| 輸入鍵序 | 目標詞 | 實測排名 | 靜默教練提示 |
| :--- | :--- | :--- | :--- |
| <kbd>dazi</kbd> | 打字（`打擊` #3） | **#1** | 無（精準優先） |
| <kbd>yiben</kbd> | 一本（`日本` #2） | **#1** | 無；第 2 項提示 `ri ben` |
| <kbd>fanying</kbd> | 反應（`歡迎` #3） | **#1** | 無；第 3 項提示 `huan ying` |
| <kbd>zongwen</kbd> | 中文 | **#1** | `標準拼音：zhong wen` |
| <kbd>laosi</kbd> | 老師 | **#1** | `標準拼音：lao shi` |
| <kbd>dianyin</kbd> | 電影 | **#1** | `標準拼音：dian ying` |
| <kbd>yongyi</kbd> | 容易 | **#1** | `標準拼音：rong yi` |
| <kbd>yuhe</kbd> | 如何 | **#1** | `標準拼音：ru he` |
| <kbd>zongwenlaosi</kbd> | 中文老師 | **#1** | `標準拼音：zhong wen lao shi` |
| <kbd>srf</kbd> / <kbd>hypy</kbd> / <kbd>ftzw</kbd> | 輸入法 / 漢語拼音 / 繁體中文 | **#1** | 聲母簡拼從屬支援 |

### 3. 常見異讀、零碰撞救援與粵語逃生

| 類別 | 輸入鍵序 | 目標字詞 | 實測排名 | 邊界防護說明 |
| :--- | :--- | :--- | :--- | :--- |
| 常見異讀 | <kbd>juese</kbd> / <kbd>jiaose</kbd> | 角色 | **#1** / **#1** | 主讀 `B1` 與常見異讀 `B2` 並容 |
| 常見異讀 | <kbd>woniu</kbd> / <kbd>guaniu</kbd> | 蝸牛 | **#1** / **#1** | 兩種常見標準讀音皆首選 |
| `ü` 鍵位 | <kbd>nvren</kbd> / <kbd>nuren</kbd> | 女人 | **#1** / **#1** | `v` 靜默無干擾；`nu` 救回提示 `nv ren` |
| `B3` 未省寫 | <kbd>duei</kbd> / <kbd>liou</kbd> / <kbd>luen</kbd> | 對 / 流 / 論 | **#1** / **#2** / **#1** | 連打 `hulue` → 忽略 **#1** |
| `B4` 空音節 | <kbd>siao</kbd> / <kbd>do</kbd> / <kbd>jhong</kbd> | 小 / 多 / 中 | **#1** / **#1** / **#1** | 不干擾 `shian` → 食安 **#1** |
| `B5` 錯鍵 | <kbd>tign</kbd> / <kbd>zhogn</kbd> | 聽 / 中 | **#1** / **#1** | 自動修正常見字母對調 |
| `B6` 粵語逃生 | <kbd>lip</kbd> / <kbd>sik</kbd> / <kbd>keoi</kbd> / <kbd>m</kbd> | 𨋢 / 食 / 佢 / 唔 | **#1** | 嚴格限單字：`sikao` → 思考 **#1** |
| 雙音節整詞優先 | <kbd>shian</kbd> / <kbd>sikao</kbd> / <kbd>dimian</kbd> | 食安 / 思考 / 地面 | **#1** | 雙音節標準詞永遠優先，不誤拆單字救援 |

---

## 日常按鍵與零切換輔助

啟拼的所有拼音輸入皆固定在標準小寫字母 `a–z` 與恆定選字鍵 `1–9, 0` 上運作，無須記憶模式快捷鍵，也不會因熟練度改變按鍵含義。所有輔助消歧工具（音節切分、以詞定字、五筆畫篩選與數字後自動標點）均配置於互不衝突的正交按鍵，讓日常盲打節奏保持連貫：

<div align="center">
<img src="docs/assets/modeless-helpers-zh.png" alt="零切換日常輔助三欄圖解：[ / ] 以詞定字取首尾字、Tab + hspnz 五筆畫篩選（h一 s丨 p丿 n丶 z乛），以及數字後自動半形標點" width="100%" />
</div>

| 按鍵／手勢 | 功能 | 設計原因 |
| :--- | :--- | :--- |
| <kbd>1</kbd>–<kbd>9</kbd>、<kbd>0</kbd> | 直接選字／選詞 | 全程固定心智模型，不隨模式改變 |
| <kbd>v</kbd> 代 <kbd>ü</kbd> | 輸入 `nv`、`lv`、`lve`、`nve` | 支援 QWERTY 通用習慣，亦容錯 `nuren`、`luxing`、`lyu`、`nyu` |
| <kbd>'</kbd> 或 <kbd>Space</kbd> | 明確切分音節 | 如 <kbd>xi'an</kbd> / <kbd>xi an</kbd> → 西安，<kbd>fang'an</kbd> → 方案 |
| <kbd>[</kbd> / <kbd>]</kbd> | **以詞定字**（取首字／尾字） | 同音字極多時用詞鎖定單字（如「思考」按 `[` 得「思」） |
| <kbd>Tab</kbd> + `hspnz` | **五筆畫篩選**（一丨丿丶乛） | 遇難辨同音字可即時篩選，免背字根（如 `shi` + `szh` → 是） |
| 數字後 `.` `:` `,` | 自動半形標點 | `3.14`、`12:30`、`1,000` 保持半形；中文句末自動全形 `。` `：` `，` |

---

## 香港繁體字形與一簡對多繁消歧

啟拼從字元層與詞組層同步維護香港繁體正字，而不在輸出端依賴事後簡轉繁轉換表。字元層透過單調上限機制將香港常用字形置於對應異體之前，同時絕不把低權重的簡體異形拉抬上首頁；詞組層則直接採用原生繁體詞頻與雙詞統計，讓一簡對多繁的同音詞在日常連打中自然落地：

<div align="center">
<img src="docs/assets/hk-orthography-specimen-zh.png" alt="香港繁體正字放大對照樣張與單調上限降級數線：展示裏>裡、衞>衛、着/著依讀音分流、炒麪/炒麵雙標準並列、原生頭髮/出發分流，以及 ge 鍵上限降級絕不拉抬 Tier 2 簡體字个" width="100%" />
</div>

- **香港常用繁體字形優先：** `裏 > 裡`、`衞 > 衛`、`着 > 著`（涵蓋 `zhe`、`zhuo`、`zhao`，同時保留 `zhu` 如「著名」「著作」「顯著」）、`污 > 汙`、`鈎 > 鉤`、`吃 > 喫`、`為 > 爲`、`偽 > 僞`、`眾 > 衆`、`床 > 牀`、`撐 > 撑`、`群 > 羣`（`qun` `#1` vs `#3`）。
- **嚴格上限保護（Cap-Only Demotion）：** 所有降級字形僅設**上限**而不拉高原本低分的 `Tier 2` 簡體字（例如 `ge` 鍵下的「個」為 `-2.0474`，簡體「个」保持 `-10.0806`，絕不被人工推高）。
- **一簡對多繁詞頻隔離：** 編譯器在繼承 `kHanyuPinlu` 詞頻前檢查繁簡多對一歸屬，避免「发→發/髮」「干→乾/幹」「脏→髒/臟」等跨字污染讀音比例。
- **常見語境消歧詞組：** `chufa`→出發 / `toufa`→頭髮、`zhihou`→之後 / `huanghou`→皇后、`mianbao`→麪包 / `biaomian`→表面、`ganjing`→乾淨 / `shugan`→樹幹 / `ganrao`→干擾、`shutai`→書檯 / `wutai`→舞台、`zhiyou`→只有、`zhunbei`→準備 / `zhunxu`→准許。

---

## 快速安裝：KeyKeyWin / KeyKeyMac 與其他引擎

### 1. [KeyKeyWin（Windows 11）](https://github.com/keithligh/KeyKeyWin) 與 [KeyKeyMac（macOS）](https://github.com/keithligh/KeyKeyMac)

- **一鍵匯入通用碼表（立即可用）：**
  1. 下載本倉庫最新 [`KeyPinyin.cin`](KeyPinyin.cin)（UTF-8 LF，`< 1 MB`）。
  2. 在 **KeyKeyWin** 開啟 **偏好設定 → 通用 → 匯入 .cin...**（在 **KeyKeyMac** 開啟對應通用碼表匯入介面），選擇 `KeyPinyin.cin`。
  3. **啟用驗證（路徑 A 單音節 `.cin`）：** 切換至啟拼後輸入單音節 `hui`、`duei`、`lip` 或 `sik`，確認候選 `#1` 顯示「回」「對」「𨋢」「食」（輸入 `mian` 亦見「麪」`#3` /「麵」`#4`）即完成啟用；KeyKeyWin 依 `%auto_compose true` 自動啟用即時組字與動態詞頻學習。連續多音節整詞（如 `zongwen → 中文 #1`、`chaomian → 炒麪 #1`）屬下方路徑 B 連續圖格引擎功能。
- **原生整句 Viterbi 整合（第二階段）：** 引擎開發者可直接將 `dist/keypinyin_*.tsv` 編譯進 `KeyKeyLexicon.klm`，完整支援雙軌整句連打、靜默教練與五筆畫篩選。

### 2. 其他輸入法生態與兩種路徑能力對照

| 功能與能力範圍 | 路徑 A：`KeyPinyin.cin` 單表零程式碼 | 路徑 B：5 份 TSV 整句雙軌解碼 |
| :--- | :--- | :--- |
| **適用平台** | KeyKey `.cin` · OpenVanilla · macOS · Fcitx5 · IBus · LIME | KeyKey `.klm` · Rime · 自訂 Rust / C++ / Swift / TS 引擎 |
| **香港正字與四層排序** | 完整支援（預先完成 `Tier 0 < 1 < 2 < 3` 零倒掛排序） | 完整支援（原生繁體單字、詞組與 OpenFormosa 雙詞機率） |
| **口音與空位救援** | 完整支援單字／單詞查表（`Class I` 零碰撞 + `Class II Layer A`） | 完整支援連續整句雙軌束搜尋（`Exact` + `Fuzzy`） |
| **進階互動輔助** | 依宿主 `.cin` 引擎能力（支援即時組字與詞頻學習） | 完整支援靜默教練提示、`Tab + hspnz` 五筆畫篩選與 `[ / ]` 以詞定字 |

- **路徑 A 編譯指令：** OpenVanilla、macOS 內建通用碼表與 Android LIME HD 可直接載入 [`KeyPinyin.cin`](KeyPinyin.cin)；Linux 用家亦可用 `gcin2tab`（gcin／hime）、`libime_tabledict`（Fcitx5）或 `ibus-table-createdb`（IBus）直接編譯成原生查表檔。
- **路徑 B 整句整合：** Rime 可用 `weight = max(1, round(10 ** (score + 7.5)))` 轉換權重、透過 `speller/algebra` 掛載拼寫衍生規則並將 `B6` 粵語逃生隔離在獨立全輸入匹配翻譯器中；自訂引擎可直接參照 [`keypinyin_ref.py`](keypinyin_ref.py) 並以 `tests/conformance_vectors.tsv` 認證。

完整的欄位定義、`librime` 順序衍生規則注意事項與 OpenVanilla v1 `.cin` 契約，請參閱 **[`docs/PORTING_GUIDE.md`](docs/PORTING_GUIDE.md)**、規範文件 **[`docs/SPECIFICATION.md`](docs/SPECIFICATION.md)**，或整合英文總覽、研究方法論與技術規範的單檔完整專論 **[`docs/COMPLETE_REFERENCE.md`](docs/COMPLETE_REFERENCE.md)**。

<div align="center">
<a href="#啟拼-keypinyin-v101"><img src="docs/assets/star-banner-zh.png" alt="啟拼永久免費開源：點擊返回頁面頂部並於右上角點按 Star 支持與收藏" width="100%" /></a>
</div>

---

## 開放架構與四層排序

<div align="center">
<img src="docs/assets/architecture-overview-zh.png" alt="啟拼 KeyPinyin 淨室離線編譯管線與四層零交錯排序架構：8 份寬鬆授權語料經 build_keypinyin.py 產出 0 倒掛四層排序，同步交付 KeyPinyin.cin 單表與 5 份 TSV 整句資料表" width="100%" />
</div>

### 三階段淨室編譯與雙軌跨引擎交付

上圖展示了啟拼從原始語料到多平台輸入法產物的完整離線編譯管線。整個標準以單一零外部依賴的編譯器 [`build_keypinyin.py`](build_keypinyin.py) 與參考解碼器 [`keypinyin_ref.py`](keypinyin_ref.py) 作為唯一事實來源，劃分為三個彼此解耦的階段：

1. **第一階段：寬鬆授權語料攝取與香港字形規範。** 編譯器離線讀取 8 份釘選 SHA-256 校驗碼的上游資料集，嚴格受限於 `MIT + Unicode-3.0 + CC0-1.0` 白名單授權防火牆：`Unicode 18.0.0 Unihan` 提供標準普通話讀音（`kMandarin`、`kTGHZ2013`、`kXHC1983`）、繁簡異體對應與單射 `kHanyuPinlu` 讀音頻率；`McBopomofo`（MIT）提供原生繁體單字詞頻率與 Big5 字集基準；`YuetYam`（CC0）提供香港日常詞彙與五筆畫序列；`OpenFormosa`（CC0）提供繁體雙詞轉移機率。在攝取階段，編譯器會剔除全部私用區（`PUA`）碼位、對次選異體套用單調上限降級並保持香港雙標準字組（`麪/麵`、`啟/啓`、`綫/線`）在 `0.05` 對數差距內並列；同時 100% 保留上游字典收錄的所有漢字與單義詞組，僅將粗俗詞過濾限制於主動預測的聯想字（`keypinyin_bigrams.tsv`）與首字母簡拼。
2. **第二階段：兩類音韻路由合成與雙軌 Viterbi 解碼契約。** 編譯器將全部 `1,577` 條音節路由嚴格區分為兩大類別：`Class I` 包含 `845` 條與標準 413 音節完全互斥的零碰撞救援（`B3` 61 條未省寫韻母與 `ü/v/yu` 變體、`B4` 227 條普通話音系空位與威妥瑪／通用拼法、`B5` 123 條相鄰字母對調錯鍵，以及 `B6` 434 條嚴格鎖定 `single_token_only` 的粵語單字逃生鍵）；`Class II` 則涵蓋落在標準 413 音節內的 `B1` 標準讀音、`B2` 常見異讀與未標記 `nu/lu→ü`，以及 `Layer A` 單步港式口音遷移（`181` 條聲母與 `136` 條韻尾，嚴格禁止聲母加韻尾的二步連鎖）。在整句解碼層，`keypinyin_ref.py` 以詞數守恆邊界評分（多字詞每增一音節 `+0.35`、跨詞邊界 `-0.35`）消除詞長偏見，並同時維護 `Exact`（`Tier 0`）與 `Fuzzy`（`Tier 1+`，連續罰分 `-1.75`、累計上限 `-3.60`）兩條各 12 條路徑的獨立搜尋束，確保精準長句絕不被模糊組合擠出首選。
3. **第三階段：單表 `.cin` 與五表 TSV 雙軌釋出。** 為確保啟拼成為真正不依附單一軟件的開放標準，編譯器同步產出兩套位元級一致的交付物：一套是小於 `1 MB`、遵循 OpenVanilla v1 格式的單檔 [`KeyPinyin.cin`](KeyPinyin.cin)（`1,258` 鍵、`112,719` 組配對），供任何查表輸入法零程式碼直接匯入；另一套是五份正規化 UTF-8 資料表（`dist/keypinyin_syllables.tsv`、`characters`、`phrases`、`bigrams`、`strokes`），讓任何現代整句引擎都能以同一套語料與評分規則實作原生高速解碼。

### 四層零交錯排序契約（`Tier 0 < Tier 1 < Tier 2 < Tier 3`）

許多傳統拼音查表與輸入法詞庫只按單一詞頻混合排序，結果導致高頻模糊音鄰居、簡體異形字或古籍罕字直接插隊至繁體常用字之前，破壞首頁可預測性。啟拼在編譯期強制執行**嚴格四層零交錯排序契約**：在 [`KeyPinyin.cin`](KeyPinyin.cin) 全部 `1,258` 個輸入鍵與 [`dist/keypinyin_characters.tsv`](dist/keypinyin_characters.tsv) 全部 `67,161` 列字音資料中，任何高層級候選字皆嚴格排於低層級之後，由 `tests/test_keypinyin.py` 的 `test_05` 在每次建置時驗證全庫 **0 次層級倒掛**：

| 層級 | 定位與涵蓋範圍 | 排序與解碼約束 | 用家端保證 |
| :--- | :--- | :--- | :--- |
| **`Tier 0`** | 標準音節（`B1` `413` 鍵、`B2` 常見異讀與 `nu/lu→ü`）與 `Class I` 零碰撞救援（`B3`/`B4`/`B5`/`B6` 共 `845` 條路由） | 單鍵內先排 `B1` 原生繁體主頻（含香港字形優先），後接 `B2` 異讀；`Class I` 鍵獨立成桶且附帶靜默教練 `rescue_hint` | 首頁 100% 為正確繁體常用字與零污染救援，對標準拼寫造成 `0.00%` 噪音 |
| **`Tier 1`** | `Class II Layer A` 單步港式口音容錯（聲母 `181` 條、韻尾 `136` 條） | 單表排於該鍵全部 `Tier 0` 候選之後（`.cin` 罰分 `-0.18 / -0.24`）；整句解碼歸入獨立 `Fuzzy` 搜尋束（罰分 `-1.75`） | 精準輸入領先（貝氏跨越門檻 `> 1.75`）；發生口音混淆時仍能快速救回並低調顯示標準拼音 |
| **`Tier 2`** | 簡體專用字（`国`、`学`、`体`、`个`、`发`、`启` 等）與非常用 CJK 擴展區漢字（Ext-A `U+3400..U+4DBF`、第二平面 `≥ U+20000`） | 嚴格隔離於 `Tier 0` 與 `Tier 1` 之後，且套用上限保護（絕不人工拉高簡體字分數），不進入繁體整詞輸出 | 日常翻頁零簡體字污染，同時保留完整字典查字能力 |
| **`Tier 3`** | 無現代語料印證的古籍罕讀與冷門 `Unihan` 殘餘讀音 | 固定置於每鍵候選清單最末段 | 維持 Unicode 詞典學術完整性，絕不干擾現代日常書寫 |

這套分層亦精確劃清香港繁體與簡體專用字的字集邊界：香港日常使用的增補字集漢字（`COMMON_HK_HKSCS_CHARS`，包含「𨋢」「邨」「埗」「啲」「嘢」「喺」以及所有具實證的香港 HKSCS 字典字）與繁簡同形正字（如「后」「面」「干」「台」「只」「里」「回」「着」）全部保留在 **`Tier 0`** 原生層級；只有依 `Unihan` `kTraditionalVariant` 與 Big5／HKSCS 交叉比對確認屬簡體專用異形的字元，以及極罕用的擴展區古字，才會被隔離至 `Tier 2` 與 `Tier 3`。換言之，啟拼在不刪減任何一個字典漢字的前提下，從資料結構層根絕了首頁噪音。

---

## 實測產物與校驗碼

執行 `python build_keypinyin.py` 可從已釘選 SHA-256 的 8 個上游檔案完整離線重現；執行 `python build_keypinyin.py --verify` 可進行位元組級確定性校驗：

| 產物路徑 | 規模 | 檔案大小 | SHA-256 |
| :--- | :--- | ---: | :--- |
| [`KeyPinyin.cin`](KeyPinyin.cin) | `1,258` 鍵 · `44,964` 字 · `112,719` 配對 | `964,811` bytes | `772148696560e7d73015c3d26f93e34dde362fbc3cb4c7b33e41264c4dfbedb4` |
| [`dist/keypinyin_syllables.tsv`](dist/keypinyin_syllables.tsv) | `1,577` 條路由（`Tier 0`: `1,260` / `Tier 1`: `317`） | `58,786` bytes | `061adfecbedf989500dcb43ec07123f15b38d31f7cdcb5507d546f6c2bfe2a40` |
| [`dist/keypinyin_characters.tsv`](dist/keypinyin_characters.tsv) | `67,161` 列 | `2,745,449` bytes | `d5bda948af1e7371fa4f007c6f4100d36594729e760fdb7a29920b1d2b9fd7ed` |
| [`dist/keypinyin_phrases.tsv`](dist/keypinyin_phrases.tsv) | `154,644` 列 | `7,117,652` bytes | `51bb30eba8d926d5b4110f67262c82c507319623a4ddac0e3ef6f16edd796872` |
| [`dist/keypinyin_bigrams.tsv`](dist/keypinyin_bigrams.tsv) | `434` 列 | `22,966` bytes | `d85a5860ea667589d78d23306af81a4629fe4ec35cfd1a5e689d9becc7e5d8b7` |
| [`dist/keypinyin_strokes.tsv`](dist/keypinyin_strokes.tsv) | `74,512` 列 | `1,473,965` bytes | `081c7ace953da037e1ed1113b1d94ee08cca87c65f3893af6c4ab189fc76cc7d` |

<details>
<summary><b>展開：音節路由分佈、淨室授權防火牆與本機重現指令</b></summary>

<br>

- **音節路由明細（合計 `1,577` 條）：**
  - `B1` 標準普通話音節：`413`
  - `B2` 重疊 unmarked `ü`（`nu→nv`、`lu→lv`）：`2`
  - `B3` 零碰撞未省寫韻母與 `ü/v/yu` 變體：`61`
  - `B4` 空音節與威妥瑪／通用拼音：`227`
  - `B5` 常見鍵盤對調容錯：`123`
  - `B6` 粵語逃生（僅限單字輸入）：`434`
  - `LayerA_Init` 港式聲母與單向尖音容錯：`181`
  - `LayerA_Coda` 前後鼻音與去介音 `-u-`：`136`
- **嚴格白名單防火牆（僅允許 `MIT`、`Unicode-3.0`、`CC0-1.0`）：**
  - 詳見 [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)。零 GPL/LGPL/MPL、零 CC-BY-SA、零 ODbL、零 CC-BY-NC、零 CC-BY-4.0、零 BSD-3-Clause。
- **本機建置、驗證與測試指令（Python 3.8+ 零外部依賴）：**

```bash
python build_keypinyin.py
python build_keypinyin.py --verify
python -m unittest discover -s tests -v
python keypinyin_ref.py --dist-dir dist --check-vectors tests/conformance_vectors.tsv
python keypinyin_ref.py "womenyiqixuezhongwen" "xiaoxueshengxuehanyupinyin" "fan ti zhong wen"
```

</details>

---

## 結語與學術貢獻

長期以來，中文拼音輸入法工程往往將「初學者容錯」、「熟手盲打自動化」、「跨方言語音遷移」、「繁體字形精準度」與「詞典收字完整性」視為彼此互斥的零和取捨：為了遷就口音或錯拼，往往會污染精準候選或強迫用家在入門與進階模式之間來回切換；為了套用現成語料規模，又常被迫忍受簡轉繁錯字與不透明的詞庫刪節。**啟拼（KeyPinyin）** 證明，只要將每一個設計層建立在經同行評審的跨學科理論基礎之上，這些目標可以統一於同一套嚴謹的雜訊通道與認知工學架構之中：恆定無模式按鍵守護了長期的記憶實例自動化（Raskin, 2000；Logan, 1988），普通話音系的互補空位以 `0.00%` 標準條件熵成本吸納 `845` 條零碰撞拼寫與粵語單字救援（Chao, 1934, 1968；Shannon, 1948；Chen & Lee, 2000），受實證音系約束的單步港式口音遷移配合詞數守恆雙軌束搜尋確保日常精準表達穩居首位而容錯自然兜底（Flege, 1995；To, C. K. S. et al., 2015；Viterbi, 1967；Jia & Zhao, 2014），而偶發靜默教練、單射原生繁體語料與描述詞典學分界則在不打擾熟手、不竄改活語言的前提下，兼顧隱性正音學習與主動預測介面潔淨度（Kalyuga et al., 2003；Schmidt, 1990；Halpern & Kerman, 1999；Landau, 2001）。

作為一套可證偽的開放研究與工程標準，啟拼同時明確界定自身的方法論邊界：本規範刻意採用確定性離線統計圖格（Unigram + OpenFormosa Bigram）與透明可審計的音韻規則，排除依賴雲端遙測、動態用戶側寫或不可重現黑盒權重的神經語言模型，以換取 100% 本地隱私、亞毫秒級低延遲與跨作業系統的位元級一致行為。所有 8 份 SHA-256 釘選上游語料、數學不變量、淨室編譯器、零依賴參考解碼器、`214` 條一致性向量與 `16` 組自動化驗證套件均在嚴格的 `MIT + Unicode-3.0 + CC0-1.0` 寬鬆授權防火牆下公開釋出。我們誠邀計算語言學、人機互動、二語習得與輸入法工程領域的研究者與開發者獨立重現本基準、展開縱向打字效率與語音習得實證研究，並將此標準移植至更多輸入法生態（完整形式化證明與溯源矩陣載於 **[`docs/RESEARCH_METHODOLOGY.md`](docs/RESEARCH_METHODOLOGY.md)**）。

---

## 引用格式

如在學術論文、語料評測、教學研究或輸入法軟件文件中引用 **啟拼（KeyPinyin）** 規範、詞庫產物或研究方法論專論（[`docs/RESEARCH_METHODOLOGY.md`](docs/RESEARCH_METHODOLOGY.md)），請使用以下引用格式：

```text
李勁華（2026）。《啟拼（KeyPinyin）：開放式無模式繁體中文漢語拼音標準與確定性雜訊通道詞庫》（1.0.1 版）［電腦軟件與技術規範］。https://github.com/keithligh/KeyPinyin

Li, King Wah (Keith). (2026). KeyPinyin (啟拼): An Open, Modeless Traditional Chinese Hanyu Pinyin Standard and Deterministic Noisy-Channel Lexicon (Version 1.0.1) [Computer software and specification]. https://github.com/keithligh/KeyPinyin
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

## 學術與標準參考

完整的數學證明與方法論分析請參閱 **[`docs/RESEARCH_METHODOLOGY.md`](docs/RESEARCH_METHODOLOGY.md)**。

<details>
<summary><b>展開全部 24 篇同行評審文獻與語文編碼標準</b></summary>

<br>

### 人機互動、技能自動化與認知負荷
- **Damerau, F. J. (1964).** A technique for computer detection and correction of spelling errors. *Communications of the ACM*, 7(3), 171–176.
- **Kalyuga, S., Ayres, P., Chandler, P., & Sweller, J. (2003).** The expertise reversal effect. *Educational Psychologist*, 38(1), 23–31.
- **Logan, G. D. (1988).** Toward an instance theory of automatization. *Psychological Review*, 95(4), 492–527.
- **Raskin, J. (2000).** *The Humane Interface: New Directions for Designing Interactive Systems*. Boston, MA: Addison-Wesley.
- **Salthouse, T. A. (1986).** Perceptual, cognitive, and motoric aspects of transcription typing. *Psychological Bulletin*, 99(3), 303–319.
- **Schmidt, R. W. (1990).** The role of consciousness in second language learning. *Applied Linguistics*, 11(2), 129–158.
- **Sweller, J. (1988).** Cognitive load during problem solving: Effects on learning. *Cognitive Science*, 12(2), 257–285.
- **Tesler, L. (2012).** A personal history of modeless text editing and cut/copy-paste. *interactions*, 19(4), 70–75.

### 計算語言學、拼音雜訊通道與圖格解碼
- **Chen, Z., & Lee, K.-F. (2000).** A new statistical approach to Chinese Pinyin input. *Proceedings of ACL 2000*, Hong Kong, 241–247.
- **Halpern, J., & Kerman, J. (1999).** The pitfalls and complexities of Chinese to Chinese conversion. *Proceedings of Machine Translation Summit VII*, 458–466 / *14th International Unicode Conference*.
- **Jia, Z., & Zhao, H. (2014).** A joint graph model for Pinyin-to-Chinese conversion with typo correction. *Proceedings of ACL 2014*, 1512–1523 (`P14-1142`).
- **Shannon, C. E. (1948).** A mathematical theory of communication. *Bell System Technical Journal*, 27(3), 379–423.
- **Sproat, R., Shih, C., Gale, W., & Chang, N. (1996).** A stochastic finite-state word-segmentation algorithm for Chinese. *Computational Linguistics*, 22(3), 377–404.
- **Viterbi, A. J. (1967).** Error bounds for convolutional codes and an asymptotically optimum decoding algorithm. *IEEE Transactions on Information Theory*, 13(2), 260–269.
- **Zheng, Y., Li, C., & Sun, M. (2011).** CHIME: An efficient error-tolerant Chinese Pinyin input method. *Proceedings of IJCAI 2011*, 2551–2555.

### 漢粵音韻學、二語遷移與描述詞典學
- **Bauer, R. S., & Benedict, P. K. (1997).** *Modern Cantonese Phonology*. Berlin & New York: Mouton de Gruyter.
- **Chao, Y. R. [趙元任] (1934).** The non-uniqueness of phonemic solutions of phonetic systems. *Bulletin of the Institute of History and Philology, Academia Sinica*, 4(4), 363–397; **Chao, Y. R. (1968).** *A Grammar of Spoken Chinese*. University of California Press.
- **Flege, J. E. (1995).** Second language speech learning: Theory, findings, and problems. In W. Strange (Ed.), *Speech Perception and Linguistic Experience* (pp. 233–277). York Press.
- **Landau, S. I. (2001).** *Dictionaries: The Art and Craft of Lexicography* (2nd ed.). Cambridge University Press.
- **To, C. K. S., McLeod, S., & Cheung, P. S. P. (2015).** Phonetic variations and sound changes in Hong Kong Cantonese: Diachronic review, synchronic study and implications for speech sound assessment. *Clinical Linguistics & Phonetics*, 29(5), 333–353 (`doi:10.3109/02699206.2014.1003329`).
- **Trench, R. C. (1857).** *On Some Deficiencies in Our English Dictionaries* (*Transactions of the Philological Society*).
- **Yang, J., & Chen, Y. (2026).** Beyond orthography: A refined perceptual assimilation task paradigm for measuring cross-linguistic phonetic similarity. *Frontiers in Psychology*, 17:1859283 (`doi:10.3389/fpsyg.2026.1859283`).
- **Zee, E. (1999).** Chinese (Hong Kong Cantonese). In *Handbook of the International Phonetic Association* (pp. 58–60). Cambridge University Press.

### 語文與字元編碼標準
- 《漢語拼音方案》（1958）與中國國家標準 `GB/T 16159-2012`《漢語拼音正詞法基本規則》
- 《通用規範漢字表》（2013）、香港增補字符集 `HKSCS-2016` 及 Unicode Consortium `UAX #38` `Unihan` 18.0.0（`kMandarin`、`kTGHZ2013`、`kXHC1983`、`kHanyuPinyin`、`kHanyuPinlu`、`kCantonese`）
- 《重編國語辭典修訂本》與《國語一字多音審訂表》（常見異讀 `B2` 參考）

</details>

---

## 作者

**啟拼（KeyPinyin）** created by **李勁華 · King Wah (Keith) Li**（**Keith Li**）, follow me on [LinkedIn](https://www.linkedin.com/in/keithlihk/) or [keithli.com](https://keithli.com)（`Copyright (c) 2026 Keith Li`, MIT License）。

姊妹專案：**[KeyKeyWin](https://github.com/keithligh/KeyKeyWin)**（Windows 11）· **[KeyKeyMac](https://github.com/keithligh/KeyKeyMac)**（macOS）· **[NewYale](https://github.com/keithligh/NewYale)**（新耶魯多習慣香港粵語輸入表）。
