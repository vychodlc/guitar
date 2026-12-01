/**
 * Native Guitar Pro / AlphaTab Viewer (`@coderline/alphatab` 1.9.0)
 * - 100% Native AlphaTab Rendering & Native AlphaSynth Player (`api.playPause()`):
 *   Uses AlphaTab's built-in cursor (`ToNextBeatAnimatingCursorHandler`), element highlighting (`.at-highlight`),
 *   auto-scrolling, and SoundFont synthesizer (`sonivox.sf2`), with zero custom cursor DOM hacks.
 * - Top 6-string fretboard diagram (`指型`) passively listens to AlphaTab's `playedBeatChanged` and `beatMouseDown`
 *   events to display the active beat's left-hand fingerings (`大/食/中/无/小`).
 */
(function () {
  const CATALOG = window.SONGS_CATALOG || {
    defaultSongId: "river-flows-in-you-2022",
    songs: window.SCORE_CONFIG ? [window.SCORE_CONFIG] : [],
  };
  const SONGS = CATALOG.songs || [];
  const ALPHATEX_MAP = window.ALPHATEX_SCORES || {};

  const params = new URLSearchParams(window.location.search);
  const initialSongId = params.get("song") || CATALOG.defaultSongId;
  let CONFIG =
    SONGS.find((s) => (s.id || s.meta?.id) === initialSongId) ||
    SONGS[0] ||
    window.SCORE_CONFIG;

  if (!CONFIG) {
    console.error("Missing window.SONGS_CATALOG / window.SCORE_CONFIG");
    return;
  }
  window.SCORE_CONFIG = CONFIG;

  const KEY_NAMES = ["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "G♯", "A", "B♭", "B"];
  const KEY_TO_INDEX = {
    C: 0, "C#": 1, "C♯": 1, Db: 1, "D♭": 1,
    D: 2, "D#": 3, "D♯": 3, Eb: 3, "E♭": 3,
    E: 4, F: 5, "F#": 6, "F♯": 6, Gb: 6, "G♭": 6,
    G: 7, "G#": 8, "G♯": 8, Ab: 8, "A♭": 8,
    A: 9, "A#": 10, "A♯": 10, Bb: 10, "B♭": 10,
    B: 11,
  };

  const state = {
    songId: CONFIG.id || CONFIG.meta.id || "river-flows-in-you-2022",
    measureId: Number(params.get("m")) || CONFIG.meta.defaultMeasure || 2,
    beatIndex: Number(params.get("b")) || 0,
    subEventIndex: 0,
    bpm: CONFIG.meta.bpm || 60,
    playKey: CONFIG.meta.playKey || "E",
    halfStepDown: Boolean(CONFIG.meta.halfStepDown ?? false),
    capo: Number(CONFIG.meta.capo ?? 0),
    draftHalfStepDown: Boolean(CONFIG.meta.halfStepDown ?? false),
    draftCapo: Number(CONFIG.meta.capo ?? 0),
    showFretboard: params.get("fb") === "0" ? false : true,
    atApi: null,
  };

  function computeSemitoneOffset(halfStepDown, capo) {
    return (halfStepDown ? -1 : 0) + Number(capo || 0);
  }

  function computeConcertKeyName(playKey, halfStepDown, capo) {
    const baseIdx = KEY_TO_INDEX[playKey] ?? 7;
    const offset = computeSemitoneOffset(halfStepDown, capo);
    const idx = ((baseIdx + offset) % 12 + 12) % 12;
    return `${KEY_NAMES[idx]}调`;
  }

  function formatCapoSubText(halfStepDown, capo) {
    const tuningLabel = CONFIG.meta.tuningName || CONFIG.meta.tuningLabel || "";
    const isSpecialTuning = Boolean(tuningLabel && !tuningLabel.includes("标准") && !tuningLabel.includes("降半"));
    if (isSpecialTuning) {
      const prefix = halfStepDown ? `${tuningLabel}·降半` : tuningLabel;
      return capo > 0 ? `${prefix}·夹${capo}品` : `${prefix}·不夹`;
    }
    if (halfStepDown && capo === 0) return "降半调弦";
    if (halfStepDown && capo > 0) return `降半·夹${capo}品`;
    if (!halfStepDown && capo === 0) return "标准不夹";
    return `夹${capo}品`;
  }

  function getMeasure(id) {
    return CONFIG.measures.find((m) => m.id === id) || CONFIG.measures[0];
  }

  function buildCapoOptionButtons() {
    const row = document.getElementById("capo-options-row");
    const maxCapo = Math.max(9, Number(CONFIG.meta.defaultCapo || CONFIG.meta.capo || 6));
    let html = `<button type="button" id="opt-half-down" class="capo-opt-btn">降半</button>`;
    html += `<button type="button" data-capo="0" class="capo-opt-btn capo-fret-btn">不夹</button>`;
    for (let c = 1; c <= maxCapo; c++) {
      html += `<button type="button" data-capo="${c}" class="capo-opt-btn capo-fret-btn">${c}品</button>`;
    }
    row.innerHTML = html;

    document.getElementById("opt-half-down").addEventListener("click", () => {
      state.draftHalfStepDown = !state.draftHalfStepDown;
      renderCapoPopoverState();
    });

    row.querySelectorAll(".capo-fret-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.draftCapo = Number(btn.getAttribute("data-capo"));
        renderCapoPopoverState();
      });
    });
  }

  function updateKeyCapoBadge() {
    const keyText = computeConcertKeyName(state.playKey, state.halfStepDown, state.capo);
    const subText = formatCapoSubText(state.halfStepDown, state.capo);
    document.getElementById("key-badge-main").textContent = `${keyText} ›`;
    document.getElementById("capo-badge-sub").textContent = subText;
  }

  function renderCapoPopoverState() {
    const halfBtn = document.getElementById("opt-half-down");
    if (halfBtn) {
      halfBtn.classList.toggle("selected", state.draftHalfStepDown);
    }

    document.querySelectorAll(".capo-fret-btn").forEach((btn) => {
      const f = Number(btn.getAttribute("data-capo"));
      btn.classList.toggle("selected", f === state.draftCapo);
    });

    const draftKey = computeConcertKeyName(state.playKey, state.draftHalfStepDown, state.draftCapo);
    const shift = computeSemitoneOffset(state.draftHalfStepDown, state.draftCapo);
    const shiftStr = shift >= 0 ? `+${shift}` : `${shift}`;
    const sub = formatCapoSubText(state.draftHalfStepDown, state.draftCapo);
    document.getElementById("capo-preview-hint").textContent =
      `当前选择：${draftKey} · ${sub}（空弦偏移 ${shiftStr} 半音）`;
  }

  // Render the Top 6-String Fretboard Diagram from CONFIG
  function renderFretboard(customNotes = null) {
    const panel = document.getElementById("fretboard-panel");
    panel.classList.toggle("hidden", !state.showFretboard);
    if (!state.showFretboard) return;

    const container = document.getElementById("fretboard-svg-container");
    const m = getMeasure(state.measureId);
    const beat = (m && m.beats && m.beats[Math.min(state.beatIndex, m.beats.length - 1)]) || (m && m.beats && m.beats[0]) || { fretboard: [], events: [] };
    const currentEvent = (beat.events && beat.events[state.subEventIndex]) || [];

    const strings = CONFIG.meta.strings || [
      { string: 1, label: "1弦" },
      { string: 2, label: "2弦" },
      { string: 3, label: "3弦" },
      { string: 4, label: "4弦" },
      { string: 5, label: "5弦" },
      { string: 6, label: "6弦" },
    ];
    const fretCount = CONFIG.meta.fretCount || 8;
    const inlayFrets = CONFIG.meta.inlayFrets || [3, 5, 7];
    const capo = state.capo;
    const fingerColors = CONFIG.fingerColors || {};

    const W = 680;
    const H = 178;
    const padL = 74;
    const padR = 16;
    const topY = 24;
    const strGap = 22;
    const boardH = strGap * (strings.length - 1);
    const fretW = (W - padL - padR) / fretCount;

    let svg = `<svg viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block">`;

    // Dark walnut fretboard background
    svg += `<rect x="${padL}" y="${topY - 9}" width="${W - padL - padR}" height="${boardH + 18}" rx="4" fill="#3b2718" />`;

    // Nut / Capo bar
    if (capo > 0) {
      svg += `<rect x="${padL - 9}" y="${topY - 11}" width="9" height="${boardH + 22}" rx="3.5" fill="#d97706" />`;
      const capoTitle = state.halfStepDown ? `降半·Capo ${capo}` : `Capo ${capo}`;
      svg += `<text x="${padL - 4}" y="${topY - 13}" font-size="10.5" font-weight="800" fill="#b45309" text-anchor="middle">${capoTitle}</text>`;
    } else {
      svg += `<rect x="${padL - 6}" y="${topY - 9}" width="6" height="${boardH + 18}" rx="2" fill="#d6d3d1" />`;
      const nutTitle = state.halfStepDown ? "降半·不夹" : "不夹";
      svg += `<text x="${padL - 3}" y="${topY - 13}" font-size="10.5" font-weight="800" fill="#78716c" text-anchor="middle">${nutTitle}</text>`;
    }

    // Fret wires & fret labels (1品 .. N品)
    for (let f = 1; f <= fretCount; f++) {
      const fx = padL + f * fretW;
      svg += `<line x1="${fx}" y1="${topY - 9}" x2="${fx}" y2="${topY + boardH + 9}" stroke="#a8a29e" stroke-width="2" />`;
      svg += `<text x="${fx - fretW / 2}" y="${topY + boardH + 24}" font-size="11.5" font-weight="700" fill="#57534e" text-anchor="middle">${f}品</text>`;
    }

    // Fretboard inlay dots
    inlayFrets.forEach((f) => {
      if (f <= fretCount) {
        const cx = padL + (f - 0.5) * fretW;
        const cy = topY + boardH / 2;
        svg += `<circle cx="${cx}" cy="${cy}" r="5" fill="#78716c" opacity="0.45" />`;
      }
    });

    // Horizontal strings (1弦 .. 6弦)
    strings.forEach((sCfg, idx) => {
      const sy = topY + idx * strGap;
      const sw = 1.15 + idx * 0.34;
      svg += `<line x1="${padL - 9}" y1="${sy}" x2="${W - padR}" y2="${sy}" stroke="#e7e5e4" stroke-width="${sw}" />`;
      svg += `<text x="${padL - 15}" y="${sy + 4.5}" font-size="11.5" font-weight="800" fill="#334155" text-anchor="end">${sCfg.label}</text>`;
    });

    // Merge beat's fretboard positions with the active sub-event notes
    const dotMap = new Map();
    if (customNotes && customNotes.length > 0) {
      customNotes.forEach((cn) => {
        if (cn.fret >= 1) {
          dotMap.set(cn.string, {
            string: cn.string,
            fret: cn.fret,
            finger: cn.finger || "按",
            active: true,
            isSubActive: true,
          });
        }
      });
    } else {
      (beat.fretboard || []).forEach((d) => {
        if (d.fret >= 1 && d.finger && d.finger !== "空") {
          dotMap.set(d.string, { ...d, isSubActive: false });
        }
      });
      currentEvent.forEach((n) => {
        if (n.fret >= 1 && n.left && n.left !== "空") {
          dotMap.set(n.string, {
            string: n.string,
            fret: n.fret,
            finger: n.left,
            active: true,
            isSubActive: true,
          });
        }
      });
    }

    // Draw finger circles (大/食/中/无/小) on the fretboard
    dotMap.forEach((dot) => {
      const sIdx = strings.findIndex((s) => s.string === dot.string);
      if (sIdx < 0 || dot.fret < 1) return;
      const sy = topY + sIdx * strGap;
      const clampedFret = Math.min(fretCount, dot.fret);
      const cx = padL + (clampedFret - 0.5) * fretW;
      const color = fingerColors[dot.finger] || "#2563eb";
      const isLit = dot.isSubActive || dot.active;

      svg += `<g class="fb-dot" data-string="${dot.string}" data-fret="${dot.fret}">`;
      svg += `<circle cx="${cx}" cy="${sy}" r="${isLit ? 11 : 9.5}" fill="${color}" stroke="${isLit ? "#ffffff" : "#e2e8f0"}" stroke-width="${isLit ? 2.2 : 1.5}" opacity="${isLit ? 1 : 0.84}" />`;
      svg += `<text x="${cx}" y="${sy + 4}" font-size="11" font-weight="900" fill="#ffffff" text-anchor="middle">${dot.finger}</text>`;
      svg += `</g>`;
    });

    svg += `</svg>`;
    container.innerHTML = svg;
  }

  function syncFretboardFromAlphaTabBeat(beat) {
    if (!beat || !beat.voice || !beat.voice.bar) return;
    const barIndex = beat.voice.bar.index; // 0-based
    const mId = barIndex + 1;
    state.measureId = mId;

    const mCfg = getMeasure(mId);
    let rem = beat.index;
    let foundBeat = 0;
    let foundSub = 0;
    if (mCfg && mCfg.beats) {
      for (let b = 0; b < mCfg.beats.length; b++) {
        const evCount = Math.max(1, (mCfg.beats[b].events || []).length);
        if (rem < evCount) {
          foundBeat = b;
          foundSub = rem;
          break;
        }
        rem -= evCount;
        foundBeat = b;
      }
    }
    state.beatIndex = foundBeat;
    state.subEventIndex = foundSub;

    if (beat.notes && beat.notes.length > 0) {
      const stringCount = beat.voice.bar.staff.tuning.length || 6;
      const bCfg = mCfg && mCfg.beats && mCfg.beats[state.beatIndex];
      const cfgFingers = new Map();
      if (bCfg) {
        (bCfg.fretboard || []).forEach((d) => cfgFingers.set(d.string, d.finger));
        ((bCfg.events || [])[state.subEventIndex] || []).forEach((n) => cfgFingers.set(n.string, n.left));
      }

      const customNotes = beat.notes.map((n) => {
        const guitarStr = stringCount - n.string + 1;
        return {
          string: guitarStr,
          fret: n.fret,
          finger: cfgFingers.get(guitarStr) || (n.fret >= 1 ? "按" : "空"),
        };
      });
      renderFretboard(customNotes);
    } else {
      renderFretboard();
    }
  }

  function initAlphaTab() {
    const container = document.getElementById("alphatab-container");
    const sheetCard = document.getElementById("tab-sheet");

    const atSettings = {
      core: {
        scriptFile: new URL("vendor/alphatab/alphaTab.min.js", window.location.href).href,
        fontDirectory: new URL("vendor/alphatab/font/", window.location.href).href,
        useWorkers: false,
        enableLazyLoading: false,
      },
      display: {
        layoutMode: alphaTab.LayoutMode.Page,
        staveProfile: alphaTab.StaveProfile.Tab,
        scale: 1.0,
        barsPerRow: 2,
      },
      notation: {
        rhythmMode: alphaTab.TabRhythmMode.ShowWithBars,
        elements: {
          scoreTitle: true,
          scoreSubTitle: true,
          scoreArtist: true,
          scoreAlbum: true,
          scoreWords: true,
          scoreMusic: true,
          scoreWordsAndMusic: true,
          effectTempo: true,
          effectCapo: true,
          effectLetRing: true,
          chordDiagrams: true,
          guitarTuning: false,
          trackNames: false,
        },
      },
      player: {
        enablePlayer: true,
        enableCursor: true,
        enableAnimatedBeatCursor: true,
        enableElementHighlighting: true,
        enableUserInteraction: true,
        soundFont: "vendor/alphatab/soundfont/sonivox.sf2",
        scrollElement: sheetCard,
        scrollMode: alphaTab.ScrollMode.Continuous,
      },
    };

    const api = new alphaTab.AlphaTabApi(container, atSettings);
    state.atApi = api;

    // Load initial song AlphaTex
    const initialTex = ALPHATEX_MAP[state.songId];
    if (initialTex) {
      api.tex(initialTex);
    }

    // Native AlphaTab player state updates play/pause button text
    api.playerStateChanged.on((e) => {
      const btn = document.getElementById("btn-play");
      // e.state === 1 means Playing in AlphaTab
      btn.textContent = e.state === 1 ? "⏸ 暂停" : "▶ 播放";
    });

    // Native AlphaTab playedBeatChanged passively updates our top 6-string fretboard diagram
    api.playedBeatChanged.on((beat) => {
      syncFretboardFromAlphaTabBeat(beat);
    });

    // Clicking any beat on the sheet updates the top fretboard & plays that beat via AlphaTab
    api.beatMouseDown.on((beat) => {
      syncFretboardFromAlphaTabBeat(beat);
    });
  }

  function togglePlay() {
    if (!state.atApi) return;
    state.atApi.playPause();
  }

  function applyCapoTranspositionToAlphaTab() {
    if (!state.atApi || !state.atApi.score) return;
    const defaultShift = computeSemitoneOffset(
      Boolean(CONFIG.meta.defaultHalfStepDown ?? false),
      Number(CONFIG.meta.defaultCapo ?? 0)
    );
    const currentShift = computeSemitoneOffset(state.halfStepDown, state.capo);
    const deltaSemitones = currentShift - defaultShift;
    state.atApi.changeTrackTranspositionPitch(state.atApi.score.tracks, deltaSemitones);
  }

  function switchSong(songId) {
    const found = SONGS.find((s) => (s.id || s.meta?.id) === songId);
    if (!found) return;
    if (state.atApi) {
      state.atApi.stop();
    }
    CONFIG = found;
    window.SCORE_CONFIG = CONFIG;
    state.songId = CONFIG.id || CONFIG.meta.id;
    state.measureId = CONFIG.meta.defaultMeasure || 2;
    state.beatIndex = 0;
    state.subEventIndex = 0;
    state.bpm = CONFIG.meta.bpm || 60;
    state.playKey = CONFIG.meta.playKey || "E";
    state.halfStepDown = Boolean(CONFIG.meta.halfStepDown ?? false);
    state.capo = Number(CONFIG.meta.capo ?? 0);
    state.draftHalfStepDown = state.halfStepDown;
    state.draftCapo = state.capo;

    const songSelect = document.getElementById("song-select");
    if (songSelect && songSelect.value !== state.songId) {
      songSelect.value = state.songId;
    }
    const starBadge = document.getElementById("song-star-badge");
    if (starBadge) {
      starBadge.textContent = CONFIG.meta.difficultyLabel || "★★";
    }
    document.getElementById("song-subtitle").textContent = CONFIG.meta.subtitle || "";
    document.title = `${CONFIG.meta.title || state.songId} · Guitar Pro 吉他跟练`;
    const bpmSlider = document.getElementById("bpm-slider");
    const bpmVal = document.getElementById("bpm-val");
    bpmSlider.value = state.bpm;
    bpmVal.textContent = state.bpm;

    buildCapoOptionButtons();
    updateKeyCapoBadge();
    renderFretboard();

    if (state.atApi && ALPHATEX_MAP[state.songId]) {
      state.atApi.playbackSpeed = 1.0;
      state.atApi.tex(ALPHATEX_MAP[state.songId]);
    }
  }

  function init() {
    const songSelect = document.getElementById("song-select");
    songSelect.innerHTML = SONGS.map((s) => {
      const id = s.id || s.meta?.id;
      const title = s.meta?.title || id;
      const stars = s.meta?.difficultyLabel ? `${s.meta.difficultyLabel} · ` : "";
      return `<option value="${id}">${stars}${title}</option>`;
    }).join("");
    songSelect.value = state.songId;
    songSelect.addEventListener("change", (e) => {
      switchSong(e.target.value);
    });

    const starBadge = document.getElementById("song-star-badge");
    if (starBadge) {
      starBadge.textContent = CONFIG.meta?.difficultyLabel || "★★";
    }

    // Native .gp / .gp5 / .gpx file importer
    const gpInput = document.getElementById("gp-file-input");
    gpInput.addEventListener("change", (e) => {
      const file = e.target.files && e.target.files[0];
      if (!file || !state.atApi) return;
      const reader = new FileReader();
      reader.onload = (ev) => {
        const buf = new Uint8Array(ev.target.result);
        state.atApi.load(buf);
        document.getElementById("song-subtitle").textContent = `已加载 Guitar Pro 文件：${file.name}`;
      };
      reader.readAsArrayBuffer(file);
    });

    document.getElementById("song-subtitle").textContent = CONFIG.meta.subtitle || "";
    document.title = `${CONFIG.meta.title || state.songId} · Guitar Pro 吉他跟练`;
    document.getElementById("btn-play").addEventListener("click", togglePlay);

    const bpmSlider = document.getElementById("bpm-slider");
    const bpmVal = document.getElementById("bpm-val");
    bpmSlider.value = state.bpm;
    bpmVal.textContent = state.bpm;
    bpmSlider.addEventListener("input", (e) => {
      state.bpm = Number(e.target.value);
      bpmVal.textContent = state.bpm;
      if (state.atApi) {
        const baseBpm = CONFIG.meta.bpm || 60;
        state.atApi.playbackSpeed = state.bpm / baseBpm;
      }
    });

    const toggleFb = document.getElementById("toggle-fretboard");
    toggleFb.checked = state.showFretboard;
    toggleFb.addEventListener("change", (e) => {
      state.showFretboard = e.target.checked;
      renderFretboard();
    });

    const toggleStaff = document.getElementById("toggle-standard-staff");
    if (toggleStaff) {
      toggleStaff.checked = false;
      toggleStaff.addEventListener("change", (e) => {
        if (!state.atApi) return;
        state.atApi.settings.display.staveProfile = e.target.checked
          ? alphaTab.StaveProfile.ScoreTab
          : alphaTab.StaveProfile.Tab;
        state.atApi.updateSettings();
        state.atApi.render();
      });
    }

    // Capo Popover Interactions
    buildCapoOptionButtons();
    const capoTrigger = document.getElementById("btn-capo-trigger");
    const capoPopover = document.getElementById("capo-popover");

    capoTrigger.addEventListener("click", (e) => {
      e.stopPropagation();
      const willOpen = capoPopover.classList.contains("hidden");
      if (willOpen) {
        state.draftHalfStepDown = state.halfStepDown;
        state.draftCapo = state.capo;
        renderCapoPopoverState();
        capoPopover.classList.remove("hidden");
      } else {
        capoPopover.classList.add("hidden");
      }
    });

    document.getElementById("btn-capo-reset").addEventListener("click", () => {
      state.draftHalfStepDown = Boolean(CONFIG.meta.defaultHalfStepDown ?? false);
      state.draftCapo = Number(CONFIG.meta.defaultCapo ?? 0);
      renderCapoPopoverState();
    });

    document.getElementById("btn-capo-cancel").addEventListener("click", () => {
      capoPopover.classList.add("hidden");
    });

    document.getElementById("btn-capo-confirm").addEventListener("click", () => {
      state.halfStepDown = state.draftHalfStepDown;
      state.capo = state.draftCapo;
      CONFIG.meta.halfStepDown = state.halfStepDown;
      CONFIG.meta.capo = state.capo;
      updateKeyCapoBadge();
      renderFretboard();
      applyCapoTranspositionToAlphaTab();
      capoPopover.classList.add("hidden");
    });

    document.addEventListener("click", (e) => {
      if (!capoPopover.classList.contains("hidden")) {
        const wrap = document.querySelector(".capo-trigger-wrap");
        if (wrap && !wrap.contains(e.target)) {
          capoPopover.classList.add("hidden");
        }
      }
    });

    // Config Modal
    const modal = document.getElementById("config-modal");
    const editor = document.getElementById("config-editor");
    const status = document.getElementById("config-status");

    document.getElementById("btn-open-config").addEventListener("click", () => {
      document.getElementById("config-modal-title").textContent =
        `曲谱与指板配置 · ${CONFIG.meta.title || ""}`;
      editor.value = JSON.stringify(CONFIG, null, 2);
      status.textContent = "";
      modal.classList.remove("hidden");
    });

    document.getElementById("btn-close-config").addEventListener("click", () => {
      modal.classList.add("hidden");
    });

    document.getElementById("btn-apply-config").addEventListener("click", () => {
      try {
        const parsed = JSON.parse(editor.value);
        const idx = SONGS.findIndex((s) => (s.id || s.meta?.id) === state.songId);
        if (idx >= 0) {
          SONGS[idx] = parsed;
        }
        CONFIG = parsed;
        window.SCORE_CONFIG = parsed;
        state.bpm = CONFIG.meta.bpm || state.bpm;
        state.playKey = CONFIG.meta.playKey || state.playKey;
        state.halfStepDown = Boolean(CONFIG.meta.halfStepDown ?? state.halfStepDown);
        state.capo = Number(CONFIG.meta.capo ?? state.capo);
        document.getElementById("song-subtitle").textContent = CONFIG.meta.subtitle || "";
        bpmSlider.value = state.bpm;
        bpmVal.textContent = state.bpm;
        buildCapoOptionButtons();
        updateKeyCapoBadge();
        renderFretboard();
        status.style.color = "#059669";
        status.textContent = "✓ 配置已更新并实时渲染";
      } catch (err) {
        status.style.color = "#dc2626";
        status.textContent = "JSON 格式有误：" + err.message;
      }
    });

    // Repertoire Modal (All 75 Yuanzi songs by star rating)
    const repModal = document.getElementById("repertoire-modal");
    const repFilterBar = document.getElementById("repertoire-filter-bar");
    const repList = document.getElementById("repertoire-list");
    const repertoire = window.YUANZI_REPERTOIRE || [];
    const interactiveSongIds = new Set(SONGS.map((s) => s.id || s.meta?.id));
    const getInteractiveSongId = (item) =>
      item.builtinSongId && interactiveSongIds.has(item.builtinSongId) ? item.builtinSongId : "";
    let activeStarFilter = "all";

    const scoreViewerModal = document.getElementById("score-viewer-modal");
    const scoreViewerImage = document.getElementById("score-viewer-image");
    let viewerPages = [];
    let viewerPageIndex = 0;
    let viewerZoom = 1;

    function renderScoreViewerPage() {
      const total = viewerPages.length;
      if (!total) return;
      viewerPageIndex = Math.max(0, Math.min(viewerPageIndex, total - 1));
      scoreViewerImage.src = viewerPages[viewerPageIndex];
      scoreViewerImage.style.width = `${Math.round(viewerZoom * 100)}%`;
      document.getElementById("score-viewer-page-indicator").textContent =
        `${viewerPageIndex + 1} / ${total}`;
      document.getElementById("btn-score-prev").disabled = viewerPageIndex === 0;
      document.getElementById("btn-score-next").disabled = viewerPageIndex === total - 1;
      document.getElementById("btn-score-zoom-reset").textContent = `${Math.round(viewerZoom * 100)}%`;
      document.getElementById("score-viewer-stage").scrollTop = 0;
    }

    function openScoreViewer(item) {
      viewerPages = item.scorePages || [];
      if (!viewerPages.length) return;
      viewerPageIndex = 0;
      viewerZoom = 1;
      document.getElementById("score-viewer-title").textContent = `🎼 ${item.title} · 原版谱例`;
      document.getElementById("score-viewer-subtitle").textContent =
        `${item.artist} · ${item.difficultyLabel || "未标星级"} · 本地高清图片，无需加载 B 站正文`;
      const source = document.getElementById("score-viewer-source");
      source.href = item.scoreUrl || item.videoUrl;
      source.classList.toggle("hidden", !item.scoreUrl);
      scoreViewerModal.classList.remove("hidden");
      renderScoreViewerPage();
      document.getElementById("btn-close-score-viewer").focus();
    }

    function closeScoreViewer() {
      scoreViewerModal.classList.add("hidden");
      scoreViewerImage.removeAttribute("src");
    }

    function stepScoreViewer(delta) {
      viewerPageIndex += delta;
      renderScoreViewerPage();
    }

    function zoomScoreViewer(delta) {
      viewerZoom = Math.max(0.5, Math.min(2.5, viewerZoom + delta));
      renderScoreViewerPage();
    }

    document.getElementById("btn-close-score-viewer").addEventListener("click", closeScoreViewer);
    document.getElementById("btn-score-prev").addEventListener("click", () => stepScoreViewer(-1));
    document.getElementById("btn-score-next").addEventListener("click", () => stepScoreViewer(1));
    document.getElementById("btn-score-zoom-out").addEventListener("click", () => zoomScoreViewer(-0.25));
    document.getElementById("btn-score-zoom-in").addEventListener("click", () => zoomScoreViewer(0.25));
    document.getElementById("btn-score-zoom-reset").addEventListener("click", () => {
      viewerZoom = 1;
      renderScoreViewerPage();
    });
    scoreViewerModal.addEventListener("click", (e) => {
      if (e.target === scoreViewerModal) closeScoreViewer();
    });

    function renderRepertoireModal() {
      const filters = [
        { key: "all", label: `全部 (${repertoire.length})` },
        { key: "builtin", label: `已内置跟练 .gp (${SONGS.length})` },
        { key: "1", label: `★ 1星入门 (${repertoire.filter((r) => r.stars === 1).length})` },
        { key: "2", label: `★★ 2星初中级 (${repertoire.filter((r) => r.stars === 2).length})` },
        { key: "3", label: `★★★ 3星中级 (${repertoire.filter((r) => r.stars === 3).length})` },
        { key: "4", label: `★★★★ 4星进阶 (${repertoire.filter((r) => r.stars === 4).length})` },
        { key: "5", label: `★★★★★+ 5星高级 (${repertoire.filter((r) => r.stars >= 5).length})` },
      ];
      repFilterBar.innerHTML = filters
        .map(
          (f) =>
            `<button type="button" data-filter="${f.key}" class="rep-filter-btn ${
              activeStarFilter === f.key ? "active" : ""
            }">${f.label}</button>`
        )
        .join("");
      repFilterBar.querySelectorAll(".rep-filter-btn").forEach((btn) => {
        btn.addEventListener("click", () => {
          activeStarFilter = btn.getAttribute("data-filter");
          renderRepertoireModal();
        });
      });

      const filtered = repertoire.filter((item) => {
        if (activeStarFilter === "all") return true;
        if (activeStarFilter === "builtin") return Boolean(getInteractiveSongId(item));
        return String(item.stars) === activeStarFilter;
      });

      repList.innerHTML = filtered
        .map((item) => {
          const interactiveSongId = getInteractiveSongId(item);
          const playBtn = interactiveSongId
            ? `<button type="button" class="btn btn-primary rep-play-btn" data-song-id="${interactiveSongId}">▶ 跟练此曲 (.gp)</button>`
            : "";
          const localScoreBtn = item.scorePages && item.scorePages.length
            ? `<button type="button" class="btn rep-score-btn" data-score-key="${item.key}">🎼 本地高清谱例 (${item.scorePages.length}页)</button>`
            : "";
          const scoreLink = item.scoreUrl && !localScoreBtn
            ? `<a href="${item.scoreUrl}" target="_blank" rel="noopener" class="btn">🎼 B 站原版谱例</a>`
            : (!item.scoreUrl ? `<span class="rep-tag-muted">店铺谱例</span>` : "");
          const demoLink = item.demoUrl
            ? `<a href="${item.demoUrl}" target="_blank" rel="noopener" class="btn">▶ 演示</a>`
            : "";
          const slowLink = item.slowUrl
            ? `<a href="${item.slowUrl}" target="_blank" rel="noopener" class="btn">🐢 慢速</a>`
            : "";
          return `
            <div class="rep-row ${interactiveSongId ? "rep-row-builtin" : ""}">
              <div class="rep-row-main">
                <span class="star-badge">${item.difficultyLabel || "★★★"}</span>
                <strong class="rep-title">${item.title}</strong>
                <span class="rep-artist">${item.artist}</span>
              </div>
              <div class="rep-row-actions">
                ${playBtn}
                ${localScoreBtn}
                ${scoreLink}
                ${demoLink}
                ${slowLink}
                <a href="${item.videoUrl}" target="_blank" rel="noopener" class="btn">📺 教学 (${item.bvid})</a>
              </div>
            </div>
          `;
        })
        .join("");

      repList.querySelectorAll(".rep-score-btn").forEach((btn) => {
        btn.addEventListener("click", () => {
          const item = repertoire.find((r) => r.key === btn.getAttribute("data-score-key"));
          if (item) openScoreViewer(item);
        });
      });

      repList.querySelectorAll(".rep-play-btn").forEach((btn) => {
        btn.addEventListener("click", () => {
          const sid = btn.getAttribute("data-song-id");
          repModal.classList.add("hidden");
          switchSong(sid);
        });
      });
    }

    const openRepBtn = document.getElementById("btn-open-repertoire");
    if (openRepBtn && repModal) {
      openRepBtn.addEventListener("click", () => {
        renderRepertoireModal();
        repModal.classList.remove("hidden");
      });
      document.getElementById("btn-close-repertoire").addEventListener("click", () => {
        repModal.classList.add("hidden");
      });
    }

    window.addEventListener("keydown", (e) => {
      if (scoreViewerModal && !scoreViewerModal.classList.contains("hidden")) {
        if (e.key === "Escape") closeScoreViewer();
        if (e.key === "ArrowLeft") stepScoreViewer(-1);
        if (e.key === "ArrowRight") stepScoreViewer(1);
        if (["Escape", "ArrowLeft", "ArrowRight", "Space"].includes(e.key) || e.code === "Space") {
          e.preventDefault();
        }
        return;
      }
      if (e.key === "Escape" && repModal && !repModal.classList.contains("hidden")) {
        repModal.classList.add("hidden");
        return;
      }
      if (!modal.classList.contains("hidden") || (repModal && !repModal.classList.contains("hidden"))) return;
      if (e.target && ["INPUT", "TEXTAREA", "SELECT"].includes(e.target.tagName)) return;
      if (e.code === "Space") {
        e.preventDefault();
        togglePlay();
      }
    });

    updateKeyCapoBadge();
    renderFretboard();
    initAlphaTab();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
