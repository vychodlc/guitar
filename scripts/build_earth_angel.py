#!/usr/bin/env python3
"""《Earth Angel》65 个原谱编号小节的声明式配置。

来源：assets/scores/earth-angel/score_page_01.gif～03.gif（第 4 页为双吉他补充谱）。
调弦：A E E F# B E（6→1），Capo 0，建议速度 70–75 BPM。

所有弦位均逐小节对照原谱图片录入；没有按 D.S. 反复展开，也没有用通用音型补小节。
"""


def n(string, fret, finger=None, ghost=False, tie=False, to=None, tech="", to2=None, harmonic=None):
    if finger is None:
        # The source has no left-hand finger numbers; do not invent them.
        finger = "空" if fret == 0 else ""
    item = {"string": string, "fret": fret, "finger": finger}
    if ghost:
        item["ghost"] = True
    if tie:
        item["tie"] = True
    if to is not None:
        item["to"] = to
    if to2 is not None:
        item["to2"] = to2
    if tech:
        item["tech"] = tech
    if harmonic is not None:
        item["harmonic"] = harmonic
    return item


def make_beat(beat_idx, sub_events, extra_held=None):
    dots_by_string = {}
    if extra_held:
        for held in extra_held:
            if held["fret"] >= 1 and held["finger"] in ("大", "食", "中", "无", "小"):
                dots_by_string[held["string"]] = {
                    "string": held["string"],
                    "fret": held["fret"],
                    "finger": held["finger"],
                    "active": False,
                }
    for event in sub_events:
        for note in event:
            string = note["string"]
            fret = note["fret"]
            finger = note.get("finger", "空")
            if fret is not None and fret >= 1 and finger in ("大", "食", "中", "无", "小"):
                dot = {
                    "string": string,
                    "fret": fret,
                    "finger": finger,
                    "active": not note.get("tie", False),
                }
                if note.get("to") is not None:
                    dot["to"] = note["to"]
                    dot["tech"] = note.get("tech", "")
                if note.get("harmonic") is not None:
                    dot["harmonic"] = note["harmonic"]
                dots_by_string[string] = dot
    return {
        "beat": beat_idx,
        "fretboard": [dots_by_string[key] for key in sorted(dots_by_string)],
        "events": sub_events,
    }


