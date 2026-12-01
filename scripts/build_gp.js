#!/usr/bin/env node
/**
 * Convert per-song configurations (`config/songs/*.json`)
 * into valid AlphaTex (`.atex`), native Guitar Pro 7 (`.gp`) files, and the frontend bundle (`config/catalog.js`)
 * using @coderline/alphatab.
 * - Supports native ties (`-.string`), 16th-note triplets (`{tu 3}`), half-beat rests (`r.8`),
 *   whole-note final chords (`.1`), repeat signs (`\ro`, `\rc 2`, `\ae 1`, `\ae 2`), and Guitar Pro chord diagrams.
 */
const fs = require("fs");
const path = require("path");
const alphaTab = require("../vendor/alphatab/alphaTab.js");

const ROOT = path.resolve(__dirname, "..");
const CONFIG_DIR = path.join(ROOT, "config");
const SONGS_DIR = path.join(CONFIG_DIR, "songs");
const SCORES_DIR = path.join(ROOT, "scores");
fs.mkdirSync(SCORES_DIR, { recursive: true });

const SONG_ORDER = [
  "haru-kuru",
  "shonen-no-yume",
  "all-laid-back-and-stuff",
  "nagareyuku-kumo",
  "kiseki-no-yama",
  "hana-flower",
  "asa-no-hikari",
  "oasis",
  "waltz-1310",
  "ameagari",
  "earth-angel",
  "first-shoes",
  "passion",
  "river-flows-in-you-2022",
];

const SONG_CHORD_HEADERS = {
  "shonen-no-yume": [
    '\\chord ("D" 0 0 0 0 0 0)',
    '\\chord ("Bm7" 0 4 0 2 4 4)',
    '\\chord ("Gmaj7" 0 0 2 0 0 5)',
    '\\chord ("F#m7" 0 0 1 2 1 0)',
    '\\chord ("Em7" 0 2 1 0 2 2)',
    '\\chord ("A7" 0 4 3 0 0 x)',
  ],
  "asa-no-hikari": [
    '\\chord ("Gadd9" 0 0 0 0 0 0)',
    '\\chord ("Gmaj7" 4 4 0 4 0 0)',
    '\\chord ("Cadd9/G" 0 4 0 0 0 0)',
    '\\chord ("Am7/G" 0 0 0 2 0 0)',
    '\\chord ("Dsus4" 0 2 0 0 0 0)',
    '\\chord ("Cadd9" 0 2 2 0 0 0)',
  ],
  "oasis": [
    '\\chord ("Amaj7" 0 4 0 5 7 0)',
    '\\chord ("Emaj7" 9 9 11 12 12 0)',
    '\\chord ("F#m7" 0 0 0 4 5 5)',
    '\\chord ("B7sus4" 0 0 0 5 5 5)',
    '\\chord ("C#m7" 0 0 0 6 6 5)',
    '\\chord ("Dmaj7" 0 4 0 4 5 0)',
  ],
  "haru-kuru": [
    '\\chord ("D" 0 0 0 0 0 0)',
    '\\chord ("A/C#" 0 0 1 2 2 x)',
    '\\chord ("F#m/C#" 0 4 3 0 4 4)',
    '\\chord ("G" 0 5 3 0 0 5)',
    '\\chord ("Em7" 0 2 1 0 2 2)',
    '\\chord ("A7" 0 4 3 0 0 x)',
  ],
  "all-laid-back-and-stuff": [
    '\\chord ("Gm(add9)" 4 5 0 0 0 0)',
    '\\chord ("Eb" 4 5 0 0 0 4)',
    '\\chord ("Csus2" 5 5 5 5 5 0)',
    '\\chord ("D7" 0 0 0 0 4 2)',
  ],
  "river-flows-in-you-2022": [
    '\\chord ("F#m7" 0 4 2 2 4 x)',
    '\\chord ("Dmaj7" 0 0 1 2 0 x)',
    '\\chord ("Asus2" 0 0 2 2 0 x)',
    '\\chord ("E" 0 0 1 2 2 0)',
    '\\chord ("B7" 2 4 2 4 2 x)',
    '\\chord ("C#m7" 4 5 6 6 4 x)',
  ],
  "nagareyuku-kumo": [
    '\\chord ("G" 0 0 2 0 0 x)',
    '\\chord ("Asus4/F#" 0 0 4 2 2 x)',
    '\\chord ("Em7/B" 0 0 0 4 4 4)',
    '\\chord ("Csus2" 0 4 0 0 0 x)',
    '\\chord ("Gmaj7" 2 0 2 0 0 x)',
    '\\chord ("D7sus4" 0 2 3 0 2 x)',
  ],
  "kiseki-no-yama": [
    '\\chord ("Gadd9/B" 0 2 0 0 0 5)',
    '\\chord ("F#m7" 0 2 4 3 2 4)',
    '\\chord ("Em7" 0 2 0 0 0 2)',
    '\\chord ("Bm7" 4 2 1 0 2 x)',
    '\\chord ("Gmaj7" 4 2 0 4 0 5)',
    '\\chord ("A7sus4" 0 2 3 2 0 x)',
  ],
  "hana-flower": [
    '\\chord ("D" 0 0 0 0 0 0)',
    '\\chord ("F#m/C#" 0 0 0 2 0 4)',
    '\\chord ("Bm7" 0 4 0 0 2 x)',
    '\\chord ("G" 0 2 0 0 0 5)',
    '\\chord ("Em7" 0 0 1 2 0 2)',
    '\\chord ("Gmaj7" 4 5 0 0 0 5)',
  ],
};

