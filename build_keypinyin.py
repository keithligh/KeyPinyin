#!/usr/bin/env python3
"""
build_keypinyin.py: Deterministic Clean-Room Compiler for KeyPinyin (啟拼) v1.0.1

Builds the standalone KeyPinyin open Traditional Chinese Pinyin standard from
strictly permissive, SHA-256-pinned upstream corpora (MIT + Unicode-3.0 + CC0-1.0):
  - KeyPinyin.cin                (Universal OpenVanilla v1 .cin table, 4-tier non-interleaved)
  - dist/keypinyin_syllables.tsv (Syllable routing table: B1..B6 + Layer A, penalties, dag_scope)
  - dist/keypinyin_characters.tsv(Canonical + rescue character lexicon with HK orthography guards)
  - dist/keypinyin_phrases.tsv   (Native Traditional Chinese + HK + dual-standard phrase lexicon)
  - dist/keypinyin_bigrams.tsv   (OpenFormosa CC0-1.0 decoded Traditional Chinese bigrams)
  - dist/keypinyin_strokes.tsv   (Normalized 5-stroke hspnz lookup table for Tab homophone filter)

License Firewall (enforced programmatically):
  Allowed ONLY: MIT, Unicode-3.0, CC0-1.0.
  Strictly excluded: GPL/LGPL/MPL, CC-BY-SA, ODbL, CC-BY-NC, BSD-3-Clause, CC-BY-4.0.

Author: Keith Li (https://keithli.com, https://www.linkedin.com/in/keithlihk/)
License: MIT
"""

from __future__ import annotations

import argparse
import hashlib
import math
import os
import pathlib
import re
import shutil
import ssl
import sys
import tempfile
import unicodedata
import urllib.error
import urllib.request
import zipfile
from collections import defaultdict

from keypinyin_ref import is_unsolicited_excluded

VERSION = "1.0.1"
ALLOWED_LICENSES = frozenset({"MIT", "Unicode-3.0", "CC0-1.0"})

MCBOPOMOFO_COMMIT = "34fad8208fade9b6f99fe9961baaeb007c1f1bc4"
YUETYAM_COMMIT = "d9bcc17fa49ae3398b68cae81e2188d568f7c614"
CHIAKEY_COMMIT = "53ffead237c292ae75ad3e62efb13351e0ee980a"

PINNED_SOURCES = {
    "unihan_18": {
        "relpath": os.path.join("unihan", "Unihan-18.0.0.zip"),
        "license": "Unicode-3.0",
        "url": "https://www.unicode.org/Public/18.0.0/ucd/Unihan.zip",
        "sha256": "4c93ea9c1f636451729a840978f1667a53886af37ba854fdcce109721c63d43e",
        "attribution": "Unicode Consortium, Unicode 18.0.0 Unihan Database",
    },
    "mc_base": {
        "relpath": os.path.join("mcbopomofo", "BPMFBase.txt"),
        "license": "MIT",
        "url": f"https://raw.githubusercontent.com/openvanilla/McBopomofo/{MCBOPOMOFO_COMMIT}/Source/Data/BPMFBase.txt",
        "sha256": "0acea11158afb2d4bf6e81729b427c3807c377c9656f6438221ac510ccae29bd",
        "attribution": "OpenVanilla / McBopomofo Contributors",
    },
    "mc_mappings": {
        "relpath": os.path.join("mcbopomofo", "BPMFMappings.txt"),
        "license": "MIT",
        "url": f"https://raw.githubusercontent.com/openvanilla/McBopomofo/{MCBOPOMOFO_COMMIT}/Source/Data/BPMFMappings.txt",
        "sha256": "0972cc95cce2fe50fb933a304305203def87e09361f0f7b9b23195cda7801a78",
        "attribution": "OpenVanilla / McBopomofo Contributors",
    },
    "mc_occ": {
        "relpath": os.path.join("mcbopomofo", "phrase.occ"),
        "license": "MIT",
        "url": f"https://raw.githubusercontent.com/openvanilla/McBopomofo/{MCBOPOMOFO_COMMIT}/Source/Data/phrase.occ",
        "sha256": "a58542861974bb1284988e989c1ef3cf28a358a5461ebf57e1b21db916fd3f47",
        "attribution": "OpenVanilla / McBopomofo Contributors",
    },
    "mc_exclusion": {
        "relpath": os.path.join("mcbopomofo", "exclusion.txt"),
        "license": "MIT",
        "url": f"https://raw.githubusercontent.com/openvanilla/McBopomofo/{MCBOPOMOFO_COMMIT}/Source/Data/exclusion.txt",
        "sha256": "d0d72eb220d31d5800658de8d788a9e2531b504e9f05ffe633fb11d43d217a3d",
        "attribution": "OpenVanilla / McBopomofo Contributors",
    },
    "yuetyam_jyutping": {
        "relpath": os.path.join("cantonese", "yuetyam_jyutping.txt"),
        "license": "CC0-1.0",
        "url": f"https://raw.githubusercontent.com/yuetyam/jyutping/{YUETYAM_COMMIT}/Modules/Preparing/Sources/Preparing/Resources/jyutping.txt",
        "sha256": "30d6722f0c4ba651e3d9cc0ac19bb9f60d7f1b6badc8cbbdfbe5b0449a32915a",
        "attribution": "YuetYam / Jyutping Contributors (CC0-1.0)",
    },
    "yuetyam_stroke": {
        "relpath": os.path.join("cantonese", "stroke.txt"),
        "license": "CC0-1.0",
        "url": f"https://raw.githubusercontent.com/yuetyam/jyutping/{YUETYAM_COMMIT}/Modules/Preparing/Sources/Preparing/Resources/stroke.txt",
        "sha256": "293309af6dd642fb9c26ebe5b1dadc136cd4a52113c83389ce44d0c3cefb542a",
        "attribution": "YuetYam / Jyutping Contributors (CC0-1.0)",
    },
    "openformosa_bigrams": {
        "relpath": os.path.join("openformosa", "bigrams.tsv"),
        "license": "CC0-1.0",
        "url": f"https://raw.githubusercontent.com/chiakich/ChiaKey-Lexicon/{CHIAKEY_COMMIT}/sources/openformosa-common-voice-25-zh-tw/bigrams.tsv",
        "sha256": "c08cc0c7d04eca2a0a893cf2586b4977920c655366f5627966fad6c5896475b8",
        "attribution": "OpenFormosa Common Voice 25 (CC0-1.0)",
    },
}

# Exact 413 canonical Mandarin toneless ASCII syllables (409 plain + lv, lve, nv, nve for ü).
CANONICAL_413 = frozenset({
    # Zero initial (36)
    "a", "ai", "an", "ang", "ao", "e", "ei", "en", "eng", "er", "o", "ou",
    "ya", "yan", "yang", "yao", "ye", "yi", "yin", "ying", "yo", "yong", "you",
    "yu", "yuan", "yue", "yun",
    "wa", "wai", "wan", "wang", "wei", "wen", "weng", "wo", "wu",
    # b (16)
    "ba", "bai", "ban", "bang", "bao", "bei", "ben", "beng",
    "bi", "bian", "biao", "bie", "bin", "bing", "bo", "bu",
    # p (17)
    "pa", "pai", "pan", "pang", "pao", "pei", "pen", "peng",
    "pi", "pian", "piao", "pie", "pin", "ping", "po", "pou", "pu",
    # m (19)
    "ma", "mai", "man", "mang", "mao", "me", "mei", "men", "meng",
    "mi", "mian", "miao", "mie", "min", "ming", "miu", "mo", "mou", "mu",
    # f (10)
    "fa", "fan", "fang", "fei", "fen", "feng", "fiao", "fo", "fou", "fu",
    # d (23)
    "da", "dai", "dan", "dang", "dao", "de", "dei", "den", "deng",
    "di", "dia", "dian", "diao", "die", "ding", "diu", "dong", "dou",
    "du", "duan", "dui", "dun", "duo",
    # t (20)
    "ta", "tai", "tan", "tang", "tao", "te", "tei", "teng",
    "ti", "tian", "tiao", "tie", "ting", "tong", "tou",
    "tu", "tuan", "tui", "tun", "tuo",
    # n (25)
    "na", "nai", "nan", "nang", "nao", "ne", "nei", "nen", "neng",
    "ni", "nian", "niang", "niao", "nie", "nin", "ning", "niu", "nong", "nou",
    "nu", "nuan", "nun", "nuo", "nv", "nve",
    # l (26)
    "la", "lai", "lan", "lang", "lao", "le", "lei", "leng",
    "li", "lia", "lian", "liang", "liao", "lie", "lin", "ling", "liu", "lo",
    "long", "lou", "lu", "luan", "lun", "luo", "lv", "lve",
    # g (19)
    "ga", "gai", "gan", "gang", "gao", "ge", "gei", "gen", "geng",
    "gong", "gou", "gu", "gua", "guai", "guan", "guang", "gui", "gun", "guo",
    # k (19)
    "ka", "kai", "kan", "kang", "kao", "ke", "kei", "ken", "keng",
    "kong", "kou", "ku", "kua", "kuai", "kuan", "kuang", "kui", "kun", "kuo",
    # h (19)
    "ha", "hai", "han", "hang", "hao", "he", "hei", "hen", "heng",
    "hong", "hou", "hu", "hua", "huai", "huan", "huang", "hui", "hun", "huo",
    # j (14)
    "ji", "jia", "jian", "jiang", "jiao", "jie", "jin", "jing", "jiong", "jiu",
    "ju", "juan", "jue", "jun",
    # q (14)
    "qi", "qia", "qian", "qiang", "qiao", "qie", "qin", "qing", "qiong", "qiu",
    "qu", "quan", "que", "qun",
    # x (14)
    "xi", "xia", "xian", "xiang", "xiao", "xie", "xin", "xing", "xiong", "xiu",
    "xu", "xuan", "xue", "xun",
    # zh (20)
    "zha", "zhai", "zhan", "zhang", "zhao", "zhe", "zhei", "zhen", "zheng", "zhi",
    "zhong", "zhou", "zhu", "zhua", "zhuai", "zhuan", "zhuang", "zhui", "zhun", "zhuo",
    # ch (19)
    "cha", "chai", "chan", "chang", "chao", "che", "chen", "cheng", "chi",
    "chong", "chou", "chu", "chua", "chuai", "chuan", "chuang", "chui", "chun", "chuo",
    # sh (19)
    "sha", "shai", "shan", "shang", "shao", "she", "shei", "shen", "sheng", "shi",
    "shou", "shu", "shua", "shuai", "shuan", "shuang", "shui", "shun", "shuo",
    # r (14)
    "ran", "rang", "rao", "re", "ren", "reng", "ri", "rong", "rou",
    "ru", "ruan", "rui", "run", "ruo",
    # z (17)
    "za", "zai", "zan", "zang", "zao", "ze", "zei", "zen", "zeng", "zi",
    "zong", "zou", "zu", "zuan", "zui", "zun", "zuo",
    # c (16)
    "ca", "cai", "can", "cang", "cao", "ce", "cen", "ceng", "ci",
    "cong", "cou", "cu", "cuan", "cui", "cun", "cuo",
    # s (17)
    "sa", "sai", "san", "sang", "sao", "se", "sei", "sen", "seng", "si",
    "song", "sou", "su", "suan", "sui", "sun", "suo",
})

assert len(CANONICAL_413) == 413, f"Expected 413 canonical syllables, got {len(CANONICAL_413)}"

# Everyday Hong Kong Plane-2+ / Ext-A HKSCS characters promoted to Tier 0 alongside BMP.
COMMON_HK_HKSCS_CHARS = frozenset({
    "𨋢", "𠱁", "𠺖", "𡃁", "𠸄", "𠵼", "𠳕", "𠹌", "𠼻", "𠽌",
    "𡁵", "𡁶", "𢲷", "𢳂", "𣲷", "𤓓", "𥄫", "𥅈", "𧙕",
    "𩶘", "𪘲", "𠮩", "𠻹", "𠸐", "𠹻", "𠿪", "𡆀", "𢫏",
    "𢱕", "𢱑", "𣁾", "𣳼", "𤷪", "𦧺", "𦺙", "𨉖", "𨍾", "𨐅",
    "𨑬", "𨭆", "𩗴", "𩘀", "𩜍", "𩠌", "𪨶", "㗾", "㗻", "㖭",
    "𨳍", "𨳒", "𨳊", "𨶙", "𠝹", "𡃶", "𦧷", "𡁻", "𦧲", "𠵱", "𠮶",
    "㗎", "啲", "嘢", "喺", "唔", "冇", "嘅", "嗰", "邨", "埗",
    "咗", "睇", "咩", "諗", "拗", "掂", "乜", "佢", "咁", "噉",
    "搵", "裏", "衞", "着", "啓", "啟", "麪", "麵", "綫",
    "線", "羣", "群", "恒", "恆", "滙", "匯", "峯", "峰", "污",
    "鈎", "檯",
})

# Big5-colliding Simplified-only forms explicitly demoted to Tier 2 & excluded from Traditional phrases.
EXPLICIT_SIMPLIFIED_DEMOTE = frozenset({"体", "个", "么"})

# High-frequency everyday dual-primary polyphones whose secondary B1 reading stays unpenalized.
DUAL_PRIMARY_POLYPHONES = frozenset({
    ("地", "di"),
    ("地", "de"),
    ("的", "de"),
    ("得", "de"),
    ("了", "le"),
    ("長", "chang"),
    ("長", "zhang"),
    ("重", "zhong"),
    ("重", "chong"),
    ("行", "xing"),
    ("行", "hang"),
    ("還", "hai"),
    ("還", "huan"),
    ("會", "hui"),
    ("和", "he"),
    ("給", "gei"),
    ("都", "dou"),
    ("都", "du"),
    ("沒", "mei"),
    ("覺", "jue"),
    ("覺", "jiao"),
    ("樂", "le"),
    ("樂", "yue"),
    ("便", "bian"),
    ("傳", "chuan"),
    ("調", "diao"),
    ("調", "tiao"),
    ("數", "shu"),
    ("着", "zhe"),
    ("着", "zhao"),
    ("着", "zhuo"),
    ("血", "xue"),
    ("熟", "shu"),
    ("誰", "shui"),
    ("誰", "shei"),
    ("角", "jiao"),
    ("角", "jue"),
})

LITERARY_ZHU_CHESS_PHRASES = frozenset({
    "末著", "名著", "棋高一著", "失著",
})
# Cantonese-only grammatical particles excluded from automatic Mandarin phrase synthesis.
CANTO_ONLY_PARTICLES = frozenset({
    "唔", "嘅", "咗", "喺", "啲", "佢", "咁", "噉", "睇", "咩", "乜",
    "冇", "㗎", "嚟", "嘢", "諗", "搵", "噃", "喎", "囉", "啫", "咋", "吖", "嗱",
})

