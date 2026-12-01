#!/usr/bin/env python3
"""
Generate full 27-measure declarative configuration for:
《All Laid Back and Stuff》 - Andy McKee
Transcribed from Yuanzi's score (`opus/1231180863939543047` / `BV1uz3b6bESp`, 3 pages, 27 measures).
Difficulty: ★ (1 Star)
Tuning: C G D G A D (6弦=C2, 5弦=G2, 4弦=D3, 3弦=G3, 2弦=A3, 1弦=D4)
Capo: 0 (Concert Key: C / G modal)
Tempo: 77 BPM
"""


def n(string, fret, finger="空", ghost=False, tie=False, to=None, tech="", to2=None):
    item = {
        "string": string,
        "fret": fret,
        "finger": finger,
    }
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


def make_beat(beat_idx, sub_events, extra_held=None):
    dots_by_string = {}
    if extra_held:
        for h in extra_held:
            if h["fret"] >= 1 and h["finger"] in ("大", "食", "中", "无", "小"):
                dots_by_string[h["string"]] = {
                    "string": h["string"],
                    "fret": h["fret"],
                    "finger": h["finger"],
                    "active": False,
                }
    for ev in sub_events:
        for note in ev:
            s = note["string"]
            f = note["fret"]
            fg = note.get("finger", "空")
            if f is not None and f >= 1 and fg in ("大", "食", "中", "无", "小"):
                dot = {
                    "string": s,
                    "fret": f,
                    "finger": fg,
                    "active": not note.get("tie", False),
                }
                if note.get("to") is not None:
                    dot["to"] = note["to"]
                    dot["tech"] = note.get("tech", "")
                dots_by_string[s] = dot
    fretboard = [dots_by_string[k] for k in sorted(dots_by_string.keys())]
    return {
        "beat": beat_idx,
        "fretboard": fretboard,
        "events": sub_events,
    }


