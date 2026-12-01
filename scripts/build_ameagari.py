#!/usr/bin/env python3
"""Initial measure-by-measure transcription of 押尾光太郎《雨上がり（雨后）》.

Source score: assets/ameagari/img_04.jpg through img_07.jpg (printed measures 1–72).
The source's repeats, alternate endings, D.S. and Coda jumps are deliberately not
expanded: the 72 objects below retain the original printed measure numbers.
"""


def n(string, fret, finger=None, ghost=False, tie=False, to=None, tech="", to2=None, harmonic=None):
    # The source does not print left-hand finger numbers; leave them unknown.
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
    if harmonic:
        item["harmonic"] = harmonic
    return item


def make_beat(beat_idx, sub_events, extra_held=None):
    dots_by_string = {}
    if extra_held:
        for held in extra_held:
            if held["fret"] >= 1 and held["finger"] in ("大", "食", "中", "无", "小"):
                dots_by_string[held["string"]] = {
                    "string": held["string"], "fret": held["fret"],
                    "finger": held["finger"], "active": False,
                }
    for event in sub_events:
        for note in event:
            fret = note["fret"]
            finger = note.get("finger", "空")
            if fret is not None and fret >= 1 and finger in ("大", "食", "中", "无", "小"):
                dot = {
                    "string": note["string"], "fret": fret, "finger": finger,
                    "active": not note.get("tie", False),
                }
                if note.get("to") is not None:
                    dot["to"] = note["to"]
                    dot["tech"] = note.get("tech", "")
                if note.get("harmonic"):
                    dot["harmonic"] = note["harmonic"]
                dots_by_string[note["string"]] = dot
    return {
        "beat": beat_idx,
        "fretboard": [dots_by_string[key] for key in sorted(dots_by_string)],
        "events": sub_events,
    }