# Hong Kong colloquial & HKSCS characters mapped to their standard Mandarin Putonghua B1 readings.
HK_COLLOQUIAL_B1 = {
    "啲": ("di", -3.8),
    "嘢": ("ye", -3.9),
    "喺": ("xi", -4.1),
    "唔": ("wu", -3.6),
    "冇": ("mao", -3.9),
    "𨋢": ("li", -4.3),
    "嘅": ("ge", -3.9),
    "嗰": ("ge", -4.3),
    "邨": ("cun", -4.0),
    "埗": ("bu", -4.3),
    "㗎": ("jia", -4.5),
    "咗": ("zuo", -4.1),
    "睇": ("ti", -4.3),
    "咩": ("mie", -4.1),
    "諗": ("shen", -4.4),
    "乜": ("mie", -4.2),
    "佢": ("qu", -4.0),
    "咁": ("gan", -4.3),
    "噉": ("gan", -4.4),
    "搵": ("wen", -4.2),
    "掂": ("dian", -4.4),
    "拗": ("ao", -4.4),
    "𨳍": ("qi", -5.35),
    "𨳒": ("diao", -5.55),
    "𡃁": ("liang", -4.40),
    "𠝹": ("jie", -4.60),
    "𡃶": ("xi", -4.50),
    "𤷪": ("meng", -5.10),
    "𤓓": ("luo", -5.10),
    "𧙕": ("wei", -5.20),
    "𡁵": ("jin", -4.80),
    "𡁶": ("zhi", -5.30),
    "𣁾": ("dou", -5.30),
    "𠸐": ("qin", -5.20),
    "𠹻": ("zhen", -5.20),
    "𠿪": ("jia", -4.90),
    "𠮩": ("a", -5.20),
    "𢱑": ("wa", -4.90),
    "𨍾": ("lang", -5.40),
    "𦧷": ("tian", -5.10),
    "𡁻": ("jiao", -5.10),
    "𦧲": ("luo", -5.20),
    "𠵱": ("yi", -4.80),
    "𠮶": ("ge", -4.80),
}

# Additional B1 readings for HK characters with secondary Mandarin counterpart readings.
HK_COLLOQUIAL_EXTRA_B1 = [
    ("嗰", "ke", -4.5),
    ("㗎", "ga", -4.6),
    ("𨶙", "nian", -5.60),
]

# HK characters whose Cantonese Jyutping reading coincides with a CANONICAL_413 syllable;
# placed in B2 (Tier 0 subtier 1, strictly behind native Mandarin B1 characters).
# Format: (char, colliding_canonical_syl, score, mandarin_b1_hint)
HK_COLLOQUIAL_CANTO_B2 = [
    ("𨳒", "diu", -5.60, "diao"),
    ("屌", "diu", -5.55, "diao"),
    ("𡃁", "leng", -4.50, "liang"),
    ("𨶙", "lan", -5.65, "neng"),
    ("撚", "lan", -5.20, "nian"),
    ("閪", "hai", -5.80, "se"),
    ("屄", "hai", -5.90, "bi"),
    ("𤷪", "mang", -5.20, "meng"),
    ("𤓓", "lo", -5.20, "luo"),
    ("𧙕", "mei", -5.30, "wei"),
    ("𡁵", "gan", -4.90, "jin"),
]

# Explicit dual-standard B1 (primary Putonghua) + B2 (secondary Guoyu) character readings.
# Format: (char, b1_primary, b2_secondary)
CROSS_STRAIT_ANCHORS = [
    ("垃", "la", "le"),
    ("圾", "ji", "se"),
    ("酵", "jiao", "xiao"),
    ("角", "jue", "jiao"),
    ("液", "ye", "yi"),
    ("和", "he", "han"),
    ("曝", "bao", "pu"),
    ("暴", "bao", "pu"),
    ("攜", "xie", "xi"),
    ("蝸", "wo", "gua"),
    ("驟", "zhou", "zou"),
    ("暫", "zan", "zhan"),
    ("褪", "tui", "tun"),
]

# Strict HK Traditional orthography preference: (demoted_form, hk_standard_form, restricted_syllables_or_None)
HK_STRICT_PREFERENCE_PAIRS = [
    ("裡", "裏", None),
    ("衛", "衞", None),
    ("著", "着", frozenset({"zhe", "zhuo", "zhao"})),
    ("汙", "污", None),
    ("鉤", "鈎", None),
    ("喫", "吃", None),
    ("爲", "為", None),
    ("僞", "偽", None),
    ("衆", "眾", None),
    ("牀", "床", None),
    ("撑", "撐", None),
    ("个", "個", None),
]

# Soft HK preference pairs: (secondary_form, hk_primary_form, gap_log10)
HK_SOFT_PREFERENCE_PAIRS = [
    ("羣", "群", 0.25),
]

# Co-standard HK parity pairs: (primary_hk_form, co_standard_form), max gap = 0.05 log10.
HK_COSTANDARD_PARITY_PAIRS = [
    ("啟", "啓"),
    ("麪", "麵"),
    ("綫", "線"),
    ("恒", "恆"),
    ("滙", "匯"),
    ("峯", "峰"),
]

# Clean-room MIT Hong Kong everyday, classroom, and disambiguation anchor phrases.
# Format: (pinyin_key, phrase, score, variant)
CURATED_HK_PHRASES = [
    # Hong Kong daily & everyday vocabulary (strictly trademark-free common nouns)
    ("cha can ting", "茶餐廳", -2.15, "hk"),
    ("wu cun", "屋邨", -2.30, "hk"),
    ("gong ke", "功課", -2.10, "hk"),
    ("mo shu", "默書", -2.15, "hk"),
    ("xiao xi", "小息", -2.45, "hk"),
    ("di tie", "地鐵", -1.85, "hk"),
    ("da di tie", "搭地鐵", -2.25, "hk"),
    ("di qu", "地區", -1.90, "common"),
    ("fa da di qu", "發達地區", -2.45, "common"),
    ("da di shi", "搭的士", -2.40, "hk"),
    ("da pu xu", "大埔墟", -2.55, "hk"),
    ("huang pu", "黃埔", -2.45, "hk"),
    ("chang zhou", "長洲", -2.50, "hk"),
    ("chang sha wan", "長沙灣", -2.50, "hk"),
    ("hong kan", "紅磡", -2.45, "hk"),
    ("le fu", "樂富", -2.60, "hk"),
    ("tiao jing ling", "調景嶺", -2.55, "hk"),
    ("xiang gang zai", "香港仔", -2.50, "hk"),
    ("ma an shan", "馬鞍山", -2.50, "hk"),
    ("xi ou", "西歐", -2.45, "common"),
    ("xuan ya", "懸崖", -2.50, "common"),
    ("da an", "答案", -1.95, "common"),
    ("fa an", "法案", -2.10, "common"),
    ("zhi an", "治安", -2.15, "common"),
    ("da ai", "大愛", -2.35, "common"),
    ("shi an", "食安", -2.45, "hk"),
    ("si yin", "私隱", -2.25, "hk"),
    ("xue gui", "雪櫃", -2.30, "hk"),
    ("di shi", "的士", -2.25, "hk"),
    ("ba shi", "巴士", -2.20, "hk"),
    ("xiao ba", "小巴", -2.40, "hk"),
    ("ruan jian", "軟件", -2.15, "hk"),
    ("ying jian", "硬件", -2.25, "hk"),
    ("ren gong zhi neng", "人工智能", -1.95, "hk"),
    ("ti shi ci", "提示詞", -2.30, "hk"),
    ("zi xun ke ji", "資訊科技", -2.15, "hk"),
    ("chao mian", "炒麪", -2.30, "hk"),
    ("chao mian", "炒麵", -2.35, "common"),
    ("yun tun mian", "雲吞麪", -2.30, "hk"),
    ("yun tun mian", "雲吞麵", -2.35, "common"),
    ("fang bian mian", "方便麪", -2.35, "hk"),
    ("ji shi mian", "即食麪", -2.30, "hk"),
    ("yuan jian", "元件", -2.85, "common"),
    ("yuan jian", "遠見", -3.05, "common"),
    ("hui ji", "滙集", -2.90, "hk"),
    ("fan an", "犯案", -2.90, "common"),
    ("fan an", "翻案", -3.10, "common"),
    ("bo luo bao", "菠蘿包", -2.45, "hk"),
    ("dong ning cha", "凍檸茶", -2.45, "hk"),
    ("nai cha", "奶茶", -2.30, "common"),
    ("yuan yang", "鴛鴦", -2.60, "common"),
    ("dian xin", "點心", -2.35, "common"),
    ("yin cha", "飲茶", -2.40, "hk"),
    ("wei duo li ya gang", "維多利亞港", -2.50, "hk"),
    ("wei gang", "維港", -2.55, "hk"),
    ("zhong huan", "中環", -2.30, "hk"),
    ("tong luo wan", "銅鑼灣", -2.35, "hk"),
    ("wang jiao", "旺角", -2.30, "hk"),
    ("jian sha zui", "尖沙咀", -2.35, "hk"),
    ("sha tian", "沙田", -2.35, "hk"),
    ("quan wan", "荃灣", -2.40, "hk"),
    ("yuan lang", "元朗", -2.40, "hk"),
    ("tun men", "屯門", -2.40, "hk"),
    ("jiang jun ao", "將軍澳", -2.40, "hk"),
    ("shen shui bu", "深水埗", -2.35, "hk"),
    ("da pu", "大埔", -2.45, "hk"),
    ("jiu long", "九龍", -2.25, "hk"),
    ("xin jie", "新界", -2.30, "hk"),
    ("xiang gang dao", "香港島", -2.40, "hk"),
    ("xiang gang", "香港", -1.60, "hk"),
    ("ao men", "澳門", -2.15, "hk"),
    ("qi pin", "啟拼", -2.30, "hk"),
    ("xin ye lu", "新耶魯", -2.60, "hk"),
    ("han yu pin yin", "漢語拼音", -2.10, "common"),
    ("pu tong hua", "普通話", -2.10, "hk"),
    ("guang dong hua", "廣東話", -2.10, "hk"),
    ("yue yu", "粵語", -2.25, "hk"),
    ("shu ru fa", "輸入法", -2.10, "common"),
    ("fan ti zhong wen", "繁體中文", -2.10, "common"),
    ("zheng ti zhong wen", "正體中文", -2.25, "common"),
    ("zhong wen", "中文", -1.75, "common"),
    ("lao shi", "老師", -1.75, "common"),
    ("ping guo", "蘋果", -2.00, "common"),
    ("si kao", "思考", -1.95, "common"),
    ("fang an", "方案", -1.85, "common"),
    ("xi an", "西安", -2.15, "common"),
    ("zhong guo", "中國", -1.55, "common"),
    ("guo jia", "國家", -1.65, "common"),
    ("shuo hua", "說話", -1.85, "common"),
    ("shang tang", "上堂", -2.45, "hk"),
    ("luo tang", "落堂", -2.55, "hk"),
    ("fang xue", "放學", -2.20, "common"),
    ("ban zhu ren", "班主任", -2.30, "hk"),
    ("xiang gang ren", "香港人", -2.25, "hk"),
    ("wei sheng jian", "衞生間", -2.45, "hk"),
    ("wei sheng jian", "衛生間", -2.80, "tw"),
    ("xi shou jian", "洗手間", -2.35, "hk"),
    ("xiao xue sheng", "小學生", -2.40, "common"),
    ("zhong xue sheng", "中學生", -2.55, "common"),
    ("da zi", "打字", -2.55, "common"),
    ("zhao ji", "着急", -2.65, "hk"),
    ("shui zhao", "睡着", -2.75, "hk"),
    ("zhao huo", "着火", -2.95, "hk"),
    ("zhao xiang", "着想", -3.10, "hk"),
    ("zhao mi", "着迷", -3.10, "hk"),
    ("zhuo luo", "着落", -3.10, "hk"),
    ("zhuo shou", "着手", -3.05, "hk"),
    ("mo bu zhao tou nao", "摸不着頭腦", -3.40, "hk"),
    ("bu zhuo bian ji", "不着邊際", -3.50, "hk"),
    # Dual-standard variant-reading phrases (both primary B1 and secondary B2 work #1)
    ("la ji", "垃圾", -2.05, "common"),
    ("le se", "垃圾", -2.15, "tw"),
    ("fa jiao", "發酵", -2.35, "common"),
    ("fa xiao", "發酵", -2.45, "tw"),
    ("jue se", "角色", -2.05, "common"),
    ("jiao se", "角色", -2.15, "tw"),
    ("xue ye", "血液", -2.20, "common"),
    ("xue yi", "血液", -2.30, "tw"),
    ("bao guang", "曝光", -2.25, "common"),
    ("pu guang", "曝光", -2.35, "tw"),
    ("xie dai", "攜帶", -2.25, "common"),
    ("xi dai", "攜帶", -2.35, "tw"),
    ("wo niu", "蝸牛", -2.45, "common"),
    ("gua niu", "蝸牛", -2.55, "tw"),
    ("bu zhou", "步驟", -2.15, "common"),
    ("bu zou", "步驟", -2.25, "tw"),
    ("zan shi", "暫時", -2.05, "common"),
    ("zhan shi", "暫時", -2.20, "tw"),
    ("tui se", "褪色", -2.55, "common"),
    ("tun se", "褪色", -2.65, "tw"),
    # 1-to-Many Simplified->Traditional disambiguation phrases (HK standard forms #1)
    ("chu fa", "出發", -2.10, "common"),
    ("fa xian", "發現", -1.75, "common"),
    ("tou fa", "頭髮", -2.15, "common"),
    ("li fa", "理髮", -2.50, "common"),
    ("zhi hou", "之後", -1.70, "common"),
    ("hou mian", "後面", -2.00, "common"),
    ("huang hou", "皇后", -2.30, "common"),
    ("tai hou", "太后", -2.55, "common"),
    ("li mian", "裏面", -1.85, "hk"),
    ("li mian", "裡面", -2.25, "tw"),
    ("zhe li", "這裏", -1.75, "hk"),
    ("zhe li", "這裡", -2.15, "tw"),
    ("gong li", "公里", -2.05, "common"),
    ("lin li", "鄰里", -2.55, "common"),
    ("mian bao", "麪包", -2.20, "hk"),
    ("mian bao", "麵包", -2.25, "common"),
    ("biao mian", "表面", -2.15, "common"),
    ("qian mian", "前面", -2.00, "common"),
    ("gan jing", "乾淨", -2.20, "common"),
    ("bing gan", "餅乾", -2.40, "common"),
    ("shu gan", "樹幹", -2.65, "common"),
    ("neng gan", "能幹", -2.55, "common"),
    ("gan rao", "干擾", -2.35, "common"),
    ("ruo gan", "若干", -2.35, "common"),
    ("shu tai", "書檯", -2.50, "hk"),
    ("can tai", "餐檯", -2.55, "hk"),
    ("wu tai", "舞台", -2.15, "common"),
    ("dian tai", "電台", -2.25, "common"),
    ("tai wan", "台灣", -1.85, "common"),
    ("tai wan", "臺灣", -2.05, "tw"),
    ("yi zhi mao", "一隻貓", -2.60, "common"),
    ("liang zhi shou", "兩隻手", -2.60, "common"),
    ("zhi you", "只有", -1.75, "common"),
    ("zhi shi", "只是", -1.75, "common"),
    ("zhun bei", "準備", -1.80, "common"),
    ("biao zhun", "標準", -1.90, "common"),
    ("pi zhun", "批准", -2.30, "common"),
    ("zhun xu", "准許", -2.50, "common"),
    ("kan zhe", "看着", -2.05, "hk"),
    ("kan zhe", "看著", -2.45, "tw"),
    ("zhu ming", "著名", -2.05, "common"),
    ("zhu zuo", "著作", -2.25, "common"),
    ("wei sheng", "衞生", -2.10, "hk"),
    ("wei sheng", "衛生", -2.50, "tw"),
    ("wei xing", "衞星", -2.25, "hk"),
    ("wei xing", "衛星", -2.65, "tw"),
    ("lv xing", "旅行", -2.05, "common"),
    ("lv se", "綠色", -2.20, "common"),
    ("nv ren", "女人", -1.90, "common"),
    ("nv sheng", "女生", -2.05, "common"),
    ("zhan lve", "戰略", -2.20, "common"),
    ("nve dai", "虐待", -2.55, "common"),
    # Cantonese-accent & learner test phrases
    ("ri ben", "日本", -1.80, "common"),
    ("rong yi", "容易", -1.85, "common"),
    ("ru he", "如何", -1.80, "common"),
    ("huan ying", "歡迎", -1.95, "common"),
    ("fang xiang", "方向", -1.95, "common"),
    ("fei ji", "飛機", -2.05, "common"),
    ("tian qi", "天氣", -2.05, "common"),
    ("peng you", "朋友", -1.80, "common"),
    ("shi jian", "時間", -1.55, "common"),
    ("xue xi", "學習", -1.75, "common"),
    ("wen ti", "問題", -1.60, "common"),
    ("ni hao", "你好", -1.85, "common"),
    ("xie xie", "謝謝", -1.85, "common"),
]

