# Third-Party Notices and License Firewall: KeyPinyin (`啟拼`) v1.0.1

KeyPinyin (`啟拼`) is released under the **MIT License** (see [`LICENSE`](LICENSE)).

## Strict Permissive License Firewall ("Always Free")

KeyPinyin enforces a programmatic license whitelist in [`build_keypinyin.py`](build_keypinyin.py) (`ALLOWED_LICENSES = {"MIT", "Unicode-3.0", "CC0-1.0"}`). Every upstream dataset is a plain-text or zip release pinned by exact version/Git commit SHA and verified by SHA-256 digest before a single byte is parsed.

Downstream open-source, educational, commercial, and App Store IME engines may redistribute `KeyPinyin.cin`, `dist/keypinyin_*.tsv`, `build_keypinyin.py`, and `keypinyin_ref.py` freely with zero copyleft, zero ShareAlike, zero non-commercial restrictions, and zero Adapted-Material encumbrances beyond standard MIT and Unicode-3.0 copyright notices.

---

## 1. Unicode 18.0.0 Unihan Database (`Unicode-3.0`)

- **Upstream:** Unicode Consortium, Unicode Character Database `18.0.0`
- **File Used:**
  - `https://www.unicode.org/Public/18.0.0/ucd/Unihan.zip`
  - SHA-256: `4c93ea9c1f636451729a840978f1667a53886af37ba854fdcce109721c63d43e`
  - Archive members parsed: `Unihan_Readings.txt` (`kMandarin`, `kTGHZ2013`, `kXHC1983`, `kHanyuPinyin`, `kHanyuPinlu`, `kCantonese`) and `Unihan_Variants.txt` (`kTraditionalVariant`, `kSimplifiedVariant`).
