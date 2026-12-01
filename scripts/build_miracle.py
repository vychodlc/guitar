#!/usr/bin/env python3
"""
Build the complete, verified 55-measure configuration for
岸部真明《奇迹の山》（奇迹的山）· 元子弹吉他 BV1Xb41137rM / cv2603488.
Tuning: D A D F# A D (6th -> 1st string), Capo = 2.
Strictly verified against assets/miracle_mountain/score_page_01.jpg .. 03.jpg.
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


def build_miracle_measures() -> list[dict]:
    measures = []
    for m in range(1, 56):
        sec = ""
        if m == 1:
            sec = "Intro"
        elif m == 2:
            sec = "A"
        elif m == 10:
            sec = "B"
        elif m == 18:
            sec = "C"
        elif m == 26:
            sec = "D"
        elif m == 35:
            sec = "C2"
        elif m == 43:
            sec = "C3"

        chords = []
        beats = []

        # M1: Pickup (2.5 beats rest -> 3rd string 0 on 3& -> 2nd string 0 -> 1st string 0 on beat 4)
        if m == 1:
            chords = [{"beat": 2, "name": "Pickup"}]
            beats = [
                {"beat": 1, "fretboard": [], "events": []},
                {"beat": 2, "fretboard": [], "events": []},
                {"beat": 3, "fretboard": [], "events": [[], [n(3, 0, "空")]]},
                {"beat": 4, "fretboard": [], "events": [[n(2, 0, "空")], [n(1, 0, "空")]]},
            ]

        # M2, 6: Section A main phrase (6th=5, 2nd=2 -> 1st=4 -> barre 6th=4, 5th=2, 4th=3, 3rd=4, 2nd=2)
        elif m in (2, 6):
            chords = [{"beat": 0, "name": "Gadd9/B"}, {"beat": 2, "name": "F♯m7"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((6, 5, "无", True), (2, 2, "食", True)),
                    "events": [[n(2, 2, "食"), n(3, 0, "空"), n(4, 0, "空"), n(6, 5, "无")], [n(5, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((6, 5, "无", False), (2, 2, "食", False), (1, 4, "小", True)),
                    "events": [[n(1, 4, "小")], [n(5, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((6, 4, "无", True), (5, 2, "食", True), (4, 3, "中", True), (3, 4, "小", True), (2, 2, "食", True)),
                    "events": [[n(2, 2, "食"), n(3, 4, "小"), n(4, 3, "中"), n(6, 4, "无")], [n(5, 2, "食")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((6, 4, "无", False), (5, 2, "食", False), (4, 3, "中", True), (3, 4, "小", True)),
                    "events": [[n(3, 4, "小"), n(4, 3, "中")]],
                },
            ]

        # M3, 7: Section A response (5th=2, 2nd=4 -> 5th=0, 2nd=2, 4th=2 -> 6th=0)
        elif m in (3, 7):
            chords = [{"beat": 0, "name": "Em7"}, {"beat": 2, "name": "Asus4"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((5, 2, "食", True), (2, 4, "小", False)),
                    "events": [[n(1, 0, "空"), n(3, 0, "空"), n(5, 2, "食")], [n(2, 4, "小")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((5, 2, "食", False)),
                    "events": [[n(3, 0, "空")], [n(2, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((2, 2, "中", True), (4, 2, "食", True)),
                    "events": [[n(2, 2, "中"), n(5, 0, "空")], [n(4, 2, "食")]],
                },
                {
                    "beat": 4,
                    "fretboard": [],
                    "events": [[n(2, 0, "空"), n(6, 0, "空")], [n(5, 0, "空")]],
                },
            ]

        # M4, 8, 16: Section A second sub-phrase
        elif m in (4, 8, 16):
            chords = [{"beat": 0, "name": "Gadd9/B"}, {"beat": 2, "name": "F♯m7"}]
            b2_events = [[n(1, 0, "空")], [n(4, 0, "空")]] if m == 16 else [[n(4, 0, "空")], [n(1, 0, "空")]]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((6, 5, "无", True), (2, 2, "食", True)),
                    "events": [[n(2, 2, "食"), n(3, 0, "空"), n(4, 0, "空"), n(6, 5, "无")], [n(5, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((6, 5, "无", False), (2, 2, "食", False)),
                    "events": b2_events,
                },
                {
                    "beat": 3,
                    "fretboard": fb((6, 4, "无", True), (5, 2, "食", True), (4, 3, "中", True), (2, 4, "小", True)),
                    "events": [[n(2, 4, "小"), n(4, 3, "中"), n(6, 4, "无")], [n(5, 2, "食")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((6, 4, "无", False), (5, 2, "食", False)),
                    "events": [[n(2, 0, "空")], [n(3, 0, "空")]],
                },
            ]

        # M5: Em7/E (6th=2, 2nd=2)
        elif m == 5:
            chords = [{"beat": 0, "name": "Em7"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((6, 2, "食", True), (2, 2, "中", True)),
                    "events": [[n(2, 2, "中"), n(6, 2, "食")], [n(5, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((6, 2, "食", False), (2, 2, "中", False)),
                    "events": [[n(4, 0, "空")], [n(1, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((6, 2, "食", True), (2, 2, "中", True)),
                    "events": [[n(2, 2, "中"), n(3, 0, "空"), n(4, 0, "空"), n(6, 2, "食")], [n(4, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((6, 2, "食", False), (2, 2, "中", False)),
                    "events": [[n(3, 0, "空")], [n(2, 0, "空")]],
                },
            ]

        # M9: End of Section A (quarter notes on beats 3 & 4)
        elif m == 9:
            chords = [{"beat": 0, "name": "Em7"}, {"beat": 2, "name": "Asus4"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((6, 2, "食", True), (2, 2, "中", True)),
                    "events": [[n(2, 2, "中"), n(6, 2, "食")], [n(5, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((6, 2, "食", False), (2, 2, "中", False)),
                    "events": [[n(4, 0, "空")], [n(1, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((6, 2, "食", True), (2, 2, "中", True)),
                    "events": [[n(2, 2, "中"), n(3, 0, "空"), n(4, 0, "空"), n(6, 2, "食")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((2, 4, "小", True)),
                    "events": [[n(2, 4, "小")]],
                },
            ]

        # M10, 12, 14: Section B (5th=2, 3rd=1, 1st=4 -> 2nd=2, 3rd=1 -> 5th=0, 4th=2, 3rd=1, 1st=0)
        elif m in (10, 12, 14):
            chords = [{"beat": 0, "name": "Bm7"}, {"beat": 2, "name": "A"}]
            last_q = [n(1, 2, "中")] if m == 12 else [n(2, 4, "小")]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((5, 2, "中", True), (3, 1, "食", True), (1, 4, "小", True)),
                    "events": [[n(1, 4, "小"), n(3, 1, "食"), n(5, 2, "中")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((5, 2, "中", False), (3, 1, "食", True), (2, 2, "无", True)),
                    "events": [[n(2, 2, "无"), n(3, 1, "食")], [n(4, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((4, 2, "中", True), (3, 1, "食", True)),
                    "events": [[n(1, 0, "空"), n(3, 1, "食"), n(4, 2, "中"), n(5, 0, "空")], [n(4, 2, "中")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((1, 2, "中", True)) if m == 12 else fb((2, 4, "小", True)),
                    "events": [last_q],
                },
            ]

        # M11: Section B open D response
        elif m == 11:
            chords = [{"beat": 0, "name": "D"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((2, 4, "小", True)),
                    "events": [[n(2, 4, "小"), n(6, 0, "空")], [n(5, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": [],
                    "events": [[n(4, 0, "空")], [n(2, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": [],
                    "events": [[n(3, 0, "空"), n(6, 0, "空")], [n(5, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": [],
                    "events": [[n(1, 0, "空")], [n(4, 0, "空")]],
                },
            ]

        # M13: Section B second response (1st=4, 6th=0 -> 2nd=4, 3rd=3 tied across beat 3)
        elif m == 13:
            chords = [{"beat": 0, "name": "Dmaj7"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((1, 4, "小", True)),
                    "events": [[n(1, 4, "小"), n(6, 0, "空")], [n(5, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((2, 4, "小", True), (3, 3, "无", True)),
                    "events": [[n(4, 0, "空")], [n(2, 4, "小"), n(3, 3, "无")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((2, 4, "小", False), (3, 3, "无", False)),
                    "events": [[n(2, 4, "小", tie=True), n(3, 3, "无", tie=True), n(6, 0, "空")], [n(5, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": [],
                    "events": [[n(1, 0, "空")], [n(4, 0, "空")]],
                },
            ]

        # M15: Section B pull-off 2p0 on 1st string
        elif m == 15:
            chords = [{"beat": 0, "name": "Em7"}, {"beat": 2, "name": "Asus4"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((5, 2, "食", True), (1, 2, "中", True)),
                    "events": [[n(1, 0, "空"), n(3, 0, "空"), n(5, 2, "食")], [n(1, 2, "中", tech="p", to=0)]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((2, 4, "小", True), (4, 2, "食", True)),
                    "events": [[n(2, 4, "小"), n(5, 0, "空")], [n(4, 2, "食")]],
                },
                {
                    "beat": 3,
                    "fretboard": [],
                    "events": [[n(3, 0, "空")], [n(2, 0, "空"), n(5, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": [],
                    "events": [[n(2, 0, "空", tie=True), n(6, 0, "空")]],
                },
            ]

        # M17, 33, 34: Transition / 1st & 2nd Endings
        elif m in (17, 33, 34):
            chords = [{"beat": 0, "name": "1st Ending" if m == 33 else ("2nd Ending" if m == 34 else "Em7")}]
            b1_second = [n(5, 0, "空")] if m == 17 else [n(4, 0, "空")]
            b2_first = [n(4, 0, "空")] if m == 17 else [n(3, 0, "空")]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((6, 2, "食", True), (2, 2, "中", True)),
                    "events": [[n(2, 2, "中"), n(6, 2, "食")], b1_second],
                },
                {
                    "beat": 2,
                    "fretboard": fb((6, 2, "食", False), (2, 2, "中", False)),
                    "events": [b2_first, [n(1, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((6, 2, "食", True), (2, 2, "中", True)),
                    "events": [[n(2, 2, "中"), n(3, 0, "空"), n(4, 0, "空"), n(6, 2, "食")], [n(3, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": [],
                    "events": [[n(2, 0, "空")], [n(3, 0, "空")]],
                },
            ]

        # M18, 20, 22, 35, 37, 39, 43, 45, 47: Section C / C2 / C3 chorus high-position melody
        elif m in (18, 20, 22, 35, 37, 39, 43, 45, 47):
            chords = [{"beat": 0, "name": "Gmaj7"}, {"beat": 2, "name": "D"}]
            b4_second = [n(1, 9, "无")] if m in (20, 37, 45) else [n(3, 10, "无")]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((6, 5, "大", True), (3, 5, "中", True), (1, 4, "食", True)),
                    "events": [[n(1, 4, "食"), n(3, 5, "中"), n(6, 5, "大")], [n(5, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((2, 7, "小", True), (3, 5, "中", True)),
                    "events": [[n(2, 7, "小"), n(3, 5, "中")], [n(5, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((3, 10, "无", True), (2, 9, "中", True)),
                    "events": [[n(3, 9, "无", tech="s", to=10), n(6, 0, "空")], [n(2, 9, "中")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((1, 7, "食", True), (3, 10, "无", True)),
                    "events": [[n(1, 7, "食")], b4_second],
                },
            ]

        # M19, 23, 36, 40, 44, 48: Section C / C2 / C3 descending arpeggio (2nd=9 -> 7 -> 3rd=8 -> 4th=9 -> 2nd=0)
        elif m in (19, 23, 36, 40, 44, 48):
            chords = [{"beat": 0, "name": "Dmaj7"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((2, 9, "无", True)),
                    "events": [[n(2, 9, "无"), n(6, 0, "空")], [n(5, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((2, 7, "食", True)),
                    "events": [[n(4, 0, "空")], [n(2, 7, "食")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((3, 8, "中", True)),
                    "events": [[n(3, 8, "中"), n(6, 0, "空")], [n(5, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((4, 9, "无", True)),
                    "events": [[n(4, 9, "无")], [n(2, 0, "空")]],
                },
            ]

        # M21, 38, 46: Section C / C2 / C3 high double-stops (12 -> 11/10 -> 9/8 -> 7/7)
        elif m in (21, 38, 46):
            chords = [{"beat": 0, "name": "Dmaj7 (High)"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((2, 9, "无", True)),
                    "events": [[n(2, 9, "无"), n(6, 0, "空")], [n(5, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((3, 12, "无", True)),
                    "events": [[n(4, 0, "空")], [n(3, 11, "无", tech="s", to=12)]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((1, 12, "小", True), (1, 11, "无", True), (3, 10, "中", True)),
                    "events": [[n(1, 12, "小")], [n(1, 11, "无"), n(3, 10, "中")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((1, 9, "无", True), (3, 8, "中", True), (1, 7, "食", True), (3, 7, "食", True)),
                    "events": [[n(1, 9, "无"), n(3, 8, "中")], [n(1, 7, "食"), n(3, 7, "食")]],
                },
            ]

        # M24, 41, 49: Section C / C2 / C3 pre-cadence
        elif m in (24, 41, 49):
            chords = [{"beat": 0, "name": "Gmaj7"}, {"beat": 2, "name": "D/F♯"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((6, 5, "大", True), (3, 5, "中", True), (1, 4, "食", True)),
                    "events": [[n(1, 4, "食"), n(3, 5, "中"), n(6, 5, "大")], [n(5, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((2, 7, "小", True), (3, 5, "中", True)),
                    "events": [[n(2, 7, "小"), n(3, 5, "中")], [n(5, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((1, 4, "食", True), (3, 5, "中", True), (2, 7, "小", False)),
                    "events": [[n(1, 4, "食"), n(3, 5, "中"), n(6, 0, "空")], [n(2, 7, "小")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((3, 5, "中", True), (2, 7, "小", True)),
                    "events": [[n(3, 5, "中")], [n(2, 7, "小")]],
                },
            ]

        # M25, 50: Section C / C3 resolution
        elif m in (25, 50):
            chords = [{"beat": 0, "name": "Asus4"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((4, 2, "食", False)),
                    "events": [[n(1, 0, "空"), n(3, 0, "空"), n(6, 0, "空")], [n(5, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((4, 2, "食", True)),
                    "events": [[n(4, 2, "食")], [n(3, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": [],
                    "events": [[n(6, 0, "空")], [n(1, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((2, 4, "小", True)),
                    "events": [[n(2, 4, "小")], [n(2, 0, "空")]],
                },
            ]

        # M26, 51, 53: Section D / Outro theme
        elif m in (26, 51, 53):
            chords = [{"beat": 0, "name": "Gadd9/B"}, {"beat": 2, "name": "F♯m7"}]
            b4_first = [n(1, 0, "空")] if m in (51, 53) else [n(2, 0, "空")]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((6, 5, "无", True), (2, 2, "食", True)),
                    "events": [[n(2, 2, "食"), n(3, 0, "空"), n(6, 5, "无")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((6, 5, "无", False), (2, 2, "食", False)),
                    "events": [[n(1, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((6, 4, "无", True), (4, 2, "食", True), (3, 3, "中", True), (2, 4, "小", True)),
                    "events": [[n(2, 4, "小"), n(3, 3, "中"), n(6, 4, "无")], [n(4, 2, "食")]],
                },
                {
                    "beat": 4,
                    "fretboard": [],
                    "events": [b4_first, [n(3, 0, "空")]],
                },
            ]

        # M27, 52: Section D / Outro second measure
        elif m in (27, 52):
            chords = [{"beat": 0, "name": "Em7"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((6, 2, "食", True), (2, 2, "中", True)),
                    "events": [[n(2, 2, "中"), n(6, 2, "食")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((6, 2, "食", False), (2, 2, "中", False)),
                    "events": [[n(3, 0, "空")], [n(1, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((6, 2, "食", True), (2, 2, "中", True)),
                    "events": [[n(2, 2, "中"), n(3, 0, "空"), n(4, 0, "空"), n(6, 2, "食")], [n(1, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((2, 4, "小", True)),
                    "events": [[n(2, 4, "小")], [n(2, 0, "空")]],
                },
            ]

        # M28: Section D third measure (ascending 0 - 2 - 4 on 1st string)
        elif m == 28:
            chords = [{"beat": 0, "name": "Gadd9/B"}, {"beat": 2, "name": "Asus4"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((6, 5, "无", True), (2, 2, "食", True)),
                    "events": [[n(2, 2, "食"), n(3, 0, "空"), n(6, 5, "无")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((6, 5, "无", False), (2, 2, "食", False)),
                    "events": [[n(1, 0, "空")], [n(4, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((2, 4, "小", True)),
                    "events": [[n(2, 4, "小"), n(3, 0, "空"), n(4, 0, "空"), n(5, 0, "空")], [n(1, 0, "空")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((1, 2, "食", True), (1, 4, "小", True)),
                    "events": [[n(1, 2, "食")], [n(1, 4, "小")]],
                },
            ]

        # M29: Section D fourth measure ((4) tied on 1st string)
        elif m == 29:
            chords = [{"beat": 0, "name": "Bm7"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((5, 2, "食", True), (1, 4, "小", True)),
                    "events": [[n(1, 4, "小", tie=True), n(5, 2, "食")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((2, 2, "中", True)),
                    "events": [[n(3, 0, "空")], [n(2, 2, "中")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((4, 2, "食", True)),
                    "events": [[n(5, 0, "空")], [n(4, 2, "食")]],
                },
                {
                    "beat": 4,
                    "fretboard": [],
                    "events": [[n(2, 0, "空"), n(6, 0, "空")], [n(5, 0, "空")]],
                },
            ]

        # M30: Section D fifth measure
        elif m == 30:
            chords = [{"beat": 0, "name": "Gadd9/B"}, {"beat": 2, "name": "Asus4"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((6, 5, "无", True), (2, 2, "食", True)),
                    "events": [[n(2, 2, "食"), n(3, 0, "空"), n(6, 5, "无")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((2, 2, "食", True)),
                    "events": [[n(3, 0, "空")], [n(2, 2, "食")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((2, 4, "小", True), (4, 2, "食", True)),
                    "events": [[n(2, 4, "小"), n(5, 0, "空")], [n(4, 2, "食")]],
                },
                {
                    "beat": 4,
                    "fretboard": [],
                    "events": [[n(3, 0, "空")], [n(2, 0, "空")]],
                },
            ]

        # M31: Section D sixth measure (6th=6, 5th=7, 4th=6, 3rd=5, 2nd=5)
        elif m == 31:
            chords = [{"beat": 0, "name": "Bm7"}, {"beat": 2, "name": "G♯m7♭5"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((5, 2, "食", True), (1, 2, "中", True)),
                    "events": [[n(1, 0, "空"), n(3, 0, "空"), n(5, 2, "食")], [n(1, 2, "中")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((1, 4, "小", True)),
                    "events": [[n(1, 4, "小"), n(5, 0, "空")], [n(1, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((6, 6, "大", True), (5, 7, "无", True), (2, 5, "食", True)),
                    "events": [[n(2, 5, "食"), n(6, 6, "大")], [n(5, 7, "无")]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((4, 6, "中", True), (3, 5, "食", True)),
                    "events": [[n(4, 6, "中")], [n(3, 5, "食")]],
                },
            ]

        # M32: Section D seventh measure
        elif m == 32:
            chords = [{"beat": 0, "name": "Gmaj7"}, {"beat": 2, "name": "F♯m7"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((6, 5, "大", True), (3, 5, "中", True)),
                    "events": [[n(1, 0, "空"), n(3, 5, "中"), n(6, 5, "大")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((2, 4, "食", True), (3, 5, "中", True)),
                    "events": [[n(2, 4, "食")], [n(3, 5, "中")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((6, 4, "无", True), (4, 2, "食", True)),
                    "events": [[n(1, 0, "空"), n(6, 4, "无")], [n(4, 2, "食")]],
                },
                {
                    "beat": 4,
                    "fretboard": [],
                    "events": [[n(3, 0, "空")], [n(2, 0, "空")]],
                },
            ]

        # M42: End of C2 with 16th-note hammer-on run (5th 0h2 -> 4th 0h2 -> 3rd 0 -> 2nd 0)
        elif m == 42:
            chords = [{"beat": 0, "name": "D (Fill)"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": [],
                    "events": [[n(1, 0, "空"), n(6, 0, "空")], [n(5, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((4, 2, "中", True)),
                    "events": [[n(4, 2, "中")], [n(3, 0, "空")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((5, 2, "中", True)),
                    "events": [[n(6, 0, "空")], [n(5, 0, "空", tech="h", to=2)]],
                },
                {
                    "beat": 4,
                    "fretboard": fb((4, 2, "中", True)),
                    "events": [[n(4, 0, "空", tech="h", to=2)], [n(3, 0, "空")], [n(2, 0, "空")]],
                },
            ]

        # M54: Penultimate arpeggio
        elif m == 54:
            chords = [{"beat": 0, "name": "Em7 (rit.)"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((5, 2, "食", True)),
                    "events": [[n(5, 2, "食")], [n(4, 0, "空")]],
                },
                {
                    "beat": 2,
                    "fretboard": fb((2, 2, "中", True)),
                    "events": [[n(3, 0, "空")], [n(2, 2, "中")]],
                },
                {
                    "beat": 3,
                    "fretboard": fb((2, 2, "中", True)),
                    "events": [[n(1, 0, "空")], [n(2, 2, "中")]],
                },
                {
                    "beat": 4,
                    "fretboard": [],
                    "events": [[n(3, 0, "空")], [n(4, 0, "空")]],
                },
            ]

        # M55: Final chord (1st=4, 2nd=2, 3rd=0, 4th=0, 5th=2)
        elif m == 55:
            chords = [{"beat": 0, "name": "Bm7add11 (Fine)"}]
            beats = [
                {
                    "beat": 1,
                    "fretboard": fb((5, 2, "食", True), (2, 2, "中", True), (1, 4, "小", True)),
                    "events": [[n(1, 4, "小"), n(2, 2, "中"), n(3, 0, "空"), n(4, 0, "空"), n(5, 2, "食")]],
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


def build_miracle_song_config() -> dict:
    # D A D F# A D open string MIDI notes (without capo):
    # 6th=D2(38), 5th=A2(45), 4th=D3(50), 3rd=F#3(54), 2nd=A3(57), 1st=D4(62)
    return {
        "id": "kiseki-no-yama",
        "meta": {
            "title": "奇迹の山（奇迹的山）",
            "subtitle": "岸部真明 · 元子弹吉他教学 (BV1Xb41137rM) · 特殊调弦 D A D F♯ A D",
            "videoUrl": "https://www.bilibili.com/video/BV1Xb41137rM/",
            "scoreUrl": "https://www.bilibili.com/read/cv2603488",
            "difficultyStars": 2,
            "difficultyLabel": "★★",
            "scorePages": [
                "assets/miracle_mountain/score_page_01.jpg",
                "assets/miracle_mountain/score_page_02.jpg",
                "assets/miracle_mountain/score_page_03.jpg",
            ],
            "roadmap": "视奏顺序：1→33 ➔ 2→32 ➔ 34→55 (结束)",
            "bpm": 68,
            "tuningName": "D A D F♯ A D",
            "playKey": "D",
            "halfStepDown": False,
            "capo": 2,
            "defaultHalfStepDown": False,
            "defaultCapo": 2,
            "maxCapoChoice": 9,
            "fretCount": 12,
            "inlayFrets": [3, 5, 7, 9, 12],
            "strings": [
                {"string": 1, "label": "1弦(D)", "standardMidi": 62},
                {"string": 2, "label": "2弦(A)", "standardMidi": 57},
                {"string": 3, "label": "3弦(F♯)", "standardMidi": 54},
                {"string": 4, "label": "4弦(D)", "standardMidi": 50},
                {"string": 5, "label": "5弦(A)", "standardMidi": 45},
                {"string": 6, "label": "6弦(D)", "standardMidi": 38},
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
        "measures": build_miracle_measures(),
    }


if __name__ == "__main__":
    cfg = build_miracle_song_config()
    out_path = CONFIG_DIR / "miracle.config.json"
    out_path.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {out_path} with {len(cfg['measures'])} measures.")