const SONG_METADATA = {
  "shonen-no-yume": {
    title: "少年的梦 (A Boy's Dream)",
    subtitle: "Masaaki Kishibe (岸部真明) · 难度 ★",
    artist: "Album: 12 Stories · Tuning: D A D F# A D (Capo=4)",
    words: "Masaaki Kishibe",
    music: "Masaaki Kishibe",
    tempoMood: "Dreamy & Gentle",
    ks: "D",
    tuning: "D4 A3 Gb3 D3 A2 D2",
    capo: 4,
    sections: {
      1: ["A", "Intro"],
      10: ["B", "Theme B"],
      14: ["C", "Theme C"],
      21: ["D", "Theme D"],
      31: ["E", "Theme A2"],
      39: ["F", "Theme B2"],
      43: ["G", "Theme C2"],
      50: ["H", "Theme D2"],
      60: ["I", "Ending"],
    },
    repeats: {},
  },
  "asa-no-hikari": {
    title: "朝の光を感じて (Feel the Morning Light)",
    subtitle: "Masaaki Kishibe (岸部真明) · 难度 ★★",
    artist: "Album: 12 Stories · Tuning: C G D G A D (Capo=3)",
    words: "Masaaki Kishibe",
    music: "Masaaki Kishibe",
    tempoMood: "Morning Light",
    ks: "C",
    tuning: "D4 A3 G3 D3 G2 C2",
    capo: 3,
    sections: {
      1: ["Intro", "Intro"],
      7: ["A", "Theme A"],
      16: ["B", "Theme B"],
      24: ["C", "Harmonics"],
      32: ["D", "Theme D"],
      40: ["E", "Theme A2"],
      48: ["F", "Coda"],
      49: ["G", "Theme D2"],
      59: ["H", "Ending"],
    },
    repeats: {},
  },
  "oasis": {
    title: "Oasis (绿洲)",
    subtitle: "Kotaro Oshio (押尾光太郎) · 难度 ★★",
    artist: "Album: Starting Point · Tuning: A E E F# B E",
    words: "Kotaro Oshio",
    music: "Kotaro Oshio",
    tempoMood: "Desert Wind",
    ks: "A",
    tuning: "E4 B3 Gb3 E3 E3 A2",
    capo: 0,
    sections: {
      1: ["Intro", "Intro"],
      5: ["A", "Theme A"],
      13: ["B", "Theme A2"],
      21: ["C", "Theme B"],
      30: ["D", "Theme A3"],
      38: ["E", "Theme B2"],
      47: ["F", "Outro"],
    },
    repeats: {},
  },
  "first-shoes": {
    title: "First Shoes",
    subtitle: "Shun Komatsubara (小松原俊) · 难度 ★★ · Swing",
    artist: "Tuning: D A D F# B D (Capo=2)",
    words: "Shun Komatsubara",
    music: "Shun Komatsubara",
    tempoMood: "Swing (practice tempo)",
    ks: "D",
    tuning: "D4 B3 Gb3 D3 A2 D2",
    capo: 2,
    sections: {
      1: ["Intro", "Intro"],
      5: ["A", "Theme A"],
      13: ["A2", "Theme A2"],
      21: ["B", "Theme B"],
      29: ["Inter", "Interlude"],
      33: ["A3", "Theme A3"],
      41: ["C", "Theme C"],
      49: ["A4", "Theme A4"],
      57: ["A5", "Theme A5"],
      65: ["C2", "Ending"],
    },
    repeats: {},
  },
  "waltz-1310": {
    title: "WALTZ1310",
    subtitle: "Kotaro Oshio (押尾光太郎) · 难度 ★★ · 3/4",
    artist: "Standard Tuning (Capo=0)",
    words: "Kotaro Oshio",
    music: "Kotaro Oshio",
    tempoMood: "Waltz",
    ks: "G",
    tuning: "E4 B3 G3 D3 A2 E2",
    capo: 0,
    sections: {
      1: ["Intro", "Intro"],
      10: ["A", "Theme A"],
      31: ["B", "Theme B"],
      47: ["B2", "Theme B2"],
      63: ["Inter", "Interlude"],
      79: ["A2", "Theme A2"],
      95: ["B3", "Theme B3"],
      111: ["B4", "Theme B4"],
      127: ["Ending", "Ending"],
    },
    repeats: {},
  },
  "ameagari": {
    title: "雨上がり (AFTER THE RAIN)",
    subtitle: "Kotaro Oshio (押尾光太郎) · 难度 ★★",
    artist: "Tuning: Eb Ab Db Gb Bb Eb (Capo=0)",
    words: "Kotaro Oshio",
    music: "Kotaro Oshio",
    tempoMood: "After the Rain",
    ks: "Eb",
    tuning: "D#4 A#3 Gb3 Db3 Ab2 Eb2",
    capo: 0,
    sections: {
      1: ["Intro", "Intro"],
      3: ["A", "Theme A"],
      11: ["B", "Theme B"],
      19: ["C", "Theme C"],
      27: ["D", "Theme D"],
      35: ["E", "Theme E"],
      48: ["Inter", "Interlude"],
      54: ["G", "Theme G"],
      62: ["Coda", "Coda"],
      68: ["Ending", "Ending"],
    },
    repeats: {},
  },
  "earth-angel": {
    title: "Earth Angel",
    subtitle: "Kotaro Oshio (押尾光太郎) · 难度 ★★",
    artist: "Tuning: A E E F# B E (Capo=0)",
    words: "Kotaro Oshio",
    music: "Kotaro Oshio",
    tempoMood: "Gentle & Spacious",
    ks: "A",
    tuning: "E4 B3 Gb3 E3 E3 A2",
    capo: 0,
    sections: {
      1: ["Intro", "Intro"],
      5: ["A", "Theme A"],
      13: ["B", "Theme B"],
      21: ["C", "Theme C"],
      29: ["C2", "Theme C2"],
      37: ["Inter", "Harmonics Interlude"],
      45: ["Coda", "Coda"],
      46: ["C3", "Theme C3"],
      54: ["C4", "Theme C4"],
      62: ["Ending", "Ending"],
    },
    repeats: {},
  },
  "haru-kuru": {
    title: "春、来る (春来了)",
    subtitle: "Masaaki Kishibe (岸部真明) · 难度 ★",
    artist: "Album: 12 Stories · Tuning: D A D F# A D (Capo=7)",
    words: "Masaaki Kishibe",
    music: "Masaaki Kishibe",
    tempoMood: "Warm & Bright",
    ks: "D",
    tuning: "D4 A3 Gb3 D3 A2 D2",
    capo: 7,
    sections: {
      1: ["A", "Theme A"],
      10: ["B", "Theme B"],
      20: ["C", "Inter"],
      24: ["D", "Ending 2"],
      28: ["E", "Inter 2"],
      32: ["F", "Ending"],
    },
    repeats: {
      2: "\\ro",
      16: "\\ae 1",
      23: "\\rc 2",
      24: "\\ae 2",
    },
  },
  "all-laid-back-and-stuff": {
    title: "All Laid Back and Stuff",
    subtitle: "Andy McKee · 难度 ★",
    artist: "Album: Art of Motion · Tuning: C G D G A D",
    words: "Andy McKee",
    music: "Andy McKee",
    tempoMood: "Groovy Fingerstyle",
    ks: "C",
    tuning: "D4 A3 G3 D3 G2 C2",
    capo: 0,
    sections: {
      1: ["A", "Section A"],
      9: ["B", "Section A2"],
      17: ["C", "Section B"],
      27: ["D", "Coda"],
    },
    repeats: {},
  },
  "hana-flower": {
    title: "花 (FLOWER)",
    subtitle: "Masaaki Kishibe (岸部真明) · 难度 ★★",
    artist: "Album: Growing Up · Tuning: D A D F# A D (Capo=2)",
    words: "Masaaki Kishibe",
    music: "Masaaki Kishibe",
    tempoMood: "Tender Ballad",
    ks: "D",
    tuning: "D4 A3 Gb3 D3 A2 D2",
    capo: 2,
    sections: {
      1: ["A", "Intro"],
      2: ["B", "Section A"],
      10: ["C", "Section A2"],
      18: ["D", "Section B"],
      26: ["E", "Section A3"],
      30: ["F", "Section C"],
      40: ["G", "Coda"],
      41: ["H", "Ending"],
    },
    repeats: {},
  },
  "river-flows-in-you-2022": {
    title: "RIVER FLOWS IN YOU",
    subtitle: "Sungha Jung",
    artist: "Arrangement: Sungha Jung (2022 Fingerstyle)",
    words: "Yiruma",
    music: "Yiruma",
    tempoMood: "Slow Ballad",
    ks: "A",
    tuning: "E4 B3 G3 D3 A2 E2",
    capo: 5,
    sections: {
      1: ["A", "Intro"],
      6: ["B", "Verse"],
      14: ["C", "Chorus"],
      22: ["D", "Interlude"],
      31: ["E", "Chorus II"],
      39: ["F", "Bridge"],
      46: ["G", "Final Chorus"],
      54: ["H", "Outro"],
    },
    repeats: {},
  },
  "nagareyuku-kumo": {
    title: "流れ行く云 (FLOWING CLOUDS)",
    subtitle: "Masaaki Kishibe (岸部真明)",
    artist: "Album: 12 Stories · Tuning: C G D G A D",
    words: "Masaaki Kishibe",
    music: "Masaaki Kishibe",
    tempoMood: "Gentle Ballad",
    ks: "G",
    tuning: "D4 A3 G3 D3 G2 C2",
    capo: 9,
    sections: {
      1: ["A", "Intro"],
      2: ["B", "Theme A"],
      10: ["C", "Theme B"],
      15: ["D", "Section C"],
      18: ["E", "Section D"],
      26: ["F", "Theme A2"],
      34: ["G", "Theme B2"],
      39: ["H", "Coda"],
      40: ["I", "Section D2"],
      47: ["J", "Ending"],
    },
    repeats: {
      15: "\\ro",
      38: "\\rc 2",
    },
  },
  "kiseki-no-yama": {
    title: "奇迹の山 (MIRACLE MOUNTAIN)",
    subtitle: "Masaaki Kishibe (岸部真明)",
    artist: "Album: 12 Stories · Tuning: D A D F# A D",
    words: "Masaaki Kishibe",
    music: "Masaaki Kishibe",
    tempoMood: "Warm & Flowing",
    ks: "D",
    tuning: "D4 A3 Gb3 D3 A2 D2",
    capo: 2,
    sections: {
      1: ["A", "Intro"],
      2: ["B", "Section A"],
      10: ["C", "Section B"],
      18: ["D", "Section C"],
      26: ["E", "Section D"],
      35: ["F", "Section C2"],
      43: ["G", "Section C3"],
      51: ["H", "Outro"],
    },
    repeats: {
      2: "\\ro",
      33: "\\ae 1 \\rc 2",
      34: "\\ae 2",
    },
  },
};