- **License:** Unicode License v3 (`Unicode-3.0`, https://www.unicode.org/license.txt)

```text
UNICODE LICENSE V3

COPYRIGHT AND PERMISSION NOTICE

Copyright © 1991-2026 Unicode, Inc.

NOTICE TO USER: Carefully read the following legal agreement. BY
DOWNLOADING, INSTALLING, COPYING OR OTHERWISE USING DATA FILES, AND/OR
SOFTWARE, YOU UNEQUIVOCALLY ACCEPT, AND AGREE TO BE BOUND BY, ALL OF THE
TERMS AND CONDITIONS OF THIS AGREEMENT. IF YOU DO NOT AGREE, DO NOT
DOWNLOAD, INSTALL, COPY, DISTRIBUTE OR USE THE DATA FILES OR SOFTWARE.

Permission is hereby granted, free of charge, to any person obtaining a
copy of data files and any associated documentation (the "Data Files") or
software and any associated documentation (the "Software") to deal in the
Data Files or Software without restriction, including without limitation
the rights to use, copy, modify, merge, publish, distribute, and/or sell
copies of the Data Files or Software, and to permit persons to whom the
Data Files or Software are furnished to do so, provided that either
(a) this copyright and permission notice appear with all copies of the
Data Files or Software, or
(b) this copyright and permission notice appear in associated
Documentation.

THE DATA FILES AND SOFTWARE ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY
KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT OF
THIRD PARTY RIGHTS.

IN NO EVENT SHALL THE COPYRIGHT HOLDER OR HOLDERS INCLUDED IN THIS NOTICE
BE LIABLE FOR ANY CLAIM, OR ANY SPECIAL INDIRECT OR CONSEQUENTIAL DAMAGES,
OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS,
WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION,
ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THE DATA
FILES OR SOFTWARE.

Except as contained in this notice, the name of a copyright holder shall
not be used in advertising or otherwise to promote the sale, use or other
dealings in these Data Files or Software without prior written
authorization of the copyright holder.
```

---

## 2. McBopomofo Traditional Chinese Lexicon (`MIT`)

- **Upstream:** `openvanilla/McBopomofo` (commit `34fad8208fade9b6f99fe9961baaeb007c1f1bc4`)
- **Files Used:**
  - `Source/Data/BPMFBase.txt` : SHA-256: `0acea11158afb2d4bf6e81729b427c3807c377c9656f6438221ac510ccae29bd`
  - `Source/Data/BPMFMappings.txt` : SHA-256: `0972cc95cce2fe50fb933a304305203def87e09361f0f7b9b23195cda7801a78`
  - `Source/Data/phrase.occ` : SHA-256: `a58542861974bb1284988e989c1ef3cf28a358a5461ebf57e1b21db916fd3f47`
  - `Source/Data/exclusion.txt` : SHA-256: `d0d72eb220d31d5800658de8d788a9e2531b504e9f05ffe633fb11d43d217a3d`
- **License:** MIT License

```text
MIT License

Copyright (c) 2011-2026 Mengjuei Hsieh et al.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 3. YuetYam / Jyutping Hong Kong Frequency & 5-Stroke Datasets (`CC0-1.0`)

- **Upstream:** `yuetyam/jyutping` (commit `d9bcc17fa49ae3398b68cae81e2188d568f7c614`)
- **Files Used:**
  - `Modules/Preparing/Sources/Preparing/Resources/jyutping.txt` : SHA-256: `30d6722f0c4ba651e3d9cc0ac19bb9f60d7f1b6badc8cbbdfbe5b0449a32915a`
  - `Modules/Preparing/Sources/Preparing/Resources/stroke.txt` : SHA-256: `293309af6dd642fb9c26ebe5b1dadc136cd4a52113c83389ce44d0c3cefb542a`
- **License:** CC0 1.0 Universal (Public Domain Dedication): https://creativecommons.org/publicdomain/zero/1.0/
- **Explicit Exclusion:** `Resources/wordshk.txt` (Non-Commercial `words.hk` definitions) is **never** downloaded, parsed, or included.

```text
CC0 1.0 Universal (Public Domain Dedication)

The person who associated a work with this deed has dedicated the work to the
public domain by waiving all of his or her rights to the work worldwide under
copyright law, including all related and neighboring rights, to the extent
allowed by law.

You can copy, modify, distribute and perform the work, even for commercial
purposes, all without asking permission.

Full legal code: https://creativecommons.org/publicdomain/zero/1.0/legalcode
```

---

## 4. OpenFormosa Common Voice 25 Traditional Chinese Bigrams (`CC0-1.0`)

- **Upstream Dataset:** OpenFormosa Common Voice 25 (`CC0-1.0`, Public Domain Dedication)
- **Pinned Single-File Mirror:** `chiakich/ChiaKey-Lexicon` (commit `53ffead237c292ae75ad3e62efb13351e0ee980a`)
  - `sources/openformosa-common-voice-25-zh-tw/bigrams.tsv` : SHA-256: `c08cc0c7d04eca2a0a893cf2586b4977920c655366f5627966fad6c5896475b8`
- **License:** CC0 1.0 Universal (Public Domain Dedication) for the OpenFormosa Common Voice 25 corpus (`https://creativecommons.org/publicdomain/zero/1.0/`). All sibling directories inside `chiakich/ChiaKey-Lexicon` carrying `ODbL-1.0` or `CC BY-NC` datasets are strictly excluded.

---

## 5. Explicitly Excluded Sources (Zero Tolerance)

To preserve an unencumbered `MIT + Unicode-3.0 + CC0-1.0` redistribution boundary permanently, the following datasets and repositories are **strictly excluded** from KeyPinyin:

| Excluded Source | License / Reason |
| :--- | :--- |
| `iDvel/rime-ice`, `rime/rime-pinyin-simp` | `GPL-3.0` / `LGPL-3.0` copyleft |
| `CC-CEDICT`, `mozillazg/pinyin-data` merged `pinyin.txt` / `large_pinyin.txt` | `CC-BY-SA-4.0` ShareAlike |
| `rime/rime-cantonese` (`jyut6ping3.*.yaml`, `essay-cantonese.txt`, `maps.dict.yaml`) | `CC-BY-4.0` Adapted Material / `LGPL-3.0` / `GPL-3.0` / `ODbL-1.0` (not needed by KeyPinyin) |
| `rime/rime-essay`, `rime/rime-stroke`, `rime/rime-cangjie`, `chewing/libchewing-data` | `LGPL-3.0` / `LGPL-2.1+` |
| `words.hk` (`wordshk.txt`) and `CC-BY-NC` dictionaries | Non-Commercial restriction |
| `jacksonllee/pycantonese` `common_voice` | `MPL-2.0` |
| `BSD-3-Clause` legacy seed blobs and unverified web scrapes (`zdic.txt`, `GBK_PUA.txt`) | Unverified provenance / incompatible firewall policy |

---

## 6. Scholarly & Standards References Consulted (Methodology Only)

- *Hanyu Pinyin Fang'an* (1958) and `GB/T 16159-2012` *Basic Rules of the Hanyu Pinyin Orthography*.
- *Table of General Standard Chinese Characters* (`通用規範漢字表`, 2013).
- *Revised Mandarin Chinese Dictionary* (`重編國語辭典修訂本`) & *Pronunciation Table of Polyphonic Characters* (`國語一字多音審訂表`) (secondary `B2` variant reading methodology).

Created by **Keith Li**, follow me on [LinkedIn](https://www.linkedin.com/in/keithlihk/) or [keithli.com](https://keithli.com) (`Copyright (c) 2026 Keith Li`). Sister projects: [KeyKeyWin](https://github.com/keithligh/KeyKeyWin), [KeyKeyMac](https://github.com/keithligh/KeyKeyMac), [NewYale](https://github.com/keithligh/NewYale).
