#!/usr/bin/env python3
"""
Build the complete, verified 50-measure configuration for
岸部真明《流れ行く云》（流行的云）· 元子弹吉他 BV1Db41137nr / cv2603484.
Tuning: C G D G A D (6th -> 1st string), Capo = 9.
Strictly verified against assets/clouds/score_page_01.jpg & score_page_02.jpg.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = ROOT / "config"


def n(
    string: int,
    fret: int,
    left: str,
    tech: str = "",
    to: int | None = None,
    ghost: bool = False,
    to2: int | None = None,
    tie: bool = False,
) -> dict:
    item = {
        "string": string,
        "fret": fret,
        "left": left,
    }
    if tech:
        item["tech"] = tech
    if to is not None:
        item["to"] = to
    if to2 is not None:
        item["to2"] = to2
    if ghost:
        item["ghost"] = True
    if tie:
        item["tie"] = True
    return item


def fb(*dots: tuple[int, int, str, bool]) -> list[dict]:
    """Helper to build fretboard dots: (string, fret, finger, active)."""
    return [
        {"string": s, "fret": f, "finger": fn, "active": act}
        for (s, f, fn, act) in dots
        if f >= 1 and fn in ("大", "食", "中", "无", "小")
    ]


def build_clouds_measures() -> list[dict]:
    measures = []
    for m in range(1, 51):
        sec = ""
        if m == 1:
            sec = "Intro"
        elif m == 2:
            sec = "A"
        elif m == 10:
            sec = "B"
        elif m == 15:
            sec = "C"
        elif m == 18:
            sec = "D"
        elif m == 26:
            sec = "A2"
        elif m == 34:
            sec = "B2"
        elif m == 39:
            sec = "Coda"
        elif m == 40:
            sec = "D2"
        elif m == 47:
            sec = "Ending"

        chords = []
        beats = []

        # M1: 3 beats rest + 4th beat pickup (3rd string 0 -> 2nd string 0)
        if m == 1:
            chords = [{"beat": 3, "name": "Pickup"}]
            beats = [
                {"beat": 1, "fretboard": [], "events": []},
                {"beat": 2, "fretboard": [], "events": []},
                {"beat": 3, "fretboard": [], "events": []},
                {"beat": 4, "fretboard": [], "events": [[n(3, 0, "空")], [n(2, 0, "空")]]},
            ]

        # M2, 4, 6, 8, 26, 28, 30, 32: Main A / A2 theme first measure
        elif m in (2, 4, 6, 8, 26, 28, 30, 32):
            chords = [
                {"beat": 0, "name": "G"},
                {"beat": 2, "name": "Asus4/F♯"},
            ]
            last_note = [n(2, 4, "小")] if m in (4, 28) else [n(3, 0, "空")]
            b4_fb = (
                fb((5, 2, "食", False), (4, 2, "食", False), (3, 4, "无", True), (2, 4, "小", True))
                if m in (4, 28)
                else fb((5, 2, "食", False), (4, 2, "食", False), (3, 4, "无", True))
            )
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((3, 2, "中", True)),
                    "events": [[n(3, 2, "中"), n(4, 0, "空"), n(5, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((3, 2, "中", False)),
                    "events": [[n(2, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((5, 2, "食", True), (4, 2, "食", True), (3, 4, "无", True)),
                    "events": [[n(3, 4, "无"), n(4, 2, "食"), n(5, 2, "食")], [n(2, 0, "空"), n(4, 2, "食")]],
                },
                {
                    "beat": 4,
                    "fretboard": b4_fb,
                    "events": [[n(1, 0, "空"), n(3, 4, "无")], last_note],
                },
            ]

        # M3, 7, 27, 31: Main A / A2 theme second measure (3rd string (0) is tied from previous measure!)
        elif m in (3, 7, 27, 31):
            chords = [{"beat": 0, "name": "Em7/B"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((6, 4, "无", True), (5, 4, "无", True), (4, 4, "无", False)),
                    "events": [[n(3, 0, "空", tie=True), n(6, 4, "无")], [n(5, 4, "无")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((6, 4, "无", False), (5, 4, "无", False), (4, 4, "无", True)),
                    "events": [[n(4, 4, "无")], [n(3, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((4, 4, "无", True)),
                    "events": [[n(1, 0, "空")], [n(4, 4, "无")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((4, 4, "无", False)),
                    "events": [[n(3, 0, "空")], [n(2, 0, "空")]],
                },
            ]

        # M5, 29: A / A2 phrase ending on 2nd string (4) tied from M4/M28 + open 4th & 5th strings
        elif m in (5, 29):
            chords = [{"beat": 0, "name": "Csus2"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((2, 4, "小", True)),
                    "events": [[n(2, 4, "小", tie=True), n(4, 0, "空"), n(5, 0, "空")], [n(3, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((2, 4, "小", True)),
                    "events": [[n(2, 4, "小")], [n(1, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": [],
                    "events": [[n(2, 0, "空")], [n(3, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": [],
                    "events": [[n(2, 0, "空")], [n(1, 0, "空")]],
                },
            ]

        # M9, 33: A / A2 turnaround (3rd string (0) tied from M8/M32, all 8th notes: 5+4 -> 3 -> 1 -> 4 -> 3+5 -> 3 -> 2 -> 1)
        elif m in (9, 33):
            chords = [{"beat": 0, "name": "Csus2"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": [],
                    "events": [[n(3, 0, "空", tie=True), n(4, 0, "空"), n(5, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": [],
                    "events": [[n(3, 0, "空")], [n(1, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": [],
                    "events": [[n(3, 0, "空"), n(5, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": [],
                    "events": [[n(3, 0, "空")], [n(1, 0, "空")]],
                },
            ]

        # M10, 12: B section melody on 1st string 2nd fret -> 3rd string 2nd fret
        elif m in (10, 12):
            chords = [{"beat": 0, "name": "Gmaj7"}, {"beat": 2, "name": "Csus2"}]
            b4_first = [n(1, 0, "空")] if m == 12 else [n(2, 0, "空")]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((1, 2, "中", True)),
                    "events": [[n(1, 2, "中"), n(5, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((1, 2, "中", False)),
                    "events": [[n(2, 0, "空")], [n(3, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((3, 2, "中", True)),
                    "events": [[n(3, 2, "中"), n(5, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((3, 2, "中", False)),
                    "events": [b4_first, [n(3, 0, "空")]],
                },
            ]

        # M11, 35: B / B2 response measure
        elif m in (11, 35):
            chords = [{"beat": 0, "name": "Asus4/F♯"}, {"beat": 2, "name": "Csus2"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((5, 2, "食", True), (4, 2, "食", True), (3, 4, "无", True)),
                    "events": [[n(3, 4, "无"), n(4, 2, "食"), n(5, 2, "食")], [n(2, 0, "空"), n(4, 2, "食")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((5, 2, "食", False), (4, 2, "食", False), (3, 4, "无", True)),
                    "events": [[n(1, 0, "空"), n(3, 4, "无")], [n(2, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": [],
                    "events": [[n(2, 0, "空", tie=True), n(5, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": [],
                    "events": [[n(3, 0, "空")], [n(2, 0, "空")]],
                },
            ]

        # M13, 37: B / B2 barre 113 chord (5th=2, 4th=2, 3rd=4)
        elif m in (13, 37):
            chords = [{"beat": 0, "name": "Asus4/F♯"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((5, 2, "食", True), (4, 2, "食", True), (3, 4, "无", False)),
                    "events": [[n(1, 0, "空"), n(5, 2, "食")], [n(4, 2, "食")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((5, 2, "食", False), (4, 2, "食", False), (3, 4, "无", True)),
                    "events": [[n(3, 4, "无")], [n(2, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((5, 2, "食", True), (4, 2, "食", True), (3, 4, "无", False)),
                    "events": [[n(5, 2, "食")], [n(1, 0, "空"), n(4, 2, "食")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((5, 2, "食", False), (4, 2, "食", False), (3, 4, "无", True)),
                    "events": [[n(2, 0, "空"), n(3, 4, "无")], [n(3, 0, "空")]],
                },
            ]

        # M14: B section cadence with 0h2 on 2nd string (two 8th notes: 0 -> 2 on 2nd string)
        elif m == 14:
            chords = [{"beat": 0, "name": "Gmaj7"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((1, 2, "中", True)),
                    "events": [[n(1, 2, "中"), n(5, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((3, 3, "无", True)),
                    "events": [[n(2, 0, "空")], [n(3, 3, "无")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((3, 3, "无", False)),
                    "events": [[n(3, 3, "无", tie=True), n(5, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((2, 2, "中", True)),
                    "events": [[n(2, 0, "空", tech="h")], [n(2, 2, "中")]],
                },
            ]

        # M15: Section C start (Em7/B: 6th=4, 5th=4, 4th=4, 2nd=3)
        elif m == 15:
            chords = [{"beat": 0, "name": "Em7"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((2, 3, "中", True), (3, 4, "无", False)),
                    "events": [[n(1, 0, "空"), n(4, 0, "空")], [n(2, 3, "中"), n(3, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((2, 3, "中", False), (3, 4, "无", True)),
                    "events": [[n(3, 4, "无")], [n(2, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((6, 4, "无", True), (5, 4, "无", True), (4, 4, "无", False)),
                    "events": [[n(3, 0, "空"), n(6, 4, "无")], [n(5, 4, "无")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((6, 4, "无", False), (5, 4, "无", False), (4, 4, "无", True)),
                    "events": [[n(4, 4, "无")], [n(3, 0, "空")]],
                },
            ]

        # M16: Section C 111-3 barre (5th=2, 4th=2, 3rd=2, 2nd=3) + 0h2p0 triplet on 2nd string
        elif m == 16:
            chords = [{"beat": 0, "name": "Asus4/F♯"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((5, 2, "食", True), (4, 2, "食", True), (2, 3, "无", True)),
                    "events": [[n(2, 3, "无"), n(5, 2, "食")], [n(4, 2, "食")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((5, 2, "食", False), (2, 2, "中", True)),
                    "events": [[n(2, 0, "空", tech="hp", to=2, to2=0)], [n(3, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((5, 2, "食", True), (4, 2, "食", True)),
                    "events": [[n(2, 0, "空"), n(5, 2, "食")], [n(3, 0, "空"), n(4, 2, "食")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((5, 2, "食", False), (4, 2, "食", False), (3, 4, "无", True)),
                    "events": [[n(3, 4, "无")], [n(3, 0, "空")]],
                },
            ]

        # M17, 25, 39: Arpeggio sustain turnaround (3rd string (0) tied from previous measure)
        elif m in (17, 25, 39):
            label = "Coda" if m == 39 else "Csus2"
            chords = [{"beat": 0, "name": label}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": [],
                    "events": [[n(3, 0, "空", tie=True), n(4, 0, "空"), n(5, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": [],
                    "events": [[n(3, 0, "空")], [n(2, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": [],
                    "events": [[n(3, 0, "空"), n(5, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": [],
                    "events": [[n(3, 0, "空")], [n(2, 0, "空")]],
                },
            ]

        # M18, 22, 40, 44: Section D / D2 first measure
        elif m in (18, 22, 40, 44):
            chords = [{"beat": 0, "name": "Csus2"}, {"beat": 2, "name": "Asus4/F♯"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((3, 2, "中", False)),
                    "events": [[n(1, 0, "空"), n(5, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((3, 2, "中", True)),
                    "events": [[n(1, 0, "空"), n(3, 2, "中")], [n(2, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((5, 2, "食", True), (4, 2, "食", True)),
                    "events": [[n(1, 0, "空"), n(5, 2, "食")], [n(4, 2, "食")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((5, 2, "食", False), (4, 2, "食", False), (3, 4, "无", True)),
                    "events": [[n(3, 4, "无"), n(4, 2, "食", tie=True)], [n(2, 0, "空")]],
                },
            ]

        # M19, 21, 41, 43: Section D / D2 second measure (6th=4, 5th=4, 4th=4; 2nd/1st string (0) tied)
        elif m in (19, 21, 41, 43):
            tied_str = 1 if m in (21, 43) else 2
            chords = [{"beat": 0, "name": "Em7/B"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((6, 4, "无", True), (5, 4, "无", True), (4, 4, "无", False)),
                    "events": [[n(tied_str, 0, "空", tie=True), n(6, 4, "无")], [n(5, 4, "无")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((6, 4, "无", False), (5, 4, "无", False), (4, 4, "无", True)),
                    "events": [[n(4, 4, "无")], [n(3, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((6, 4, "无", True), (5, 4, "无", True), (4, 4, "无", False)),
                    "events": [[n(6, 4, "无")], [n(1, 0, "空"), n(4, 4, "无")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((6, 4, "无", False), (5, 4, "无", False), (4, 4, "无", True)),
                    "events": [[n(2, 0, "空"), n(3, 4, "无")], [n(3, 0, "空")]],
                },
            ]

        # M20, 42: Section D / D2 melody 5-4-0 on 1st string
        elif m in (20, 42):
            chords = [{"beat": 0, "name": "Csus2"}, {"beat": 2, "name": "Asus4/F♯"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((3, 2, "中", False)),
                    "events": [[n(1, 0, "空"), n(5, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((3, 2, "中", True)),
                    "events": [[n(1, 0, "空"), n(3, 2, "中")], [n(2, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((5, 2, "食", True), (1, 5, "小", True)),
                    "events": [[n(5, 2, "食")], [n(1, 5, "小")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((5, 2, "食", False), (1, 4, "无", True)),
                    "events": [[n(1, 4, "无")], [n(1, 0, "空")]],
                },
            ]

        # M23, 45: Section D / D2 6th=4, 5th=4, 4th=4 + 1st string 5-4-0
        elif m in (23, 45):
            chords = [{"beat": 0, "name": "Em7/B"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((6, 4, "无", True), (5, 4, "无", True), (4, 4, "无", False)),
                    "events": [[n(2, 0, "空", tie=True), n(6, 4, "无")], [n(5, 4, "无")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((6, 4, "无", False), (5, 4, "无", False), (4, 4, "无", True)),
                    "events": [[n(4, 4, "无")], [n(3, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((6, 4, "中", True), (1, 5, "小", True)),
                    "events": [[n(6, 4, "中")], [n(1, 5, "小")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((1, 4, "无", True)),
                    "events": [[n(1, 4, "无")], [n(1, 0, "空")]],
                },
            ]

        # M24, 46: Section D / D2 resolution (to Coda on 3rd pass at M24)
        elif m in (24, 46):
            chords = [{"beat": 0, "name": "Csus2 (to Coda)" if m == 24 else "Csus2"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": [],
                    "events": [[n(1, 0, "空", tie=True), n(5, 0, "空")], [n(1, 0, "空"), n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((3, 2, "中", True)),
                    "events": [[n(2, 0, "空"), n(3, 2, "中")], [n(1, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((5, 2, "食", True), (4, 2, "食", True)),
                    "events": [[n(5, 2, "食")], [n(4, 2, "食")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((5, 2, "食", False), (4, 2, "食", False), (3, 4, "无", True)),
                    "events": [[n(3, 4, "无")], [n(3, 0, "空")]],
                },
            ]

        # M34, 36: Section B2 with 0h2p0 triplet on 2nd string
        elif m in (34, 36):
            chords = [{"beat": 0, "name": "Gmaj7"}, {"beat": 2, "name": "Csus2"}]
            b4_first = [n(1, 0, "空")] if m == 36 else [n(2, 0, "空")]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((1, 2, "中", True)),
                    "events": [[n(1, 2, "中"), n(5, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((2, 2, "中", True)),
                    "events": [[n(2, 0, "空", tech="hp", to=2, to2=0)], [n(3, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((3, 2, "中", True)),
                    "events": [[n(3, 2, "中"), n(5, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((3, 2, "中", False)),
                    "events": [b4_first, [n(3, 0, "空")]],
                },
            ]

        # M38: End of B2 with 0h2p0 on 2nd string + 0h2 on 2nd string (repeats to M15)
        elif m == 38:
            chords = [{"beat": 0, "name": "Gmaj7 (跳回15小节)"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((1, 2, "中", True)),
                    "events": [[n(1, 2, "中"), n(5, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((2, 2, "中", True), (3, 3, "无", True)),
                    "events": [[n(2, 0, "空", tech="hp", to=2, to2=0)], [n(3, 3, "无")]],
                },
                {
                    "beat": 3,
                    "fretboard": [],
                    "events": [[n(3, 3, "无", tie=True), n(5, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((2, 2, "中", True)),
                    "events": [[n(2, 0, "空", tech="h")], [n(2, 2, "中")]],
                },
            ]

        # M47, 48, 49: Ending open-string arpeggio (with tied (0) at beat 1)
        elif m in (47, 48, 49):
            tied_s = 3 if m == 47 else 1
            chords = [{"beat": 0, "name": "Ending · Csus2" if m == 47 else "Csus2"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": [],
                    "events": [[n(tied_s, 0, "空", tie=True), n(5, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": [],
                    "events": [[n(3, 0, "空")], [n(2, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": [],
                    "events": [[n(3, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": [],
                    "events": [[n(3, 0, "空")], [n(1, 0, "空")]],
                },
            ]

        # M50: Final open chord strum
        elif m == 50:
            chords = [{"beat": 0, "name": "G (Fine)"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": [],
                    "events": [[n(2, 0, "空"), n(3, 0, "空"), n(4, 0, "空"), n(5, 0, "空")]],
                },
                {"beat": 2, "fretboard": [], "events": []},
                {"beat": 3, "fretboard": [], "events": []},
                {"beat": 4, "fretboard": [], "events": []},
            ]

        measures.append({
            "id": m,
            "section": sec,
            "chords": chords,
            "beats": beats,
        })

    return measures


def build_clouds_song_config() -> dict:
    # CGDGAD open string MIDI notes (without capo):
    # 6th=C2(36), 5th=G2(43), 4th=D3(50), 3rd=G3(55), 2nd=A3(57), 1st=D4(62)
    return {
        "id": "nagareyuku-kumo",
        "meta": {
            "title": "流れ行く云（流行的云）",
            "subtitle": "岸部真明 · 元子弹吉他教学 (BV1Db41137nr) · 特殊调弦 C G D G A D",
            "videoUrl": "https://www.bilibili.com/video/BV1Db41137nr/",
            "scoreUrl": "https://www.bilibili.com/read/cv2603484",
            "difficultyStars": 2,
            "difficultyLabel": "★★",
            "scorePages": [
                "assets/clouds/score_page_01.jpg",
                "assets/clouds/score_page_02.jpg",
            ],
            "roadmap": "视奏顺序：1→38 ➔ 15→38 ➔ 15→24 ➔ 39→50 (结束)",
            "bpm": 72,
            "tuningName": "C G D G A D",
            "playKey": "G",
            "halfStepDown": False,
            "capo": 9,
            "defaultHalfStepDown": False,
            "defaultCapo": 9,
            "maxCapoChoice": 9,
            "fretCount": 8,
            "inlayFrets": [3, 5, 7],
            "strings": [
                {"string": 1, "label": "1弦(D)", "standardMidi": 62},
                {"string": 2, "label": "2弦(A)", "standardMidi": 57},
                {"string": 3, "label": "3弦(G)", "standardMidi": 55},
                {"string": 4, "label": "4弦(D)", "standardMidi": 50},
                {"string": 5, "label": "5弦(G)", "standardMidi": 43},
                {"string": 6, "label": "6弦(C)", "standardMidi": 36},
            ],
            "measuresPerRow": 2,
            "defaultMeasure": 2,
        },
        "fingerColors": {
            "大": "#7c3aed",
            "食": "#2563eb",
            "中": "#059669",
            "无": "#d97706",
            "小": "#dc2626",
        },
        "measures": build_clouds_measures(),
    }


if __name__ == "__main__":
    cfg = build_clouds_song_config()
    out_path = CONFIG_DIR / "clouds.config.json"
    out_path.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {out_path} with {len(cfg['measures'])} measures.")
