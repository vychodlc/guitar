#!/usr/bin/env python3
"""
《WALTZ1310》 - 押尾光太郎，元子弹吉他原谱逐小节转录。

来源：assets/scores/waltz-1310/score_page_01.jpg ~ score_page_05.jpg。
（封面清理前为第 02~06 张；）实际 TAB 谱面编号 1~137。
Standard Tuning（E A D G B E），未标 Capo，3/4，建议速度 122 BPM。

当前构建器固定使用四个拍位，因此每个原谱 3/4 小节的前三拍放在拍位
1~3，拍位 4 一律为空；这不是原谱多了一拍。原谱附记演奏顺序为：
1~25 -> 1~20 -> 26~137；这里保留谱面编号，不展开重复演奏。

原谱没有左手指法数字，故按品音符的 finger 留空，不虚构指法。波浪扫弦
在当前事件模型中记为同拍和弦；g. 滑入/滑出保留 tech="g"，s. 保留目标
品位。括号延音用 tie=True 表示，不是重新拨弦。
无法确认的小节：无；137 个小节均已逐页核对。
"""


def n(string, fret, finger=None, ghost=False, tie=False, to=None, tech="", to2=None):
    if finger is None:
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
    return item


def c(name, beat=1):
    return {"beat": beat, "name": name}


def make_beat(beat_idx, sub_events):
    dots_by_string = {}
    for event in sub_events:
        for note in event:
            fret = note["fret"]
            finger = note.get("finger", "")
            if fret >= 1 and finger in ("大", "食", "中", "无", "小"):
                dot = {
                    "string": note["string"],
                    "fret": fret,
                    "finger": finger,
                    "active": not note.get("tie", False),
                }
                if note.get("to") is not None:
                    dot["to"] = note["to"]
                    dot["tech"] = note.get("tech", "")
                dots_by_string[note["string"]] = dot
    return {
        "beat": beat_idx,
        "fretboard": [dots_by_string[key] for key in sorted(dots_by_string)],
        "events": sub_events,
    }