/**
 * Expand a single beat into rhythmic events (notes + duration: 4, 8, or 16, plus optional tuplet)
 */
function expandBeatToAlphaEvents(beat, isFirstEventOfMeasure) {
  const rawEvents = beat.events || [];
  if (rawEvents.length === 0) {
    return [{ type: "rest", dur: 4 }];
  }

  // Special case: 2 sub-events where the first has a 3-note slur (`to` + `to2`, i.e. 16th-note triplet `0h2p0` in 1st eighth + normal 2nd eighth)
  if (
    rawEvents.length === 2 &&
    rawEvents[0].length === 1 &&
    rawEvents[0][0].to !== undefined &&
    rawEvents[0][0].to !== null &&
    rawEvents[0][0].to2 !== undefined &&
    rawEvents[0][0].to2 !== null
  ) {
    const n0 = rawEvents[0][0];
    const secondHalfNotes = rawEvents[1].map((n) => ({
      string: n.string,
      fret: n.fret,
      ghost: Boolean(n.ghost),
      tie: Boolean(n.tie),
      letRing: false,
      harmonic: n.harmonic || "",
      slurStart: n.to !== undefined && n.to !== null || n.tech === "h" || n.tech === "p",
      tech: n.tech || "",
    }));
    return [
      {
        dur: 16,
        tuplet: 3,
        notes: [{ string: n0.string, fret: n0.fret, ghost: false, tie: false, letRing: false, slurStart: true, tech: "h" }],
      },
      {
        dur: 16,
        tuplet: 3,
        notes: [{ string: n0.string, fret: n0.to, ghost: false, tie: false, letRing: false, slurStart: true, tech: "p" }],
      },
      {
        dur: 16,
        tuplet: 3,
        notes: [{ string: n0.string, fret: n0.to2, ghost: false, tie: false, letRing: false, slurStart: false, tech: "" }],
      },
      {
        dur: 8,
        notes: secondHalfNotes,
      },
    ];
  }

  // Build sub-columns including hammer-on/pull-off/slide target notes
  const cols = [];
  rawEvents.forEach((chord, idx) => {
    if (!chord || chord.length === 0) {
      cols.push({ type: "rest" });
      return;
    }

    cols.push({
      notes: chord.map((n) => ({
        string: n.string,
        fret: n.fret,
        ghost: Boolean(n.ghost),
        tie: Boolean(n.tie),
        letRing: idx === 0 && isFirstEventOfMeasure && !n.tie,
        harmonic: n.harmonic || "",
        slurStart: (n.to !== undefined && n.to !== null) || n.tech === "h" || n.tech === "p" || n.tech === "s",
        tech: n.tech || "",
      })),
    });

    const toNotes = chord
      .filter((n) => n.to !== undefined && n.to !== null)
      .map((n) => ({
        string: n.string,
        fret: n.to,
        ghost: false,
        tie: false,
        letRing: false,
        slurStart: n.to2 !== undefined && n.to2 !== null,
        tech: n.to2 !== undefined && n.to2 !== null ? "p" : "",
      }));

    if (toNotes.length > 0) {
      cols.push({
        isSlurChild: true,
        notes: toNotes,
      });
    }

    const to2Notes = chord
      .filter((n) => n.to2 !== undefined && n.to2 !== null)
      .map((n) => ({
        string: n.string,
        fret: n.to2,
        ghost: false,
        tie: false,
        letRing: false,
        slurStart: false,
        tech: "",
      }));

    if (to2Notes.length > 0) {
      cols.push({
        isSlurChild: true,
        notes: to2Notes,
      });
    }
  });

  if (cols.length === 1) {
    cols[0].dur = 4;
  } else if (cols.length === 2) {
    cols[0].dur = 8;
    cols[1].dur = 8;
  } else if (cols.length === 3) {
    if (cols[1].isSlurChild) {
      cols[0].dur = 16;
      cols[1].dur = 16;
      cols[2].dur = 8;
    } else {
      cols[0].dur = 8;
      cols[1].dur = 16;
      cols[2].dur = 16;
    }
  } else {
    cols.splice(4);
    cols.forEach((c) => {
      c.dur = 16;
    });
  }

  return cols;
}