# Dual-standard secondary->primary single-syllable phrase reading synthesis map.
CROSS_STRAIT_TW_TO_CN = {
    ("垃", "le"): "la",
    ("圾", "se"): "ji",
    ("酵", "xiao"): "jiao",
    ("液", "yi"): "ye",
    ("和", "han"): "he",
    ("曝", "pu"): "bao",
    ("暴", "pu"): "bao",
    ("攜", "xi"): "xie",
    ("蝸", "gua"): "wo",
    ("驟", "zou"): "zhou",
    ("暫", "zhan"): "zan",
    ("褪", "tun"): "tui",
}

# B6 high-utility Hong Kong Cantonese non-Mandarin Yale aliases (strictly non-colliding).
B6_YALE_ALIASES = {
    "yat": "jat",
    "yut": "jyut",
    "mh": "m",
    "kwok": "gwok",
    "kwan": "gwan",
    "yau": "jau",
    "yuk": "juk",
    "yap": "jap",
    "yak": "jak",
    "yam": "jam",
    "yip": "jip",
    "yik": "jik",
    "yit": "jit",
    "yim": "jim",
    "yeuk": "joek",
    "heung": "hoeng",
    "leung": "loeng",
    "cheung": "coeng",
    "seung": "soeng",
    "jeung": "zoeng",
    "keung": "koeng",
    "geung": "goeng",
    "teung": "toeng",
    "deung": "doeng",
    "neung": "noeng",
}

# Minimum base_score for Layer A expansion inside KeyPinyin.cin (keeps table crisp & <250k pairs).
LAYER_A_CIN_SCORE_FLOOR = -7.50
# Maximum active characters per B6 Cantonese rescue key (COMMON_HK_HKSCS_CHARS are always retained).
B6_MAX_CHARS_PER_KEY = 48
# Maximum characters per B4/B5 rescue key in KeyPinyin.cin (keeps table lean without dropping everyday chars).
CLASS_I_B4_B5_SCORE_FLOOR = -8.20


class FirewallError(RuntimeError):
    """Raised on any license firewall or SHA-256 verification violation."""


def assert_license_firewall() -> None:
    for name, spec in PINNED_SOURCES.items():
        lic = spec.get("license", "")
        if lic not in ALLOWED_LICENSES:
            raise FirewallError(
                f"License firewall blocked source '{name}' with license '{lic}' "
                f"(allowed: {sorted(ALLOWED_LICENSES)})"
            )
        sha = spec.get("sha256", "")
        if not re.fullmatch(r"[0-9a-f]{64}", sha):
            raise FirewallError(f"Source '{name}' lacks a valid 64-hex SHA-256 pin: {sha!r}")


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest().lower()


def is_pua_char(ch: str) -> bool:
    u = ord(ch)
    return (0xE000 <= u <= 0xF8FF) or (u >= 0xF0000)


def has_pua(text: str) -> bool:
    return any(is_pua_char(c) for c in text)


# Version-independent Unicode format (Cf) codepoint ranges (Unicode 18.0.0) so
# older Python interpreters never reject newer CJK ideographs classified as Cn.
_UNICODE_FORMAT_RANGES: tuple[tuple[int, int], ...] = (
    (0x00AD, 0x00AD),
    (0x0600, 0x0605),
    (0x061C, 0x061C),
    (0x06DD, 0x06DD),
    (0x070F, 0x070F),
    (0x0890, 0x0891),
    (0x08E2, 0x08E2),
    (0x180E, 0x180E),
    (0x200B, 0x200F),
    (0x202A, 0x202E),
    (0x2060, 0x2064),
    (0x2066, 0x206F),
    (0xFEFF, 0xFEFF),
    (0xFFF9, 0xFFFB),
    (0x110BD, 0x110BD),
    (0x110CD, 0x110CD),
    (0x13430, 0x1343F),
    (0x1BCA0, 0x1BCA3),
    (0x1D173, 0x1D17A),
    (0xE0001, 0xE0001),
    (0xE0020, 0xE007F),
)


def is_rejected_char(ch: str) -> bool:
    """Version-independently reject non-single codepoints, Cc/Cf/Cs/PUA, and noncharacters.

    Avoids host `unicodedata.category(ch)` so older Python runtimes (e.g., 3.8 / Unicode 12.1)
    do not drop valid Unicode 13–18 CJK Extension G/H/I/J ideographs classified as `Cn`.
    """
    if len(ch) != 1 or is_pua_char(ch):
        return True
    u = ord(ch)
    if u <= 0x1F or (0x7F <= u <= 0x9F):
        return True
    if 0xD800 <= u <= 0xDFFF:
        return True
    if (0xFDD0 <= u <= 0xFDEF) or ((u & 0xFFFF) in (0xFFFE, 0xFFFF)):
        return True
    return any(lo <= u <= hi for lo, hi in _UNICODE_FORMAT_RANGES)


def build_ssl_context() -> ssl.SSLContext:
    """Honor custom proxy CA bundles (SSL_CERT_FILE / CURL_CA_BUNDLE / GIT_SSL_CAINFO)."""
    for env_var in ("SSL_CERT_FILE", "CURL_CA_BUNDLE", "GIT_SSL_CAINFO"):
        ca_path = os.environ.get(env_var, "").strip()
        if ca_path and os.path.isfile(ca_path):
            return ssl.create_default_context(cafile=ca_path)
    return ssl.create_default_context()