def build_ameagari_song_config():
    measures = []

    def add_m(mid, section, beats_spec, chords=None):
        assert len(beats_spec) == 4, f"Measure {mid} must contain four beat slots"
        beats = []
        for index, spec in enumerate(beats_spec, start=1):
            if isinstance(spec, tuple):
                sub_events, held = spec
            else:
                sub_events, held = spec, None
            beats.append(make_beat(index, sub_events, held))
        measures.append({
            "id": mid, "section": section, "chords": chords or [], "beats": beats,
        })

    # img_04.jpg / score_page_02.jpg: printed measures 1–19.
    add_m(1, "Intro", [
        [[n(6, 0)]],
        [[], [n(4, 7, harmonic="nh")]],
        [[n(6, 4), n(3, 7, harmonic="nh")], [n(2, 7, harmonic="nh")]],
        [[], [n(4, 5, harmonic="nh")]],
    ])
    add_m(2, "Intro", [
        [[n(6, 2)], [n(2, 5, harmonic="nh")]],
        [[], [n(3, 7, harmonic="nh")]],
        [[n(6, 0)], [n(1, 0), n(2, 0), n(3, 0)]],
        [[n(1, 0), n(2, 0), n(3, 0)], [n(1, 0), n(2, 0), n(3, 0)]],
    ])
    add_m(3, "A", [
        [[n(1, 0), n(2, 0), n(3, 0), n(4, 7), n(5, 9), n(6, 0)]],
        [[], [n(3, 7, tie=True), n(4, 0)]],
        [[n(1, 0), n(2, 0), n(3, 0), n(4, 7), n(5, 7), n(6, 0)]],
        [[], [n(4, 4), n(5, 4)]],
    ])
    add_m(4, "A", [
        [[n(1, 0), n(2, 0), n(3, 6), n(4, 4), n(5, 4), n(6, 4)]],
        [[], [n(4, 4)]],
        [[n(1, 0), n(2, 5), n(3, 6), n(4, 4), n(5, 4), n(6, 4)]],
        [[], [n(6, 2)]],
    ])
    add_m(5, "A", [
        [[n(1, 0), n(2, 0), n(3, 4), n(4, 2), n(5, 2), n(6, 2)]],
        [[], [n(5, 2), n(6, 2)]],
        [[n(5, 2), n(6, 2)], [n(4, 2), n(5, 2), n(6, 2)]],
        [[], [n(5, 2), n(6, 2)]],
    ])
    add_m(6, "A", [
        [[n(5, 2), n(6, 2)], [n(2, 0, tie=True), n(3, 0), n(4, 2)]],
        [[], [n(5, 2), n(6, 2)]],
        [[n(5, 2), n(6, 2)], [n(3, 0), n(4, 0), n(5, 2)]],
        [[], [n(5, 7), n(6, 7)]],
    ])
    add_m(7, "A", [
        [[n(1, 0), n(2, 0), n(3, 7), n(4, 7), n(5, 7), n(6, 7)]],
        [[], [n(4, 7), n(5, 7), n(6, 7)]],
        [[n(1, 0), n(2, 7), n(3, 7), n(4, 7), n(5, 7), n(6, 7)]],
        [[], [n(3, 8), n(5, 7), n(6, 7)]],
    ])
    add_m(8, "A", [
        [[n(1, 9), n(2, 0), n(3, 8), n(4, 7), n(5, 7), n(6, 7)]],
        [[], [n(4, 7), n(5, 7), n(6, 7)]],
        [[n(1, 10), n(2, 0), n(3, 8), n(4, 7), n(5, 7), n(6, 7)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
    ])
    add_m(9, "A", [
        [[n(1, 9), n(2, 7), n(3, 0), n(4, 0), n(5, 0), n(6, 0)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
        [[n(2, 12, harmonic="nh"), n(3, 12, harmonic="nh")], [n(4, 0), n(5, 0), n(6, 0)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
    ])
    add_m(10, "A", [
        [[n(5, 0), n(6, 0)], [n(3, 0, tie=True), n(4, 0)]],
        [[], [n(4, 0, tie=True)]],
        [[n(5, 0), n(6, 0)], [n(2, 0), n(3, 0), n(4, 0)]],
        [[], [n(4, 9), n(5, 0), n(6, 0)]],
    ])
    add_m(11, "B", [
        [[n(1, 0), n(2, 0), n(3, 7), n(4, 9), n(5, 9), n(6, 0)]],
        [[], [n(4, 7), n(5, 0), n(6, 0)]],
        [[n(1, 0), n(2, 0), n(3, 9), n(4, 9), n(5, 9), n(6, 0)]],
        [[], [n(4, 4), n(5, 4)]],
    ])
    add_m(12, "B", [
        [[n(1, 0), n(2, 0), n(3, 6), n(4, 4), n(5, 4), n(6, 4)]],
        [[], [n(4, 0), n(5, 0), n(6, 3)]],
        [[n(1, 0), n(2, 2), n(3, 1), n(4, 2), n(5, 3), n(6, 3)]],
        [[], [n(5, 3)]],
    ])
    add_m(13, "B", [
        [[n(1, 0), n(2, 0), n(3, 2), n(4, 0), n(5, 2), n(6, 2)]],
        [[], [n(4, 2), n(5, 2), n(6, 2)]],
        [[n(4, 2), n(5, 2), n(6, 2)], [n(2, 2), n(3, 0), n(4, 2), n(5, 2), n(6, 2)]],
        [[], [n(3, 2, tie=True)]],
    ])
    add_m(14, "B", [
        [[n(4, 2), n(5, 2), n(6, 2)], [n(2, 0), n(3, 0)]],
        [[], [n(4, 2), n(5, 2), n(6, 2)]],
        [[n(4, 2), n(5, 2), n(6, 2)], [n(2, 0), n(3, 0)]],
        [[], [n(5, 6, to=7, tech="s"), n(6, 6, to=7, tech="s")]],
    ])
    add_m(15, "B", [
        [[n(1, 0), n(2, 0), n(3, 7), n(4, 7), n(5, 7), n(6, 7)]],
        [[], [n(4, 7), n(5, 7), n(6, 7)]],
        [[n(1, 0), n(2, 0), n(3, 7), n(4, 7), n(5, 7), n(6, 7)]],
        [[], [n(3, 8), n(5, 7), n(6, 7)]],
    ])
    add_m(16, "B", [
        [[n(1, 9), n(2, 0), n(3, 8), n(4, 7), n(5, 7), n(6, 7)]],
        [[], [n(4, 7), n(5, 7), n(6, 7)]],
        [[n(1, 10), n(2, 0, tie=True), n(3, 0), n(4, 8), n(5, 7), n(6, 7)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
    ])
    add_m(17, "B", [
        [[n(1, 9), n(2, 9), n(3, 7), n(6, 0)]],
        [[], [n(4, 0), n(6, 0)]],
        [[n(2, 9), n(3, 9), n(6, 0)]],
        [[], [n(5, 4, tie=True), n(6, 0)]],
    ])
    add_m(18, "B", [
        [[n(1, 0), n(2, 5), n(3, 4), n(4, 4), n(6, 0)]],
        [[], [n(4, 0), n(5, 0)]],
        [[n(4, 0), n(5, 0), n(6, 0)], [n(1, 0), n(2, 5), n(3, 4), n(4, 4), n(6, 6)]],
        [[n(3, 4), n(4, 0), n(6, 5)]],
    ])
    add_m(19, "C", [
        [[n(1, 0), n(2, 0), n(4, 4), n(5, 0), n(6, 5)]],
        [[], [n(6, 5)]],
        [[n(1, 0), n(2, 0), n(4, 4), n(5, 0), n(6, 5)], [n(2, 0, tie=True)]],
        [[], [n(6, 5)]],
    ])

    # img_05.jpg / score_page_03.jpg: printed measures 20–44.
    add_m(20, "C", [
        [[n(1, 4), n(2, 0), n(3, 0), n(4, 0), n(6, 5)]],
        [[], [n(6, 5)]],
        [[n(2, 0), n(3, 0), n(4, 0), n(6, 5)], [n(1, 0), n(2, 0), n(3, 0), n(4, 0)]],
        [[], [n(6, 4)]],
    ])
    add_m(21, "C", [
        [[n(1, 0), n(2, 0), n(3, 2), n(4, 0), n(6, 4)]],
        [[], [n(6, 4)]],
        [[n(1, 0), n(2, 0), n(3, 2), n(4, 0), n(6, 4)], [n(2, 0, tie=True)]],
        [[], [n(3, 0, tie=True)]],
    ])
    add_m(22, "C", [
        [[n(1, 4), n(2, 0), n(3, 2), n(4, 0), n(6, 4)]],
        [[], [n(3, 0, tie=True), n(6, 4)]],
        [[n(6, 4)], [n(3, 2, tie=True)]],
        [[n(1, 2), n(2, 0), n(3, 0), n(4, 0), n(6, 4)], [], [n(5, 2), n(6, 2)]],
    ])
    add_m(23, "C", [
        [[n(1, 0), n(2, 4), n(3, 2), n(4, 2), n(5, 2), n(6, 2)]],
        [[], [n(4, 2), n(5, 2), n(6, 2)]],
        [[n(4, 2), n(5, 2), n(6, 2)], [n(2, 0, tie=True)]],
        [[], [n(2, 0, tie=True), n(4, 0), n(5, 0), n(6, 0)]],
    ])
    add_m(24, "C", [
        [[n(1, 10), n(2, 0), n(3, 0), n(4, 9), n(5, 9), n(6, 0)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
        [[n(1, 9), n(3, 8), n(4, 8), n(5, 0), n(6, 0)]],
        [[], [n(3, 0, tie=True), n(4, 0), n(5, 0), n(6, 0)]],
    ])
    add_m(25, "C", [
        [[n(1, 0), n(2, 9), n(3, 9), n(4, 7), n(5, 7), n(6, 0)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
        [[n(3, 0), n(4, 0), n(5, 0), n(6, 0)], [n(1, 3), n(2, 3), n(3, 2), n(4, 0), n(5, 0), n(6, 0)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
    ])
    add_m(26, "C", [
        [[n(1, 0), n(2, 3), n(3, 2), n(4, 0), n(5, 0), n(6, 0)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
        [[n(2, 3), n(3, 2), n(4, 0), n(5, 0), n(6, 0)], [n(2, 0), n(3, 0), n(4, 0), n(5, 0), n(6, 0)]],
        [[], [n(5, 5), n(6, 5)]],
    ])
    add_m(27, "D", [
        [[n(1, 0), n(2, 0), n(3, 4), n(4, 4), n(5, 4), n(6, 5)]],
        [[], [n(5, 5), n(6, 5)]],
        [[n(1, 0), n(2, 0), n(3, 4), n(4, 4), n(5, 4), n(6, 5)]],
        [[], [n(5, 5), n(6, 5)]],
    ])
    add_m(28, "D", [
        [[n(1, 4), n(2, 0), n(3, 0), n(4, 0), n(6, 5)]],
        [[], [n(5, 5), n(6, 5)]],
        [[n(4, 0), n(5, 5), n(6, 5)], [n(1, 0), n(2, 0), n(3, 0), n(4, 0), n(5, 5), n(6, 5)]],
        [[], [n(6, 4)]],
    ])
    add_m(29, "D", [
        [[n(1, 0), n(2, 0), n(3, 2), n(4, 2), n(5, 0), n(6, 4)]],
        [[], [n(5, 0), n(6, 4)]],
        [[n(1, 0), n(2, 0), n(3, 2), n(4, 2), n(5, 0), n(6, 4)]],
        [[], [n(5, 0), n(6, 4)]],
    ])
    add_m(30, "D", [
        [[n(1, 4), n(2, 0), n(3, 2), n(4, 0), n(6, 4)]],
        [[], [n(6, 4)]],
        [[n(4, 0), n(6, 4)], [n(2, 0), n(3, 2), n(4, 0), n(6, 2)]],
        [[], [n(6, 2)]],
    ])
    add_m(31, "D", [
        [[n(1, 0), n(2, 0), n(3, 4), n(4, 2), n(5, 2), n(6, 2)]],
        [[], [n(6, 4)]],
        [[n(1, 0), n(2, 0), n(3, 2), n(4, 0), n(6, 4)]],
        [[], [n(6, 5)]],
    ])
    add_m(32, "D", [
        [[n(1, 5), n(2, 0), n(3, 4), n(4, 0), n(6, 5)]],
        [[], [n(6, 6)]],
        [[n(1, 4), n(2, 5), n(3, 4), n(4, 0), n(6, 6)]],
        [[], [n(5, 0), n(6, 0, tie=True)]],
    ])
    add_m(33, "D", [
        [[n(1, 0), n(2, 7), n(3, 7), n(4, 7), n(6, 0)]],
        [[], [n(5, 0), n(6, 0)]],
        [[n(1, 0), n(2, 7), n(3, 7), n(4, 7), n(6, 0)], [n(4, 0), n(5, 7), n(6, 0)]],
        [[], [n(5, 0), n(6, 0)]],
    ])
    add_m(34, "D", [
        [[n(1, 0, tie=True), n(2, 7, tie=True), n(4, 7, tie=True)], [n(3, 0), n(4, 7), n(6, 0, tie=True)]],
        [[], [n(1, 7), n(2, 0), n(3, 0), n(4, 7), n(5, 7), n(6, 0)]],
        [[n(1, 7, tie=True), n(2, 0, tie=True), n(3, 0, tie=True), n(4, 7, tie=True), n(5, 7, tie=True), n(6, 0, tie=True)]],
        [[], [n(5, 0), n(6, 0)]],
    ])
    add_m(35, "E", [
        [[n(1, 0), n(2, 2), n(3, 11), n(4, 11), n(5, 0), n(6, 0)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
        [[n(1, 11), n(2, 0), n(3, 0), n(4, 0), n(5, 0), n(6, 0)], [n(1, 11, tie=True), n(4, 0, tie=True), n(5, 0, tie=True), n(6, 0, tie=True)]],
        [[], [n(1, 10, tie=True), n(4, 0, tie=True), n(5, 0, tie=True), n(6, 0, tie=True)]],
    ])
    add_m(36, "E", [
        [[n(1, 9), n(2, 0), n(3, 10), n(4, 0), n(6, 0)]],
        [[], [n(2, 10, tie=True), n(5, 0), n(6, 0)]],
        [[n(1, 12), n(2, 11), n(3, 10), n(4, 0), n(6, 0)]],
        [[], [n(4, 0), n(5, 0)]],
    ])
    add_m(37, "E", [
        [[n(1, 0), n(2, 0), n(3, 4), n(4, 0), n(6, 5)]],
        [[], [n(5, 5), n(6, 5)]],
        [[n(1, 5), n(2, 0), n(3, 4), n(4, 0), n(6, 5)]],
        [[], [n(5, 0), n(6, 0)]],
    ])
    add_m(38, "E", [
        [[n(1, 0), n(2, 11), n(3, 11), n(4, 11), n(5, 0), n(6, 0)]],
        [[], [n(5, 0), n(6, 0)]],
        [[n(1, 0, tie=True), n(2, 0, tie=True), n(5, 0), n(6, 0)], [n(6, 5)]],
        [[], [n(5, 0), n(6, 0)]],
    ])
    add_m(39, "E", [
        [[n(1, 0), n(2, 4), n(3, 4), n(4, 4), n(6, 5)]],
        [[], [n(2, 0, tie=True), n(6, 5)]],
        [[n(1, 5), n(2, 0), n(3, 4), n(4, 0), n(6, 5)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
    ])
    add_m(40, "E", [
        [[n(1, 0), n(2, 0), n(3, 11), n(4, 11), n(5, 0), n(6, 0)]],
        [[], [n(5, 9), n(6, 9)]],
        [[n(1, 0), n(2, 0), n(3, 9), n(4, 9), n(5, 9), n(6, 9)], [n(2, 0, tie=True)]],
        [[], [n(5, 2), n(6, 2)]],
    ])
    add_m(41, "E", [
        [[n(1, 0), n(2, 0), n(3, 2), n(4, 0), n(5, 2), n(6, 2)]],
        [[], [n(5, 2), n(6, 2)]],
        [[n(1, 4), n(2, 0), n(3, 2), n(4, 0), n(5, 2), n(6, 2)]],
        [[], [n(2, 0, to=2, tech="h"), n(3, 0), n(4, 0), n(5, 0), n(6, 0)]],
    ])
    add_m(42, "E", [
        [[n(1, 2), n(2, 0), n(3, 2), n(4, 2), n(5, 0), n(6, 0)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
        [[n(1, 7), n(2, 7), n(3, 7), n(4, 7), n(5, 7), n(6, 0)], [n(1, 7), n(2, 0), n(3, 7), n(4, 7), n(5, 7), n(6, 0)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
    ])
    add_m(43, "F", [
        [[n(1, 0), n(2, 12), n(3, 12), n(4, 0), n(5, 0), n(6, 0)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
        [[n(1, 0), n(2, 11, tie=True), n(3, 0), n(4, 0), n(5, 0), n(6, 0)], [n(1, 0), n(2, 12, tie=True), n(3, 0), n(4, 0), n(5, 0), n(6, 0)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
    ])
    add_m(44, "F", [
        [[n(1, 9), n(2, 0), n(3, 10), n(4, 0), n(6, 0)]],
        [[], [n(3, 10, tie=True), n(5, 0), n(6, 0)]],
        [[n(1, 12), n(2, 0), n(3, 10), n(4, 0), n(6, 0)]],
        [[], [n(3, 0, tie=True), n(5, 5), n(6, 5)]],
    ])

    # img_06.jpg / score_page_04.jpg: printed measures 45–68.
    add_m(45, "F", [
        [[n(1, 0), n(2, 4), n(3, 4), n(4, 4), n(6, 5)]],
        [[], [n(2, 0, tie=True), n(6, 5)]],
        [[n(1, 5), n(2, 0), n(3, 4), n(4, 0), n(6, 5)]],
        [[], [n(2, 0, tie=True), n(4, 0), n(5, 0), n(6, 0)]],
    ])
    add_m(46, "F", [
        [[n(1, 0), n(2, 0), n(3, 11), n(4, 11), n(5, 0), n(6, 0)]],
        [[], [n(2, 0, tie=True), n(5, 0), n(6, 0)]],
        [[n(1, 0), n(2, 0), n(3, 11), n(4, 11), n(5, 0), n(6, 0)], [n(1, 0, tie=True), n(2, 0, tie=True), n(3, 11, tie=True), n(4, 11, tie=True), n(5, 0, tie=True), n(6, 0, tie=True)]],
        [[], [n(2, 4, tie=True), n(5, 5), n(6, 5)]],
    ])
    add_m(47, "F", [
        [[n(1, 0), n(2, 4), n(3, 4), n(4, 4), n(6, 5)]],
        [[], [n(5, 5), n(6, 5)]],
        [[n(1, 5), n(2, 0), n(3, 4), n(4, 0), n(6, 5)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
    ])
    add_m(48, "F", [
        [[n(1, 0), n(2, 14), n(3, 11), n(4, 0), n(5, 9), n(6, 0)]],
        [[], [n(4, 9), n(5, 9), n(6, 9)]],
        [[n(1, 0), n(2, 0), n(3, 9), n(4, 9), n(5, 9), n(6, 9)], [n(1, 0, tie=True), n(2, 0, tie=True)]],
        [[], [n(5, 2), n(6, 2)]],
    ])
    add_m(49, "F", [
        [[n(1, 0), n(2, 0), n(3, 2), n(4, 2), n(5, 2), n(6, 2)]],
        [[], [n(5, 7), n(6, 7)]],
        [[n(1, 0), n(2, 0), n(3, 9), n(4, 7), n(5, 7), n(6, 7)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
    ])
    add_m(50, "Inter", [
        [[n(6, 0)]],
        [[], [n(3, 7, harmonic="nh")]],
        [[n(6, 4), n(3, 7, harmonic="nh")], [n(3, 7, harmonic="nh")]],
        [[], [n(4, 5, harmonic="nh")]],
    ])
    add_m(51, "Inter", [
        [[n(6, 2)], [n(4, 5, harmonic="nh")]],
        [[], [n(4, 5, harmonic="nh")]],
        [[n(6, 0)], [n(2, 0), n(3, 0), n(4, 2)]],
        [[n(2, 0), n(3, 0), n(4, 2)], [n(2, 0), n(3, 0), n(4, 2)]],
    ])
    add_m(52, "Inter", [
        [[n(1, 0), n(2, 0), n(3, 4), n(4, 2), n(5, 2), n(6, 2)]],
        [[], [n(5, 7), n(6, 7)]],
        [[n(1, 0), n(2, 7), n(3, 7), n(4, 7), n(5, 7), n(6, 7)]],
        [[], [n(1, 0), n(2, 0), n(3, 7), n(4, 7), n(5, 7), n(6, 7)]],
    ])
    add_m(53, "Inter", [
        [[n(1, 0), n(2, 0), n(3, 2), n(4, 4), n(5, 0), n(6, 0)]],
        [[], [n(2, 12), n(3, 11), n(4, 0)]],
        [[], [n(2, 12), n(3, 11), n(4, 0), n(5, 0), n(6, 0)]],
        [[], [n(4, 10), n(5, 10), n(6, 10)]],
    ])
    add_m(54, "G", [
        [[n(1, 0), n(2, 12), n(3, 0), n(4, 10), n(5, 10), n(6, 10)], [n(5, 10), n(6, 10)]],
        [[], [n(4, 10), n(5, 10), n(6, 10)]],
        [[n(4, 10), n(5, 10), n(6, 10)], [n(2, 10)]],
        [[n(2, 11)], [n(2, 10)]],
    ])
    add_m(55, "G", [
        [[n(1, 0), n(2, 0), n(3, 0), n(4, 0), n(6, 9)], [n(2, 0)]],
        [[], [n(1, 0), n(2, 0), n(3, 0), n(4, 0), n(6, 9)]],
        [[n(1, 0), n(2, 0), n(3, 0), n(4, 0), n(6, 9)], [n(2, 0)]],
        [[], [n(4, 8), n(5, 8), n(6, 8)]],
    ])
    add_m(56, "G", [
        [[n(1, 10), n(2, 0), n(3, 8), n(4, 8), n(5, 8), n(6, 8)]],
        [[], [n(4, 8), n(5, 8), n(6, 8)]],
        [[n(4, 8), n(5, 8), n(6, 8)], [n(2, 9)]],
        [[n(2, 9)], [n(2, 9)]],
    ])
    add_m(57, "G", [
        [[n(1, 0), n(2, 9), n(3, 7), n(4, 7), n(5, 7), n(6, 7)]],
        [[], [n(4, 0), n(5, 6), n(6, 6)]],
        [[n(1, 0), n(2, 5), n(3, 4), n(4, 0), n(6, 6)]],
        [[], [n(4, 0), n(6, 5)]],
    ])
    add_m(58, "G", [
        [[n(1, 0), n(2, 0), n(3, 4), n(4, 4), n(6, 5)]],
        [[], [n(4, 5), n(5, 5), n(6, 5)]],
        [[n(4, 0), n(6, 5)], [n(2, 0), n(3, 4)]],
        [[], [n(6, 4)]],
    ])
    add_m(59, "G", [
        [[n(1, 0), n(2, 0), n(3, 2), n(4, 2), n(5, 0), n(6, 4)]],
        [[], [n(4, 0), n(5, 0), n(6, 4)]],
        [[n(4, 0), n(6, 4)], [n(2, 0), n(3, 2), n(4, 0)]],
        [[], [n(4, 0), n(6, 2)]],
    ])
    add_m(60, "G", [
        [[n(1, 0), n(2, 2), n(3, 1), n(4, 0), n(5, 2), n(6, 2)]],
        [[], [n(5, 2), n(6, 2)]],
        [[n(5, 2), n(6, 2)], [n(2, 0), n(3, 2)]],
        [[], [n(5, 2), n(6, 2)]],
    ])
    add_m(61, "G", [
        [[n(1, 0), n(2, 0), n(3, 6), n(4, 7), n(5, 7), n(6, 7)], [n(4, 7), n(5, 7), n(6, 7)]],
        [[n(4, 7), n(5, 7), n(6, 7)], [n(4, 7), n(5, 7), n(6, 7)]],
        [[n(4, 7), n(5, 7), n(6, 7)], [n(4, 7), n(5, 7), n(6, 7)]],
        [[n(4, 7), n(5, 7), n(6, 7)], [n(4, 7), n(5, 7), n(6, 7)]],
    ])
    add_m(62, "Coda", [
        [[n(1, 0), n(2, 0), n(3, 0), n(4, 0), n(5, 2), n(6, 2)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
        [[n(1, 2), n(2, 0), n(3, 0), n(4, 0), n(5, 2), n(6, 2)]],
        [[], [n(4, 0), n(5, 0), n(6, 0)]],
    ])
    add_m(63, "Coda", [
        [[n(1, 0), n(2, 2), n(3, 2), n(4, 4), n(5, 0), n(6, 0)]],
        [[], [n(4, 4), n(5, 0), n(6, 0)]],
        [[n(4, 4), n(5, 0), n(6, 0)], [n(1, 0), n(2, 0), n(3, 2), n(4, 0)]],
        [[], [n(5, 2), n(6, 2)]],
    ])
    add_m(64, "Coda", [
        [[n(1, 0), n(2, 0), n(3, 0), n(4, 2), n(5, 2), n(6, 2)]],
        [[], [n(5, 2), n(6, 2)]],
        [[n(4, 2), n(5, 2), n(6, 2)], [n(1, 0), n(2, 0), n(3, 0), n(4, 0)]],
        [[], [n(5, 2), n(6, 2)]],
    ])
    add_m(65, "Coda", [
        [[n(1, 4), n(2, 0), n(3, 0), n(4, 2), n(5, 2), n(6, 2)]],
        [[], [n(5, 2), n(6, 2)]],
        [[n(4, 2), n(5, 2), n(6, 2)], [n(2, 0), n(3, 0), n(4, 0)]],
        [[], [n(4, 7), n(5, 7), n(6, 7)]],
    ])
    add_m(66, "Coda", [
        [[n(1, 0), n(2, 0), n(3, 7), n(4, 7), n(5, 7), n(6, 7)]],
        [[], [n(4, 7), n(5, 7), n(6, 7)]],
        [[n(4, 7), n(5, 7), n(6, 7)], [n(1, 0), n(2, 0), n(3, 0), n(4, 0)]],
        [[], [n(4, 8), n(5, 7), n(6, 7)]],
    ])
    add_m(67, "Coda", [
        [[n(2, 9), n(3, 0), n(4, 8), n(5, 7), n(6, 7)]],
        [[n(2, 9, tie=True), n(3, 0, tie=True), n(4, 8, tie=True), n(5, 7, tie=True), n(6, 7, tie=True)]],
        [[n(2, 9, tie=True), n(3, 0, tie=True), n(4, 8, tie=True), n(5, 7, tie=True), n(6, 7, tie=True)]],
        [],
    ])
    add_m(68, "Ending", [
        [[n(6, 0)]],
        [[n(6, 0, tie=True)]],
        [[n(6, 0, tie=True)]],
        [[n(6, 0, tie=True)]],
    ])

    # img_07.jpg / score_page_05.jpg: original alternate endings 69–72.
    add_m(69, "Ending", [
        [[n(6, 2)], [n(4, 5, harmonic="nh")]],
        [[], [n(2, 7, harmonic="nh")]],
        [[n(6, 0)], [n(4, 7, harmonic="nh")]],
        [[n(1, 0), n(2, 0), n(3, 0)], [n(1, 0), n(2, 0), n(3, 0)]],
    ])
    add_m(70, "Ending", [
        [[n(6, 2)], [n(4, 5, harmonic="nh")]],
        [[], [n(4, 5, harmonic="nh")]],
        [[n(6, 0)], [n(2, 0), n(3, 0), n(4, 2)]],
        [[n(2, 0), n(3, 0), n(4, 2)], [n(2, 0), n(3, 0), n(4, 2)]],
    ])
    add_m(71, "Ending", [
        [[n(6, 2)], [n(4, 5, harmonic="nh")]],
        [[], [n(4, 5, harmonic="nh")]],
        [[n(6, 0), n(3, 4, harmonic="nh")]],
        [[n(6, 0)]],
    ])
    add_m(72, "Ending", [
        [[n(1, 4, harmonic="nh"), n(2, 0), n(3, 2), n(4, 4), n(5, 0), n(6, 0)]],
        [],
        [],
        [],
    ])

    assert len(measures) == 72, f"Expected 72 measures, got {len(measures)}"
    assert [measure["id"] for measure in measures] == list(range(1, 73)), "Measure IDs must remain 1–72"

    return {
        "id": "ameagari",
        "meta": {
            "title": "雨上がり（雨后）",
            "subtitle": "押尾光太郎 · 元子弹吉他教学 (BV1ib41137BA) · 全弦降半音 E♭ A♭ D♭ G♭ B♭ E♭",
            "videoUrl": "https://www.bilibili.com/video/BV1ib41137BA/",
            "scoreUrl": "https://www.bilibili.com/read/cv2603494",
            "difficultyStars": 2,
            "difficultyLabel": "★★",
            "bpm": 90,
            "tuningName": "E♭ A♭ D♭ G♭ B♭ E♭",
            "playKey": "E♭",
            "halfStepDown": False,
            "capo": 0,
            "defaultHalfStepDown": False,
            "defaultCapo": 0,
            "maxCapoChoice": 9,
            "fretCount": 14,
            "inlayFrets": [3, 5, 7, 9, 12],
            "strings": [
                {"string": 1, "label": "1弦(E♭)", "standardMidi": 51},
                {"string": 2, "label": "2弦(B♭)", "standardMidi": 58},
                {"string": 3, "label": "3弦(G♭)", "standardMidi": 54},
                {"string": 4, "label": "4弦(D♭)", "standardMidi": 49},
                {"string": 5, "label": "5弦(A♭)", "standardMidi": 44},
                {"string": 6, "label": "6弦(E♭)", "standardMidi": 39},
            ],
            "measuresPerRow": 2,
            "defaultMeasure": 1,
            "transcriptionStatus": "initial-from-score",
            "transcriptionNotes": [
                "逐页读取 assets/ameagari/img_04.jpg～img_07.jpg（等同封面清理后的 assets/scores/ameagari/score_page_01.jpg～04.jpg）；保留原谱 1～72 编号小节。",
                "原谱 4x 反复、1./2./3./4. 跳房子、D.S.、to Coda、Segno 及页脚演奏顺序均未展开；本配置不是完整线性演奏顺序。",
                "1x/2x/3x only 等替换音目前按可放入四拍主干的方式初录，部分分支只保留一种读法；不可把同一拍中的变体理解为新增同时音。",
                "节奏沿用构建器规则：每拍 1/2/3/4 个子事件；X 制音和拍弦忽略后保留空子事件。非均匀扫弦、独立延音线、Ras. 及部分带符尾的变体无法精确表示。",
                "括号音在可对应位置使用 tie=True；不同遍数的括号替换音尚未建立独立 variant 数据。自然泛音按 Harm.4/5/7/12 标为 harmonic='nh'。",
                "重点听感复核：1、2、4、10、17、18、20～26、28、31、33～36、38、41～43、46、48、50～53、58～59、67～71 的节奏、替换结尾及延音；高把位和弦也需对照音频复核。",
                "原谱未在这些页面标出 BPM，90 仅是练习默认值；原谱未标左手指法数字，按品音符的 finger 留空，播放时指板只显示把位而不虚构具体手指。",
            ],
        },
        "fingerColors": {
            "大": "#7c3aed", "食": "#2563eb", "中": "#059669",
            "无": "#d97706", "小": "#dc2626",
        },
        "measures": measures,
    }


if __name__ == "__main__":
    config = build_ameagari_song_config()
    note_count = sum(
        len(event)
        for measure in config["measures"]
        for beat in measure["beats"]
        for event in beat["events"]
    )
    harmonic_count = sum(
        1
        for measure in config["measures"]
        for beat in measure["beats"]
        for event in beat["events"]
        for note in event
        if note.get("harmonic") == "nh"
    )
    assert len(config["measures"]) == 72
    print(f"Built 雨上がり（雨后） config: {len(config['measures'])} measures, {note_count} note attacks/variants, {harmonic_count} natural harmonics.")