def build_earth_angel_song_config():
    measures = []

    def add_m(mid, section, chords, beats_spec):
        assert len(beats_spec) == 4, f"M{mid}: expected four beats"
        beats = []
        for index, beat_spec in enumerate(beats_spec, start=1):
            if isinstance(beat_spec, tuple):
                sub_events, held = beat_spec
            else:
                sub_events, held = beat_spec, None
            beats.append(make_beat(index, sub_events, held))
        measures.append({"id": mid, "section": section, "chords": chords, "beats": beats})

    # p.1, Intro：第 1 拍高音声部休止，5 弦低音仍按原谱发声。
    add_m(1, "Intro", [], [
        [[n(5, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(2, 0)]],
        [[n(3, 3)], [n(4, 4)]],
        [[n(3, 0)], [n(4, 0)]],
    ])
    add_m(2, "Intro", [], [
        [[n(4, 0, tie=True), n(5, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(2, 0)]],
        [[n(1, 12, harmonic="nh")], [n(2, 12, harmonic="nh")]],
        [[n(1, 7, harmonic="nh")], [n(2, 7, harmonic="nh")]],
    ])
    add_m(3, "Intro", [], [
        [[n(2, 7, tie=True, harmonic="nh"), n(5, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(2, 0)]],
        [[n(3, 3)], [n(4, 4)]],
        [[n(3, 0)], [n(4, 0)]],
    ])
    add_m(4, "Intro", [], [
        [[n(3, 4), n(5, 0)]], [], [], [],
    ])

    # p.1, A（Segno 在第 5 小节）。
    add_m(5, "A", [], [
        [[n(1, 0), n(5, 0)], [n(1, 2), n(4, 0)]],
        [[n(1, 4), n(3, 0)], [n(1, 5)]],
        [[n(1, 4), n(5, 0)], [n(4, 0)]],
        [[n(1, 2), n(3, 0)], [n(1, 0)]],
    ])
    add_m(6, "A", [], [
        [[n(2, 0), n(5, 4)], [n(4, 0)]],
        [[n(3, 0)], [n(4, 0)]],
        [[n(5, 4)], [n(4, 0)]],
        [[n(3, 0)], [n(4, 0)]],
    ])
    add_m(7, "A", [], [
        [[n(1, 0), n(5, 4)], [n(2, 7), n(4, 0)]],
        [[n(1, 4)], [n(1, 5)]],
        [[n(1, 4), n(5, 4)], [n(4, 0)]],
        [[n(2, 7)], [n(1, 0)]],
    ])
    add_m(8, "A", [], [
        [[n(1, 4), n(6, 2)], [n(4, 0)]],
        [[n(3, 0)], [n(4, 0)]],
        [[n(2, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(4, 0)]],
    ])
    add_m(9, "A", [], [
        [[n(1, 4), n(6, 2)], [n(4, 0)]],
        [[n(3, 0)], [n(2, 0)]],
        [[n(2, 0, tie=True), n(6, 2)], [n(4, 0)]],
        [[n(3, 0)], [n(4, 0)]],
    ])
    add_m(10, "A", [], [
        [[n(3, 3), n(5, 0)]],
        [[n(4, 4), n(5, 0)]],
        [[n(2, 0), n(5, 0, tie=True)]],
        [[n(4, 0), n(5, 0)]],
    ])
    add_m(11, "A", [], [
        [[n(3, 7), n(5, 5)], [n(2, 0), n(4, 5)]],
        [[n(3, 7)], [n(1, 0)]],
        [[n(3, 9, tech="s"), n(5, 7, tech="s")], [n(1, 0)]],
        [[n(2, 7), n(3, 7)], [n(1, 0)]],
    ])
    # 第 12 小节采用谱面编号小节的第一结尾；未编号的第二结尾不另造小节。
    add_m(12, "A", [], [
        [[n(1, 0, tie=True), n(5, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(2, 0)]],
        [[n(4, 4)]], [],
    ])

    # p.1, B。
    add_m(13, "B", [], [
        [[n(1, 4), n(2, 4), n(3, 6), n(5, 4)], [n(4, 4)]],
        [[n(1, 5), n(2, 4), n(3, 6)], [n(1, 4)]],
        [[n(1, 4, tie=True), n(5, 4)], [n(4, 4)]],
        [[n(2, 4), n(3, 6)], [n(1, 0)]],
    ])
    add_m(14, "B", [], [
        [[n(1, 0, tie=True), n(5, 9, tech="s")], [n(4, 9)]],
        [[n(3, 9)], [n(2, 0)]],
        [[n(1, 0)], [n(2, 0), n(4, 9)]],
        [[n(2, 0)]],
    ])
    add_m(15, "B", [], [
        [[n(1, 4), n(2, 4), n(3, 6), n(5, 4)], [n(4, 4)]],
        [[n(1, 5), n(2, 4), n(3, 6)], [n(1, 4)]],
        [[n(1, 4, tie=True), n(5, 4)], [n(4, 4)]],
        [[n(2, 4), n(3, 6)], [n(1, 0)]],
    ])

    # p.2, B 后半。
    add_m(16, "B", [], [
        [[n(1, 0, tie=True), n(5, 9)], [n(2, 9), n(3, 10), n(4, 9)]],
        [[n(1, 9)], [n(1, 11)]],
        [[n(1, 12)], [n(1, 9)]],
        [[n(1, 11)], [n(1, 12)]],
    ])
    add_m(17, "B", [], [
        [[n(1, 12), n(6, 9)], [n(4, 9)]],
        [[n(3, 10)], [n(1, 11)]],
        [[n(1, 11), n(6, 9)], [n(4, 9)]],
        [[n(3, 10)], [n(2, 12)]],
    ])
    add_m(18, "B", [], [
        [[n(2, 12), n(6, 9)], [n(4, 9)]],
        [[n(3, 10)], [n(2, 10)]],
        [[n(2, 10), n(6, 9)], [n(4, 9)]],
        [[n(3, 10)], [n(2, 9)]],
    ])
    add_m(19, "B", [], [
        [[n(2, 9), n(5, 7)], [n(4, 7)]],
        [[n(2, 7), n(3, 7), n(4, 7)], [n(2, 7)]],
        [[n(2, 7), n(5, 7)], [n(4, 7)]],
        [[n(3, 7), n(4, 7)], [n(2, 7)]],
    ])
    add_m(20, "B", [], [
        [[n(1, 7), n(2, 7), n(3, 10), n(5, 7)], [n(4, 7)]],
        [[n(3, 10)], [n(2, 7)]],
        [[n(3, 9), n(5, 7)], [n(2, 7), n(4, 7)]],
        [[n(3, 9)], [n(3, 10, tech="s")]],
    ])

    # p.2, C。
    add_m(21, "C", [], [
        [[n(2, 12), n(3, 14), n(4, 0), n(5, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(1, 12)]],
        [[n(1, 12), n(5, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(1, 14)]],
    ])
    add_m(22, "C", [], [
        [[n(1, 14), n(6, 11)], [n(4, 0)]],
        [[n(1, 12)], [n(4, 0)]],
        [[n(1, 11)], [n(4, 0)]],
        [[n(2, 12)], [n(3, 0)]],
    ])
    add_m(23, "C", [], [
        [[n(2, 12), n(6, 0)], [n(4, 0)]],
        [[n(2, 10), n(3, 10)], [n(1, 12)]],
        [[n(1, 12, tie=True), n(6, 0)], [n(4, 9)]],
        [[n(3, 10)], [n(2, 10)]],
    ])
    add_m(24, "C", [], [
        [[n(2, 10, tie=True), n(6, 0)], [n(4, 9)]],
        [[n(3, 10)], [n(1, 12)]],
        [[n(1, 12)], [], [], [n(1, 11)]],
        [[n(1, 11, tie=True), n(2, 12, to=14, tech="s")], []],
    ])
    add_m(25, "C", [], [
        [[n(2, 12), n(6, 11)], [n(4, 0)]],
        [[n(3, 0)], [n(4, 0)]],
        [[n(1, 14)], [n(3, 0)]],
        [[n(4, 0)], [n(3, 0)]],
    ])
    add_m(26, "C", [], [
        [[n(1, 12), n(5, 9)], [n(4, 9)]],
        [[n(3, 9)], [n(4, 9)]],
        [[n(1, 11)], [n(4, 9)]],
        [[n(2, 12)], [n(3, 0)]],
    ])
    add_m(27, "C", [], [
        [[n(2, 12), n(3, 10), n(4, 9), n(6, 9)], [n(4, 9)]],
        [[n(3, 10)], [n(2, 10)]],
        [[n(2, 10), n(6, 9)], [n(4, 9)]],
        [[n(3, 10)], [n(2, 9)]],
    ])
    add_m(28, "C", [], [
        [[n(2, 9), n(5, 7)], [n(4, 7)]],
        [[n(2, 7), n(3, 7)], [n(4, 7)]],
        [[n(1, 7), n(2, 7), n(3, 10)], [n(4, 7)]],
        [[n(1, 7), n(2, 7), n(3, 9, tech="s")]],
    ])

    # p.2, C2。
    add_m(29, "C2", [], [
        [[n(2, 12), n(3, 14), n(4, 0), n(5, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(1, 12)]],
        [[n(1, 12), n(5, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(1, 14)]],
    ])
    add_m(30, "C2", [], [
        [[n(1, 14), n(6, 11)], [n(4, 0)]],
        [[n(1, 12)], [n(4, 0)]],
        [[n(1, 11)], [n(4, 0)]],
        [[n(2, 12)], [n(3, 0)]],
    ])
    add_m(31, "C2", [], [
        [[n(2, 12), n(6, 0)], [n(4, 0)]],
        [[n(2, 10), n(3, 10), n(4, 9)], [n(1, 12)]],
        [[n(1, 12, tie=True), n(6, 0)], [n(4, 9)]],
        [[n(2, 10), n(3, 10)], [n(4, 9)]],
    ])
    add_m(32, "C2", [], [
        [[n(4, 9, tie=True), n(6, 0)], [n(4, 9)]],
        [[n(3, 10)], [n(1, 12)]],
        [[n(1, 12)], [], [], [n(1, 11)]],
        [[n(1, 11, tie=True), n(2, 12, to=14, tech="s")], []],
    ])
    add_m(33, "C2", [], [
        [[n(2, 12), n(6, 11)], [n(4, 0)]],
        [[n(3, 0)], [n(4, 0)]],
        [[n(1, 14)], [n(3, 0)]],
        [[n(4, 0)], [n(3, 0)]],
    ])
    add_m(34, "C2", [], [
        [[n(1, 12), n(5, 9)], [n(4, 9)]],
        [[n(3, 9)], [n(4, 9)]],
        [[n(1, 11)], [n(4, 9)]],
        [[n(2, 12)], [n(3, 0)]],
    ])
    add_m(35, "C2", [], [
        [[n(2, 12), n(3, 10), n(4, 9), n(6, 9)], [n(4, 9)]],
        [[n(3, 10)], [n(2, 10)]],
        [[n(2, 10), n(6, 9)], [n(4, 9)]],
        [[n(3, 10)], [n(2, 9)]],
    ])
    add_m(36, "C2", [], [
        [[n(2, 9), n(5, 7)], [n(4, 7)]],
        [[n(3, 7)], [n(2, 7)]],
        [[n(2, 7), n(3, 9), n(5, 7)]],
        [[n(1, 0)]],
    ])

    # p.2, Inter：尖括号数字全部是自然泛音。
    add_m(37, "Inter", [], [
        [[n(2, 7, harmonic="nh"), n(6, 0)], [n(3, 0)]],
        [[n(1, 12, harmonic="nh")], [n(3, 0)]],
        [[n(1, 7, harmonic="nh")]],
        [[n(2, 7, harmonic="nh")]],
    ])
    add_m(38, "Inter", [], [
        [[n(4, 4, harmonic="nh"), n(5, 4)], [n(4, 0)]],
        [[n(1, 5, harmonic="nh")], [n(3, 0)]],
        [[n(2, 4, harmonic="nh")]], [],
    ])
    add_m(39, "Inter", [], [
        [[n(2, 7, harmonic="nh"), n(6, 9)], [n(3, 0)]],
        [[n(1, 12, harmonic="nh")], []],
        [[n(1, 7, harmonic="nh"), n(5, 7)], [n(3, 0)]],
        [[n(2, 7, harmonic="nh")], []],
    ])
    add_m(40, "Inter", [], [
        [[n(4, 4, harmonic="nh"), n(5, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(4, 0)]],
        [[n(2, 7, harmonic="nh")], [n(3, 0)]],
        [[n(1, 12, harmonic="nh")]],
    ])
    add_m(41, "Inter", [], [
        [[n(1, 7, harmonic="nh"), n(6, 0)], [n(3, 0)]],
        [[n(2, 7, harmonic="nh")], [n(3, 0)]],
        [[n(1, 5, harmonic="nh")], [n(3, 0)]],
        [[n(2, 4, harmonic="nh")]],
    ])
    add_m(42, "Inter", [], [
        [[n(2, 5, harmonic="nh"), n(5, 4)], [n(4, 0)]],
        [[n(3, 0)], [n(4, 0)]],
        [[n(1, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(4, 0)]],
    ])

    # p.3, Inter 末尾与 Coda；第 44 小节印有 D.S.。
    add_m(43, "Inter", [], [
        [[n(1, 7, harmonic="nh"), n(6, 9)], [n(3, 0)]],
        [[n(2, 7, harmonic="nh")]],
        [[n(1, 5, harmonic="nh"), n(5, 7)], [n(3, 0)]],
        [[n(2, 4, harmonic="nh")]],
    ])
    add_m(44, "Inter (D.S.)", [], [
        [[n(1, 5, harmonic="nh"), n(2, 5, harmonic="nh"), n(3, 5, harmonic="nh"), n(5, 0)], [n(3, 0)]],
        [[n(2, 0)], [n(3, 0)]],
        [[n(4, 4)]], [],
    ])
    add_m(45, "Coda", [], [
        [[n(1, 7), n(5, 7, tie=True)], [n(3, 10)]],
        [[n(2, 7)], [n(1, 7)]],
        [[n(3, 9), n(5, 7)], [n(2, 7), n(4, 7)]],
        [[n(1, 7), n(3, 9)], [n(3, 10, tech="s")]],
    ])

    # p.3, C3。
    add_m(46, "C3", [], [
        [[n(1, 0), n(2, 12), n(3, 14), n(4, 0), n(5, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(1, 12)]],
        [[n(1, 12), n(5, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(1, 14)]],
    ])
    add_m(47, "C3", [], [
        [[n(1, 14), n(6, 11)], [n(4, 0)]],
        [[n(1, 12)], [n(4, 0)]],
        [[n(1, 11), n(6, 11)], [n(4, 0)]],
        [[n(2, 12)], [n(3, 0)]],
    ])
    add_m(48, "C3", [], [
        [[n(2, 12), n(6, 0)]],
        [[n(2, 10), n(3, 10), n(4, 9)], [n(1, 12)]],
        [[n(1, 12, tie=True), n(6, 0)], [n(4, 9)]],
        [[n(2, 10), n(3, 10)], [n(4, 9)]],
    ])
    add_m(49, "C3", [], [
        [[n(4, 9, tie=True), n(6, 0)], [n(4, 9)]],
        [[n(3, 10)], [n(1, 12)]],
        [[n(1, 12)], [], [], [n(1, 11)]],
        [[n(1, 11, tie=True), n(2, 12, to=14, tech="s")], []],
    ])
    add_m(50, "C3", [], [
        [[n(2, 12), n(6, 11)], [n(4, 0)]],
        [[n(3, 0)], [n(4, 0)]],
        [[n(1, 14)], [n(3, 0)]],
        [[n(2, 12)], [n(3, 0)]],
    ])
    add_m(51, "C3", [], [
        [[n(1, 12), n(5, 9)], [n(4, 9)]],
        [[n(3, 10)], [n(4, 9)]],
        [[n(1, 11), n(2, 9), n(3, 10)], [n(4, 9)]],
        [[n(2, 12)], [n(1, 0)]],
    ])
    add_m(52, "C3", [], [
        [[n(2, 12), n(3, 10), n(4, 9), n(6, 9)], [n(4, 9)]],
        [[n(3, 10)], [n(2, 10)]],
        [[n(2, 10), n(6, 9)], [n(4, 9)]],
        [[n(3, 10)], [n(2, 9)]],
    ])
    add_m(53, "C3", [], [
        [[n(2, 9), n(5, 7)], [n(4, 7)]],
        [[n(2, 7), n(3, 7)], [n(4, 7)]],
        [[n(1, 7), n(2, 7), n(3, 10)], [n(4, 7)]],
        [[n(1, 7), n(2, 7), n(3, 9, tech="s")]],
    ])

    # p.3, C4。
    add_m(54, "C4", [], [
        [[n(1, 0), n(2, 12), n(3, 14), n(4, 0), n(5, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(1, 12)]],
        [[n(1, 12), n(5, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(1, 14)]],
    ])
    add_m(55, "C4", [], [
        [[n(1, 14), n(6, 11)], [n(4, 0)]],
        [[n(1, 12)], [n(4, 0)]],
        [[n(1, 11), n(6, 11)], [n(4, 0)]],
        [[n(2, 12)], [n(3, 0)]],
    ])
    add_m(56, "C4", [], [
        [[n(2, 12), n(6, 0)]],
        [[n(2, 10), n(3, 10), n(4, 9)], [n(1, 12)]],
        [[n(1, 12, tie=True), n(6, 0)], [n(4, 9)]],
        [[n(2, 10), n(3, 10)], [n(4, 9)]],
    ])
    add_m(57, "C4", [], [
        [[n(4, 9, tie=True), n(6, 0)], [n(4, 9)]],
        [[n(3, 10)], [n(1, 12)]],
        [[n(1, 12)], [], [], [n(1, 11)]],
        [[n(1, 11, tie=True), n(2, 12, to=14, tech="s")], []],
    ])
    add_m(58, "C4", [], [
        [[n(2, 12), n(6, 11)], [n(4, 0)]],
        [[n(3, 0)], [n(4, 0)]],
        [[n(1, 14)], [n(3, 0)]],
        [[n(4, 0)], [n(3, 0)]],
    ])
    add_m(59, "C4", [], [
        [[n(1, 12), n(5, 9)], [n(4, 9)]],
        [[n(3, 9)], [n(4, 9)]],
        [[n(1, 11)], [n(4, 9)]],
        [[n(2, 12)], [n(3, 0)]],
    ])
    add_m(60, "C4", [], [
        [[n(2, 12), n(3, 10), n(4, 9), n(6, 9)], [n(4, 9)]],
        [[n(3, 10)], [n(2, 10)]],
        [[n(2, 10), n(6, 9)], [n(4, 9)]],
        [[n(3, 10)], [n(2, 9)]],
    ])
    add_m(61, "C4", [], [
        [[n(2, 9), n(5, 7)], [n(4, 7)]],
        [[n(1, 7), n(2, 7), n(3, 7)], []],
        [[n(1, 7), n(2, 7), n(3, 10)], [n(4, 7)]],
        [[n(2, 7), n(3, 9)], [n(3, 9)]],
    ])

    # p.3, Ending；第 62 小节第 1 拍比 Intro 多一个 1 弦空弦。
    add_m(62, "Ending", [], [
        [[n(1, 0), n(5, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(2, 0)]],
        [[n(3, 3)], [n(4, 4)]],
        [[n(3, 0)], [n(4, 0)]],
    ])
    add_m(63, "Ending", [], [
        [[n(4, 0, tie=True), n(5, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(2, 0)]],
        [[n(1, 12, harmonic="nh")], [n(2, 12, harmonic="nh")]],
        [[n(1, 7, harmonic="nh")], [n(2, 7, harmonic="nh")]],
    ])
    add_m(64, "Ending", [], [
        [[n(2, 7, tie=True, harmonic="nh"), n(5, 0)], [n(4, 0)]],
        [[n(3, 0)], [n(2, 0)]],
        [[n(3, 3)], [n(4, 4)]],
        [[n(3, 0)], [n(4, 0)]],
    ])
    add_m(65, "Ending (Fermata)", [], [
        [[n(3, 4), n(5, 0)]], [], [], [],
    ])

    assert len(measures) == 65, f"Expected 65 measures, got {len(measures)}"
    assert [measure["id"] for measure in measures] == list(range(1, 66))
    for measure in measures:
        assert len(measure["beats"]) == 4
        assert [beat["beat"] for beat in measure["beats"]] == [1, 2, 3, 4]
        measure_note_count = 0
        for beat in measure["beats"]:
            assert 0 <= len(beat["events"]) <= 4, f"M{measure['id']} beat {beat['beat']}"
            for event in beat["events"]:
                for note in event:
                    measure_note_count += 1
                    assert 1 <= note["string"] <= 6
                    assert isinstance(note["fret"], int) and 0 <= note["fret"] <= 14
                    assert note.get("harmonic") in (None, "nh")
        assert measure_note_count > 0, f"M{measure['id']}: empty measure"

    return {
        "id": "earth-angel",
        "meta": {
            "title": "Earth Angel",
            "subtitle": "押尾光太郎 · 元子弹吉他教学 (BV1Za4y1L7JW) · 特殊调弦 A E E F♯ B E",
            "videoUrl": "https://www.bilibili.com/video/BV1Za4y1L7JW/",
            "scoreUrl": "https://www.bilibili.com/read/cv7519392",
            "difficultyStars": 2,
            "difficultyLabel": "★★",
            "bpm": 72,
            "bpmRange": [70, 75],
            "tuningName": "A E E F♯ B E",
            "playKey": "A",
            "halfStepDown": False,
            "capo": 0,
            "defaultHalfStepDown": False,
            "defaultCapo": 0,
            "maxCapoChoice": 0,
            "fretCount": 14,
            "inlayFrets": [3, 5, 7, 9, 12],
            "strings": [
                {"string": 1, "label": "1弦(E)", "standardMidi": 64},
                {"string": 2, "label": "2弦(B)", "standardMidi": 59},
                {"string": 3, "label": "3弦(F♯)", "standardMidi": 54},
                {"string": 4, "label": "4弦(E)", "standardMidi": 52},
                {"string": 5, "label": "5弦(E)", "standardMidi": 52},
                {"string": 6, "label": "6弦(A)", "standardMidi": 45},
            ],
            "measuresPerRow": 2,
            "defaultMeasure": 1,
            "transcriptionStatus": "initial-from-score",
            "sourcePages": [
                "assets/scores/earth-angel/score_page_01.gif",
                "assets/scores/earth-angel/score_page_02.gif",
                "assets/scores/earth-angel/score_page_03.gif",
            ],
            "printedPlaybackOrder": "1–12 → 5–44 → 5–19 → 45–65（仅记录原谱提示，未展开）",
            "transcriptionNotes": (
                "按第 1–3 页正式谱逐小节初录，保留 1–65 原谱编号；第 4 页双吉他补充谱未混入。"
                "第 5 小节 Segno、第 19 小节 to Coda、第 44 小节 D.S. 与第 45 小节 Coda 仅作结构标记，不生成反复后的小节。"
                "第 12 小节录入编号小节的第一结尾，谱面紧随其后的未编号第二结尾未另造编号小节。"
                "每拍以 1/2/3/4 个子事件记录发音位置；四分及更长音符只写起始子事件，其余位置留空。"
                "第 24/32/49/57 小节第 3 拍用四个十六分位置近似表示附点八分加十六分，滑弦 12→14 用 tech='s'、to=14 表示，不额外重拨目标音。"
                "原谱 g. 的进入/离开滑音若未给起点或终点，只保留 tech='s'，不补造品位。"
                "琶音波浪线落在同一子事件，未虚构依次拨弦的细分时间；原谱跨弦弧线不强行解释为同音延音。"
                "原谱未标左手指法，按品音符finger留空；和弦顶标留空，因为正式谱没有和弦名称。"
            ),
        },
        "fingerColors": {
            "大": "#7c3aed",
            "食": "#2563eb",
            "中": "#059669",
            "无": "#d97706",
            "小": "#dc2626",
        },
        "measures": measures,
    }


if __name__ == "__main__":
    config = build_earth_angel_song_config()
    note_count = sum(
        len(event)
        for measure in config["measures"]
        for beat in measure["beats"]
        for event in beat["events"]
    )
    print(f"Built Earth Angel config with {len(config['measures'])} measures and {note_count} note events.")