def build_laidback_song_config():
    m = []

    def add_m(mid, section, chords, beats_spec):
        beats = []
        for idx, bspec in enumerate(beats_spec, start=1):
            if isinstance(bspec, tuple):
                sub_evs, held = bspec
            else:
                sub_evs, held = bspec, None
            beats.append(make_beat(idx, sub_evs, held))
        m.append({
            "id": mid,
            "section": section,
            "chords": chords,
            "beats": beats,
        })

    # === Section A (Measures 1 - 8) ===
    # M1: Beat 1: (5弦0+1弦4p0) -> (2弦5+1弦0) | Beat 2: 5弦0 -> 2弦5p0 | Beat 3: (5弦0+3弦4s2p0) -> 3弦2 | Beat 4: 5弦0 -> 3弦2p0
    add_m(1, "A", [{"beat": 1, "name": "Gm(add9)"}], [
        [[n(5, 0, "空"), n(1, 4, "食", to=0, tech="p")], [n(2, 5, "中"), n(1, 0, "空")]],
        [[n(5, 0, "空")], [n(2, 5, "中", to=0, tech="p")]],
        [[n(5, 0, "空"), n(3, 4, "食", to=2, to2=0, tech="s")], [n(3, 2, "食")]],
        [[n(5, 0, "空")], [n(3, 2, "食", to=0, tech="p")]],
    ])

    # M2: Beat 1: (5弦0+1弦5p4p0) -> (2弦5+1弦0) | Beat 2: 5弦0 -> 1弦5h7p0 | Beat 3: (5弦0+1弦4) -> 2弦5p4s2 | Beat 4: 2弦0
    add_m(2, "A", [{"beat": 1, "name": "Gm"}], [
        [[n(5, 0, "空"), n(1, 5, "中", to=4, to2=0, tech="p")], [n(2, 5, "中"), n(1, 0, "空")]],
        [[n(5, 0, "空")], [n(1, 5, "食", to=7, to2=0, tech="h")]],
        [[n(5, 0, "空"), n(1, 4, "食")], [n(2, 5, "中", to=4, to2=2, tech="p")]],
        [[n(2, 0, "空")]],
    ])

    # M3: Same as M1
    add_m(3, "A", [{"beat": 1, "name": "Gm(add9)"}], [
        [[n(5, 0, "空"), n(1, 4, "食", to=0, tech="p")], [n(2, 5, "中"), n(1, 0, "空")]],
        [[n(5, 0, "空")], [n(2, 5, "中", to=0, tech="p")]],
        [[n(5, 0, "空"), n(3, 4, "食", to=2, to2=0, tech="s")], [n(3, 2, "食")]],
        [[n(5, 0, "空")], [n(3, 2, "食", to=0, tech="p")]],
    ])

    # M4: Beat 1: (5弦0+1弦5p4p0) -> (2弦5+1弦0) | Beat 2: 5弦0 -> 1弦7h9p0 | Beat 3: (5弦0+2弦7) -> 2弦9p7s5 | Beat 4: 2弦0
    add_m(4, "A", [{"beat": 1, "name": "Gm"}], [
        [[n(5, 0, "空"), n(1, 5, "中", to=4, to2=0, tech="p")], [n(2, 5, "中"), n(1, 0, "空")]],
        [[n(5, 0, "空")], [n(1, 7, "食", to=9, to2=0, tech="h")]],
        [[n(5, 0, "空"), n(2, 7, "食")], [n(2, 9, "无", to=7, to2=5, tech="p")]],
        [[n(2, 0, "空")]],
    ])

    # M5: Beat 1: (6弦4+1弦4p0) -> (2弦5+1弦0) | Beat 2: 6弦4 -> 2弦5p0 | Beat 3: (6弦0+5弦5) -> (4弦5+3弦5) | Beat 4: (2弦5+3弦5)
    add_m(5, "A", [{"beat": 1, "name": "Eb"}, {"beat": 3, "name": "Csus2"}], [
        [[n(6, 4, "食"), n(1, 4, "中", to=0, tech="p")], [n(2, 5, "无"), n(1, 0, "空")]],
        [[n(6, 4, "食")], [n(2, 5, "无", to=0, tech="p")]],
        [[n(6, 0, "空"), n(5, 5, "中")], [n(4, 5, "中"), n(3, 5, "中")]],
        [[n(2, 5, "中")], [n(3, 5, "中")]],
    ])

    # M6: Beat 1: (6弦4+1弦4p0) -> (2弦5+1弦0) | Beat 2: 6弦4 -> 2弦5p0 | Beat 3: (6弦0+5弦5) -> (4弦5+3弦5) | Beat 4: (2弦5+1弦5)
    add_m(6, "A", [{"beat": 1, "name": "Eb"}, {"beat": 3, "name": "Csus2"}], [
        [[n(6, 4, "食"), n(1, 4, "中", to=0, tech="p")], [n(2, 5, "无"), n(1, 0, "空")]],
        [[n(6, 4, "食")], [n(2, 5, "无", to=0, tech="p")]],
        [[n(6, 0, "空"), n(5, 5, "中")], [n(4, 5, "中"), n(3, 5, "中")]],
        [[n(2, 5, "中")], [n(1, 5, "中")]],
    ])

    # M7: Same as M5
    add_m(7, "A", [{"beat": 1, "name": "Eb"}, {"beat": 3, "name": "Csus2"}], [
        [[n(6, 4, "食"), n(1, 4, "中", to=0, tech="p")], [n(2, 5, "无"), n(1, 0, "空")]],
        [[n(6, 4, "食")], [n(2, 5, "无", to=0, tech="p")]],
        [[n(6, 0, "空"), n(5, 5, "中")], [n(4, 5, "中"), n(3, 5, "中")]],
        [[n(2, 5, "中")], [n(3, 5, "中")]],
    ])

    # M8: Beat 1: (6弦4+1弦4p0) -> (2弦5+1弦0) | Beat 2: 6弦4 -> 2弦5p0 | Beat 3: 6弦2 -> 5弦0h4 | Beat 4: 4弦0 -> 3弦0
    add_m(8, "A", [{"beat": 1, "name": "Eb"}, {"beat": 3, "name": "D7"}], [
        [[n(6, 4, "食"), n(1, 4, "中", to=0, tech="p")], [n(2, 5, "无"), n(1, 0, "空")]],
        [[n(6, 4, "食")], [n(2, 5, "无", to=0, tech="p")]],
        [[n(6, 2, "食")], [n(5, 0, "空", to=4, tech="h")]],
        [[n(4, 0, "空")], [n(3, 0, "空")]],
    ])

    # === Section A2 (Measures 9 - 16, Segno) ===
    for offset, base_m in enumerate([1, 2, 3, 4, 5, 6, 7, 8], start=9):
        src = m[base_m - 1]
        add_m(offset, "A2", src["chords"], [b["events"] for b in src["beats"]])

    # === Section B (Measures 17 - 26) ===
    # M17: Beat 1: (6弦0+2弦5) -> 1弦7 | Beat 2: (6弦0+2弦2) -> 1弦4 | Beat 3: (6弦0+2弦7) -> 1弦9 | Beat 4: (6弦0+2弦5) -> (1弦7+2弦10) -> 1弦12
    add_m(17, "B", [{"beat": 1, "name": "Cmaj7"}], [
        [[n(6, 0, "空"), n(2, 5, "食")], [n(1, 7, "小")]],
        [[n(6, 0, "空"), n(2, 2, "食")], [n(1, 4, "无")]],
        [[n(6, 0, "空"), n(2, 7, "食")], [n(1, 9, "无")]],
        [[n(6, 0, "空"), n(2, 5, "食"), n(1, 7, "无")], [n(2, 10, "食"), n(1, 12, "无")]],
    ])

    # M18: Beat 1: (5弦11+1弦0+2弦12) -> 3弦11 | Beat 2: (6弦11+2弦12) -> (3弦11+1弦0) | Beat 3: (5弦11+2弦12) -> 3弦11 | Beat 4: 6弦11
    add_m(18, "B", [{"beat": 1, "name": "F#m11"}], [
        [[n(5, 11, "食"), n(1, 0, "空"), n(2, 12, "无")], [n(3, 11, "中")]],
        [[n(6, 11, "食"), n(2, 12, "无")], [n(3, 11, "中"), n(1, 0, "空")]],
        [[n(5, 11, "食"), n(2, 12, "无")], [n(3, 11, "中")]],
        [[n(6, 11, "食")]],
    ])

    # M19: Beat 1: (5弦9+2弦10+3弦9) -> (1弦0+2弦10) | Beat 2: (6弦9+3弦9) -> 2弦9 | Beat 3: (5弦7+3弦9) -> (1弦0+2弦9) | Beat 4: (6弦7+3弦9)
    add_m(19, "B", [{"beat": 1, "name": "Em9"}, {"beat": 3, "name": "Dmaj7"}], [
        [[n(5, 9, "食"), n(2, 10, "无"), n(3, 9, "中")], [n(1, 0, "空"), n(2, 10, "无")]],
        [[n(6, 9, "食"), n(3, 9, "中")], [n(2, 9, "小")]],
        [[n(5, 7, "食"), n(3, 9, "无")], [n(1, 0, "空"), n(2, 9, "小")]],
        [[n(6, 7, "食"), n(3, 9, "无")]],
    ])

    # M20 - M22: Repeat of M17 - M19
    for offset, base_m in enumerate([17, 18, 19], start=20):
        src = m[base_m - 1]
        add_m(offset, "B", src["chords"], [b["events"] for b in src["beats"]])

    # M23: Beat 1: (6弦0+2弦5) -> 1弦7 | Beat 2: (6弦0+2弦2) -> 1弦4 | Beat 3: (6弦0+4弦0h4) -> 3弦0h2 | Beat 4: (6弦0+2弦0) -> (1弦0+4弦4) -> 3弦0
    add_m(23, "B", [{"beat": 1, "name": "Cmaj9"}], [
        [[n(6, 0, "空"), n(2, 5, "食")], [n(1, 7, "无")]],
        [[n(6, 0, "空"), n(2, 2, "食")], [n(1, 4, "无")]],
        [[n(6, 0, "空"), n(4, 0, "空", to=4, tech="h")], [n(3, 0, "空", to=2, tech="h")]],
        [[n(6, 0, "空"), n(2, 0, "空"), n(1, 0, "空")], [n(4, 4, "无"), n(3, 0, "空")]],
    ])

    # M24 - M26: Same groove as M23
    for offset in [24, 25, 26]:
        src = m[22]
        add_m(offset, "B", src["chords"], [b["events"] for b in src["beats"]])

    # M27 (Coda): Final whole-note chord (5弦0 + 1弦4)
    add_m(27, "Coda", [{"beat": 1, "name": "Gm(add9)"}], [
        [[n(5, 0, "空"), n(1, 4, "食")]],
        [],
        [],
        [],
    ])

    assert len(m) == 27, f"Expected 27 measures, got {len(m)}"

    return {
        "id": "all-laid-back-and-stuff",
        "meta": {
            "title": "All Laid Back and Stuff",
            "subtitle": "Andy McKee · 元子弹吉他教学 (BV1uz3b6bESp) · 特殊调弦 C G D G A D",
            "videoUrl": "https://www.bilibili.com/video/BV1uz3b6bESp/",
            "scoreUrl": "https://www.bilibili.com/opus/1231180863939543047",
            "difficultyStars": 1,
            "difficultyLabel": "★",
            "bpm": 77,
            "tuningName": "C G D G A D",
            "playKey": "G",
            "halfStepDown": False,
            "capo": 0,
            "defaultHalfStepDown": False,
            "defaultCapo": 0,
            "maxCapoChoice": 9,
            "fretCount": 12,
            "inlayFrets": [3, 5, 7, 9, 12],
            "strings": [
                {"string": 1, "label": "1弦(D)", "standardMidi": 62},
                {"string": 2, "label": "2弦(A)", "standardMidi": 57},
                {"string": 3, "label": "3弦(G)", "standardMidi": 55},
                {"string": 4, "label": "4弦(D)", "standardMidi": 50},
                {"string": 5, "label": "5弦(G)", "standardMidi": 43},
                {"string": 6, "label": "6弦(C)", "standardMidi": 36},
            ],
            "measuresPerRow": 2,
            "defaultMeasure": 1,
        },
        "fingerColors": {
            "大": "#7c3aed",
            "食": "#2563eb",
            "中": "#059669",
            "无": "#d97706",
            "小": "#dc2626",
        },
        "measures": m,
    }


if __name__ == "__main__":
    cfg = build_laidback_song_config()
    print("Built All Laid Back and Stuff config with", len(cfg["measures"]), "measures.")