def build_waltz1310_song_config():
    measures = []

    def add_m(mid, section, chords, beat1, beat2, beat3):
        # 原谱只有三拍；第四拍是固定四拍数据结构的兼容空位。
        beats = [make_beat(index, events) for index, events in enumerate(
            (beat1, beat2, beat3, []), start=1
        )]
        measures.append({
            "id": mid,
            "section": section,
            "chords": chords,
            "beats": beats,
        })

    # Intro，谱页 02，M1~25。
    add_m(1, "Intro", [],
          [[n(1, 7)]], [[n(2, 7)]], [[n(1, 7)]])
    add_m(2, "Intro", [],
          [[n(1, 7)]], [[n(3, 6)]], [[n(1, 7)]])
    add_m(3, "Intro", [],
          [[n(1, 7)]], [[n(3, 5)]], [[n(1, 7, tech="g")]])
    add_m(4, "Intro", [],
          [[n(1, 3), n(2, 3), n(3, 4)]], [], [])
    add_m(5, "Intro", [],
          [[n(2, 3), n(3, 4)]], [[n(1, 3)]], [[n(2, 3)]])
    add_m(6, "Intro", [],
          [[n(2, 2), n(3, 3)]], [[n(1, 3)]], [[n(2, 2)]])
    add_m(7, "Intro", [],
          [[n(2, 1), n(4, 2)]], [[n(1, 3)]], [[n(2, 1)]])
    add_m(8, "Intro", [c("D7")],
          [[n(1, 2), n(2, 1), n(4, 0)]], [], [])
    add_m(9, "Intro", [],
          [[n(1, 2, tie=True), n(2, 1, tie=True), n(4, 0, tie=True)]],
          [], [[n(4, 0)]])

    # A，M10~30；M21~25 是第一结尾，M26 是第二结尾。
    add_m(10, "A", [c("G")],
          [[n(6, 3), n(2, 0)]], [[n(4, 0)]], [[n(4, 0)]])
    add_m(11, "A", [c("D/F#")],
          [[n(6, 2), n(2, 3)]], [[n(2, 2), n(3, 0)]],
          [[n(2, 2), n(3, 0)]])
    add_m(12, "A", [c("C/E")],
          [[n(6, 0), n(2, 1)]], [[n(3, 0), n(4, 2)]],
          [[n(3, 0), n(4, 2)]])
    add_m(13, "A", [c("G/D")],
          [[n(2, 0), n(4, 0)]], [[n(3, 0)]], [[n(4, 0)]])
    add_m(14, "A", [c("C#dim")],
          [[n(5, 4), n(4, 2)]], [[n(5, 4)]], [[n(3, 0)]])
    add_m(15, "A", [c("Csus4")],
          [[n(5, 3), n(4, 4)]], [[n(3, 0)]], [[n(3, 2)]])
    add_m(16, "A", [c("Bm7")],
          [[n(5, 2), n(2, 3)]], [[n(2, 2)]], [[n(2, 2)]])
    add_m(17, "A", [c("E")],
          [[n(6, 0), n(4, 6), n(3, 4)]], [[n(3, 5)]], [[n(3, 7)]])
    add_m(18, "A", [c("Am")],
          [[n(5, 0), n(2, 5)]], [[n(2, 7), n(3, 5), n(4, 5)]],
          [[n(2, 8)]])
    add_m(19, "A", [c("Adim/C")],
          [[n(5, 3), n(3, 2)]], [[n(4, 1)]], [[n(4, 1)]])
    add_m(20, "A", [c("Bm7")],
          [[n(6, 7), n(4, 7), n(3, 7)]], [[n(1, 5)]], [[n(1, 7)]])
    add_m(21, "A", [c("Em7")],
          [[n(5, 0), n(3, 0)]], [[n(4, 0)]], [[n(2, 0)]])
    add_m(22, "A", [c("C#m7")],
          [[n(5, 4), n(3, 0)]], [[n(2, 2)]], [[n(3, 0)]])
    add_m(23, "A", [],
          [[n(5, 4), n(2, 0)]], [[n(3, 0)]], [[n(4, 0)]])
    add_m(24, "A", [c("D5")],
          [[n(4, 0), n(3, 2)]], [], [[n(1, 3)]])
    add_m(25, "A", [],
          [[n(1, 2), n(4, 0, tie=True)]], [], [[n(4, 0)]])
    add_m(26, "A", [c("Em")],
          [[n(6, 0), n(2, 8)]], [[n(2, 5)]], [[n(2, 7)]])
    add_m(27, "A", [c("Am")],
          [[n(5, 0), n(2, 8)]], [[n(2, 5)]], [[n(2, 5)]])
    add_m(28, "A", [c("D7")],
          [[n(4, 0), n(1, 0)]], [[n(2, 1)]], [[n(1, 2), n(3, 2)]])
    add_m(29, "A", [c("G")],
          [[n(6, 3), n(1, 3)]], [[n(3, 0)]], [[n(4, 0)]])
    add_m(30, "A", [c("D")],
          [[n(1, 2), n(2, 3), n(3, 2), n(4, 0)]],
          [[n(1, 3), n(3, 4)]], [[n(1, 5), n(3, 5)]])

    # B，谱页 03，M31~46。
    add_m(31, "B", [c("G")],
          [[n(6, 3), n(1, 7)]], [[n(2, 0), n(4, 0)]], [[n(3, 0)]])
    add_m(32, "B", [c("D/F#")],
          [[n(6, 2), n(1, 5)]], [[n(2, 3), n(4, 0)]],
          [[n(4, 0, tie=True)]])
    add_m(33, "B", [c("Em")],
          [[n(6, 0), n(2, 8, tech="g")]], [[n(1, 7), n(3, 0)]],
          [[n(1, 8)]])
    add_m(34, "B", [c("D5"), c("G", 2)],
          [[n(4, 0), n(2, 5)]], [[n(1, 7), n(3, 0)]], [[n(2, 8)]])
    add_m(35, "B", [c("C")],
          [[n(6, 8), n(1, 0)]], [[n(3, 0)]], [[n(1, 12, tech="g")]])
    add_m(36, "B", [c("D7")],
          [[n(4, 0), n(1, 10)]], [[n(1, 7)]], [[n(1, 8)], []])
    add_m(37, "B", [c("G")],
          [[n(6, 3), n(1, 7)]], [[n(2, 0), n(4, 0)]], [[n(4, 0)]])
    add_m(38, "B", [c("G#dim")],
          [[n(6, 4), n(4, 0, tie=True)]], [[n(2, 3), n(3, 4)]],
          [[n(3, 4)]])
    add_m(39, "B", [c("Am")],
          [[n(6, 5), n(3, 5), n(1, 5)]], [[n(1, 4), n(3, 5)]],
          [[n(1, 5, tech="g")]])
    add_m(40, "B", [c("B")],
          [[n(6, 7), n(1, 8)]], [[n(1, 7), n(3, 8)]], [[n(1, 5)]])
    add_m(41, "B", [c("E"), c("D#dim", 3)],
          [[n(6, 0), n(1, 8)]], [[n(1, 7), n(2, 0)]],
          [[n(6, 6), n(1, 5)]])
    add_m(42, "B", [c("Dsus4")],
          [[n(4, 0), n(2, 7, to=8, tech="s")]], [[n(3, 0)]], [[n(1, 7)]])
    add_m(43, "B", [c("Cmaj7")],
          [[n(5, 3), n(1, 0)]], [[n(3, 0)]], [[n(3, 0, tie=True)]])
    add_m(44, "B", [c("Am")],
          [[n(5, 0), n(3, 5), n(2, 5)]], [[n(2, 7), n(4, 7)]],
          [[n(2, 8)]])
    add_m(45, "B", [c("D7")],
          [[n(4, 0), n(1, 5)]], [[n(2, 5), n(3, 5)]], [[n(2, 6)]])
    add_m(46, "B", [],
          [[n(2, 7), n(4, 0, tie=True)]], [], [[n(3, 7)]])

    # B2，M47~62；M54 的第三拍只有 3 弦 4。
    add_m(47, "B2", [c("G")],
          [[n(6, 3), n(1, 7)]], [[n(2, 0), n(4, 0)]], [[n(3, 0)]])
    add_m(48, "B2", [c("D/F#")],
          [[n(6, 2), n(1, 5)]], [[n(2, 3), n(4, 0)]],
          [[n(4, 0, tie=True)]])
    add_m(49, "B2", [c("Em")],
          [[n(6, 0), n(2, 8, tech="g")]], [[n(1, 7), n(3, 0)]],
          [[n(1, 8)]])
    add_m(50, "B2", [c("D5"), c("G", 2)],
          [[n(4, 0), n(2, 5)]], [[n(1, 7), n(3, 0)]], [[n(2, 8)]])
    add_m(51, "B2", [c("C")],
          [[n(6, 8), n(1, 0)]], [[n(3, 0)]], [[n(1, 12, tech="g")]])
    add_m(52, "B2", [c("D7")],
          [[n(4, 0), n(1, 10)]], [[n(1, 7)]], [[n(1, 8)], []])
    add_m(53, "B2", [c("G")],
          [[n(6, 3), n(1, 7)]], [[n(2, 0), n(4, 0)]], [[n(4, 0)]])
    add_m(54, "B2", [c("G#dim")],
          [[n(6, 4), n(4, 0, tie=True)]], [[n(2, 3), n(3, 4)]],
          [[n(3, 4)]])
    add_m(55, "B2", [c("Am")],
          [[n(6, 5), n(1, 5)]], [[n(1, 4), n(3, 5)]],
          [[n(1, 5, tech="g")]])
    add_m(56, "B2", [c("B")],
          [[n(6, 7), n(1, 8)]], [[n(1, 7), n(3, 8)]], [[n(1, 5)]])
    add_m(57, "B2", [c("E"), c("D#dim", 3)],
          [[n(6, 0), n(1, 8)]], [[n(1, 7), n(2, 0)]],
          [[n(6, 6), n(1, 5)]])
    add_m(58, "B2", [c("Dsus4")],
          [[n(4, 0), n(2, 7, to=8, tech="s")]], [[n(3, 0)]], [[n(1, 7)]])
    add_m(59, "B2", [c("Cadd11")],
          [[n(5, 3), n(1, 0)]], [[n(3, 0), n(1, 2)]],
          [[n(1, 3, tech="g")]])
    add_m(60, "B2", [c("CmM7")],
          [[n(6, 8), n(1, 7)]], [[n(1, 10)]], [[n(1, 8)]])
    add_m(61, "B2", [c("Dsus4")],
          [[n(2, 8), n(3, 7), n(4, 0)]], [], [])
    add_m(62, "B2", [],
          [[n(2, 8, tie=True), n(3, 7, tie=True), n(4, 0, tie=True)]],
          [], [[n(1, 0)]])

    # Inter，谱页 04，M63~78。
    add_m(63, "Inter", [c("Cadd9")],
          [[n(5, 3), n(2, 3)]], [[n(3, 0)]], [[n(1, 0)]])
    add_m(64, "Inter", [],
          [[n(5, 3), n(2, 3)]], [[n(3, 0)]], [[n(1, 3), n(4, 0)]])
    add_m(65, "Inter", [c("Gmaj7/B")],
          [[n(5, 2), n(1, 2)]], [[n(3, 0)]], [[n(2, 3)]])
    add_m(66, "Inter", [c("Em/B")],
          [[n(5, 2), n(2, 0)]], [[n(3, 0)]], [[n(1, 0)]])
    add_m(67, "Inter", [c("Cadd9")],
          [[n(5, 3), n(2, 3)]], [[n(3, 0)]], [[n(1, 0)]])
    add_m(68, "Inter", [],
          [[n(5, 3), n(2, 3)]], [[n(3, 0)]], [[n(1, 3)]])
    add_m(69, "Inter", [c("Gmaj7")],
          [[n(6, 3), n(2, 0), n(1, 2)]], [], [])
    add_m(70, "Inter", [],
          [[n(6, 3, tie=True), n(2, 0, tie=True), n(1, 2, tie=True)]],
          [], [[n(1, 0)]])
    add_m(71, "Inter", [c("Cadd9")],
          [[n(5, 3), n(2, 3)]], [[n(3, 0)]], [[n(1, 0)]])
    add_m(72, "Inter", [],
          [[n(5, 3), n(2, 3)]], [[n(3, 0)]], [[n(2, 3), n(4, 0)]])
    add_m(73, "Inter", [c("Gmaj7/B")],
          [[n(5, 2), n(1, 2)]], [[n(3, 0)]], [[n(2, 3)]])
    add_m(74, "Inter", [c("E")],
          [[n(6, 0), n(3, 1), n(2, 0)]], [], [[n(1, 0)]])
    add_m(75, "Inter", [c("Asus4")],
          [[n(5, 0), n(2, 3)]], [[n(2, 5), n(3, 5)]], [[n(1, 0)]])
    add_m(76, "Inter", [],
          [[n(5, 0, tie=True), n(2, 3)]], [], [[n(1, 3)]])
    add_m(77, "Inter", [c("D7")],
          [[n(4, 0), n(1, 2)]], [[n(2, 2)]], [[n(1, 0)]])
    add_m(78, "Inter", [],
          [[n(2, 1), n(3, 2), n(4, 0)]], [], [])

    # A2，M79~94；M88、M90~94 与 A 段对应位置并不相同。
    add_m(79, "A2", [c("G")],
          [[n(6, 3), n(2, 0)]], [[n(4, 0)]], [[n(4, 0)]])
    add_m(80, "A2", [c("D/F#")],
          [[n(6, 2), n(2, 3)]], [[n(2, 2), n(3, 0)]],
          [[n(2, 2), n(3, 0)]])
    add_m(81, "A2", [c("C/E")],
          [[n(6, 0), n(2, 1)]], [[n(3, 0), n(4, 2)]],
          [[n(3, 0), n(4, 2)]])
    add_m(82, "A2", [c("G/D")],
          [[n(2, 0), n(4, 0)]], [[n(3, 0)]], [[n(4, 0)]])
    add_m(83, "A2", [c("C#dim")],
          [[n(5, 4), n(4, 2)]], [[n(5, 4)]], [[n(3, 0)]])
    add_m(84, "A2", [c("Csus4")],
          [[n(5, 3), n(4, 4)]], [[n(3, 0)]], [[n(3, 2)]])
    add_m(85, "A2", [c("Bm7")],
          [[n(5, 2), n(2, 3)]], [[n(2, 2)]], [[n(2, 2)]])
    add_m(86, "A2", [c("E")],
          [[n(6, 0), n(4, 6), n(3, 4)]], [[n(3, 5)]], [[n(3, 7)]])
    add_m(87, "A2", [c("Am")],
          [[n(5, 0), n(2, 5)]], [[n(2, 7), n(3, 5), n(4, 5)]],
          [[n(2, 8)]])
    add_m(88, "A2", [c("Adim/C")],
          [[n(5, 3), n(4, 1), n(3, 2)]], [[n(4, 1)]], [])
    add_m(89, "A2", [c("Bm7")],
          [[n(6, 7), n(4, 7), n(3, 7)]], [[n(1, 5)]], [[n(1, 7)]])
    add_m(90, "A2", [c("Am")],
          [[n(5, 0), n(2, 8)]], [[n(1, 5)]], [[n(1, 7)]])
    add_m(91, "A2", [c("D7")],
          [[n(4, 0), n(1, 8)]], [[n(2, 5), n(3, 0)]], [])
    add_m(92, "A2", [c("D7")],
          [[n(4, 0), n(2, 1), n(1, 0)]], [[n(3, 0, tie=True)]],
          [[n(1, 2), n(3, 2)]])
    add_m(93, "A2", [c("G")],
          [[n(6, 3), n(1, 3)]], [[n(2, 0), n(3, 0)]], [[n(3, 0)]])
    add_m(94, "A2", [c("D")],
          [[n(1, 2), n(3, 2), n(4, 0)]],
          [[n(1, 3), n(3, 4)]], [[n(1, 5), n(3, 5)]])

    # B3，M95~110。
    add_m(95, "B3", [c("G")],
          [[n(6, 3), n(1, 7)]], [[n(2, 0), n(4, 0)]], [[n(3, 0)]])
    add_m(96, "B3", [c("D/F#")],
          [[n(6, 2), n(1, 5)]], [[n(2, 3), n(4, 0)]], [[n(2, 3)]])
    add_m(97, "B3", [c("Em")],
          [[n(6, 0), n(2, 8, tech="g")]], [[n(1, 7), n(3, 0)]],
          [[n(1, 8)]])
    add_m(98, "B3", [c("D5"), c("G", 2)],
          [[n(4, 0), n(2, 5)]], [[n(1, 7), n(3, 0)]], [[n(2, 8)]])
    add_m(99, "B3", [c("C")],
          [[n(6, 8), n(1, 0)]], [[n(3, 0)]], [[n(1, 12, tech="g")]])
    add_m(100, "B3", [c("D7")],
          [[n(4, 0), n(1, 10)]], [[n(1, 7)]], [[n(1, 8)], []])
    add_m(101, "B3", [c("G")],
          [[n(6, 3), n(1, 7)]], [[n(2, 0), n(4, 0)]], [[n(4, 0)]])
    add_m(102, "B3", [c("G#dim")],
          [[n(6, 4), n(4, 0, tie=True)]], [[n(1, 3), n(3, 4)]],
          [[n(2, 3)]])
    add_m(103, "B3", [c("Am")],
          [[n(6, 5), n(1, 5)]], [[n(1, 4), n(3, 5)]],
          [[n(1, 5, tech="g")]])
    add_m(104, "B3", [c("B")],
          [[n(6, 7), n(1, 8)]], [[n(1, 7), n(3, 8)]], [[n(1, 5)]])
    add_m(105, "B3", [c("E"), c("D#dim", 3)],
          [[n(6, 0), n(1, 8)]], [[n(1, 7), n(2, 0)]],
          [[n(6, 6), n(1, 5)]])
    add_m(106, "B3", [c("Dsus4")],
          [[n(4, 0), n(2, 7, to=8, tech="s")]], [[n(3, 0)]], [[n(1, 7)]])
    add_m(107, "B3", [c("Cmaj7")],
          [[n(5, 3), n(1, 0)]], [[n(3, 0)]], [[n(1, 0)]])
    add_m(108, "B3", [c("Am")],
          [[n(5, 0), n(3, 5), n(2, 5)]], [[n(2, 7), n(4, 7)]],
          [[n(2, 8)]])
    add_m(109, "B3", [c("D7")],
          [[n(4, 0), n(1, 5)]], [[n(2, 5), n(3, 5)]], [[n(2, 6)]])
    add_m(110, "B3", [],
          [[n(2, 7), n(4, 0, tie=True)]], [], [[n(3, 7)]])

    # B4，谱页 05，M111~126。
    add_m(111, "B4", [c("G")],
          [[n(6, 3), n(1, 7)]], [[n(2, 0), n(4, 0)]], [[n(3, 0)]])
    add_m(112, "B4", [c("D/F#")],
          [[n(6, 2), n(1, 5)]], [[n(2, 3)]], [[n(4, 0)]])
    add_m(113, "B4", [c("Em")],
          [[n(6, 0), n(2, 8, tech="g")]], [[n(1, 7), n(3, 0)]],
          [[n(1, 8)]])
    add_m(114, "B4", [c("D5"), c("G", 2)],
          [[n(4, 0), n(2, 5)]], [[n(1, 7), n(3, 0)]], [[n(2, 8)]])
    add_m(115, "B4", [c("C")],
          [[n(6, 8), n(1, 0)]], [[n(3, 0)]], [[n(1, 12, tech="g")]])
    add_m(116, "B4", [c("D7")],
          [[n(4, 0), n(1, 10)]], [[n(1, 7)]], [[n(1, 8)], []])
    add_m(117, "B4", [c("G")],
          [[n(6, 3), n(1, 7)]], [[n(2, 0), n(4, 0)]], [[n(4, 0)]])
    add_m(118, "B4", [c("G#dim")],
          [[n(6, 4), n(4, 0, tie=True)]], [[n(1, 3), n(3, 4)]], [])
    add_m(119, "B4", [c("Am")],
          [[n(6, 5), n(1, 5)]], [[n(1, 4), n(3, 5)]],
          [[n(1, 5, tech="g")]])
    add_m(120, "B4", [c("B")],
          [[n(6, 7), n(1, 8)]], [[n(1, 7), n(3, 8)]], [[n(1, 5)]])
    add_m(121, "B4", [c("E"), c("D#dim", 3)],
          [[n(6, 0), n(1, 8)]], [[n(1, 7), n(2, 0)]],
          [[n(6, 6), n(1, 5)]])
    add_m(122, "B4", [c("Dsus4")],
          [[n(4, 0), n(2, 7, to=8, tech="s")]], [[n(3, 0)]], [[n(1, 7)]])
    add_m(123, "B4", [c("Cadd11")],
          [[n(5, 3), n(1, 0)]], [[n(3, 0), n(1, 2)]],
          [[n(1, 3, tech="g")]])
    add_m(124, "B4", [c("CmM7")],
          [[n(6, 8), n(2, 8), n(1, 7)]], [[n(1, 10)]], [[n(1, 8)]])
    add_m(125, "B4", [c("Gsus2/A")],
          [[n(5, 0), n(3, 7), n(2, 8)]], [[n(4, 7)]], [])
    add_m(126, "B4", [c("F#/A#")],
          [[n(6, 6), n(3, 6), n(2, 7)]], [], [[n(2, 8)]])

    # Ending，M127~137；最后和弦为一个事件加三个空拍位。
    add_m(127, "Ending", [c("Am")],
          [[n(5, 0), n(3, 5), n(2, 5)]], [[n(1, 7)]], [[n(1, 8)]])
    add_m(128, "Ending", [],
          [[n(5, 0, tie=True), n(2, 8), n(1, 7)]],
          [[n(1, 10)]], [[n(1, 8)]])
    add_m(129, "Ending", [c("Em")],
          [[n(6, 0), n(3, 9), n(2, 8)]],
          [[n(1, 7), n(2, 8)]], [[n(1, 8), n(2, 7)]])
    add_m(130, "Ending", [c("Am7")],
          [[n(5, 0), n(2, 8)]], [[n(4, 7)]], [[n(3, 0)]])
    add_m(131, "Ending", [c("Am")],
          [[n(5, 0), n(3, 5), n(2, 5)]], [[n(1, 7)]], [[n(1, 8)], []])
    add_m(132, "Ending", [c("Bm7/D")],
          [[n(4, 0), n(3, 5), n(1, 7)]], [[n(1, 5)]], [[n(1, 8)]])
    add_m(133, "Ending", [c("G/B")],
          [[n(6, 7), n(2, 8)]], [[n(2, 7)]], [[n(2, 8)]])
    add_m(134, "Ending", [c("Gdim/Bb")],
          [[n(6, 6), n(2, 8)]], [[n(2, 6)]], [[n(2, 8)]])
    add_m(135, "Ending", [c("Am")],
          [[n(5, 0), n(3, 5), n(2, 5)]], [[n(1, 7)]], [[n(1, 8)], []])
    add_m(136, "Ending", [c("Bm7/D")],
          [[n(4, 0), n(3, 5), n(1, 7)]], [[n(1, 5)]],
          [[n(2, 7, to=8, tech="s")]])
    add_m(137, "Ending", [c("G")],
          [[n(5, 10), n(4, 12), n(2, 12)]], [], [])

    assert len(measures) == 137, f"Expected 137 measures, got {len(measures)}"
    assert [measure["id"] for measure in measures] == list(range(1, 138))
    for measure in measures:
        assert len(measure["beats"]) == 4, f"M{measure['id']} is not four beat slots"
        assert measure["beats"][3]["events"] == [], f"M{measure['id']} beat 4 must be empty"
        for beat in measure["beats"]:
            assert len(beat["events"]) <= 4, f"M{measure['id']} has over four sub-events"
            for event in beat["events"]:
                strings = [note["string"] for note in event]
                assert len(strings) == len(set(strings)), f"M{measure['id']} duplicate string"
                for note in event:
                    assert 1 <= note["string"] <= 6
                    assert 0 <= note["fret"] <= 12

    return {
        "id": "waltz-1310",
        "meta": {
            "title": "WALTZ1310",
            "subtitle": "押尾光太郎 · 元子弹吉他教学 (BV1zX4y127hS) · 标准调弦 · 3/4",
            "videoUrl": "https://www.bilibili.com/video/BV1zX4y127hS/",
            "scoreUrl": "https://www.bilibili.com/read/cv23532904",
            "difficultyStars": 2,
            "difficultyLabel": "★★",
            "bpm": 122,
            "timeSignature": "3/4",
            "tuningName": "E A D G B E",
            "playKey": "G",
            "halfStepDown": False,
            "capo": 0,
            "defaultHalfStepDown": False,
            "defaultCapo": 0,
            "maxCapoChoice": 9,
            "fretCount": 12,
            "inlayFrets": [3, 5, 7, 9, 12],
            "strings": [
                {"string": 1, "label": "1弦(E)", "standardMidi": 64},
                {"string": 2, "label": "2弦(B)", "standardMidi": 59},
                {"string": 3, "label": "3弦(G)", "standardMidi": 55},
                {"string": 4, "label": "4弦(D)", "standardMidi": 50},
                {"string": 5, "label": "5弦(A)", "standardMidi": 45},
                {"string": 6, "label": "6弦(E)", "standardMidi": 40},
            ],
            "measuresPerRow": 2,
            "defaultMeasure": 1,
            "transcriptionStatus": "initial-from-score",
            "transcriptionNotes": (
                "依据当前 score_page_01.jpg~05.jpg（封面清理前 02~06）逐小节转录全部 137 小节，仍需逐段听感复核。"
                "原谱为 3/4；前三拍为谱面内容，第四拍仅为当前四拍构建器的兼容空拍。"
                "原谱演奏顺序 1~25 -> 1~20 -> 26~137，本配置不展开重复。"
                "原谱未标左手指法，按品音符 finger 留空；扫弦波浪线按同拍和弦记录。"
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
    config = build_waltz1310_song_config()
    note_count = sum(
        len(event)
        for measure in config["measures"]
        for beat in measure["beats"]
        for event in beat["events"]
    )
    print(
        f"Built WALTZ1310: {len(config['measures'])} measures, "
        f"{note_count} notes; 3/4 source in 4 beat slots (fourth empty)."
    )
