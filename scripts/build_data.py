#!/usr/bin/env python3
"""
Build per-song declarative configurations under config/songs/<song-id>.json.
Includes River Flows In You and the other interactive Yuanzi repertoire songs.
Run scripts/build_gp.js afterwards to generate AlphaTex, GP7 and catalog.js.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_GUIDE = ROOT / "data" / "raw_guide.json"
OUT_JSON = ROOT / "data" / "score.json"

FINGER_CN = {
    "T": "大",
    "1": "食",
    "2": "中",
    "3": "无",
    "4": "小",
    "0": "空",
}

FINGER_FULL = {
    "T": "大拇指(T)",
    "1": "食指(1)",
    "2": "中指(2)",
    "3": "无名指(3)",
    "4": "小拇指(4)",
    "0": "空弦(0)",
}

STRING_NUM = {
    "①": 1, "②": 2, "③": 3, "④": 4, "⑤": 5, "⑥": 6,
    "1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6,
}

SYSTEM_MAP = [
    (1, 4, "sys_01_m01_04"),
    (5, 7, "sys_02_m05_07"),
    (8, 9, "sys_03_m08_09"),
    (10, 11, "sys_04_m10_11"),
    (12, 13, "sys_05_m12_13"),
    (14, 15, "sys_06_m14_15"),
    (16, 17, "sys_07_m16_17"),
    (18, 19, "sys_08_m18_19"),
    (20, 22, "sys_09_m20_22"),
    (23, 24, "sys_10_m23_24"),
    (25, 26, "sys_11_m25_26"),
    (27, 28, "sys_12_m27_28"),
    (29, 30, "sys_13_m29_30"),
    (31, 32, "sys_14_m31_32"),
    (33, 34, "sys_15_m33_34"),
    (35, 36, "sys_16_m35_36"),
    (37, 38, "sys_17_m37_38"),
    (39, 42, "sys_18_m39_42"),
    (43, 45, "sys_19_m43_45"),
    (46, 47, "sys_20_m46_47"),
    (48, 49, "sys_21_m48_49"),
    (50, 51, "sys_22_m50_51"),
    (52, 53, "sys_23_m52_53"),
    (54, 55, "sys_24_m54_55"),
]


def system_for_measure(m: int) -> str:
    for s, e, name in SYSTEM_MAP:
        if s <= m <= e:
            return name
    return "sys_01_m01_04"


def chord_for_measure(m: int) -> list[dict]:
    """Return chord markers (beatIndex 0..3, chord name relative & concert) matching the reference tab style."""
    if m in (1, 3, 5):
        return [{"beat": 0, "name": "Asus2 / E", "sub": "预备/延音"}]
    if m in (2, 4, 6, 10, 14, 16, 18, 20, 23, 27, 31, 33, 35, 37, 46, 48, 50, 52):
        return [
            {"beat": 0, "name": "F♯m7", "sub": "C♯m7手型"},
            {"beat": 1, "name": "Dmaj7", "sub": "Amaj7手型"},
            {"beat": 2, "name": "A", "sub": "Asus2手型"},
        ]
    if m in (7, 11, 24, 28):
        return [
            {"beat": 0, "name": "E", "sub": "6弦空弦低音"},
            {"beat": 2, "name": "B7sus4", "sub": "食指2品横按"},
        ]
    if m in (8, 12, 25, 29):
        return [
            {"beat": 0, "name": "F♯m7", "sub": "5弦4品+4弦2品"},
            {"beat": 2, "name": "Dmaj7", "sub": "5弦空弦+3弦1品"},
        ]
    if m in (9, 13, 26, 30):
        return [
            {"beat": 0, "name": "A / E", "sub": "6弦空弦"},
            {"beat": 2, "name": "B7", "sub": "5弦2品+4弦4品"},
        ]
    if m in (15, 17, 19, 21, 32, 34, 36, 38, 47, 49, 51, 53):
        return [
            {"beat": 0, "name": "E", "sub": "双音滑音段"},
            {"beat": 2, "name": "B7", "sub": "小横按2品"},
        ]
    if m == 22:
        return [{"beat": 0, "name": "B7", "sub": "延音过渡"}]
    if m in (39, 43):
        return [
            {"beat": 0, "name": "F♯m7", "sub": "D段分解"},
            {"beat": 2, "name": "Dmaj7", "sub": "三连音律动"},
        ]
    if m in (40, 44):
        return [
            {"beat": 0, "name": "Asus2", "sub": "5弦空弦"},
            {"beat": 3, "name": "G♯m7", "sub": "大拇指反扣6弦4品"},
        ]
    if m in (41, 45):
        return [
            {"beat": 0, "name": "F♯m7/C♯", "sub": "大拇指6弦2品"},
            {"beat": 2, "name": "B7", "sub": "5弦2品"},
        ]
    if m == 42:
        return [
            {"beat": 0, "name": "E", "sub": "6弦空弦"},
            {"beat": 2, "name": "B7", "sub": "4弦4品小指"},
        ]
    if m in (54, 55):
        return [{"beat": 0, "name": "F♯m7 (Ending)", "sub": "自由延音收尾"}]
    return [{"beat": 0, "name": "F♯m7", "sub": ""}]


def right_finger_for_string(s: int, m: int = 0, b: int = 0, chord_strings: list[int] | None = None) -> str:
    """
    Assign right-hand plucking finger (大/食/中/无) based on fingerstyle conventions + Teacher Yuanzi's instructions:
    - In m2/m4 beat 2 (1+3 strings), Sungha Jung & Yuanzi note thumb (大) plucks 3rd string while ring/middle plucks 1st string.
    - Standard fingerstyle: strings 6, 5, 4 -> 大 (p); string 3 -> 食 (i); string 2 -> 中 (m); string 1 -> 无 (a).
    - When 4+3+2 or 4+2 are plucked together without 5/6 bass, 4 -> 大, 3 -> 食, 2 -> 中, 1 -> 无.
    """
    if m in (2, 4) and b == 1 and s == 3 and chord_strings and 1 in chord_strings and 5 not in chord_strings:
        return "大"
    if s in (6, 5, 4):
        return "大"
    if s == 3:
        return "食"
    if s == 2:
        return "中"
    return "无"


def n(string: int, fret: int, left: str, tech: str = "", to: int | None = None, ghost: bool = False, right: str = "", to_left: str = "", to2: int | None = None) -> dict:
    rf = right or right_finger_for_string(string)
    item = {
        "string": string,
        "fret": fret,
        "left": left,  # 大 / 食 / 中 / 无 / 小 / 空
        "right": rf,   # 大 / 食 / 中 / 无
    }
    if tech:
        item["tech"] = tech
    if to is not None:
        item["to"] = to
    if to2 is not None:
        item["to2"] = to2
    if ghost:
        item["ghost"] = True
    return item


def build_measure_events(m: int) -> list[list[list[dict]]]:
    """
    Return 4 beats (or step list for m54-55), where each beat is a list of sub-beat note groups (chords/single notes)
    matching the exact score in assets/systems/sys_*.png!
    """
    # M1: 3.5 beats rest, beat 4& has 4th string fret 2 (中) -> 3rd string fret 1 (食)
    if m == 1:
        return [
            [],
            [],
            [],
            [[n(4, 2, "中")], [n(3, 1, "食")]],
        ]
    # M2 & M4: Main A-section theme
    if m in (2, 4):
        return [
            [[n(1, 0, "空"), n(5, 4, "无")], [n(2, 4, "小"), n(4, 2, "中")]],
            [[n(1, 0, "空"), n(3, 1, "食", right="大")], [n(2, 4, "小"), n(4, 2, "中")]],
            [[n(1, 0, "空"), n(5, 0, "空")], [n(2, 0, "空"), n(4, 2, "中")]],
            [[n(1, 0, "空"), n(5, 0, "空")], [n(3, 2, "无"), n(4, 2, "中")]],
        ]
    # M3 & M5: Sustain from previous measure + 4& pickup (4th string 2 -> 3rd string 1)
    if m in (3, 5):
        return [
            [[n(3, 2, "无", ghost=True), n(4, 2, "中", ghost=True)]],
            [],
            [],
            [[n(4, 2, "中")], [n(3, 1, "食")]],
        ]
    # M6: B-section start (with 16th-note open 1st string pickups)
    if m == 6:
        return [
            [[n(1, 0, "空"), n(5, 4, "无")], [n(2, 4, "小"), n(4, 2, "中")], [n(1, 0, "空")]],
            [[n(1, 0, "空"), n(3, 1, "食"), n(5, 4, "无")], [n(2, 4, "小"), n(4, 2, "中")], [n(1, 0, "空")]],
            [[n(5, 0, "空")], [n(4, 2, "中")], [n(2, 0, "空")], [n(1, 0, "空")]],
            [[n(5, 0, "空")], [n(4, 2, "中")], [n(3, 2, "无")], [n(4, 2, "中")]],
        ]
    # M7 & M24: E -> B7sus4 with grace hammer-on 0h1 on 3rd string and slide 2\1 at end
    if m in (7, 24):
        end_str = 4 if m == 7 else 3
        return [
            [[n(6, 0, "空"), n(4, 2, "中"), n(3, 0, "空", tech="h", to=1)], [n(3, 2, "食"), n(4, 4, "无")], [n(6, 0, "空")]],
            [[n(2, 0, "空"), n(3, 1, "食"), n(4, 2, "中")], [n(3, 1, "食")]],
            [[n(4, 4, "无"), n(5, 2, "食")]],
            [[n(4, 4, "无", ghost=True)], [n(5, 2, "食", ghost=True)], [n(end_str, 2, "食", tech="s", to=1)]],
        ]
    # M8: F#m7 -> Dmaj7 with 4th string hammer-on 2h4 and double slide
    if m == 8:
        return [
            [[n(4, 2, "食"), n(5, 4, "无")]],
            [[n(1, 0, "空"), n(3, 4, "小")], [n(5, 4, "无")], [n(4, 2, "食", tech="h", to=4)]],
            [[n(3, 1, "食"), n(5, 0, "空")], [n(4, 2, "中")]],
            [[n(2, 0, "空"), n(3, 1, "食")], [n(5, 0, "空")], [n(3, 1, "食", tech="s", to=2), n(4, 2, "中", tech="s", to=4)]],
        ]
    # M9: A/E -> B7
    if m == 9:
        return [
            [[n(2, 0, "空"), n(3, 1, "食"), n(6, 0, "空")], [n(4, 2, "中")]],
            [[n(1, 0, "空"), n(3, 1, "食")], [n(6, 0, "空")], [n(3, 2, "无"), n(4, 2, "中")], [n(3, 1, "食")]],
            [[n(4, 3, "小", tech="s", to=4)], [n(5, 2, "中")]],
            [[n(4, 1, "食"), n(5, 2, "中")]],
        ]
    # M10 & M27: B-section second phrase
    if m in (10, 27):
        return [
            [[n(1, 0, "空"), n(5, 4, "中")], [n(2, 4, "小"), n(3, 4, "无"), n(4, 2, "食")], [n(1, 0, "空")]],
            [[n(5, 4, "中")], [n(4, 2, "食")], [n(2, 4, "小"), n(3, 4, "无")], [n(1, 0, "空")]],
            [[n(5, 0, "空")], [n(4, 2, "中")], [n(2, 0, "空"), n(3, 2, "无")], [n(1, 0, "空")]],
            [[n(5, 0, "空")], [n(4, 2, "中")], [n(3, 2, "无")], [n(4, 2, "中")]],
        ]
    # M11: E -> B7 barre with 1st string 2h4p2 and 2nd string 5\4 slide
    if m == 11:
        return [
            [[n(6, 0, "空"), n(4, 2, "中"), n(3, 0, "空", tech="h", to=1)], [n(3, 2, "食"), n(4, 4, "无")], [n(6, 0, "空")]],
            [[n(2, 0, "空"), n(3, 1, "食"), n(4, 2, "中")], [n(1, 2, "小", tech="s", to=4), n(3, 2, "无", tech="s", to=4)]],
            [[n(1, 2, "食"), n(3, 4, "无"), n(5, 2, "食")], [n(5, 2, "食")]],
            [[n(1, 2, "食", tech="hp", to=4, to2=2), n(3, 4, "无")], [n(2, 5, "小", tech="s", to=4)]],
        ]
    # M12 & M29: High B5 (2nd string 5th fret with pinky) + F#m7 + Dmaj7
    if m in (12, 29):
        return [
            [[n(2, 5, "小"), n(5, 4, "中")], [n(4, 2, "食")]],
            [[n(1, 0, "空"), n(3, 4, "无")], [n(5, 4, "中", ghost=True)], [n(4, 2, "食", tech="h", to=4)]],
            [[n(3, 1, "食"), n(5, 0, "空")], [n(4, 2, "中")]],
            [[n(1, 0, "空"), n(3, 1, "食")], [n(5, 0, "空")], [n(3, 1, "食", tech="s", to=2), n(4, 2, "中", tech="s", to=4)]],
        ]
    # M13: Pre-chorus turnaround with 3rd string pull-off 2p1 and 1st string 0-2-0-4(2nd string) pickup into Chorus
    if m == 13:
        return [
            [[n(2, 0, "空"), n(3, 1, "食"), n(6, 0, "空")], [n(4, 2, "中")]],
            [[n(1, 0, "空"), n(3, 1, "食")], [n(6, 0, "空")], [n(3, 2, "无", tech="p", to=1), n(4, 2, "中")]],
            [[n(4, 3, "无", tech="s", to=4)], [n(5, 2, "食")], [n(4, 4, "无")], [n(3, 2, "食")]],
            [[n(1, 0, "空")], [n(1, 2, "食")], [n(1, 0, "空")], [n(2, 4, "小")]],
        ]
    # M14, M16, M31, M33, M46, M48: Chorus Part 1 (with 2p0 on 1st string)
    if m in (14, 16, 31, 33, 46, 48):
        bass3 = 6 if m in (46, 48) else 5
        return [
            [[n(1, 0, "空"), n(5, 4, "中")], [n(4, 2, "食")], [n(2, 0, "空"), n(3, 4, "无")], [n(5, 4, "中")]],
            [[n(1, 0, "空"), n(3, 4, "无")], [n(1, 2, "食", tech="p", to=0)], [n(2, 4, "小")]],
            [[n(1, 0, "空"), n(bass3, 0, "空")], [n(4, 2, "中")], [n(2, 0, "空"), n(3, 2, "无")], [n(bass3, 0, "空")]],
            [[n(1, 0, "空"), n(3, 2, "无")], [n(1, 2, "小", tech="p", to=0)], [n(2, 2, "小", tech="s", to=4), n(3, 2, "无", tech="s", to=4)]],
        ]
    # M18, M20, M35, M37, M50, M52: Chorus Part 1 variation (with 0h2p0 on 1st string)
    if m in (18, 20, 35, 37, 50, 52):
        bass3_fret = 2 if m in (50, 52) else 0
        bass3_finger = "中" if m in (50, 52) else "空"
        mid3_str = 4 if m == 52 else 4
        mid3_fret = 4 if m == 52 else 2
        mid3_finger = "小" if m == 52 else "中"
        return [
            [[n(1, 0, "空"), n(5, 4, "中")], [n(4, 2, "食")], [n(2, 0, "空"), n(3, 4, "无")], [n(5, 4, "中")]],
            [[n(1, 0, "空"), n(3, 4, "无")], [n(1, 0, "空", tech="hp", to=2, to2=0)], [n(2, 4, "小")]],
            [[n(1, 0, "空"), n(5, bass3_fret, bass3_finger)], [n(mid3_str, mid3_fret, mid3_finger)], [n(2, 0, "空"), n(3, 2, "无")], [n(5, bass3_fret, bass3_finger)]],
            [[n(1, 0, "空"), n(3, 2, "无")], [n(1, 0, "空", tech="hp", to=2, to2=0)], [n(2, 2, "小", tech="s", to=4), n(3, 2, "无", tech="s", to=4)]],
        ]
    # M15, M17, M19, M32, M34, M36, M47, M49, M51: Chorus Part 2 (Iconic sixths slides 2/2->4/4, 5/6->7/8, 4/4->2/2)
    if m in (15, 17, 19, 32, 34, 36, 47, 49, 51):
        bass1 = 5 if m == 51 else 6
        has_c_sharp_bass = m in (17, 19, 32, 34, 36, 47, 49, 51)
        beat4_second = [n(1, 2, "食"), n(5, 3, "中")] if has_c_sharp_bass else [n(1, 2, "食")]
        beat3 = (
            [[n(2, 4, "小"), n(6, 4, "中")], [n(3, 4, "无")], [n(2, 0, "空")], [n(5, 2, "中")]]
            if m == 51
            else [[n(2, 3, "小", tech="s", to=4)], [n(5, 2, "食")], [n(2, 0, "空"), n(4, 4, "无")], [n(5, 2, "食")]]
        )
        return [
            [[n(1, 0, "空"), n(3, 1, "食"), n(bass1, 0, "空")], [n(1, 2, "无", tech="s", to=4), n(3, 2, "中", tech="s", to=4)]],
            [[n(1, 5, "食", tech="s", to=7), n(3, 6, "中", tech="s", to=8)], [n(1, 4, "无", tech="s", to=2), n(3, 4, "中", tech="s", to=2)], [n(1, 0, "空"), n(3, 1, "食")]],
            beat3,
            [[n(1, 0, "空"), n(3, 2, "食")], beat4_second, [n(1, 0, "空")], [n(2, 4, "小")]],
        ]
    # M21, M38, M53: End of Chorus (slides + B7 cadential chord)
    if m in (21, 38, 53):
        bass1 = 5 if m == 53 else 6
        beat4_end = (
            [n(2, 2, "小"), n(3, 1, "食"), n(5, 2, "中")]
            if m == 53
            else [n(4, 1, "食"), n(5, 2, "中")]
        )
        return [
            [[n(1, 0, "空"), n(3, 1, "食"), n(bass1, 0, "空")], [n(1, 2, "无", tech="s", to=4), n(3, 2, "中", tech="s", to=4)]],
            [[n(1, 5, "食", tech="s", to=7), n(3, 6, "中", tech="s", to=8)], [n(1, 4, "无", tech="s", to=2), n(3, 4, "中", tech="s", to=2)], [n(1, 0, "空"), n(3, 1, "食")]],
            [[n(2, 3, "小", tech="s", to=4)], [n(5, 2, "食")], [n(2, 0, "空"), n(4, 4, "无")], [n(5, 2, "食", ghost=True)]],
            [[n(4, 4, "无")], beat4_end],
        ]
    # M22: B7 sustain + 4& pickup
    if m == 22:
        return [
            [[n(4, 1, "食", ghost=True), n(5, 2, "中", ghost=True)]],
            [],
            [],
            [[n(4, 2, "中")], [n(3, 1, "食")]],
        ]
    # M23: B2 start
    if m == 23:
        return [
            [[n(1, 0, "空"), n(5, 4, "无")], [n(2, 4, "小"), n(4, 2, "中")], [n(1, 0, "空")]],
            [[n(5, 4, "无")], [n(3, 1, "食")], [n(2, 4, "小"), n(4, 2, "中")], [n(1, 0, "空")]],
            [[n(5, 0, "空")], [n(4, 2, "中")], [n(2, 0, "空"), n(3, 2, "食")], [n(1, 0, "空")]],
            [[n(5, 0, "空")], [n(4, 2, "中")], [n(3, 2, "食")], [n(4, 2, "中")]],
        ]
    # M25: B2 F#m7 -> Dmaj7 with two 2h4 hammer-ons
    if m == 25:
        return [
            [[n(4, 2, "食"), n(5, 4, "无")]],
            [[n(1, 0, "空"), n(3, 4, "小")], [n(5, 4, "无")], [n(4, 2, "食", tech="h", to=4)]],
            [[n(3, 1, "食"), n(5, 0, "空")], [n(5, 0, "空")], [n(4, 2, "食", tech="h", to=4)]],
            [[n(3, 1, "食"), n(5, 0, "空")], [n(3, 1, "食", tech="s", to=2), n(4, 2, "无", tech="s", to=4)]],
        ]
    # M26 & M30: B2 turnaround
    if m in (26, 30):
        beat4 = (
            [[n(1, 0, "空")], [n(1, 2, "食")], [n(1, 0, "空")], [n(2, 4, "小")]]
            if m == 30
            else [[n(4, 3, "小", tech="s", to=4)], [n(5, 2, "中")], [n(3, 1, "食")]]
        )
        return [
            [[n(2, 0, "空"), n(3, 1, "食"), n(6, 0, "空")], [n(6, 0, "空")], [n(3, 1, "食", tech="s", to=2), n(4, 2, "无", tech="s", to=4)]],
            [[n(1, 0, "空"), n(3, 1, "食")], [n(6, 0, "空")], [n(3, 2, "食"), n(4, 4, "无")], [n(3, 1, "食"), n(4, 2, "中")]],
            [[n(4, 3, "无", tech="s", to=4)], [n(5, 2, "食")], [n(3, 2, "食"), n(4, 4, "无")], [n(3, 1, "食")]],
            beat4,
        ]
    # M28: B2 with triple slide 2/4 -> 5 -> 4
    if m == 28:
        return [
            [[n(6, 0, "空"), n(4, 2, "中"), n(3, 0, "空", tech="h", to=1)], [n(3, 2, "食"), n(4, 4, "无")], [n(6, 0, "空")]],
            [[n(2, 0, "空"), n(3, 1, "食"), n(4, 2, "中")], [n(1, 2, "小", tech="s", to=5), n(3, 2, "无", tech="s", to=5)], [n(1, 4, "小"), n(3, 4, "无")]],
            [[n(1, 2, "食"), n(3, 4, "无"), n(5, 2, "食")], [n(5, 2, "食")]],
            [[n(1, 2, "食", tech="hp", to=4, to2=2), n(3, 4, "无")], [n(2, 5, "小", tech="s", to=4)]],
        ]
    # M39: Bridge D start
    if m == 39:
        return [
            [[n(4, 2, "食"), n(5, 4, "中")], [n(3, 4, "无"), n(4, 2, "食")], [n(1, 0, "空")], [n(2, 4, "小")]],
            [[n(2, 4, "小"), n(3, 4, "无"), n(5, 4, "中")]],
            [[n(3, 2, "无", ghost=True)], [n(4, 4, "小", ghost=True)]],
            [[n(2, 2, "食", tech="p", to=0)]],
        ]
    # M40: Bridge D Asus2 -> G#m7 with thumb on 6th string 4th fret
    if m == 40:
        return [
            [[n(2, 0, "空"), n(3, 2, "无"), n(5, 0, "空")], [n(2, 2, "小")]],
            [[n(3, 2, "无"), n(4, 2, "食")]],
            [[n(5, 0, "空")]],
            [[n(4, 2, "食")], [n(3, 4, "无"), n(4, 4, "食"), n(6, 4, "大")], [n(2, 2, "食")]],
        ]
    # M41: Bridge D F#m7/C# (thumb 6th string 2nd fret) -> B7 triplets
    if m == 41:
        return [
            [[n(3, 2, "无"), n(4, 2, "食"), n(6, 2, "大")]],
            [[n(4, 2, "食")], [n(5, 3, "小", tech="s", to=4)], [n(4, 2, "食")]],
            [[n(3, 2, "无"), n(4, 1, "食"), n(5, 2, "中")], [n(3, 1, "无")], [n(3, 1, "无")]],
            [[n(3, 1, "食")], [n(4, 3, "小", tech="s", to=4)], [n(4, 4, "小")]],
        ]
    # M42: Bridge D E -> B7
    if m == 42:
        return [
            [[n(4, 4, "小"), n(6, 0, "空")], [n(5, 2, "中")], [n(3, 1, "食"), n(4, 4, "小")], [n(3, 2, "食"), n(4, 4, "小"), n(5, 3, "中")]],
            [[n(3, 1, "食"), n(4, 4, "小"), n(6, 0, "空")]],
            [[n(6, 0, "空", ghost=True)]],
            [[n(4, 2, "中")], [n(4, 1, "食")]],
        ]
    # M43: Bridge D second half
    if m == 43:
        return [
            [[n(4, 2, "食"), n(5, 4, "无")], [n(3, 4, "小")], [n(4, 2, "食")]],
            [[n(1, 0, "空")], [n(4, 2, "食")], [n(2, 4, "小")]],
            [[n(2, 4, "小"), n(5, 2, "食")], [n(4, 4, "无")]],
            [[n(5, 2, "食")], [n(2, 2, "中", tech="p", to=0)]],
        ]
    # M44: Bridge D Asus2 -> G#m7
    if m == 44:
        return [
            [[n(2, 0, "空"), n(4, 2, "食"), n(5, 0, "空")], [n(2, 2, "小"), n(3, 2, "无")], [n(3, 2, "无")], [n(4, 2, "食")]],
            [[n(5, 0, "空")], [n(4, 2, "食", ghost=True)], [n(5, 0, "空", ghost=True)]],
            [[n(3, 4, "无"), n(4, 4, "食"), n(6, 4, "大")], [n(3, 2, "无")], [n(3, 1, "食")]],
            [[n(3, 1, "食")]],
        ]
    # M45: Bridge D turnaround into Final Chorus C3
    if m == 45:
        return [
            [[n(3, 1, "食"), n(4, 2, "中"), n(6, 2, "大")], [n(3, 2, "无")]],
            [[n(4, 2, "中")], [n(5, 0, "空")], [n(4, 4, "小")]],
            [[n(4, 2, "食")], [n(4, 1, "食"), n(5, 2, "中")], [n(3, 2, "无")]],
            [[n(1, 0, "空")], [n(1, 2, "小")], [n(1, 0, "空")], [n(2, 2, "小", tech="s", to=4)]],
        ]
    # M54: Ending free-rhythm arpeggio
    if m == 54:
        return [
            [
                [n(5, 4, "中")],
                [n(4, 2, "食")],
                [n(3, 4, "无")],
                [n(2, 4, "小")],
                [n(1, 0, "空")],
                [n(2, 4, "小")],
                [n(3, 4, "无")],
                [n(4, 2, "食")],
            ]
        ]
    # M55: Final chord
    if m == 55:
        return [
            [[n(4, 2, "食"), n(5, 4, "中", ghost=True)]],
            [[n(1, 2, "食")]],
            [[n(1, 2, "食"), n(2, 4, "小"), n(3, 4, "无"), n(5, 4, "中")]],
        ]
    return [[], [], [], []]


def humanize_compact(compact: str) -> str:
    """Convert compact notation like '1③1 · 2④2 · 3⑤4 · 4②4' into explicit Chinese finger names."""
    def repl(match: re.Match) -> str:
        f = match.group(1)
        s = match.group(2)
        fret = match.group(3)
        s_num = STRING_NUM.get(s, s)
        return f"{FINGER_CN.get(f, f)}指·{s_num}弦{fret}品"

    out = re.sub(r"([1-4T])([①-⑥])(\d+)", repl, compact)
    out = re.sub(r"([1-4T])横按", lambda m: f"{FINGER_CN.get(m.group(1), m.group(1))}指横按", out)
    return out


def extract_string_holds(compact: str, events_in_beat: list[list[dict]], m_id: int, b_idx: int) -> list[dict]:
    """
    Build the 6-string finger guide for a beat:
    For each string (1..6), tells what fret is pressed/played, which LEFT hand finger (大/食/中/无/小/空)
    and which RIGHT hand finger (大/食/中/无) is used, and whether it is actively plucked or held/prepared!
    """
    string_map: dict[int, dict] = {}
    # First populate from compact string (includes held/prepared fingers like 3⑤4 · 4②4 in M1)
    for match in re.finditer(r"([1-4T])([①-⑥])(\d+)", compact):
        f_code, s_sym, fret_str = match.group(1), match.group(2), match.group(3)
        s_num = STRING_NUM[s_sym]
        fret = int(fret_str)
        string_map[s_num] = {
            "string": s_num,
            "fret": fret,
            "left": FINGER_CN.get(f_code, f_code),
            "leftFull": FINGER_FULL.get(f_code, f_code),
            "right": right_finger_for_string(s_num, m_id, b_idx),
            "status": "预按/保留",
        }
    # Handle barre chords in compact, e.g. 1横按③④⑤2 or 1横按①–⑤2
    if "1横按①–⑤2" in compact:
        for s_num in range(1, 6):
            if s_num not in string_map:
                string_map[s_num] = {
                    "string": s_num,
                    "fret": 2,
                    "left": "食",
                    "leftFull": "食指(1·横按)",
                    "right": right_finger_for_string(s_num, m_id, b_idx),
                    "status": "横按保留",
                }
    elif "1横按③④⑤2" in compact:
        for s_num in (3, 4, 5):
            if s_num not in string_map:
                string_map[s_num] = {
                    "string": s_num,
                    "fret": 2,
                    "left": "食",
                    "leftFull": "食指(1·小横按)",
                    "right": right_finger_for_string(s_num, m_id, b_idx),
                    "status": "横按保留",
                }

    # Now overlay active plucked notes from events_in_beat
    for chord in events_in_beat:
        chord_strs = [note["string"] for note in chord]
        for note in chord:
            s_num = note["string"]
            fret = note["fret"]
            left_cn = note["left"]
            left_code = {"大": "T", "食": "1", "中": "2", "无": "3", "小": "4", "空": "0"}.get(left_cn, "0")
            rf = note.get("right") or right_finger_for_string(s_num, m_id, b_idx, chord_strs)
            tech_suffix = ""
            if note.get("tech") == "h":
                tech_suffix = f" (击弦→{note.get('to')}品)"
            elif note.get("tech") == "p":
                tech_suffix = f" (勾弦→{note.get('to')}品)"
            elif note.get("tech") == "s":
                tech_suffix = f" (滑音→{note.get('to')}品)"
            string_map[s_num] = {
                "string": s_num,
                "fret": fret,
                "to": note.get("to"),
                "tech": note.get("tech", ""),
                "left": left_cn,
                "leftFull": FINGER_FULL.get(left_code, left_cn) + tech_suffix,
                "right": rf,
                "status": "幽灵音轻拨" if note.get("ghost") else "本拍弹响",
            }

    # Return all 6 strings in order 1 -> 6
    result = []
    for s_num in range(1, 7):
        if s_num in string_map:
            result.append(string_map[s_num])
        else:
            result.append({
                "string": s_num,
                "fret": None,
                "left": "—",
                "leftFull": "不按",
                "right": "—",
                "status": "不弹",
            })
    return result


def main() -> None:
    raw = json.loads(RAW_GUIDE.read_text(encoding="utf-8"))
    measures_out = []
    for m in raw["measures"]:
        m_id = int(m["id"])
        sys_name = system_for_measure(m_id)
        beat_events = build_measure_events(m_id)
        beats_out = []
        for b_idx, beat in enumerate(m["beats"]):
            ev = beat_events[b_idx] if b_idx < len(beat_events) else []
            compact_cn = humanize_compact(beat["compact"])
            strings_info = extract_string_holds(beat["compact"], ev, m_id, b_idx)
            beats_out.append({
                "index": b_idx + 1,
                "label": beat["label"],
                "compact": beat["compact"],
                "compactCn": compact_cn,
                "left": beat["left"],
                "detail": beat.get("detail", ""),
                "events": ev,
                "strings": strings_info,
            })
        measures_out.append({
            "id": m_id,
            "section": m["section"],
            "chords": chord_for_measure(m_id),
            "measureImage": f"assets/measures/measure-{m_id:02d}.png",
            "systemImage": f"assets/systems/{sys_name}.png",
            "handImage": f"assets/hands/{sys_name}.jpg",
            "width": m["width"],
            "height": m["height"],
            "source": m["source"],
            "part": m["part"],
            "time": m["time"],
            "transition": m.get("transition", ""),
            "evidence": m.get("evidence", ""),
            "beats": beats_out,
        })

    open_source_projects = [
        {
            "name": "alphaTab",
            "repo": "https://github.com/CoderLine/alphaTab",
            "license": "MPL-2.0",
            "highlights": "主流开源吉他六线谱/GP3-GP8渲染与跟练引擎，支持WebAudio合成、A-B循环、速度训练与游标同步。",
            "adopted": "借鉴其小节高亮块 + 实时蓝色游标走带 + 变速/循环跟练控制架构。"
        },
        {
            "name": "VexFlow / VexTab",
            "repo": "https://github.com/0xfe/vexflow",
            "license": "MIT",
            "highlights": "Web端矢量五线谱与六线谱SVG排版标杆，支持击弦(h.)、勾弦(p.)、滑音(s.)弧线与和弦标记。",
            "adopted": "采用SVG矢量六线谱排版，还原参考图中的清爽数字六线谱、连音圆弧与和弦顶标。"
        },
        {
            "name": "Soundslice / 有谱(Yopu) 交互范式 + Karplus-Strong 物理建模",
            "repo": "https://github.com/ad-si/awesome-sheet-music",
            "license": "Web Audio API",
            "highlights": "谱面游标与教学视频/手型同步对照，零外部SF2依赖的Karplus-Strong拨弦物理建模合成。",
            "adopted": "结合元子老师 BV1px4y1L7sH 教学，在每个音符与6根弦上直接标注「大、食、中、无、小」左右手指法并支持实时发声。"
        }
    ]

    output = {
        "title": "River Flows In You（郑晟河 2022 指弹版）",
        "subtitle": "参考简谱/六线谱黄色高亮跟练样式 · 55小节全曲预览 + 每根弦「大、食、中、无、小」左右手指法实时对照",
        "videoUrl": "https://www.bilibili.com/video/BV1px4y1L7sH/",
        "slowVideoUrl": "https://www.bilibili.com/video/BV1pG4y1N78H/",
        "tuning": "全弦降半音 D♯ G♯ C♯ F♯ A♯ D♯（E♭ A♭ D♭ G♭ B♭ E♭）",
        "capo": "变调夹夹第 5 品（谱面数字均相对变调夹；实际空弦音高 6→1 弦为 G♯2 C♯3 F♯3 B3 D♯4 G♯4）",
        "defaultBpm": 60,
        "fingerLegend": {
            "大": {"code": "T / p", "name": "大拇指", "color": "#7c3aed", "desc": "左手反扣6弦(T) / 右手负责6·5·4弦低音(p)"},
            "食": {"code": "1 / i", "name": "食指", "color": "#2563eb", "desc": "左手1指主力按弦与横按 / 右手负责3弦(i)"},
            "中": {"code": "2 / m", "name": "中指", "color": "#059669", "desc": "左手2指按弦 / 右手负责2弦(m)"},
            "无": {"code": "3 / a", "name": "无名指", "color": "#d97706", "desc": "左手3指按弦与支点保留 / 右手负责1弦(a)"},
            "小": {"code": "4 / -", "name": "小拇指", "color": "#dc2626", "desc": "左手4指负责高品位旋律与装饰滑音"},
            "空": {"code": "0", "name": "空弦", "color": "#64748b", "desc": "左手不按，直接由右手拨响空弦"}
        },
        "openSourceProjects": open_source_projects,
        "practiceTips": raw.get("practice", []),
        "measures": measures_out,
    }
    # Build per-song declarative config files under config/songs/<song-id>.json
    songs_dir = ROOT / "config" / "songs"
    songs_dir.mkdir(parents=True, exist_ok=True)
    clean_measures = []
    for m in measures_out:
        clean_beats = []
        for b in m["beats"]:
            # Extract fretted positions (fret >= 1) for the top Fretboard Diagram
            fretboard_dots = [
                {
                    "string": s["string"],
                    "fret": s["fret"],
                    "finger": s["left"],
                    "active": s["status"] in ("本拍弹响", "幽灵音轻拨"),
                    **({"to": s["to"], "tech": s.get("tech", "")} if s.get("to") is not None else {}),
                }
                for s in b["strings"]
                if s["fret"] is not None and s["fret"] >= 1 and s["left"] in ("大", "食", "中", "无", "小")
            ]
            clean_beats.append({
                "beat": b["index"],
                "fretboard": fretboard_dots,
                "events": b["events"],
            })
        clean_measures.append({
            "id": m["id"],
            "section": m["section"],
            "chords": [{"beat": c["beat"], "name": c["name"]} for c in m["chords"]],
            "beats": clean_beats,
        })

    river_config = {
        "id": "river-flows-in-you-2022",
        "meta": {
            "title": "River Flows In You",
            "subtitle": "郑晟河 2022 指弹版 · 元子弹吉他教学 (BV1px4y1L7sH)",
            "videoUrl": "https://www.bilibili.com/video/BV1px4y1L7sH/",
            "difficultyStars": 3,
            "difficultyLabel": "★★★",
            "bpm": 60,
            "tuningName": "标准/降半调弦",
            "playKey": "E",
            "halfStepDown": True,
            "capo": 5,
            "defaultHalfStepDown": True,
            "defaultCapo": 5,
            "maxCapoChoice": 6,
            "fretCount": 8,
            "inlayFrets": [3, 5, 7],
            "strings": [
                {"string": 1, "label": "1弦", "standardMidi": 64},
                {"string": 2, "label": "2弦", "standardMidi": 59},
                {"string": 3, "label": "3弦", "standardMidi": 55},
                {"string": 4, "label": "4弦", "standardMidi": 50},
                {"string": 5, "label": "5弦", "standardMidi": 45},
                {"string": 6, "label": "6弦", "standardMidi": 40},
            ],
            "measuresPerRow": 2,
            "defaultMeasure": 12,
        },
        "fingerColors": {
            "大": "#7c3aed",
            "食": "#2563eb",
            "中": "#059669",
            "无": "#d97706",
            "小": "#dc2626",
        },
        "measures": clean_measures,
    }
    from build_clouds import build_clouds_song_config
    from build_miracle import build_miracle_song_config
    from build_haru import build_haru_song_config
    from build_hana import build_hana_song_config
    from build_laidback import build_laidback_song_config
    from build_shonen import build_shonen_song_config
    from build_asa import build_asa_song_config
    from build_oasis import build_oasis_song_config
    from build_waltz1310 import build_waltz1310_song_config
    from build_ameagari import build_ameagari_song_config
    from build_earth_angel import build_earth_angel_song_config
    from build_first_shoes import build_first_shoes_song_config

    haru_config = build_haru_song_config()
    shonen_config = build_shonen_song_config()
    laidback_config = build_laidback_song_config()
    clouds_config = build_clouds_song_config()
    miracle_config = build_miracle_song_config()
    hana_config = build_hana_song_config()
    asa_config = build_asa_song_config()
    oasis_config = build_oasis_song_config()
    waltz_config = build_waltz1310_song_config()
    ameagari_config = build_ameagari_song_config()
    earth_angel_config = build_earth_angel_song_config()
    first_shoes_config = build_first_shoes_song_config()

    for song_cfg in (
        haru_config,
        shonen_config,
        laidback_config,
        clouds_config,
        miracle_config,
        hana_config,
        asa_config,
        oasis_config,
        waltz_config,
        ameagari_config,
        earth_angel_config,
        first_shoes_config,
        river_config,
    ):
        out_path = songs_dir / f"{song_cfg['id']}.json"
        out_path.write_text(
            json.dumps(song_cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        print(f"[OK] Generated song config: {out_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