def atomic_write_text(path: pathlib.Path, content: str) -> None:
    """Atomically write UTF-8 LF text via temp file + os.replace."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.tmp.{os.getpid()}")
    try:
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        os.replace(tmp, path)
    except Exception:
        if tmp.exists():
            tmp.unlink()
        raise


def is_cjk_ideograph(ch: str) -> bool:
    if is_rejected_char(ch):
        return False
    u = ord(ch)
    return (
        (0x4E00 <= u <= 0x9FFF)      # CJK Unified Ideographs (BMP)
        or (0x3400 <= u <= 0x4DBF)   # Extension A
        or (0x20000 <= u <= 0x2A6DF) # Extension B
        or (0x2A700 <= u <= 0x2B73F) # Extension C
        or (0x2B740 <= u <= 0x2B81F) # Extension D
        or (0x2B820 <= u <= 0x2CEAF) # Extension E
        or (0x2CEB0 <= u <= 0x2EBEF) # Extension F
        or (0x30000 <= u <= 0x3134F) # Extension G
        or (0x31350 <= u <= 0x323AF) # Extension H
        or (0x2EBF0 <= u <= 0x2EE5F) # Extension I
        or (0x323B0 <= u <= 0x3347F) # Extension J (Unicode 17/18)
    )


def is_bmp_or_hk_common(ch: str) -> bool:
    u = ord(ch)
    return (0x4E00 <= u <= 0x9FFF) or (ch in COMMON_HK_HKSCS_CHARS)


def fetch_source(cache_dir: pathlib.Path, key: str, spec: dict, seed_cache: pathlib.Path | None) -> pathlib.Path:
    dest = cache_dir / spec["relpath"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    expected = spec["sha256"]

    if dest.is_file() and sha256_file(dest) == expected:
        return dest

    if seed_cache is not None:
        candidate = seed_cache / spec["relpath"]
        if candidate.is_file() and sha256_file(candidate) == expected:
            shutil.copy2(candidate, dest)
            if sha256_file(dest) == expected:
                return dest

    print(f"[KeyPinyin] Downloading [{spec['license']}] {key} <- {spec['url']}", flush=True)
    req = urllib.request.Request(
        spec["url"],
        headers={"User-Agent": f"KeyPinyin-Builder/{VERSION}"},
    )
    tmp = dest.with_suffix(dest.suffix + ".download")
    ssl_ctx = build_ssl_context()
    try:
        with urllib.request.urlopen(req, timeout=600, context=ssl_ctx) as resp, open(tmp, "wb") as out:
            shutil.copyfileobj(resp, out, length=131072)
    except Exception as exc:
        if tmp.exists():
            tmp.unlink()
        raise FirewallError(f"Failed downloading {key} from {spec['url']}: {exc}") from exc

    actual = sha256_file(tmp)
    if actual != expected:
        tmp.unlink()
        raise FirewallError(
            f"SHA-256 mismatch for {key}: expected {expected}, got {actual}"
        )
    tmp.replace(dest)
    return dest


# ---------------------------------------------------------------------------
# Pinyin & Bopomofo Phonology Parsers
# ---------------------------------------------------------------------------

def parse_unihan_pinyin(raw: str) -> tuple[str, int] | None:
    """Parse a Unihan diacritic or ASCII-numbered Pinyin token to (canonical_ascii, tone)."""
    s = raw.strip().lower()
    if not s:
        return None
    # Strip frequency count in kHanyuPinlu e.g. 'de(98201)'
    if "(" in s:
        s = s.split("(", 1)[0]
    s = s.replace("u:", "ü")

    tone = 5
    if s and s[-1] in "12345":
        tone = int(s[-1])
        s = s[:-1]

    nfd = unicodedata.normalize("NFD", s)
    chars: list[str] = []
    i = 0
    while i < len(nfd):
        ch = nfd[i]
        if ch in ("\u0304", "\u0301", "\u030c", "\u0300"):
            if ch == "\u0304":
                tone = 1
            elif ch == "\u0301":
                tone = 2
            elif ch == "\u030c":
                tone = 3
            elif ch == "\u0300":
                tone = 4
            i += 1
            continue
        if ch == "\u0308":  # diaeresis (ü)
            if chars and chars[-1] == "u":
                chars[-1] = "v"
            i += 1
            continue
        if unicodedata.combining(ch):
            i += 1
            continue
        if "a" <= ch <= "z":
            chars.append(ch)
        i += 1

    syl = "".join(chars)
    if not syl:
        return None
    # Standardize jv/qv/xv/yv -> ju/qu/xu/yu (while preserving nv/nve/lv/lve)
    if syl[0] in ("j", "q", "x", "y") and "v" in syl:
        syl = syl.replace("v", "u")
    # Handle archaic 'r' -> 'er' only if explicitly er; reject standalone non-canonical
    if syl not in CANONICAL_413:
        return None
    return (syl, tone)


BPMF_INITIALS = {
    "ㄅ": "b", "ㄆ": "p", "ㄇ": "m", "ㄈ": "f",
    "ㄉ": "d", "ㄊ": "t", "ㄋ": "n", "ㄌ": "l",
    "ㄍ": "g", "ㄎ": "k", "ㄏ": "h",
    "ㄐ": "j", "ㄑ": "q", "ㄒ": "x",
    "ㄓ": "zh", "ㄔ": "ch", "ㄕ": "sh", "ㄖ": "r",
    "ㄗ": "z", "ㄘ": "c", "ㄙ": "s",
}
BPMF_MEDIANS = {"ㄧ": "i", "ㄨ": "u", "ㄩ": "v"}
BPMF_FINALS = {
    "ㄚ": "a", "ㄛ": "o", "ㄜ": "e", "ㄝ": "e",
    "ㄞ": "ai", "ㄟ": "ei", "ㄠ": "ao", "ㄡ": "ou",
    "ㄢ": "an", "ㄣ": "en", "ㄤ": "ang", "ㄥ": "eng",
    "ㄦ": "er",
}
BPMF_TONES = {"ˊ": 2, "ˇ": 3, "ˋ": 4, "˙": 5}


def bpmf_to_pinyin(bpmf: str) -> tuple[str, int] | None:
    """Convert a Mandarin Bopomofo syllable to (canonical_ascii_413, tone)."""
    init = ""
    med = ""
    fin = ""
    tone = 1
    for ch in bpmf.strip():
        if ch in BPMF_INITIALS:
            init = BPMF_INITIALS[ch]
        elif ch in BPMF_MEDIANS:
            med = BPMF_MEDIANS[ch]
        elif ch in BPMF_FINALS:
            fin = BPMF_FINALS[ch]
        elif ch in BPMF_TONES:
            tone = BPMF_TONES[ch]

    if not (init or med or fin):
        return None

    if not init:
        if med == "i":
            mapping = {
                "": "yi", "a": "ya", "o": "yo", "e": "ye", "ai": "ya",
                "ao": "yao", "ou": "you", "an": "yan", "en": "yin",
                "ang": "yang", "eng": "ying",
            }
            syl = mapping.get(fin, "")
        elif med == "u":
            mapping = {
                "": "wu", "a": "wa", "o": "wo", "ai": "wai", "ei": "wei",
                "an": "wan", "en": "wen", "ang": "wang", "eng": "weng",
            }
            syl = mapping.get(fin, "")
        elif med == "v":
            mapping = {
                "": "yu", "e": "yue", "an": "yuan", "en": "yun", "eng": "yong",
            }
            syl = mapping.get(fin, "")
        else:
            syl = fin
    else:
        if not med and not fin:
            if init in ("zh", "ch", "sh", "r", "z", "c", "s"):
                syl = init + "i"
            else:
                return None
        elif med == "v":
            if init in ("j", "q", "x"):
                if fin == "":
                    syl = init + "u"
                elif fin == "e":
                    syl = init + "ue"
                elif fin == "an":
                    syl = init + "uan"
                elif fin == "en":
                    syl = init + "un"
                elif fin == "eng":
                    syl = init + "iong"
                else:
                    return None
            elif init in ("n", "l"):
                if fin == "":
                    syl = init + "v"
                elif fin == "e":
                    syl = init + "ve"
                else:
                    return None
            else:
                return None
        elif med == "i":
            if fin == "":
                syl = init + "i"
            elif fin == "ou":
                syl = init + "iu"
            elif fin == "en":
                syl = init + "in"
            elif fin == "eng":
                syl = init + "ing"
            else:
                syl = init + "i" + fin
        elif med == "u":
            if fin == "":
                syl = init + "u"
            elif fin == "ei":
                syl = init + "ui"
            elif fin == "en":
                syl = init + "un"
            elif fin == "eng":
                syl = (init + "eng") if init == "f" else (init + "ong")
            else:
                syl = init + "u" + fin
        else:
            syl = init + fin

    if syl not in CANONICAL_413:
        return None
    return (syl, tone)


# Exact inverse of McBopomofo 2-byte absolute_order_string (for OpenFormosa bigrams.tsv).
_ABS_CONS = [
    "", "ㄅ", "ㄆ", "ㄇ", "ㄈ", "ㄉ", "ㄊ", "ㄋ", "ㄌ", "ㄍ", "ㄎ", "ㄏ",
    "ㄐ", "ㄑ", "ㄒ", "ㄓ", "ㄔ", "ㄕ", "ㄖ", "ㄗ", "ㄘ", "ㄙ",
]
_ABS_MED = ["", "ㄧ", "ㄨ", "ㄩ"]
_ABS_VOW = [
    "", "ㄚ", "ㄛ", "ㄜ", "ㄝ", "ㄞ", "ㄟ", "ㄠ", "ㄡ",
    "ㄢ", "ㄣ", "ㄤ", "ㄥ", "ㄦ",
]
_ABS_TONE = ["", "ˊ", "ˇ", "ˋ", "˙"]


def decode_openformosa_qstring(qstring: str) -> str | None:
    """Decode a McBopomofo 2-byte absolute_order_string sequence into space-separated Pinyin."""
    if not qstring or (len(qstring) % 2) != 0:
        return None
    syllables: list[str] = []
    for i in range(0, len(qstring), 2):
        low = ord(qstring[i]) - 48
        high = ord(qstring[i + 1]) - 48
        if not (0 <= low < 79 and 0 <= high < 79):
            return None
        order = high * 79 + low
        c = order % 22
        mv = (order // 22) % 4
        v = (order // (22 * 4)) % 14
        t = (order // (22 * 4 * 14)) % 5
        if c >= len(_ABS_CONS) or mv >= len(_ABS_MED) or v >= len(_ABS_VOW) or t >= len(_ABS_TONE):
            return None
        bpmf = _ABS_CONS[c] + _ABS_MED[mv] + _ABS_VOW[v] + _ABS_TONE[t]
        parsed = bpmf_to_pinyin(bpmf)
        if parsed is None:
            return None
        syllables.append(parsed[0])
    return " ".join(syllables) if syllables else None


# ---------------------------------------------------------------------------
# Upstream Corpus Ingestion
# ---------------------------------------------------------------------------

def parse_unihan_zip(zip_path: pathlib.Path) -> dict:
    """Parse Unihan_Readings.txt and Unihan_Variants.txt from Unihan-18.0.0.zip."""
    mandarin_cn: dict[str, list[str]] = defaultdict(list)
    mandarin_tw: dict[str, list[str]] = defaultdict(list)
    tghz: dict[str, list[str]] = defaultdict(list)
    xhc: dict[str, list[str]] = defaultdict(list)
    hanyupinyin: dict[str, list[str]] = defaultdict(list)
    pinlu_freq: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    cantonese: dict[str, list[str]] = defaultdict(list)
    trad_variants: dict[str, list[str]] = defaultdict(list)
    simp_variants: dict[str, list[str]] = defaultdict(list)

    def add_unique(store: dict[str, list[str]], ch: str, val: str) -> None:
        if val not in store[ch]:
            store[ch].append(val)

    def codepoint_to_char(cp_token: str) -> str | None:
        if not cp_token.startswith("U+"):
            return None
        cp_hex = cp_token[2:].split("<", 1)[0]
        try:
            ch = chr(int(cp_hex, 16))
        except ValueError:
            return None
        return ch if is_cjk_ideograph(ch) else None

    with zipfile.ZipFile(zip_path, "r") as zf:
        with zf.open("Unihan_Readings.txt") as f:
            for raw_line in f:
                line = raw_line.decode("utf-8").strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split("\t")
                if len(parts) < 3:
                    continue
                ch = codepoint_to_char(parts[0])
                if ch is None:
                    continue
                field, val = parts[1], parts[2]

                if field == "kMandarin":
                    toks = val.split()
                    if toks:
                        p0 = parse_unihan_pinyin(toks[0])
                        if p0:
                            add_unique(mandarin_cn, ch, p0[0])
                        if len(toks) >= 2:
                            p1 = parse_unihan_pinyin(toks[1])
                            if p1:
                                add_unique(mandarin_tw, ch, p1[0])
                        elif p0:
                            add_unique(mandarin_tw, ch, p0[0])
                elif field == "kTGHZ2013":
                    for item in val.split():
                        if ":" in item:
                            p = parse_unihan_pinyin(item.split(":", 1)[1])
                            if p:
                                add_unique(tghz, ch, p[0])
                elif field == "kXHC1983":
                    for item in val.split():
                        if ":" in item:
                            p = parse_unihan_pinyin(item.split(":", 1)[1])
                            if p:
                                add_unique(xhc, ch, p[0])
                elif field == "kHanyuPinyin":
                    for item in val.split():
                        if ":" in item:
                            for sub in item.split(":", 1)[1].split(","):
                                p = parse_unihan_pinyin(sub)
                                if p:
                                    add_unique(hanyupinyin, ch, p[0])
                elif field == "kHanyuPinlu":
                    for item in val.split():
                        m = re.match(r"^([a-zA-ZüÜ:]+[1-5]?)\((\d+)\)$", item)
                        if m:
                            p = parse_unihan_pinyin(m.group(1))
                            if p:
                                pinlu_freq[ch][p[0]] += int(m.group(2))
                elif field == "kCantonese":
                    for item in val.split():
                        syl = re.sub(r"[1-6]$", "", item.lower())
                        if re.fullmatch(r"[a-z]+", syl):
                            add_unique(cantonese, ch, syl)

        with zf.open("Unihan_Variants.txt") as f:
            for raw_line in f:
                line = raw_line.decode("utf-8").strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split("\t")
                if len(parts) < 3:
                    continue
                ch = codepoint_to_char(parts[0])
                if ch is None:
                    continue
                field, val = parts[1], parts[2]
                if field == "kTraditionalVariant":
                    for tok in val.split():
                        vch = codepoint_to_char(tok)
                        if vch and vch != ch:
                            add_unique(trad_variants, ch, vch)
                elif field == "kSimplifiedVariant":
                    for tok in val.split():
                        vch = codepoint_to_char(tok)
                        if vch and vch != ch:
                            add_unique(simp_variants, ch, vch)

    return {
        "mandarin_cn": mandarin_cn,
        "mandarin_tw": mandarin_tw,
        "tghz": tghz,
        "xhc": xhc,
        "hanyupinyin": hanyupinyin,
        "pinlu_freq": pinlu_freq,
        "cantonese": cantonese,
        "trad_variants": trad_variants,
        "simp_variants": simp_variants,
    }


def parse_mcbopomofo_base(path: pathlib.Path) -> tuple[dict[str, list[str]], set[str]]:
    """Parse BPMFBase.txt -> (char -> [canonical_pinyin...], big5_char_set)."""
    char_readings: dict[str, list[str]] = defaultdict(list)
    big5_chars: set[str] = set()
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) < 5:
                continue
            ch, bpmf, _py, _keys, charset = parts[0], parts[1], parts[2], parts[3], parts[4]
            if not is_cjk_ideograph(ch):
                continue
            if charset == "big5":
                big5_chars.add(ch)
            parsed = bpmf_to_pinyin(bpmf)
            if parsed is not None:
                syl = parsed[0]
                if syl not in char_readings[ch]:
                    char_readings[ch].append(syl)
    return char_readings, big5_chars


def parse_mcbopomofo_occ_and_excl(
    occ_path: pathlib.Path, excl_path: pathlib.Path
) -> dict[str, int]:
    """Parse phrase.occ and apply exclusion.txt subtractions."""
    raw_occ: dict[str, int] = {}
    with open(occ_path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) != 2:
                continue
            word, cnt_str = parts
            if not word or has_pua(word):
                continue
            if not all(is_cjk_ideograph(c) for c in word):
                continue
            try:
                cnt = int(cnt_str)
            except ValueError:
                continue
            raw_occ[word] = max(raw_occ.get(word, 0), cnt)

    adjusted = dict(raw_occ)
    with open(excl_path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split("\t")
            if len(parts) != 2:
                continue
            piece, super_phrase = parts[0].strip(), parts[1].strip()
            if piece in adjusted and super_phrase in raw_occ:
                adjusted[piece] = max(1, adjusted[piece] - raw_occ[super_phrase])
    return adjusted


def parse_yuetyam_jyutping(
    path: pathlib.Path,
) -> tuple[dict[str, int], dict[str, list[str]], list[tuple[str, int]]]:
    """
    Parse yuetyam_jyutping.txt (ordered by HK frequency).
    Returns:
      - hk_char_rank: single char -> best 1-based rank
      - canto_readings: single char -> [toneless_jyutping...]
      - hk_phrases: [(phrase, rank)...] for 2..6 char CJK phrases
    """
    hk_char_rank: dict[str, int] = {}
    canto_readings: dict[str, list[str]] = defaultdict(list)
    hk_phrases: list[tuple[str, int]] = []
    seen_phrases: set[str] = set()

    with open(path, "r", encoding="utf-8") as f:
        for rank, line in enumerate(f, start=1):
            parts = line.strip().split("\t")
            if len(parts) < 2:
                continue
            word, jp = parts[0].strip(), parts[1].strip()
            if not word or has_pua(word) or not all(is_cjk_ideograph(c) for c in word):
                continue
            if len(word) == 1:
                if word not in hk_char_rank:
                    hk_char_rank[word] = rank
                syl = re.sub(r"[1-6]$", "", jp.split()[0].lower())
                if re.fullmatch(r"[a-z]+", syl) and syl not in canto_readings[word]:
                    canto_readings[word].append(syl)
            elif 2 <= len(word) <= 6:
                if word not in seen_phrases:
                    seen_phrases.add(word)
                    hk_phrases.append((word, rank))
    return hk_char_rank, canto_readings, hk_phrases


def normalize_stroke_code(raw: str) -> str | None:
    if not raw or len(raw) > 64:
        return None
    mapping = {
        "w": "h", "h": "h", "1": "h",
        "s": "s", "2": "s",
        "a": "p", "p": "p", "3": "p",
        "d": "n", "n": "n", "4": "n",
        "z": "z", "5": "z",
    }
    out = []
    for ch in raw.lower():
        mapped = mapping.get(ch)
        if mapped is None:
            return None
        out.append(mapped)
    return "".join(out)


def parse_yuetyam_strokes(path: pathlib.Path) -> dict[str, str]:
    """Parse stroke.txt and normalize wsadz -> hspnz."""
    strokes: dict[str, str] = {}
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split("\t")
            if len(parts) < 2:
                continue
            ch, raw_code = parts[0].strip(), parts[1].strip()
            if not is_cjk_ideograph(ch):
                continue
            code = normalize_stroke_code(raw_code)
            if code and ch not in strokes:
                strokes[ch] = code
    return strokes


# ---------------------------------------------------------------------------
# Syllable Routing Synthesis (Class I: B3..B6, Class II: B1, B2, Layer A)
# ---------------------------------------------------------------------------

def build_syllable_routing(
    b6_canto_keys: set[str],
) -> list[dict]:
    """
    Build deterministic syllable routing table strictly enforcing:
      - Class I (B3, B4, B5, B6) disjoint from CANONICAL_413 (0.00% collision)
      - B6 strictly disjoint from CANONICAL_413 U B3 U B4 U B5 and dag_scope=single_token_only
      - Class II (B1, B2, Layer A) strictly within CANONICAL_413
      - Primary-only Layer A coda mergers (zero chaining with initial mergers)
    """
    routes: list[dict] = []
    seen_pairs: set[tuple[str, str]] = set()
    class1_keys: set[str] = set()

    def add_route(
        inp: str,
        canon: str,
        bucket: str,
        tier: int,
        penalty: float,
        dag_scope: str,
        hint: str,
    ) -> None:
        if (inp, canon) in seen_pairs:
            return
        seen_pairs.add((inp, canon))
        routes.append({
            "input_key": inp,
            "canonical_syllable": canon,
            "bucket": bucket,
            "tier": tier,
            "penalty": penalty,
            "dag_scope": dag_scope,
            "rescue_hint": hint,
        })

    # --- B1: Exact 413 Canonical Mandarin syllables (Tier 0, 0.00, continuous, no hint) ---
    for syl in sorted(CANONICAL_413):
        add_route(syl, syl, "B1", 0, 0.00, "continuous", "")

    # --- B2: Colliding unmarked ü (nu->nv, lu->lv) in Tier 0 (continuous) ---
    add_route("nu", "nv", "B2", 0, -0.20, "continuous", "nv")
    add_route("lu", "lv", "B2", 0, -0.30, "continuous", "lv")

    # --- Class I B3: Zero-collision un-contracted 1958 finals + ü/v/yu variants (Tier 0, 0.00) ---
    b3_map: dict[str, str] = {}
    # 12 -uei -> -ui
    for init in ("d", "t", "g", "k", "h", "zh", "ch", "sh", "r", "z", "c", "s"):
        b3_map[f"{init}uei"] = f"{init}ui"
    # 7 -iou -> -iu
    for init in ("m", "d", "n", "l", "j", "q", "x"):
        b3_map[f"{init}iou"] = f"{init}iu"
    # 13+1 -uen -> -un
    for init in ("d", "t", "n", "l", "g", "k", "h", "zh", "ch", "sh", "r", "z", "c", "s"):
        if f"{init}un" in CANONICAL_413:
            b3_map[f"{init}uen"] = f"{init}un"
    # 6 zero-initial un-contracted
    b3_map.update({
        "iou": "you",
        "uei": "wei",
        "uen": "wen",
        "iang": "yang",
        "uang": "wang",
        "ueng": "weng",
    })
    # ü / v / passport yu non-colliding variants
    b3_map.update({
        "lue": "lve",
        "nue": "nve",
        "lyu": "lv",
        "nyu": "nv",
        "lyue": "lve",
        "nyue": "nve",
        "jv": "ju",
        "qv": "qu",
        "xv": "xu",
        "yv": "yu",
        "jve": "jue",
        "qve": "que",
        "xve": "xue",
        "yve": "yue",
        "jvan": "juan",
        "qvan": "quan",
        "xvan": "xuan",
        "yvan": "yuan",
        "jvn": "jun",
        "qvn": "qun",
        "xvn": "xun",
        "yvn": "yun",
    })
    for inp, target in sorted(b3_map.items()):
        assert inp not in CANONICAL_413, f"B3 key collides with CANONICAL_413: {inp}"
        assert target in CANONICAL_413, f"B3 target not canonical: {target}"
        class1_keys.add(inp)
        add_route(inp, target, "B3", 0, 0.00, "continuous", target)

    # --- Class I B4: Empty phonological slots & non-colliding Tongyong/Wade-Giles (Tier 0, -0.10) ---
    b4_map: dict[str, str] = {}

    # Empty palatal/sibilant slots: {z,c,s,zh,ch,sh} + palatal finals -> {j,q,x}
    palatal_finals = [
        ("ia", "ia"), ("ie", "ie"), ("iao", "iao"), ("iu", "iu"),
        ("ian", "ian"), ("in", "in"), ("iang", "iang"), ("ing", "ing"),
        ("iong", "iong"), ("yu", "u"), ("yue", "ue"), ("yuan", "uan"), ("yun", "un"),
    ]
    for src_init, dst_init in (
        ("z", "j"), ("zh", "j"),
        ("c", "q"), ("ch", "q"),
        ("s", "x"), ("sh", "x"),
    ):
        for fin_in, fin_out in palatal_finals:
            inp = src_init + fin_in
            target = dst_init + fin_out
            if target in CANONICAL_413 and inp not in CANONICAL_413 and inp not in class1_keys:
                b4_map[inp] = target

    # Reverse empty palatal slots: {j,q,x} + retroflex/flat finals -> {zh,ch,sh}
    non_palatal_finals = ("a", "e", "ai", "ei", "ao", "ou", "an", "en", "ang", "eng", "ong")
    for src_init, dst_init in (("j", "zh"), ("q", "ch"), ("x", "sh")):
        for fin in non_palatal_finals:
            inp = src_init + fin
            target = dst_init + fin
            if target in CANONICAL_413 and inp not in CANONICAL_413 and inp not in class1_keys:
                b4_map[inp] = target

    # 13 empty medial -u- drop -o slots -> -uo
    for init in ("d", "t", "n", "g", "k", "h", "z", "c", "s", "zh", "ch", "sh", "r"):
        inp = init + "o"
        target = init + "uo"
        assert inp not in CANONICAL_413, f"Empty -o slot collides: {inp}"
        b4_map[inp] = target

    # Tongyong jh* -> zh*
    for syl in sorted(CANONICAL_413):
        if syl.startswith("zh"):
            inp = "jh" + syl[2:]
            if inp not in CANONICAL_413 and inp not in class1_keys:
                b4_map[inp] = syl

    # Non-colliding Tongyong / Wade-Giles / HK textbook forms
    tw_wg_extras = {
        "jhih": "zhi", "zhih": "zhi", "chih": "chi", "shih": "shi",
        "rih": "ri", "zih": "zi", "cih": "ci", "sih": "si",
        "dung": "dong", "tung": "tong", "nung": "nong", "lung": "long",
        "gung": "gong", "kung": "kong", "hung": "hong", "jhung": "zhong",
        "zhung": "zhong", "chung": "chong", "rung": "rong", "zung": "zong",
        "cung": "cong", "sung": "song", "yung": "yong",
        "jiung": "jiong", "qiung": "qiong", "xiung": "xiong",
        "jyong": "jiong", "cyong": "qiong", "syong": "xiong",
        "tsai": "cai", "tsao": "cao", "tsan": "can", "tsang": "cang",
        "tse": "ce", "tsen": "cen", "tseng": "ceng", "tso": "cuo",
        "tsou": "cou", "tsu": "cu", "tsuan": "cuan", "tsui": "cui",
        "tsun": "cun", "tsung": "cong",
        "tzu": "zi", "tzai": "zai", "tzao": "zao", "tzan": "zan",
        "tzang": "zang", "tze": "ze", "tzen": "zen", "tzeng": "zeng",
        "tzo": "zuo", "tzou": "zou", "tzuan": "zuan", "tzui": "zui",
        "tzun": "zun", "tzung": "zong",
        "hsi": "xi", "hsia": "xia", "hsian": "xian", "hsiang": "xiang",
        "hsiao": "xiao", "hsieh": "xie", "hsien": "xian", "hsin": "xin",
        "hsing": "xing", "hsiung": "xiong", "hsiu": "xiu", "hsu": "xu",
        "hsuan": "xuan", "hsueh": "xue", "hsun": "xun",
        "shieh": "xie", "chieh": "jie", "tien": "tian", "lien": "lian",
        "nien": "nian", "pien": "pian", "mien": "mian", "bien": "bian",
        "jien": "jian", "qien": "qian", "xien": "xian", "yen": "yan",
        "yai": "ya",
    }
    for inp, target in tw_wg_extras.items():
        if target in CANONICAL_413 and inp not in CANONICAL_413 and inp not in class1_keys:
            b4_map.setdefault(inp, target)

    for inp, target in sorted(b4_map.items()):
        assert inp not in CANONICAL_413 and inp not in class1_keys
        class1_keys.add(inp)
        add_route(inp, target, "B4", 0, -0.10, "continuous", target)

    # --- Class I B5: Dead-end motor transposition slips (Tier 0, -0.15, continuous) ---
    b5_map: dict[str, str] = {}
    for syl in sorted(CANONICAL_413):
        if syl.endswith("ing"):
            cand = syl[:-3] + "ign"
            if cand not in CANONICAL_413 and cand not in class1_keys:
                b5_map.setdefault(cand, syl)
        elif syl.endswith("ang"):
            cand = syl[:-3] + "agn"
            if cand not in CANONICAL_413 and cand not in class1_keys:
                b5_map.setdefault(cand, syl)
        elif syl.endswith("ong"):
            cand = syl[:-3] + "ogn"
            if cand not in CANONICAL_413 and cand not in class1_keys:
                b5_map.setdefault(cand, syl)
        elif syl.endswith("eng"):
            cand = syl[:-3] + "egn"
            if cand not in CANONICAL_413 and cand not in class1_keys:
                b5_map.setdefault(cand, syl)
        elif syl.endswith("ian") and len(syl) > 3:
            cand = syl[:-3] + "ain"
            if cand not in CANONICAL_413 and cand not in class1_keys:
                b5_map.setdefault(cand, syl)
        elif syl.endswith("iao") and len(syl) > 3:
            cand = syl[:-3] + "aio"
            if cand not in CANONICAL_413 and cand not in class1_keys:
                b5_map.setdefault(cand, syl)
        elif syl.endswith("uan") and len(syl) > 3:
            cand = syl[:-3] + "aun"
            if cand not in CANONICAL_413 and cand not in class1_keys:
                b5_map.setdefault(cand, syl)
    # Palatal -iuan slips (jiuan -> juan, etc.)
    for init in ("j", "q", "x", "y"):
        cand = f"{init}iuan"
        target = f"{init}uan"
        if cand not in CANONICAL_413 and cand not in class1_keys:
            b5_map.setdefault(cand, target)

    for inp, target in sorted(b5_map.items()):
        assert inp not in CANONICAL_413 and inp not in class1_keys
        class1_keys.add(inp)
        add_route(inp, target, "B5", 0, -0.15, "continuous", target)

    # --- Class I B6: Cantonese non-Mandarin escape hatches (Tier 0, -0.20, single_token_only) ---
    for ckey in sorted(b6_canto_keys):
        if ckey in CANONICAL_413 or ckey in class1_keys:
            continue
        class1_keys.add(ckey)
        # canonical_syllable is the B6 key itself (characters carry their own Putonghua rescue_hint)
        add_route(ckey, ckey, "B6", 0, -0.20, "single_token_only", "")

    # --- Class II Layer A: Colliding 1-hop accent mergers (Tier 1, continuous) ---
    # 1. 1-hop Initial mergers (-0.18)
    initial_pairs = [
        ("zh", "z"), ("z", "zh"),
        ("ch", "c"), ("c", "ch"),
        ("sh", "s"), ("s", "sh"),
        ("n", "l"), ("l", "n"),
        ("f", "hu"), ("hu", "f"),
        ("r", "y"), ("y", "r"),
    ]
    for syl in sorted(CANONICAL_413):
        for src_p, dst_p in initial_pairs:
            if syl.startswith(src_p):
                rest = syl[len(src_p):]
                # Prevent 'zh' from matching 'z' prefix rule
                if src_p in ("z", "c", "s") and rest.startswith("h"):
                    continue
                # Prevent 'hu' rule from firing incorrectly on 'h' alone
                if src_p == "f" and dst_p == "hu":
                    # f+a->hua, f+an->huan, f+ang->huang, f+ei->hui, f+en->hun, f+u->hu
                    f_to_hu = {
                        "fa": "hua", "fan": "huan", "fang": "huang",
                        "fei": "hui", "fen": "hun", "fu": "hu",
                    }
                    target = f_to_hu.get(syl)
                elif src_p == "hu" and dst_p == "f":
                    hu_to_f = {
                        "hua": "fa", "huan": "fan", "huang": "fang",
                        "hui": "fei", "hun": "fen", "hu": "fu",
                    }
                    target = hu_to_f.get(syl)
                else:
                    target = dst_p + rest
                if target and target != syl and target in CANONICAL_413:
                    add_route(syl, target, "LayerA_Init", 1, -0.18, "continuous", target)

    # One-way Cantonese 尖音 learner rescues (zi->ji, ci->qi, si->xi).
    # Retroflex/flat pairs (z/zh, c/ch, s/sh) are already handled by initial_pairs;
    # non-phonological retroflex<->palatal cross-links (ji<->zhi, qi<->chi, xi<->shi) are excluded.
    bare_i_groups = [
        ("zi", "ji"),
        ("ci", "qi"),
        ("si", "xi"),
    ]
    for src, dst in bare_i_groups:
        add_route(src, dst, "LayerA_Init", 1, -0.18, "continuous", dst)

    # 2. Primary-only 1-hop Coda mergers & -uan <- -an (-0.24; zero chaining with initials)
    for syl in sorted(CANONICAL_413):
        coda_targets: list[str] = []
        if syl.endswith("in") and not syl.endswith("ing"):
            coda_targets.append(syl + "g")
        elif syl.endswith("ing"):
            coda_targets.append(syl[:-1])
        elif syl.endswith("en") and not syl.endswith("eng") and not syl.endswith("uen"):
            coda_targets.append(syl + "g")
        elif syl.endswith("eng"):
            coda_targets.append(syl[:-1])
        elif syl.endswith("an") and not syl.endswith("ang"):
            coda_targets.append(syl + "g")
            # Cantonese medial -u- drop: typing -an rescues -uan (e.g. gan->guan, han->huan, san->suan)
            if len(syl) >= 3 and not syl.endswith("ian") and not syl.endswith("uan"):
                coda_targets.append(syl[:-2] + "uan")
            elif syl.endswith("ian") and syl[:-3] in ("j", "q", "x"):
                coda_targets.append(syl[:-3] + "uan")
            elif syl == "yan":
                coda_targets.append("yuan")
        elif syl.endswith("ang"):
            coda_targets.append(syl[:-1])

        for target in coda_targets:
            if target != syl and target in CANONICAL_413:
                add_route(syl, target, "LayerA_Coda", 1, -0.24, "continuous", target)

    routes.sort(key=lambda r: (r["input_key"], r["tier"], -r["penalty"], r["canonical_syllable"]))
    return routes


def is_b6_cantonese_candidate(syl: str) -> bool:
    """Return True if syl has non-Mandarin Cantonese phonotactics eligible for B6."""
    if not re.fullmatch(r"[a-z]{1,6}", syl):
        return False
    if syl in CANONICAL_413:
        return False
    if syl in ("m", "mh", "ng"):
        return True
    if syl.endswith(("p", "t", "k", "m")):
        return True
    if "aa" in syl or "oe" in syl or "eo" in syl or "au" in syl or "oi" in syl:
        return True
    if syl.startswith(("gw", "kw", "ng")):
        return True
    if syl in ("ziu", "ciu", "siu", "hiu", "kiu", "giu", "piu", "biu", "fiu"):
        return True
    return False


def select_b6_candidates(cmap: dict[str, float]) -> list[tuple[str, float]]:
    """Select top B6 candidates while guaranteeing every COMMON_HK_HKSCS_CHARS entry is retained."""
    ordered = sorted(cmap.items(), key=lambda kv: (-kv[1], ord(kv[0])))
    selected = ordered[:B6_MAX_CHARS_PER_KEY]
    seen = {ch for ch, _sc in selected}
    for ch, sc in ordered[B6_MAX_CHARS_PER_KEY:]:
        if ch in COMMON_HK_HKSCS_CHARS and ch not in seen:
            selected.append((ch, sc))
            seen.add(ch)
    return selected


# ---------------------------------------------------------------------------
# Main Compilation Pipeline
# ---------------------------------------------------------------------------

def compile_keypinyin(
    cache_dir: pathlib.Path,
    cin_output: pathlib.Path,
    dist_dir: pathlib.Path,
    seed_cache: pathlib.Path | None = None,
) -> dict:
    assert_license_firewall()

    # 1. Fetch & SHA-256 verify all 8 pinned upstream sources
    paths: dict[str, pathlib.Path] = {}
    for key, spec in PINNED_SOURCES.items():
        paths[key] = fetch_source(cache_dir, key, spec, seed_cache)

    # 2. Parse upstream corpora
    unihan = parse_unihan_zip(paths["unihan_18"])
    mc_char_readings, bpmf_big5_chars = parse_mcbopomofo_base(paths["mc_base"])
    mc_occ = parse_mcbopomofo_occ_and_excl(paths["mc_occ"], paths["mc_exclusion"])
    hk_char_rank, yuetyam_canto, yuetyam_phrases = parse_yuetyam_jyutping(paths["yuetyam_jyutping"])
    strokes = parse_yuetyam_strokes(paths["yuetyam_stroke"])

    # Identify Simplified-only forms using Unihan kTraditionalVariant + BPMF Big5 whitelist
    trad_keep = (bpmf_big5_chars | COMMON_HK_HKSCS_CHARS) - EXPLICIT_SIMPLIFIED_DEMOTE
    simplified_only_chars: set[str] = set(EXPLICIT_SIMPLIFIED_DEMOTE)
    for ch, tlist in unihan["trad_variants"].items():
        if tlist and ch not in trad_keep:
            simplified_only_chars.add(ch)

    # Compute total occurrence denominator for log10 base scoring
    total_char_occ = sum(cnt for w, cnt in mc_occ.items() if len(w) == 1)
    total_char_occ = max(total_char_occ, 1_000_000)

    # Build attested modern Mandarin reading sets per character BEFORE inheriting kHanyuPinlu,
    # so 1-to-many kSimplifiedVariant merges (发->發/髮, 干->乾/幹, 脏->髒/臟, etc.) never
    # copy a homograph's dominant reading count onto a distinct Traditional character.
    attested_modern_by_char: dict[str, set[str]] = defaultdict(set)
    for ch in set(unihan["mandarin_cn"]) | set(unihan["tghz"]) | set(unihan["xhc"]) | set(unihan["mandarin_tw"]) | set(mc_char_readings):
        s_set: set[str] = set()
        for src_dict in (unihan["mandarin_cn"], unihan["tghz"], unihan["xhc"]):
            s_set.update(src_dict.get(ch, ()))
        if not s_set:
            s_set.update(unihan["mandarin_tw"].get(ch, ()))
            s_set.update(mc_char_readings.get(ch, ()))
        if s_set:
            attested_modern_by_char[ch] = s_set

    simp_to_trad_owners: dict[str, set[str]] = defaultdict(set)
    for trad_ch, slist in unihan["simp_variants"].items():
        for simp_ch in slist:
            if simp_ch != trad_ch:
                simp_to_trad_owners[simp_ch].add(trad_ch)

    inherited_pinlu: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for ch, pmap in unihan["pinlu_freq"].items():
        for syl, cnt in pmap.items():
            inherited_pinlu[ch][syl] += cnt
    for trad_ch, slist in unihan["simp_variants"].items():
        trad_modern = attested_modern_by_char.get(trad_ch, set())
        for simp_ch in slist:
            if simp_ch == trad_ch or simp_ch not in unihan["pinlu_freq"]:
                continue
            other_owners = simp_to_trad_owners[simp_ch] - {trad_ch}
            for syl, cnt in unihan["pinlu_freq"][simp_ch].items():
                if syl not in trad_modern:
                    continue
                # Skip if another distinct Traditional character sharing simp_ch also owns syl
                if any(syl in attested_modern_by_char.get(ot, set()) for ot in other_owners):
                    continue
                inherited_pinlu[trad_ch][syl] += cnt

    # 3. Assemble Canonical Character-Reading Table (B1 & B2)
    # Key: (syl, ch) -> dict(score, bucket, tier, source, rescue_hint)
    char_entries: dict[tuple[str, str], dict] = {}
    all_chars: set[str] = set()
    for d in (
        unihan["mandarin_cn"], unihan["mandarin_tw"], unihan["tghz"],
        unihan["xhc"], unihan["hanyupinyin"], mc_char_readings,
    ):
        all_chars.update(d.keys())
    all_chars.update(HK_COLLOQUIAL_B1.keys())

    # Primary B1 reading & modern reading set per character
    primary_b1_reading: dict[str, str] = {}
    modern_cn_readings: dict[str, set[str]] = defaultdict(set)
    for ch, (syl, _) in HK_COLLOQUIAL_B1.items():
        primary_b1_reading[ch] = syl
    for ch, b1_s, _b2_s in CROSS_STRAIT_ANCHORS:
        primary_b1_reading[ch] = b1_s

    def base_char_score(ch: str) -> float:
        occ = mc_occ.get(ch, 0)
        hk_rank = hk_char_rank.get(ch)
        if occ > 0:
            s_mc = math.log10((occ + 1.0) / (total_char_occ * 0.25))
            s_mc = max(-7.2, min(-1.4, s_mc))
        else:
            s_mc = -8.2

        if hk_rank is not None:
            # Smooth log-rank HK calibration: rank 1 -> -1.5, rank 1000 -> -3.9, rank 10000 -> -5.5
            s_hk = max(-7.5, -1.5 - 1.05 * math.log10(hk_rank + 1.0))
        else:
            s_hk = -8.5

        if occ > 0 and hk_rank is not None:
            score = 0.60 * max(s_mc, s_hk) + 0.40 * min(s_mc, s_hk)
        elif occ > 0:
            score = s_mc - 0.15
        elif hk_rank is not None:
            score = s_hk - 0.10
        else:
            # Fallback to Unihan pinlu frequency for rare/classical chars
            ptot = sum(inherited_pinlu.get(ch, {}).values())
            if ptot > 0:
                score = max(-8.4, min(-4.8, -8.4 + 0.85 * math.log10(ptot + 1.0)))
            elif ch in bpmf_big5_chars:
                score = -7.8
            elif is_bmp_or_hk_common(ch):
                score = -8.6
            else:
                score = -9.2

        if ch in simplified_only_chars:
            score -= 4.5
        return round(score, 4)

    def upsert_char(
        syl: str,
        ch: str,
        score: float,
        bucket: str,
        tier: int,
        source: str,
        rescue_hint: str,
    ) -> None:
        if syl not in CANONICAL_413 or not is_cjk_ideograph(ch):
            return
        k = (syl, ch)
        prev = char_entries.get(k)
        if prev is None:
            char_entries[k] = {
                "syllable": syl,
                "char": ch,
                "score": score,
                "bucket": bucket,
                "tier": tier,
                "source": source,
                "rescue_hint": rescue_hint,
            }
        else:
            # Keep strictly better (lower) tier, or higher score within same tier
            if tier < prev["tier"] or (tier == prev["tier"] and score > prev["score"]):
                prev["score"] = score
                prev["bucket"] = bucket
                prev["tier"] = tier
                prev["source"] = source
                if bucket == "B1":
                    prev["rescue_hint"] = ""
                elif rescue_hint:
                    prev["rescue_hint"] = rescue_hint

    for ch in sorted(all_chars):
        if not is_cjk_ideograph(ch):
            continue
        bscore = base_char_score(ch)
        is_common_plane = is_bmp_or_hk_common(ch) and (ch not in simplified_only_chars)
        base_tier = 0 if is_common_plane else 2

        cn_list: list[str] = []
        for src_dict in (unihan["mandarin_cn"], unihan["tghz"], unihan["xhc"]):
            for s in src_dict.get(ch, ()):
                if s not in cn_list:
                    cn_list.append(s)

        tw_list: list[str] = []
        for src_dict in (unihan["mandarin_tw"], mc_char_readings):
            for s in src_dict.get(ch, ()):
                if s not in tw_list:
                    tw_list.append(s)

        rare_list: list[str] = []
        for s in unihan["hanyupinyin"].get(ch, ()):
            if s not in cn_list and s not in tw_list and s not in rare_list:
                rare_list.append(s)

        if not cn_list and tw_list:
            cn_list = list(tw_list)

        for s in cn_list:
            modern_cn_readings[ch].add(s)

        if ch not in primary_b1_reading:
            if cn_list:
                primary_b1_reading[ch] = cn_list[0]
            elif rare_list:
                primary_b1_reading[ch] = rare_list[0]

        pinlu_map = inherited_pinlu.get(ch, {})
        pinlu_max = max(pinlu_map.values(), default=0)

        # B1 primary / shared readings
        for idx, syl in enumerate(cn_list):
            reading_pen = 0.0
            if (ch, syl) in DUAL_PRIMARY_POLYPHONES:
                reading_pen = 0.0
            elif idx > 0:
                if pinlu_max > 0:
                    ratio = (pinlu_map.get(syl, 0) + 1.0) / (pinlu_max + 1.0)
                    reading_pen = max(-0.85, 0.55 * math.log10(ratio))
                else:
                    reading_pen = -0.45 * min(idx, 3)
            upsert_char(
                syl, ch, round(bscore + reading_pen, 4),
                "B1", base_tier, "unihan+mcbopomofo", "",
            )

        # B2 secondary standard variant readings (not in primary cn_list; penalized below native B1)
        cn_set = set(cn_list)
        main_hint = primary_b1_reading.get(ch, "")
        for idx, syl in enumerate(tw_list):
            if syl in cn_set:
                continue
            b2_pen = -0.90 if cn_set else -0.25
            upsert_char(
                syl, ch, round(bscore + b2_pen - 0.20 * min(idx, 2), 4),
                "B2", base_tier, "mcbopomofo_tw", main_hint,
            )

        # Archaic / secondary Unihan kHanyuPinyin-only readings strictly isolated to Tier 3
        # (unless the character has zero modern readings and is non-BMP/rare -> Tier 2)
        has_modern = bool(cn_list or tw_list)
        for idx, syl in enumerate(rare_list):
            rare_tier = 3 if (has_modern or is_common_plane) else 2
            rare_pen = -3.50 if has_modern else -1.40
            upsert_char(
                syl, ch, round(bscore + rare_pen - 0.20 * min(idx, 3), 4),
                "B1", rare_tier, "unihan_rare", "",
            )

    # Inject explicit HK colloquial & HKSCS characters under their Mandarin Putonghua B1 readings
    for ch, (syl, min_score) in HK_COLLOQUIAL_B1.items():
        cur = char_entries.get((syl, ch))
        sc = max(min_score, cur["score"]) if cur else min_score
        upsert_char(syl, ch, round(sc, 4), "B1", 0, "keypinyin_hk", "")
        if ch not in CANTO_ONLY_PARTICLES and not modern_cn_readings[ch]:
            modern_cn_readings[ch].add(syl)
    for ch, syl, min_score in HK_COLLOQUIAL_EXTRA_B1:
        upsert_char(syl, ch, min_score, "B1", 0, "keypinyin_hk", "")
    for ch, syl, min_score, hint in HK_COLLOQUIAL_CANTO_B2:
        upsert_char(syl, ch, min_score, "B2", 0, "keypinyin_hk_canto", hint)

    # Enforce explicit dual-standard B1 + B2 anchors
    for ch, b1_s, b2_s in CROSS_STRAIT_ANCHORS:
        sc = max(base_char_score(ch), -4.2)
        upsert_char(b1_s, ch, round(sc, 4), "B1", 0, "keypinyin_cross_strait", "")
        upsert_char(b2_s, ch, round(sc - 0.25, 4), "B2", 0, "keypinyin_cross_strait_tw", b1_s)

    # Ensure HK standard 着 carries an attested B1 reading on zhao (着急/睡着/着火)
    if ("zhao", "着") not in char_entries:
        upsert_char("zhao", "着", round(base_char_score("着"), 4), "B1", 0, "keypinyin_hk", "")
    elif char_entries[("zhao", "着")]["bucket"] != "B1" or char_entries[("zhao", "着")]["tier"] != 0:
        upsert_char("zhao", "着", round(base_char_score("着"), 4), "B1", 0, "keypinyin_hk", "")

    # 4. Apply Hong Kong Traditional Orthography & Core Candidate Hygiene Guards
    # Group by syllable for bucket-local adjustments (including B6 Cantonese rescues)
    by_syl: dict[str, dict[str, dict]] = defaultdict(dict)
    for (syl, ch), rec in char_entries.items():
        by_syl[syl][ch] = rec

    # 4a. Strict HK Preference Pairs: peak -> HK standard, CAP demoted variant at peak - 1.25
    # (NEVER boost an already lower-scoring Tier 2 simplified/archaic character upward.)
    for demoted_ch, hk_std_ch, restrict_syls in HK_STRICT_PREFERENCE_PAIRS:
        for syl, cmap in by_syl.items():
            if restrict_syls is not None and syl not in restrict_syls:
                continue
            if demoted_ch in cmap and hk_std_ch in cmap:
                r_dem = cmap[demoted_ch]
                r_std = cmap[hk_std_ch]
                peak = max(r_dem["score"], r_std["score"])
                r_std["score"] = round(peak, 4)
                cap = round(max(-9.5, peak - 1.25), 4)
                if r_dem["score"] > cap:
                    r_dem["score"] = cap
                # Ensure hk_std_ch is never in a worse tier than demoted_ch
                if r_std["tier"] > r_dem["tier"]:
                    r_std["tier"] = r_dem["tier"]

    # 4a-bis. Soft HK Preference Pairs (e.g. 群 > 羣 by 0.25 log10 on qun)
    for secondary_ch, hk_primary_ch, gap in HK_SOFT_PREFERENCE_PAIRS:
        for syl, cmap in by_syl.items():
            if secondary_ch in cmap and hk_primary_ch in cmap:
                r_sec = cmap[secondary_ch]
                r_pri = cmap[hk_primary_ch]
                peak = max(r_sec["score"], r_pri["score"])
                r_pri["score"] = round(peak, 4)
                cap = round(max(-9.5, peak - gap), 4)
                if r_sec["score"] > cap:
                    r_sec["score"] = cap
                if r_pri["tier"] > r_sec["tier"]:
                    r_pri["tier"] = r_sec["tier"]

    # 4b. Co-standard HK Parity Pairs: within 0.05 log10
    for primary_ch, secondary_ch in HK_COSTANDARD_PARITY_PAIRS:
        for syl, cmap in by_syl.items():
            if primary_ch in cmap and secondary_ch in cmap:
                r1 = cmap[primary_ch]
                r2 = cmap[secondary_ch]
                peak = max(r1["score"], r2["score"])
                r1["score"] = round(peak, 4)
                r2["score"] = round(peak - 0.05, 4)
                best_t = min(r1["tier"], r2["tier"])
                r1["tier"] = best_t
                r2["tier"] = best_t

    # 4c. Core single-char UX anchors: 回 #1 on hui, 幸 on xing Page 1 (<= #9), 麼 <= #6 on me/mo
    if "hui" in by_syl and "回" in by_syl["hui"]:
        top_hui = max(
            (r["score"] for c, r in by_syl["hui"].items() if c != "回" and r["tier"] == 0),
            default=-2.0,
        )
        by_syl["hui"]["回"]["score"] = round(max(by_syl["hui"]["回"]["score"], top_hui + 0.05), 4)
        by_syl["hui"]["回"]["tier"] = 0
        by_syl["hui"]["回"]["bucket"] = "B1"
        by_syl["hui"]["回"]["rescue_hint"] = ""

    if "xing" in by_syl and "幸" in by_syl["xing"]:
        t0_scores = sorted(
            (r["score"] for c, r in by_syl["xing"].items() if c != "幸" and r["tier"] == 0),
            reverse=True,
        )
        if len(t0_scores) >= 7:
            target_floor = t0_scores[6] + 0.02  # guarantees rank <= 8 (Page 1)
            by_syl["xing"]["幸"]["score"] = round(max(by_syl["xing"]["幸"]["score"], target_floor), 4)
        by_syl["xing"]["幸"]["tier"] = 0

    for target_syl in ("me", "mo"):
        if target_syl in by_syl and "麼" in by_syl[target_syl]:
            t0_scores = sorted(
                (r["score"] for c, r in by_syl[target_syl].items() if c != "麼" and r["tier"] == 0),
                reverse=True,
            )
            if len(t0_scores) >= 5:
                target_floor = t0_scores[4] + 0.02  # guarantees rank <= 6
                by_syl[target_syl]["麼"]["score"] = round(
                    max(by_syl[target_syl]["麼"]["score"], target_floor), 4
                )
            by_syl[target_syl]["麼"]["tier"] = 0
            by_syl[target_syl]["麼"]["bucket"] = "B1"
            by_syl[target_syl]["麼"]["rescue_hint"] = ""

    # 5. Assemble B6 Cantonese Non-Mandarin Escape Keys (CC0-1.0 yuetyam + Unicode-3.0 kCantonese)
    b6_chars_by_key: dict[str, dict[str, float]] = defaultdict(dict)
    for ch, jp_list in yuetyam_canto.items():
        if ch in simplified_only_chars or not is_bmp_or_hk_common(ch):
            continue
        rank = hk_char_rank.get(ch, 50000)
        sc = max(-7.2, -1.5 - 1.05 * math.log10(rank + 1.0))
        for jp in jp_list:
            if is_b6_cantonese_candidate(jp):
                prev = b6_chars_by_key[jp].get(ch, -99.0)
                if sc > prev:
                    b6_chars_by_key[jp][ch] = round(sc, 4)

    # Supplement with Unihan kCantonese for active HK chars (e.g., 𨋢 -> lip, 𨳍 -> cat, 𨳊 -> gau)
    for ch, jp_list in unihan["cantonese"].items():
        if ch in simplified_only_chars or not is_bmp_or_hk_common(ch):
            continue
        if ch not in hk_char_rank and ch not in COMMON_HK_HKSCS_CHARS:
            continue
        rank = hk_char_rank.get(ch, 8000)
        sc = max(-7.2, -1.7 - 1.05 * math.log10(rank + 1.0))
        for jp in jp_list:
            if is_b6_cantonese_candidate(jp):
                prev = b6_chars_by_key[jp].get(ch, -99.0)
                if sc > prev:
                    b6_chars_by_key[jp][ch] = round(sc, 4)

    # Ensure explicit HK anchor Cantonese rescues (𨋢->lip, 唔->m/mh/ng, 佢->keoi, 食/識->sik, 關->gwaan)
    b6_explicit_boosts = [
        ("lip", "𨋢", -1.90),
        ("m", "唔", -1.60),
        ("ng", "唔", -2.10),
        ("keoi", "佢", -1.70),
        ("sik", "食", -1.90),
        ("sik", "識", -1.95),
        ("jat", "一", -1.60),
        ("jat", "日", -1.75),
        ("gwaan", "關", -1.95),
        ("dim", "點", -1.90),
        ("gam", "咁", -1.95),
        ("mat", "乜", -2.05),
    ]
    for b6k, ch, sc in b6_explicit_boosts:
        b6_chars_by_key[b6k][ch] = max(b6_chars_by_key[b6k].get(ch, -99.0), sc)

    # Propagate B6 Yale aliases (yat->jat, mh->m, kwan->gwan, etc.)
    for alias_k, src_k in B6_YALE_ALIASES.items():
        if src_k in b6_chars_by_key and is_b6_cantonese_candidate(alias_k):
            for ch, sc in b6_chars_by_key[src_k].items():
                prev = b6_chars_by_key[alias_k].get(ch, -99.0)
                if sc > prev:
                    b6_chars_by_key[alias_k][ch] = sc

    # Build complete syllable routing table (enforcing strict Class I / Class II disjointness)
    routes = build_syllable_routing(set(b6_chars_by_key.keys()))

    # Verify programmatic zero-collision invariants
    class1_route_keys = {r["input_key"] for r in routes if r["bucket"] in ("B3", "B4", "B5", "B6")}
    assert class1_route_keys.isdisjoint(CANONICAL_413), "Class I collided with CANONICAL_413!"
    b6_route_keys = {r["input_key"] for r in routes if r["bucket"] == "B6"}
    b345_route_keys = {r["input_key"] for r in routes if r["bucket"] in ("B3", "B4", "B5")}
    assert b6_route_keys.isdisjoint(b345_route_keys), "B6 collided with B3..B5!"

    # Keep only B6 keys that survived into routes (guaranteed disjoint from CANONICAL_413 U B3..B5)
    b6_chars_by_key = {k: v for k, v in b6_chars_by_key.items() if k in b6_route_keys}

    # Apply HK strict & soft orthography preference caps inside B6 Cantonese rescue keys
    # (e.g., ngau -> 鈎 > 鉤, kwan -> 群 > 羣, leoi -> 裏 > 裡) without boosting lower scores.
    for b6k, cmap in b6_chars_by_key.items():
        for demoted_ch, hk_std_ch, _restrict in HK_STRICT_PREFERENCE_PAIRS:
            if demoted_ch in cmap and hk_std_ch in cmap:
                peak = max(cmap[demoted_ch], cmap[hk_std_ch])
                cmap[hk_std_ch] = round(peak, 4)
                cap = round(max(-9.5, peak - 1.25), 4)
                if cmap[demoted_ch] > cap:
                    cmap[demoted_ch] = cap
        for secondary_ch, hk_primary_ch, gap in HK_SOFT_PREFERENCE_PAIRS:
            if secondary_ch in cmap and hk_primary_ch in cmap:
                peak = max(cmap[secondary_ch], cmap[hk_primary_ch])
                cmap[hk_primary_ch] = round(peak, 4)
                cap = round(max(-9.5, peak - gap), 4)
                if cmap[secondary_ch] > cap:
                    cmap[secondary_ch] = cap

    # 6. Build Native Traditional Chinese + HK + Dual-Standard Phrase Lexicon
    # Key: (pinyin_key, phrase) -> (score, variant, source)
    phrases: dict[tuple[str, str], tuple[float, str, str]] = {}
    total_phrase_occ = sum(cnt for w, cnt in mc_occ.items() if len(w) >= 2)
    total_phrase_occ = max(total_phrase_occ, 5_000_000)

    def upsert_phrase(pkey: str, word: str, score: float, variant: str, source: str) -> None:
        word = unicodedata.normalize("NFC", word)
        if not pkey or not word or len(word) < 2 or has_pua(word):
            return
        if not all(is_cjk_ideograph(c) for c in word):
            return
        if any(c in simplified_only_chars for c in word):
            return
        k = (pkey, word)
        prev = phrases.get(k)
        if prev is None or score > prev[0]:
            phrases[k] = (round(score, 4), variant, source)

    # HK phrase orthography helper: replace strict TW variants with HK standard forms
    def hk_normalize_phrase(word: str, syls: list[str], normalize_qun: bool = False) -> str:
        word = unicodedata.normalize("NFC", word)
        out_chars: list[str] = []
        for ch, syl in zip(word, syls):
            if ch == "裡":
                out_chars.append("裏")
            elif ch == "衛":
                out_chars.append("衞")
            elif ch == "著" and syl in ("zhe", "zhuo", "zhao") and word not in LITERARY_ZHU_CHESS_PHRASES:
                out_chars.append("着")
            elif ch == "汙":
                out_chars.append("污")
            elif ch == "鉤":
                out_chars.append("鈎")
            elif ch == "喫":
                out_chars.append("吃")
            elif ch == "爲":
                out_chars.append("為")
            elif ch == "僞":
                out_chars.append("偽")
            elif ch == "衆":
                out_chars.append("眾")
            elif ch == "牀":
                out_chars.append("床")
            elif ch == "撑":
                out_chars.append("撐")
            elif normalize_qun and ch == "羣":
                out_chars.append("群")
            else:
                out_chars.append(ch)
        return "".join(out_chars)

    # 6a. McBopomofo phrases (MIT)
    with open(paths["mc_mappings"], "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) < 3:
                continue
            word = parts[0]
            bpmf_toks = parts[1:]
            if len(word) != len(bpmf_toks) or len(word) < 2 or len(word) > 8:
                continue
            if has_pua(word) or not all(is_cjk_ideograph(c) for c in word):
                continue
            if any(c in simplified_only_chars for c in word):
                continue
            syls: list[str] = []
            valid = True
            for tok in bpmf_toks:
                parsed = bpmf_to_pinyin(tok)
                if parsed is None:
                    valid = False
                    break
                syls.append(parsed[0])
            if not valid:
                continue

            occ = mc_occ.get(word, 1)
            sc = max(-6.8, min(-1.5, math.log10((occ + 1.0) / (total_phrase_occ * 0.15))))
            pkey = " ".join(syls)

            hk_word = hk_normalize_phrase(word, syls)
            if hk_word != word:
                upsert_phrase(pkey, hk_word, sc, "hk", "mcbopomofo_hk")
                upsert_phrase(pkey, word, sc - 0.35, "tw", "mcbopomofo")
            else:
                upsert_phrase(pkey, word, sc, "common", "mcbopomofo")

            # Synthesize primary Putonghua reading if phrase contains a variant-reading char
            cn_syls = list(syls)
            changed = False
            for idx, (ch, sy) in enumerate(zip(hk_word, syls)):
                repl = CROSS_STRAIT_TW_TO_CN.get((ch, sy))
                if repl is not None:
                    cn_syls[idx] = repl
                    changed = True
                elif ch == "角" and sy == "jiao" and hk_word in ("角色", "主角", "配角", "男角", "女角"):
                    cn_syls[idx] = "jue"
                    changed = True
            if changed:
                cn_pkey = " ".join(cn_syls)
                upsert_phrase(cn_pkey, hk_word, sc + 0.05, "common", "mcbopomofo_cn")
                if hk_word != word:
                    upsert_phrase(cn_pkey, word, sc - 0.30, "tw", "mcbopomofo_cn")

    # 6b. YuetYam Hong Kong phrases (CC0-1.0): strict monophonic-Mandarin linguistic gate only
    # (zero dictionary censorship; unsolicited filtering applies ONLY to 聯想字 & 首字母拼音).
    existing_phrase_words = {w for (_k, w) in phrases}
    for word, rank in yuetyam_phrases:
        word = unicodedata.normalize("NFC", word)
        if rank > 45000 or word in existing_phrase_words:
            continue
        if any(c in simplified_only_chars or c in CANTO_ONLY_PARTICLES for c in word):
            continue
        syls = []
        ok = True
        for ch in word:
            # Require strictly unambiguous single modern Mandarin reading (zero polyphone guessing)
            mset = modern_cn_readings.get(ch)
            if not mset or len(mset) != 1:
                ok = False
                break
            syls.append(next(iter(mset)))
        if not ok:
            continue
        sc = max(-6.5, -2.0 - 1.05 * math.log10(rank + 1.0))
        hk_word = hk_normalize_phrase(word, syls, normalize_qun=True)
        upsert_phrase(" ".join(syls), hk_word, sc, "hk", "yuetyam")

    # 6c. Clean-room curated MIT Hong Kong classroom, daily, & disambiguation phrases
    for pkey, word, sc, variant in CURATED_HK_PHRASES:
        upsert_phrase(pkey, word, sc, variant, "keypinyin_hk")

    # 6d. Synchronize co-standard HK 0.05 parity pairs across multi-character phrases
    for primary_ch, secondary_ch in HK_COSTANDARD_PARITY_PAIRS:
        grouped: dict[tuple[str, str], tuple[str, str]] = {}
        for pkey, word in list(phrases.keys()):
            if primary_ch in word or secondary_ch in word:
                w_pri = word.replace(secondary_ch, primary_ch)
                w_sec = word.replace(primary_ch, secondary_ch)
                if w_pri != w_sec:
                    grouped[(pkey, w_pri)] = (w_pri, w_sec)
        for (pkey, _), (w_pri, w_sec) in sorted(grouped.items()):
            rec_pri = phrases.get((pkey, w_pri))
            rec_sec = phrases.get((pkey, w_sec))
            peak = max(
                rec_pri[0] if rec_pri is not None else -99.0,
                rec_sec[0] if rec_sec is not None else -99.0,
            )
            src = rec_pri[2] if rec_pri is not None else rec_sec[2]
            var_pri = rec_pri[1] if rec_pri is not None else "hk"
            var_sec = rec_sec[1] if rec_sec is not None else "common"
            phrases[(pkey, w_pri)] = (round(peak, 4), var_pri, src)
            phrases[(pkey, w_sec)] = (round(peak - 0.05, 4), var_sec, src)

    # 7. Decode OpenFormosa CC0-1.0 Traditional Chinese Bigrams
    bigrams: dict[tuple[str, str, str, str], float] = {}
    with open(paths["openformosa_bigrams"], "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split("\t")
            if len(parts) < 4:
                continue
            qpair, prev_w, curr_w, prob_str = parts[0], parts[1], parts[2], parts[3]
            qtoks = qpair.split()
            if len(qtoks) != 2:
                continue
            if has_pua(prev_w) or has_pua(curr_w):
                continue
            if is_unsolicited_excluded(prev_w) or is_unsolicited_excluded(curr_w):
                continue
            p_py = decode_openformosa_qstring(qtoks[0])
            c_py = decode_openformosa_qstring(qtoks[1])
            if not p_py or not c_py:
                continue
            try:
                prob = round(float(prob_str), 6)
            except ValueError:
                continue
            k = (p_py, prev_w, c_py, curr_w)
            if k not in bigrams or prob > bigrams[k]:
                bigrams[k] = prob
            # Mirror HK orthography normalized form if different
            hk_prev = hk_normalize_phrase(prev_w, p_py.split()) if len(prev_w) == len(p_py.split()) else prev_w
            hk_curr = hk_normalize_phrase(curr_w, c_py.split()) if len(curr_w) == len(c_py.split()) else curr_w
            if (hk_prev, hk_curr) != (prev_w, curr_w):
                if not is_unsolicited_excluded(hk_prev) and not is_unsolicited_excluded(hk_curr):
                    hk_k = (p_py, hk_prev, c_py, hk_curr)
                    if hk_k not in bigrams or prob > bigrams[hk_k]:
                        bigrams[hk_k] = prob

    # 8. Build Universal KeyPinyin.cin (4-Tier Non-Interleaved, < 250,000 pairs)
    # Per input key: char -> (tier, subtier, score)
    # Tier 0: B1 (subtier 0), B2 (subtier 1), B3/B4/B5/B6 (subtier 0)
    # Tier 1: Layer A active chars (base_score >= LAYER_A_CIN_SCORE_FLOOR)
    # Tier 2: Rare Ext-A / Plane-2+ & Simplified-only primary readings
    # Tier 3: Rare secondary readings
    cin_buckets: dict[str, dict[str, tuple[int, int, float]]] = defaultdict(dict)

    def add_cin_pair(inp_key: str, ch: str, tier: int, subtier: int, score: float) -> None:
        bucket = cin_buckets[inp_key]
        prev = bucket.get(ch)
        if prev is None:
            bucket[ch] = (tier, subtier, score)
        else:
            # Lower tier wins; within same tier, lower subtier wins; then higher score
            if (tier, subtier, -score) < (prev[0], prev[1], -prev[2]):
                bucket[ch] = (tier, subtier, score)

    # Pre-index canonical character lists per canonical syllable for fast expansion
    canon_chars_sorted: dict[str, list[dict]] = defaultdict(list)
    for (syl, ch), rec in char_entries.items():
        canon_chars_sorted[syl].append(rec)

    for r in routes:
        inp = r["input_key"]
        target = r["canonical_syllable"]
        bkt = r["bucket"]
        pen = r["penalty"]

        if bkt == "B1":
            for rec in canon_chars_sorted.get(target, ()):
                subtier = 0 if rec["bucket"] == "B1" else 1
                add_cin_pair(inp, rec["char"], rec["tier"], subtier, rec["score"])
        elif bkt == "B2":
            # nu -> nv, lu -> lv: placed in Tier 0 subtier 1 behind native B1 nu/lu
            for rec in canon_chars_sorted.get(target, ()):
                if rec["tier"] == 0 and rec["bucket"] == "B1":
                    add_cin_pair(inp, rec["char"], 0, 1, round(rec["score"] + pen, 4))
        elif bkt == "B3":
            for rec in canon_chars_sorted.get(target, ()):
                subtier = 0 if rec["bucket"] == "B1" else 1
                add_cin_pair(inp, rec["char"], rec["tier"], subtier, rec["score"])
        elif bkt in ("B4", "B5"):
            for rec in canon_chars_sorted.get(target, ()):
                if rec["tier"] == 0 and rec["score"] >= CLASS_I_B4_B5_SCORE_FLOOR:
                    subtier = 0 if rec["bucket"] == "B1" else 1
                    add_cin_pair(inp, rec["char"], 0, subtier, round(rec["score"] + pen, 4))
        elif bkt == "B6":
            for ch, sc in select_b6_candidates(b6_chars_by_key.get(inp, {})):
                add_cin_pair(inp, ch, 0, 0, sc)
        elif bkt in ("LayerA_Init", "LayerA_Coda"):
            # Strictly Tier 1, gated to active characters (score >= LAYER_A_CIN_SCORE_FLOOR)
            for rec in canon_chars_sorted.get(target, ()):
                if rec["tier"] == 0 and rec["bucket"] == "B1" and rec["score"] >= LAYER_A_CIN_SCORE_FLOOR:
                    add_cin_pair(inp, rec["char"], 1, 0, round(rec["score"] + pen, 4))

    # 9. Emit all 6 deterministic UTF-8 LF artifacts atomically (temp file + os.replace)
    dist_dir.mkdir(parents=True, exist_ok=True)
    cin_output.parent.mkdir(parents=True, exist_ok=True)

    # 9a. dist/keypinyin_syllables.tsv
    syl_path = dist_dir / "keypinyin_syllables.tsv"
    syl_lines = [
        f"# KeyPinyin (啟拼) v{VERSION} Syllable Routing Table (MIT License)",
        "input_key\tcanonical_syllable\tbucket\ttier\tpenalty\tdag_scope\trescue_hint",
    ]
    for r in routes:
        syl_lines.append(
            f"{r['input_key']}\t{r['canonical_syllable']}\t{r['bucket']}\t"
            f"{r['tier']}\t{r['penalty']:.2f}\t{r['dag_scope']}\t{r['rescue_hint']}"
        )
    atomic_write_text(syl_path, "\n".join(syl_lines) + "\n")

    # 9b. dist/keypinyin_characters.tsv
    char_rows: list[tuple[str, str, float, str, int, str, str]] = []
    for rec in char_entries.values():
        char_rows.append((
            rec["syllable"], rec["char"], rec["score"], rec["bucket"],
            rec["tier"], rec["source"], rec["rescue_hint"],
        ))
    # Include B6 single_token_only character rescue rows with Putonghua rescue_hint
    for b6k, cmap in sorted(b6_chars_by_key.items()):
        for ch, sc in select_b6_candidates(cmap):
            hint = primary_b1_reading.get(ch, "")
            char_rows.append((b6k, ch, sc, "B6", 0, "yuetyam_canto_rescue", hint))

    char_rows.sort(key=lambda x: (x[0], x[4], 0 if x[3] != "B2" else 1, -x[2], ord(x[1])))
    char_path = dist_dir / "keypinyin_characters.tsv"
    char_lines = [
        f"# KeyPinyin (啟拼) v{VERSION} Character Lexicon (MIT + Unicode-3.0 + CC0-1.0)",
        "syllable\tchar\tscore\tbucket\ttier\tsource\trescue_hint",
    ]
    for syl, ch, sc, bkt, tier, src, hint in char_rows:
        char_lines.append(f"{syl}\t{ch}\t{sc:.4f}\t{bkt}\t{tier}\t{src}\t{hint}")
    atomic_write_text(char_path, "\n".join(char_lines) + "\n")

    # 9c. dist/keypinyin_phrases.tsv
    phrase_rows = sorted(
        ((pkey, word, sc, var, src) for (pkey, word), (sc, var, src) in phrases.items()),
        key=lambda x: (x[0], -x[2], x[1]),
    )
    phrase_path = dist_dir / "keypinyin_phrases.tsv"
    phrase_lines = [
        f"# KeyPinyin (啟拼) v{VERSION} Traditional Chinese Phrase Lexicon (MIT + CC0-1.0)",
        "pinyin_key\tphrase\tscore\tvariant\tsource",
    ]
    for pkey, word, sc, var, src in phrase_rows:
        phrase_lines.append(f"{pkey}\t{word}\t{sc:.4f}\t{var}\t{src}")
    atomic_write_text(phrase_path, "\n".join(phrase_lines) + "\n")

    # 9d. dist/keypinyin_bigrams.tsv
    bigram_rows = sorted(
        ((pp, pw, cp, cw, prob) for (pp, pw, cp, cw), prob in bigrams.items()),
        key=lambda x: (x[0], x[2], -x[4], x[1], x[3]),
    )
    bigram_path = dist_dir / "keypinyin_bigrams.tsv"
    bigram_lines = [
        f"# KeyPinyin (啟拼) v{VERSION} Traditional Chinese Bigrams (OpenFormosa CC0-1.0)",
        "prev_pinyin\tprev_word\tcurr_pinyin\tcurr_word\tlog10_prob\tsource",
    ]
    for pp, pw, cp, cw, prob in bigram_rows:
        bigram_lines.append(f"{pp}\t{pw}\t{cp}\t{cw}\t{prob:.6f}\topenformosa_cc0")
    atomic_write_text(bigram_path, "\n".join(bigram_lines) + "\n")

    # 9e. dist/keypinyin_strokes.tsv
    stroke_path = dist_dir / "keypinyin_strokes.tsv"
    stroke_lines = [
        f"# KeyPinyin (啟拼) v{VERSION} 5-Stroke Lookup Table (h=一 s=丨 p=丿 n=丶 z=乛; CC0-1.0)",
        "char\tstrokes",
    ]
    for ch in sorted(strokes.keys(), key=ord):
        stroke_lines.append(f"{ch}\t{strokes[ch]}")
    atomic_write_text(stroke_path, "\n".join(stroke_lines) + "\n")

    # 9f. KeyPinyin.cin
    total_cin_pairs = 0
    unique_cin_chars: set[str] = set()
    sorted_keys = sorted(cin_buckets.keys())
    cin_lines = [
        "%gen_inp",
        "#",
        f"# KeyPinyin.cin: 啟拼 (KeyPinyin) v{VERSION} Open Traditional Chinese Pinyin Table",
        "# Created by Keith Li | https://keithli.com | https://www.linkedin.com/in/keithlihk/",
        "# Repository: https://github.com/keithligh/KeyPinyin",
        "# Sister projects: KeyKeyWin (https://github.com/keithligh/KeyKeyWin), KeyKeyMac (https://github.com/keithligh/KeyKeyMac), NewYale (https://github.com/keithligh/NewYale)",
        "#",
        "# Independent community open-source standard.",
        "#",
        "# License & Attribution Notice (Strict Permissive Firewall: MIT + Unicode-3.0 + CC0-1.0):",
        "#   - Standard specification, compiler, phonological rules, and HK curation:",
        "#     Copyright (c) 2026 Keith Li (MIT License).",
        "#   - Unicode 18.0.0 Unihan Database (Unicode-3.0 License): https://www.unicode.org/license.txt",
        f"#   - openvanilla/McBopomofo @ {MCBOPOMOFO_COMMIT} (MIT License)",
        f"#   - yuetyam/jyutping @ {YUETYAM_COMMIT} (CC0-1.0 Public Domain Dedication)",
        f"#   - OpenFormosa Common Voice 25 bigrams @ {CHIAKEY_COMMIT} (CC0-1.0 Public Domain Dedication)",
        "#   - Zero GPL/LGPL/MPL, zero CC-BY-SA, zero ODbL, zero CC-BY-NC, zero BSD-3-Clause, zero CC-BY-4.0.",
        "#",
        "%ename KeyPinyin",
        "%cname 啟拼",
        "%tcname 啟拼",
        "%scname 启拼",
        "%encoding UTF-8",
        "%selkey 1234567890",
        "%auto_compose true",
        "%max_keystroke 12",
        "%keyname begin",
    ]
    for code in range(ord("a"), ord("z") + 1):
        ch = chr(code)
        cin_lines.append(f"{ch} {ch}")
    cin_lines.append("%keyname end")
    cin_lines.append("%chardef begin")
    for key in sorted_keys:
        items = sorted(
            cin_buckets[key].items(),
            key=lambda kv: (kv[1][0], kv[1][1], -kv[1][2], ord(kv[0])),
        )
        for ch, _meta in items:
            cin_lines.append(f"{key} {ch}")
            total_cin_pairs += 1
            unique_cin_chars.add(ch)
    cin_lines.append("%chardef end")
    atomic_write_text(cin_output, "\n".join(cin_lines) + "\n")

    artifacts = {
        "KeyPinyin.cin": cin_output,
        "dist/keypinyin_syllables.tsv": syl_path,
        "dist/keypinyin_characters.tsv": char_path,
        "dist/keypinyin_phrases.tsv": phrase_path,
        "dist/keypinyin_bigrams.tsv": bigram_path,
        "dist/keypinyin_strokes.tsv": stroke_path,
    }
    stats = {
        "version": VERSION,
        "canonical_syllables": len(CANONICAL_413),
        "syllable_routes": len(routes),
        "cin_keys": len(sorted_keys),
        "cin_unique_chars": len(unique_cin_chars),
        "cin_pairs": total_cin_pairs,
        "char_rows": len(char_rows),
        "phrase_rows": len(phrase_rows),
        "bigram_rows": len(bigram_rows),
        "stroke_rows": len(strokes),
        "sha256": {name: sha256_file(p) for name, p in artifacts.items()},
    }
    return stats


def verify_determinism(
    cache_dir: pathlib.Path,
    cin_output: pathlib.Path,
    dist_dir: pathlib.Path,
    seed_cache: pathlib.Path | None = None,
) -> bool:
    expected_files = {
        "KeyPinyin.cin": cin_output,
        "dist/keypinyin_syllables.tsv": dist_dir / "keypinyin_syllables.tsv",
        "dist/keypinyin_characters.tsv": dist_dir / "keypinyin_characters.tsv",
        "dist/keypinyin_phrases.tsv": dist_dir / "keypinyin_phrases.tsv",
        "dist/keypinyin_bigrams.tsv": dist_dir / "keypinyin_bigrams.tsv",
        "dist/keypinyin_strokes.tsv": dist_dir / "keypinyin_strokes.tsv",
    }
    for name, p in expected_files.items():
        if not p.is_file():
            print(f"[KeyPinyin --verify] FAIL: missing artifact {name} ({p})", file=sys.stderr)
            return False

    with tempfile.TemporaryDirectory(prefix="keypinyin_verify_") as tmp_dir:
        tmp_root = pathlib.Path(tmp_dir)
        tmp_cin = tmp_root / "KeyPinyin.cin"
        tmp_dist = tmp_root / "dist"
        stats = compile_keypinyin(cache_dir, tmp_cin, tmp_dist, seed_cache=seed_cache)

        ok = True
        for name, existing_path in expected_files.items():
            existing_sha = sha256_file(existing_path)
            rebuilt_sha = stats["sha256"][name]
            if existing_sha != rebuilt_sha:
                print(
                    f"[KeyPinyin --verify] MISMATCH {name}: "
                    f"on-disk={existing_sha} rebuilt={rebuilt_sha}",
                    file=sys.stderr,
                )
                ok = False
            else:
                print(f"[KeyPinyin --verify] OK {name}: {existing_sha}")
        return ok


def main() -> int:
    repo_root = pathlib.Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(
        description="Deterministic clean-room compiler for KeyPinyin (啟拼) v1.0.1"
    )
    parser.add_argument(
        "--output",
        type=pathlib.Path,
        default=repo_root / "KeyPinyin.cin",
        help="Output path for KeyPinyin.cin",
    )
    parser.add_argument(
        "--dist-dir",
        type=pathlib.Path,
        default=repo_root / "dist",
        help="Output directory for portable keypinyin_*.tsv files",
    )
    parser.add_argument(
        "--cache-dir",
        type=pathlib.Path,
        default=repo_root / ".cache" / "corpus",
        help="Local cache directory for SHA-256 verified upstream sources",
    )
    parser.add_argument(
        "--seed-cache",
        type=pathlib.Path,
        default=None,
        help="Optional read-only local directory containing pre-verified upstream files",
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="Rebuild into a temporary directory and verify byte-exact SHA-256 identity",
    )
    args = parser.parse_args()

    if args.verify:
        ok = verify_determinism(args.cache_dir, args.output, args.dist_dir, seed_cache=args.seed_cache)
        return 0 if ok else 1

    stats = compile_keypinyin(args.cache_dir, args.output, args.dist_dir, seed_cache=args.seed_cache)
    print(f"[KeyPinyin v{stats['version']}] Build complete:")
    print(f"  Canonical syllables : {stats['canonical_syllables']}")
    print(f"  Syllable routes     : {stats['syllable_routes']}")
    print(f"  KeyPinyin.cin keys  : {stats['cin_keys']}")
    print(f"  KeyPinyin.cin chars : {stats['cin_unique_chars']}")
    print(f"  KeyPinyin.cin pairs : {stats['cin_pairs']}")
    print(f"  Character TSV rows  : {stats['char_rows']}")
    print(f"  Phrase TSV rows     : {stats['phrase_rows']}")
    print(f"  Bigram TSV rows     : {stats['bigram_rows']}")
    print(f"  Stroke TSV rows     : {stats['stroke_rows']}")
    for name, digest in stats["sha256"].items():
        print(f"  SHA-256 {name:30s} : {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