function formatAlphaColumn(col) {
  if (col.type === "rest") {
    return `r.${col.dur}`;
  }
  const notes = col.notes || [];
  if (notes.length === 0) {
    return `r.${col.dur}`;
  }

  const formattedNotes = notes.map((n) => {
    // Native AlphaTex tie syntax: `-.string`
    if (n.tie) {
      return `-.${n.string}`;
    }
    const props = [];
    if (n.ghost) props.push("g");
    if (n.harmonic) props.push(n.harmonic);
    if (n.letRing) props.push("lr");
    if (n.slurStart) {
      if (n.tech === "s") {
        props.push("sl");
      } else {
        props.push("h");
      }
    }
    const propStr = props.length > 0 ? `{${props.join(" ")}}` : "";
    return `${n.fret}.${n.string}${propStr}`;
  });

  const beatProps = [];
  if (col.tuplet) {
    beatProps.push(`tu ${col.tuplet}`);
  }
  const beatPropStr = beatProps.length > 0 ? `{${beatProps.join(" ")}}` : "";

  if (formattedNotes.length === 1) {
    return `${formattedNotes[0]}.${col.dur}${beatPropStr}`;
  }
  return `(${formattedNotes.join(" ")}).${col.dur}${beatPropStr}`;
}

function formatLongNote(n) {
  if (n.tie) return `-.${n.string}`;
  const props = ["lr"];
  if (n.harmonic) props.unshift(n.harmonic);
  return `${n.fret}.${n.string}{${props.join(" ")}}`;
}

