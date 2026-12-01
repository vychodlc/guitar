#!/usr/bin/env python3
"""
Declarative transcription of 《First Shoes》 - 小松原俊.

Source images: assets/scores/first-shoes/score_page_01.jpg~04.jpg after cover cleanup.
These four TAB pages contain 68 numbered measures.
Tuning: D A D F# B D (6th to 1st), Capo=2, 4/4, Swing.
The score has a Swing symbol but no numeric BPM, so meta.bpm is None.

Transcription limits / uncertain rhythm alignment:
- Measures 1-3 have independent melody/bass rhythms which cannot be represented
  exactly by this beat-event schema; their pitches are read from the image and
  aligned approximately to the supported grid. Sustained bass notes in other
  measures are likewise represented only at their audible onset positions.
- X percussion marks are omitted because they have no string/fret pitch.
- Chord names and left-hand fingering are not printed in the source. chords is
  therefore empty; fretted notes leave finger unknown instead of inventing it.
No measure is filled by repetition, random generation, or invented pitches.
"""


def n(string, fret, finger=None, ghost=False, tie=False, to=None, tech="", to2=None, harmonic=None):
    if finger is None:
        finger = "空" if fret == 0 else ""
    item = {"string": string, "fret": fret, "finger": finger}
    if harmonic:
        item["harmonic"] = harmonic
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


