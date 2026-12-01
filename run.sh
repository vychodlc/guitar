#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PORT="${PORT:-8792}"

case "${1:-serve}" in
  build)
    python3 "$DIR/scripts/build_data.py"
    node "$DIR/scripts/build_gp.js"
    ;;
  test)
    python3 "$DIR/scripts/build_data.py"
    node "$DIR/scripts/build_gp.js"
    python3 - "$DIR" <<'PY'
import json
import sys
import zipfile
from pathlib import Path

root = Path(sys.argv[1])
songs_dir = root / "config/songs"
required = {
    "haru-kuru": 35,
    "shonen-no-yume": 60,
    "all-laid-back-and-stuff": 27,
    "nagareyuku-kumo": 50,
    "kiseki-no-yama": 55,
    "hana-flower": 42,
    "asa-no-hikari": 66,
    "oasis": 52,
    "waltz-1310": 137,
    "ameagari": 72,
    "earth-angel": 65,
    "first-shoes": 68,
    "river-flows-in-you-2022": 55,
}

for sid, expected_measures in required.items():
    cfg_path = songs_dir / f"{sid}.json"
    assert cfg_path.exists(), f"Missing song config: {cfg_path}"
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    assert cfg["id"] == sid
    measures = cfg["measures"]
    assert measures, f"{sid} has no measures"
    assert [m["id"] for m in measures] == list(range(1, len(measures) + 1)), f"Non-sequential measure ids in {sid}"
    if expected_measures is not None:
        assert len(measures) == expected_measures, f"Expected {expected_measures} measures in {sid}, got {len(measures)}"
    assert cfg["meta"]["difficultyStars"] >= 1 and cfg["meta"]["difficultyLabel"]
    assert cfg["meta"].get("videoUrl"), f"Missing tutorial URL in {sid}"
    gp_path = root / f"scores/{sid}.gp"
    assert gp_path.stat().st_size > 1000, f"Missing or empty {gp_path}"
    assert (root / f"scores/{sid}.atex").stat().st_size > 100, f"Missing AlphaTex for {sid}"
    with zipfile.ZipFile(gp_path) as gp:
        names = set(gp.namelist())
        assert "VERSION" in names and "Content/score.gpif" in names, f"Invalid GP7 container: {sid}"
        assert b"<GPIF" in gp.read("Content/score.gpif"), f"Invalid GPIF payload: {sid}"

rep = json.loads((root / "config/yuanzi-repertoire.json").read_text(encoding="utf-8"))
assert len(rep) == 75, f"Expected 75 repertoire songs, got {len(rep)}"
assert len({item["key"] for item in rep}) == 75, "Duplicate repertoire keys"
assert sum(bool(item["scoreUrl"]) for item in rep) == 65, "Public score URL count changed unexpectedly"
assert all(item["demoUrl"] for item in rep), "Every tutorial must have its performance-demo link"
assert len({item["demoBvid"] for item in rep}) == 75, "Duplicate or missing demo BV ids"
assert sum(bool(item["scorePages"]) for item in rep) == 65, "Every public score article must have local pages"
for item in rep:
    for page in item["scorePages"]:
        assert (root / page).stat().st_size > 40000, f"Missing or invalid score page: {page}"
    if item["builtinSongId"]:
        assert isinstance(item["builtinSongId"], str), f"Invalid builtin song id: {item['builtinSongId']}"

mapped_builtin_ids = {item["builtinSongId"] for item in rep if item["builtinSongId"]}
assert set(required).issubset(mapped_builtin_ids), "An interactive song is missing from the repertoire mapping"

catalog = (root / "config/catalog.js").read_text(encoding="utf-8")
assert "window.SONGS_CATALOG" in catalog and "window.YUANZI_REPERTOIRE" in catalog
print(f"Verification passed: {len(required)} interactive GP7 songs + 75-song repertoire; all referenced local score pages exist.")
PY
    ;;
  serve)
    echo "Starting Guitar Tab Practice Studio at http://127.0.0.1:${PORT}"
    exec python3 -m http.server "${PORT}" --bind 127.0.0.1 --directory "$DIR"
    ;;
  *)
    echo "Usage: $0 {build|test|serve}"
    exit 1
    ;;
esac