function buildAlphaTexForSong(songConfig) {
  const songId = songConfig.id;
  const meta = SONG_METADATA[songId];
  if (!meta) {
    throw new Error(`Missing SONG_METADATA for ${songId}; refusing to export incorrect fallback metadata.`);
  }
  const chordHeaders = SONG_CHORD_HEADERS[songId] || [];
  const bpm = songConfig.meta.bpm || 60;
  const timeSignature = songConfig.meta.timeSignature || "4/4";
  const [beatsPerMeasure, beatUnit] = timeSignature.split("/").map(Number);
  if (!Number.isInteger(beatsPerMeasure) || !Number.isInteger(beatUnit) || beatsPerMeasure < 1) {
    throw new Error(`Invalid timeSignature for ${songId}: ${timeSignature}`);
  }

  const lines = [
    `\\title "${meta.title}"`,
    `\\subtitle "${meta.subtitle}"`,
    `\\artist "${meta.artist}"`,
    `\\words "${meta.words}"`,
    `\\music "${meta.music}"`,
    `\\tempo (${bpm} "${meta.tempoMood}")`,
    `\\instrument "acousticguitarsteel"`,
    `\\capo ${meta.capo}`,
    `\\tuning (${meta.tuning})`,
    ...chordHeaders,
    `\\ks "${meta.ks}"`,
    `\\ts (${beatsPerMeasure} ${beatUnit})`,
    "",
  ];

  songConfig.measures.forEach((m, mIdx) => {
    const sec = meta.sections[m.id];
    const rep = (meta.repeats || {})[m.id];
    const barPrefix = [];
    if (rep) {
      barPrefix.push(rep);
    }
    if (sec) {
      barPrefix.push(`\\section ("${sec[0]}" "${sec[1]}")`);
    }

    const beats = m.beats || [];
    const tokens = [];

    // A single chord followed by empty slots is a full-bar sustain when the
    // source transcription explicitly uses that convention (and for every ending).
    const onlyFirstBeatSustains =
      beats.length >= beatsPerMeasure &&
      (beats[0]?.events || []).length === 1 &&
      beats.slice(1, beatsPerMeasure).every((b) => (b.events || []).length === 0);
    const isWholeNoteMeasure =
      onlyFirstBeatSustains &&
      (mIdx === songConfig.measures.length - 1 || songId === "waltz-1310");

    if (isWholeNoteMeasure) {
      const notes = beats[0].events[0].map(formatLongNote);
      tokens.push(notes.length === 1 ? `${notes[0]}.1` : `(${notes.join(" ")}).1`);
    } else if (beats.length === 2) {
      beats.forEach((b) => {
        const raw = b.events || [];
        if (raw.length === 0 || raw[0].length === 0) {
          tokens.push("r.2");
        } else {
          const notes = raw[0].map(formatLongNote);
          tokens.push(notes.length === 1 ? `${notes[0]}.2` : `(${notes.join(" ")}).2`);
        }
      });
    } else {
      beats.slice(0, beatsPerMeasure).forEach((b, bIdx) => {
        const cols = expandBeatToAlphaEvents(b, bIdx === 0 || bIdx === 2);
        cols.forEach((col) => {
          tokens.push(formatAlphaColumn(col));
        });
      });
    }

    const barLine = [...barPrefix, tokens.join(" "), "|"].join(" ");
    lines.push(barLine);
  });

  return lines.join("\n") + "\n";
}