def make_beat(beat_idx, sub_events):
    dots_by_string = {}
    for event in sub_events:
        for note in event:
            if note["fret"] >= 1 and note["finger"] in ("大", "食", "中", "无", "小"):
                dot = {
                    "string": note["string"],
                    "fret": note["fret"],
                    "finger": note["finger"],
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


def build_first_shoes_song_config():
    measures = []

    def add_m(mid, section, beats_spec):
        assert len(beats_spec) == 4, f"M{mid}: expected 4 beats, got {len(beats_spec)}"
        measures.append({
            "id": mid,
            "section": section,
            "chords": [],
            "beats": [make_beat(index, events) for index, events in enumerate(beats_spec, 1)],
        })

    # score_page_01.jpg: M1-M15
    # M1-M3: see module docstring for multi-voice rhythm approximation.
    add_m(1, "Intro", [
        [[n(6, 0)]],
        [[], [n(1, 4), n(2, 3), n(3, 0)]],
        [[n(6, 4)]],
        [],
    ])
    add_m(2, "Intro", [
        [[n(1, 5), n(2, 5), n(3, 4)], [n(1, 0)]],
        [[n(1, 2), n(3, 4, to=5, tech="s"), n(6, 4, to=5, tech="s")], [n(1, 0), n(3, 5), n(6, 5)]],
        [[n(6, 6)]],
        [[n(2, 7), n(3, 5)], [n(1, 0), n(5, 0)]],
    ])
    add_m(3, "Intro", [
        [[n(5, 0, tie=True), n(1, 5, to=7, tech="s")], [n(1, 7, to=5, tech="p")]],
        [[n(1, 5)], [n(2, 5)], [n(3, 5)]],
        [[n(4, 7, to=6, tech="s")], [n(4, 6)], [n(4, 7)]],
        [[n(2, 0)], [n(1, 0)]],
    ])
    add_m(4, "Intro", [
        [[n(5, 0)]],
        [],
        [[n(1, 2), n(2, 2), n(3, 1)]],
        [[n(5, 0)], [n(5, 1, tech="g")]],
    ])
    add_m(5, "A", [
        [[n(1, 7), n(2, 7), n(5, 5)], [n(1, 5)]],
        [[n(2, 7), n(4, 7)], [n(1, 7)]],
        [[n(1, 7, to=4, tech="p"), n(5, 4)], [n(1, 4)]],
        [[n(2, 5), n(4, 4)]],
    ])
    add_m(6, "A", [
        [[n(2, 3), n(5, 2)], [n(1, 2)]],
        [[n(2, 3), n(4, 4)], [n(1, 4)]],
        [[n(2, 2), n(5, 0)], [n(3, 3)]],
        [[n(2, 0)]],
    ])
    add_m(7, "A", [
        [[n(2, 0, tie=True), n(6, 5)], [n(3, 3)]],
        [[n(2, 0), n(4, 5)], [n(1, 0)]],
        [[n(3, 3), n(6, 4)]],
        [[], [n(1, 0), n(2, 1), n(6, 2)]],
    ])
    add_m(8, "A", [
        [[], [n(1, 0), n(2, 3), n(6, 4)]],
        [[], [n(1, 2), n(5, 0)]],
        [[n(1, 2)], [n(1, 2)]],
        [[n(2, 1)]],
    ])
    add_m(9, "A", [
        [[n(1, 7), n(2, 7), n(5, 5)], [n(1, 5)]],
        [[n(2, 7), n(4, 7)], [n(1, 7)]],
        [[n(1, 7, to=4, tech="p"), n(5, 4)], [n(1, 4)]],
        [[n(2, 5), n(4, 4)]],
    ])
    add_m(10, "A", [
        [[n(2, 3), n(5, 2)], [n(1, 2)]],
        [[n(2, 3), n(4, 4)], [n(1, 4)]],
        [[n(1, 3, to=2, tech="s"), n(5, 0)], [n(1, 2), n(4, 0)]],
        [[n(1, 0)]],
    ])
    add_m(11, "A", [
        [[n(1, 0, tie=True), n(6, 5)], [n(3, 3)]],
        [[n(2, 0), n(4, 5)], [n(1, 2)]],
        [[n(2, 2), n(5, 0)], [n(1, 2), n(4, 2)]],
        [[n(1, 0)]],
    ])
    add_m(12, "A", [
        [[n(1, 0, tie=True), n(6, 0)]],
        [[n(3, 3, to=1, tech="s"), n(4, 2)]],
        [[n(3, 0), n(4, 0)]],
        [[n(5, 2), n(6, 4)]],
    ])
    add_m(13, "A2", [
        [[n(1, 7), n(2, 7), n(5, 5)], [n(1, 5)]],
        [[n(2, 7), n(4, 7)], [n(1, 7)]],
        [[n(1, 7, to=4, tech="p"), n(5, 4)], [n(1, 4)]],
        [[n(2, 5), n(4, 4)]],
    ])
    add_m(14, "A2", [
        [[n(2, 3), n(5, 2)], [n(1, 2)]],
        [[n(2, 3), n(4, 4)], [n(1, 4)]],
        [[n(2, 2), n(5, 0)], [n(3, 3)]],
        [[n(2, 0)]],
    ])
    add_m(15, "A2", [
        [[n(2, 0, tie=True), n(6, 5)], [n(3, 3)]],
        [[n(2, 0), n(4, 5)], [n(1, 0)]],
        [[n(3, 3), n(6, 4)]],
        [[], [n(1, 0), n(2, 1), n(6, 2)]],
    ])

    # score_page_02.jpg: M16-M36
    add_m(16, "A2", [
        [[], [n(1, 0), n(2, 3), n(6, 4)]],
        [[], [n(1, 2), n(5, 0)]],
        [[n(1, 2)], [n(1, 2)]],
        [[n(2, 1)]],
    ])
    add_m(17, "A2", [
        [[n(1, 7), n(2, 7), n(5, 5)], [n(1, 5)]],
        [[n(2, 7), n(4, 7)], [n(1, 7)]],
        [[n(1, 7, to=4, tech="p"), n(5, 4)], [n(1, 4)]],
        [[n(2, 5), n(4, 4)]],
    ])
    add_m(18, "A2", [
        [[n(2, 3), n(5, 2)], [n(1, 2)]],
        [[n(2, 3), n(4, 4)], [n(1, 4)]],
        [[n(1, 3, to=2, tech="p"), n(5, 0)], [n(1, 2)], [n(1, 0), n(4, 0)]],
        [[n(2, 0)]],
    ])
    add_m(19, "A2", [
        [[n(2, 0, tie=True), n(6, 5)], [n(3, 3)]],
        [[n(2, 0), n(4, 5)], [n(1, 2)]],
        [[n(2, 2), n(5, 0)], [n(2, 2)]],
        [[n(2, 2), n(4, 2)], [n(1, 0)]],
    ])
    add_m(20, "A2", [
        [[n(2, 0), n(6, 0)], [n(3, 3)]],
        [[n(2, 0), n(4, 4)], [n(1, 0)]],
        [[], [n(1, 4, to=3, tech="s"), n(2, 3, to=2, tech="s")]],
        [[n(1, 4), n(2, 3)]],
    ])
    add_m(21, "B", [
        [[n(1, 4, tie=True), n(2, 3, tie=True), n(6, 0)]],
        [[n(6, 4)]],
        [[n(1, 3, to=2, tech="s"), n(2, 3, to=2, tech="s"), n(5, 0)], [n(1, 2), n(2, 2), n(5, 2)]],
        [[n(1, 0), n(2, 0), n(3, 0)]],
    ])
    add_m(22, "B", [
        [[n(1, 0, tie=True), n(2, 0, tie=True), n(3, 0, tie=True)]],
        [[n(5, 2)]],
        [[n(5, 0)], [n(5, 0)]],
        [[n(6, 4)]],
    ])
    add_m(23, "B", [
        [[n(2, 0), n(6, 5)], [n(2, 3)]],
        [[n(2, 5), n(4, 0)], [n(2, 0)]],
        [[n(2, 7), n(6, 6)], [n(1, 0)]],
        [[n(1, 2)]],
    ])
    add_m(24, "B", [
        [[n(1, 2, tie=True), n(5, 0)], [n(4, 2)]],
        [[n(3, 1)], [n(1, 2), n(2, 2)]],
        [[n(1, 4, to=3, tech="s"), n(2, 3, to=2, tech="s")], [n(1, 3), n(2, 2)]],
        [[n(1, 4), n(2, 3)]],
    ])
    add_m(25, "B", [
        [[n(1, 4, tie=True), n(2, 3, tie=True), n(6, 0)]],
        [[n(6, 4)]],
        [[n(1, 3, to=2, tech="s"), n(2, 3, to=2, tech="s"), n(5, 0)], [n(1, 2), n(2, 2), n(5, 2)]],
        [[n(1, 0), n(2, 0), n(3, 0)]],
    ])
    add_m(26, "B", [
        [[n(1, 0, tie=True), n(2, 0, tie=True), n(3, 0, tie=True)]],
        [[n(5, 2)]],
        [[n(5, 0)], [n(5, 0)]],
        [[n(6, 4)]],
    ])
    add_m(27, "B", [
        [[n(2, 0), n(6, 5)], [n(2, 3)]],
        [[n(2, 5), n(4, 0)], [n(2, 0)]],
        [[n(2, 7), n(6, 6)], [n(1, 0)]],
        [[n(1, 2)]],
    ])
    add_m(28, "B", [
        [[n(1, 2, tie=True), n(5, 0)], [n(4, 2)]],
        [[n(3, 1)], [n(1, 2), n(2, 2)]],
        [[n(1, 4), n(2, 2)]],
        [[n(1, 4)]],
    ])
    add_m(29, "Inter", [
        [[n(2, 0), n(5, 2)], [n(2, 2)]],
        [[n(1, 0), n(5, 2)], [n(2, 2), n(5, 1)]],
        [[n(1, 0), n(5, 1)]],
        [[n(1, 2), n(5, 1)]],
    ])
    add_m(30, "Inter", [
        [[n(1, 2, tie=True, to=0, tech="p"), n(5, 0)], [n(1, 0)]],
        [[n(2, 2), n(5, 0)]],
        [[n(2, 0), n(6, 6)]],
        [[n(2, 0), n(6, 6, tech="g")]],
    ])
    add_m(31, "Inter", [
        [[n(1, 0), n(2, 1), n(6, 2)], [n(1, 0), n(2, 2), n(6, 3)]],
        [[n(1, 0), n(2, 3), n(6, 4)]],
        [[n(1, 0), n(2, 5), n(6, 6)]],
        [[n(5, 0)]],
    ])
    add_m(32, "Inter", [
        [[n(1, 7)], [n(2, 5, to=4, tech="s")]],
        [[n(2, 4)], [n(2, 3)]],
        [],
        [[n(1, 3), n(2, 2), n(3, 1), n(5, 0)]],
    ])
    add_m(33, "A3", [
        [[n(1, 7), n(2, 7), n(5, 5)], [n(1, 5)]],
        [[n(2, 7), n(4, 7)], [n(1, 7)]],
        [[n(1, 7, to=4, tech="p"), n(5, 4)], [n(1, 4)]],
        [[n(2, 5), n(4, 4)]],
    ])
    add_m(34, "A3", [
        [[n(2, 3), n(5, 2)], [n(1, 2)]],
        [[n(2, 3), n(4, 4)], [n(1, 4)]],
        [[n(2, 2), n(5, 0)], [n(3, 3)]],
        [[n(2, 0)]],
    ])
    add_m(35, "A3", [
        [[n(2, 0, tie=True), n(6, 5)], [n(3, 3)]],
        [[n(2, 0), n(4, 5)], [n(1, 0)]],
        [[n(3, 3), n(6, 4)]],
        [[], [n(1, 0), n(2, 1), n(6, 2)]],
    ])
    add_m(36, "A3", [
        [[], [n(1, 0), n(2, 3), n(6, 4)]],
        [[], [n(1, 2), n(5, 0)]],
        [[n(1, 2)], [n(1, 2)]],
        [[n(2, 1)]],
    ])

    # score_page_03.jpg: M37-M57
    add_m(37, "A3", [
        [[n(1, 7), n(2, 7), n(5, 5)], [n(1, 5)]],
        [[n(2, 7), n(4, 7)], [n(1, 7)]],
        [[n(1, 7, to=4, tech="p"), n(5, 4)], [n(1, 4)]],
        [[n(2, 5), n(4, 4)]],
    ])
    add_m(38, "A3", [
        [[n(2, 3), n(5, 2)], [n(1, 2)]],
        [[n(2, 3), n(4, 4)], [n(1, 4)]],
        [[n(1, 3, to=2, tech="s"), n(5, 0)], [n(1, 2), n(4, 0)]],
        [[n(1, 0)]],
    ])
    add_m(39, "A3", [
        [[n(1, 0, tie=True), n(6, 5)], [n(3, 3)]],
        [[n(2, 0), n(4, 5)], [n(1, 2)]],
        [[n(2, 2), n(5, 0)], [n(1, 2), n(4, 2)]],
        [[n(1, 0)]],
    ])
    add_m(40, "A3", [
        [[n(1, 0, tie=True), n(6, 0)], [n(2, 3)]],
        [[n(2, 0), n(4, 4)]],
        [[n(1, 0, tech="Ras"), n(2, 0, tech="Ras"), n(3, 3, tech="Ras"), n(4, 4, tech="Ras"), n(5, 0, tech="Ras"), n(6, 0, tech="Ras")]],
        [[], [n(6, 0)]],
    ])
    add_m(41, "C", [
        [[n(1, 7), n(2, 7), n(5, 5)], [n(1, 5)]],
        [[n(1, 7), n(2, 7), n(5, 5)], [n(1, 7), n(5, 4)]],
        [[n(1, 12), n(3, 0)], [n(1, 10), n(5, 9)]],
        [],
    ])
    add_m(42, "C", [
        [[n(1, 9), n(5, 10)], [n(1, 10)]],
        [[n(1, 9), n(5, 10)], [n(1, 12), n(5, 9)]],
        [[n(1, 10)], [n(3, 12)]],
        [[n(1, 0)]],
    ])
    add_m(43, "C", [
        [[n(2, 7), n(3, 5), n(6, 6)], [n(1, 0)]],
        [],
        [[n(1, 4, tech="g"), n(2, 2, tech="g"), n(3, 3, tech="g")], [n(1, 2), n(2, 2), n(3, 1)]],
        [[n(1, 0), n(5, 0)]],
    ])
    add_m(44, "C", [
        [[n(1, 0, tie=True), n(6, 0)], [n(3, 3)]],
        [[n(2, 0), n(4, 4)]],
        [[n(1, 0), n(6, 0)], [n(5, 0)]],
        [[n(5, 0)], [n(5, 0)]],
    ])
    add_m(45, "C", [
        [[n(1, 9), n(5, 0, tie=True)]],
        [[n(2, 7, to=5, tech="s")], [n(2, 5)]],
        [[n(3, 7)], [n(1, 7)]],
        [[n(2, 5, to=7, tech="s")]],
    ])
    add_m(46, "C", [
        [[n(1, 8), n(2, 8), n(5, 0, tie=True)], [n(1, 9)]],
        [[n(1, 7)], [n(1, 5)]],
        [[n(2, 7)], [n(1, 5)]],
        [[n(1, 7), n(5, 0)]],
    ])
    add_m(47, "C", [
        [[n(1, 9), n(5, 0, tie=True)], [n(2, 7, to=5, tech="s")]],
        [[n(2, 5)]],
        [[n(1, 7), n(3, 7)], [n(2, 5, to=7, tech="s")]],
        [[n(2, 7)]],
    ])
    add_m(48, "C", [
        [[n(1, 8), n(2, 8), n(5, 0, tie=True)], [n(1, 9)]],
        [[n(1, 7)]],
        [[n(1, 8), n(2, 8), n(5, 0)], [n(1, 4)]],
        [[n(2, 5), n(5, 4)]],
    ])
    add_m(49, "A4", [
        [[n(1, 7), n(2, 7), n(5, 5)], [n(1, 5)]],
        [[n(2, 7), n(4, 7)], [n(1, 7)]],
        [[n(1, 7, to=4, tech="p"), n(5, 4)], [n(1, 4)]],
        [[n(2, 5), n(4, 4)]],
    ])
    add_m(50, "A4", [
        [[n(2, 3), n(5, 2)], [n(1, 2)]],
        [[n(2, 3), n(4, 4)], [n(1, 4)]],
        [[n(2, 2), n(5, 0)], [n(3, 3)]],
        [[n(2, 0)]],
    ])
    add_m(51, "A4", [
        [[n(2, 0, tie=True), n(6, 5)], [n(3, 3)]],
        [[n(2, 0), n(4, 5)], [n(1, 0)]],
        [[n(3, 3), n(6, 4)]],
        [[], [n(1, 0), n(2, 1), n(6, 2)]],
    ])
    add_m(52, "A4", [
        [[], [n(1, 0), n(2, 3), n(6, 4)]],
        [[], [n(1, 2), n(5, 0)]],
        [[n(1, 2)], [n(1, 2)]],
        [[n(2, 1)]],
    ])
    add_m(53, "A4", [
        [[n(1, 7), n(2, 7), n(5, 5)], [n(1, 5)]],
        [[n(2, 7), n(4, 7)], [n(1, 7)]],
        [[n(1, 7, to=4, tech="p"), n(5, 4)], [n(1, 4)]],
        [[n(2, 5), n(4, 4)]],
    ])
    add_m(54, "A4", [
        [[n(2, 3), n(5, 2)], [n(1, 2)]],
        [[n(2, 3), n(4, 4)], [n(1, 4)]],
        [[n(1, 3, to=2, tech="s"), n(5, 0)], [n(1, 2), n(4, 0)]],
        [[n(1, 0)]],
    ])
    add_m(55, "A4", [
        [[n(1, 0, tie=True), n(6, 5)], [n(2, 0)]],
        [[n(1, 0), n(4, 5)], [n(1, 2)]],
        [[n(2, 2), n(5, 0)], [n(2, 2)]],
        [[n(2, 2), n(4, 2)], [n(1, 0)]],
    ])
    add_m(56, "A4", [
        [[n(1, 0, tie=True), n(6, 0)]],
        [[n(3, 3, to=1, tech="s"), n(4, 2)]],
        [[n(3, 0), n(4, 0)]],
        [[n(5, 2), n(6, 4)]],
    ])
    add_m(57, "A5", [
        [[n(2, 7), n(5, 5)], [n(1, 5)]],
        [[n(1, 7), n(2, 7), n(4, 7)], [n(1, 0), n(5, 0)]],
        [[n(2, 5), n(5, 4)]],
        [[n(1, 7)], [n(4, 4)], [n(4, 0)]],
    ])

    # score_page_04.jpg: M58-M68
    add_m(58, "A5", [
        [[n(2, 3), n(5, 2)], [n(1, 2)]],
        [[n(2, 3), n(4, 4)], [n(2, 0)]],
        [[n(2, 2), n(5, 0)], [n(1, 4)]],
        [[n(2, 0), n(4, 0)]],
    ])
    add_m(59, "A5", [
        [[n(2, 0, tie=True), n(6, 5)], [n(3, 3)]],
        [[n(2, 0), n(6, 5)], [n(1, 0)]],
        [[n(3, 3), n(6, 4)]],
        [[], [n(1, 0), n(2, 1), n(5, 2)]],
    ])
    add_m(60, "A5", [
        [[n(1, 0, tie=True), n(2, 0, tie=True, to=2, tech="h"), n(3, 1, tie=True), n(5, 2, tie=True)], [n(2, 2)]],
        [[n(1, 0), n(5, 4)]],
        [[n(1, 2), n(5, 0)]],
        [[n(1, 2), n(2, 2), n(3, 1)]],
    ])
    add_m(61, "A5", [
        [[n(1, 7), n(2, 7), n(5, 5)], [n(1, 5)], [n(1, 7), n(2, 7)]],
        [[n(1, 5), n(4, 7)], [n(1, 7)]],
        [[n(1, 7, to=4, tech="p"), n(5, 4)], [n(1, 4)]],
        [[n(2, 5), n(4, 4)]],
    ])
    add_m(62, "A5", [
        [[n(2, 3), n(5, 2)], [n(1, 2)], [n(2, 3)]],
        [[n(1, 2), n(4, 4)], [n(1, 4)]],
        [[n(1, 3, to=2, tech="p"), n(5, 0)], [n(1, 2)], [n(1, 0), n(4, 0)]],
        [[n(1, 0)]],
    ])
    add_m(63, "A5", [
        [[n(1, 0, tie=True), n(6, 5)], [n(3, 3)]],
        [[n(2, 0), n(4, 5)], [n(1, 2)]],
        [[n(2, 2), n(5, 0)], [n(1, 2), n(4, 2)]],
        [[n(1, 0)]],
    ])
    add_m(64, "A5", [
        [[n(1, 0, tie=True), n(6, 0)], [n(2, 3)]],
        [[n(2, 0), n(4, 4)]],
        [[n(1, 0, tech="Ras"), n(2, 0, tech="Ras"), n(3, 3, tech="Ras"), n(4, 4, tech="Ras"), n(5, 0, tech="Ras"), n(6, 0, tech="Ras")]],
        [[], [n(6, 0)]],
    ])
    add_m(65, "C2", [
        [[n(1, 7), n(2, 7), n(5, 5)], [n(1, 5)]],
        [[n(1, 7), n(2, 7), n(5, 5)], [n(1, 7), n(5, 4)]],
        [[n(1, 12), n(3, 0)], [n(1, 10), n(5, 9)]],
        [],
    ])
    add_m(66, "C2", [
        [[n(1, 9), n(5, 10)], [n(1, 10)]],
        [[n(1, 9), n(5, 10)], [n(1, 12), n(5, 9)]],
        [[n(1, 10)], [n(3, 12)]],
        [[n(1, 0)]],
    ])
    add_m(67, "C2", [
        [[n(2, 7), n(3, 5), n(6, 6)], [n(1, 0)]],
        [],
        [[n(1, 4, tech="g"), n(2, 2, tech="g"), n(3, 3, tech="g")], [n(1, 2), n(2, 2), n(3, 1)]],
        [[n(1, 0), n(5, 0)]],
    ])
    add_m(68, "C2", [
        [[n(1, 0, tie=True), n(6, 0)], [n(2, 3)]],
        [[n(2, 0), n(4, 4)]],
        [[n(1, 12, harmonic="nh"), n(3, 12, harmonic="nh")]],
        [[n(6, 0)]],
    ])

    assert len(measures) == 68, f"Expected 68 measures, got {len(measures)}"
    assert [measure["id"] for measure in measures] == list(range(1, 69))
    for measure in measures:
        assert len(measure["beats"]) == 4, f"M{measure['id']}: expected 4 beats"
        for beat_index, beat in enumerate(measure["beats"], 1):
            assert beat["beat"] == beat_index
            assert len(beat["events"]) <= 4, f"M{measure['id']} B{beat_index}: too many sub-events"
            for event in beat["events"]:
                strings = [note["string"] for note in event]
                assert len(strings) == len(set(strings)), f"M{measure['id']} B{beat_index}: duplicate string"
                for note in event:
                    assert 1 <= note["string"] <= 6
                    assert isinstance(note["fret"], int) and note["fret"] >= 0

    return {
        "id": "first-shoes",
        "meta": {
            "title": "First Shoes",
            "subtitle": "小松原俊 · 元子弹吉他教学 (BV1f4411j7MP) · 特殊调弦 D A D F♯ B D · Swing",
            "videoUrl": "https://www.bilibili.com/video/BV1f4411j7MP/",
            "scoreUrl": "https://www.bilibili.com/read/cv3236711",
            "difficultyStars": 2,
            "difficultyLabel": "★★",
            "bpm": None,
            "tempoMarking": "Swing；原谱未标具体 BPM",
            "swing": True,
            "timeSignature": "4/4",
            "tuningName": "D A D F♯ B D",
            "playKey": "D",
            "concertKey": "E",
            "halfStepDown": False,
            "capo": 2,
            "defaultHalfStepDown": False,
            "defaultCapo": 2,
            "maxCapoChoice": 9,
            "fretCount": 13,
            "inlayFrets": [3, 5, 7, 9, 12],
            "strings": [
                {"string": 1, "label": "1弦(D)", "standardMidi": 62},
                {"string": 2, "label": "2弦(B)", "standardMidi": 59},
                {"string": 3, "label": "3弦(F♯)", "standardMidi": 54},
                {"string": 4, "label": "4弦(D)", "standardMidi": 50},
                {"string": 5, "label": "5弦(A)", "standardMidi": 45},
                {"string": 6, "label": "6弦(D)", "standardMidi": 38},
            ],
            "measuresPerRow": 2,
            "defaultMeasure": 5,
            "sourcePages": [
                "assets/scores/first-shoes/score_page_01.jpg",
                "assets/scores/first-shoes/score_page_02.jpg",
                "assets/scores/first-shoes/score_page_03.jpg",
                "assets/scores/first-shoes/score_page_04.jpg",
            ],
            "transcriptionStatus": "initial-from-score-with-rhythm-approximation",
            "transcriptionNotes": (
                "共68小节；当前第1~4张均为TAB（封面已清理）。M1-M3多声部时值按事件网格近似对齐；"
                "其余持续低音也只记录适配网格的发声点。X打击未写成音高音符；原谱未给具体BPM、"
                "和弦名或左手指法，故bpm=None、chords为空，按品音符finger留空；"
                "60 BPM仅为导出与练习默认值，Swing律动尚未映射为AlphaTab播放参数。"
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
    config = build_first_shoes_song_config()
    note_count = sum(
        len(event)
        for measure in config["measures"]
        for beat in measure["beats"]
        for event in beat["events"]
    )
    print(f"Built First Shoes config: {len(config['measures'])} measures, {note_count} note events; BPM unspecified in score.")