function compileAll() {
  const files = fs
    .readdirSync(SONGS_DIR)
    .filter((f) => f.endsWith(".json"))
    .sort((a, b) => {
      const idA = a.replace(/\.json$/, "");
      const idB = b.replace(/\.json$/, "");
      const idxA = SONG_ORDER.indexOf(idA);
      const idxB = SONG_ORDER.indexOf(idB);
      return (idxA === -1 ? 999 : idxA) - (idxB === -1 ? 999 : idxB);
    });

  const songs = files.map((file) =>
    JSON.parse(fs.readFileSync(path.join(SONGS_DIR, file), "utf-8"))
  );
  const catalog = {
    defaultSongId: songs[0]?.id || "river-flows-in-you-2022",
    songs,
  };

  const settings = new alphaTab.Settings();
  const exporter = new alphaTab.exporter.Gp7Exporter();
  const texMap = {};

  for (const song of catalog.songs) {
    const tex = buildAlphaTexForSong(song);
    const importer = new alphaTab.importer.AlphaTexImporter();
    importer.initFromString(tex, settings);
    const score = importer.readScore();

    const texFile = path.join(SCORES_DIR, `${song.id}.atex`);
    const gpFile = path.join(SCORES_DIR, `${song.id}.gp`);
    fs.writeFileSync(texFile, tex, "utf-8");

    const gpBytes = exporter.export(score, settings);
    fs.writeFileSync(gpFile, Buffer.from(gpBytes));

    texMap[song.id] = tex;
    console.log(
      `[OK] Compiled ${song.id}: ${score.masterBars.length} measures -> ${path.relative(ROOT, gpFile)} (${gpBytes.length} bytes)`
    );
  }

  const repertoirePath = path.join(CONFIG_DIR, "yuanzi-repertoire.json");
  const repertoire = fs.existsSync(repertoirePath)
    ? JSON.parse(fs.readFileSync(repertoirePath, "utf-8"))
    : [];

  const catalogJsPath = path.join(CONFIG_DIR, "catalog.js");
  const baseJs =
    "window.SONGS_CATALOG = " +
    JSON.stringify(catalog, null, 2) +
    ";\nwindow.SCORE_CONFIG = window.SONGS_CATALOG.songs[0];\n" +
    "window.ALPHATEX_SCORES = " +
    JSON.stringify(texMap, null, 2) +
    ";\nwindow.YUANZI_REPERTOIRE = " +
    JSON.stringify(repertoire, null, 2) +
    ";\n";
  fs.writeFileSync(catalogJsPath, baseJs, "utf-8");
  console.log(`[OK] Updated config/catalog.js with ${songs.length} interactive songs + ${repertoire.length} repertoire items`);
}

compileAll();
