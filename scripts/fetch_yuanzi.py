#!/usr/bin/env python3
"""
Fetch the complete Yuanzi (元子弹吉他, UID 326251291) fingerstyle repertoire:
1. All 183 videos across `合集·整曲教学＆慢速演示` (season_id 8454696) and `合集·指弹整曲演示` (season_id 8454622).
2. Parse difficulty stars (★ ~ ★★★★★+), tutorial/demo/slow-demo BV ids, and score article links.
3. Download all original high-resolution score pages (JPG/PNG) from the 65 free public Bilibili score articles.
4. Save everything into `config/yuanzi-repertoire.json` and `assets/scores/<song-key>/score_page_XX.jpg`.

Run: python3 scripts/fetch_yuanzi.py
"""

import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = ROOT / "config"
ASSETS_DIR = ROOT / "assets" / "scores"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Referer": "https://www.bilibili.com/",
}
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

BUILTIN_MAP = {
    "BV15x4y1A7rB": "haru-kuru",
    "BV1uz3b6bESp": "all-laid-back-and-stuff",
    "BV1Db41137nr": "nagareyuku-kumo",
    "BV1Xb41137rM": "kiseki-no-yama",
    "BV1Xb41137bQ": "hana-flower",
    "BV1px4y1L7sH": "river-flows-in-you-2022",
    "BV1x4411U7Mm": "shonen-no-yume",
    "BV16a411k7W8": "asa-no-hikari",
    "BV1jX4y147am": "oasis",
    "BV1zX4y127hS": "waltz-1310",
    "BV1ib41137BA": "ameagari",
    "BV1Za4y1L7JW": "earth-angel",
    "BV1f4411j7MP": "first-shoes",
    "BV1cb41157Nk": "passion",
}

DEMO_OVERRIDES = {
    # Older tutorials do not link their demo in the description. These BV ids were
    # checked against the 75-item performance collection; ambiguous versions are explicit.
    "BV1x4411U7Mm": "BV1x4411U7n7",
    "BV1f4411j7MP": "BV1q4411L7wE",
    "BV1Xb41137rM": "BV1Db41137kU",
    "BV1Xb41137bQ": "BV1Xb41137U9",
    "BV1Db41137nr": "BV1Bb411375S",
    "BV1ib41137BA": "BV1ib41137kv",
    "BV1cb41157Nk": "BV1q4411L7Vi",
    "BV1CtEz6wESy": "BV17MLm6TEyT",
    "BV1CJ411L7kA": "BV1hJ411h7ot",
    "BV1CJ41167KJ": "BV1mJ411i7dF",
    "BV1EJ411U7iv": "BV1TE411q7QC",
    "BV1BE411C7db": "BV1qE411o7Em",
    "BV1c4411r7EH": "BV1B441167DH",
    "BV1it411n7VN": "BV1jt411G7Uj",
    "BV1N4411u7Uq": "BV1P4411i7qt",
    "BV1hb41137E3": "BV1hb411374n",
    "BV1bb411371h": "BV1bb41137mQ",
    "BV1ab41137wv": "BV1hb41137eE",
    "BV1fb411V7Sw": "BV18b41137Se",
    "BV1Fb411574m": "BV1Fb41157Fk",
    "BV1Zb411V7hG": "BV1Fb41157q2",
    "BV1Zb411V7Pf": "BV1ob411V7i8",
    "BV1db411V7it": "BV1Zb411V7jL",
    "BV1Pb41157Y8": "BV1fb411V7AR",
    "BV1wb411571Z": "BV1w441177uJ",
    "BV1cb41157ju": "BV184411777N",
    "BV137411e7dy": "BV1g7411e7r5",
    "BV18J411T73y": "BV13J411u7J6",
    "BV1mt411K74d": "BV1jt411g7w4",
    "BV1Q4411F7WK": "BV1q4411w7fW",
    "BV1ib41137Gq": "BV1ib41137jF",
    "BV1Zb411V7kd": "BV1Zb411V7RC",
    "BV1ob411V7t2": "BV1fb411V78C",
    "BV1r4411372h": "BV1K4411N7jQ",
    "BV1wb41157w7": "BV134411J7Td",
}

SLUG_OVERRIDES = {
    "BV15x4y1A7rB": "haru-kuru",
    "BV1uz3b6bESp": "all-laid-back-and-stuff",
    "BV1x4411U7Mm": "shonen-no-yume",
    "BV1HseC6yEKA": "truth",
    "BV1CtEz6wESy": "ebon-coast",
    "BV1rjrWYyEsu": "kazamidori",
    "BV1zhpGeSEoo": "depapepe-one",
    "BV1qZ421u7J7": "snappy",
    "BV1Yp4y1c7Gz": "bolero",
    "BV1jX4y147am": "oasis",
    "BV1zX4y127hS": "waltz-1310",
    "BV1uh411u7Tw": "song-for-1310",
    "BV1v24y137Tw": "jyuhhyou-no-kagayaki",
    "BV1px4y1L7sH": "river-flows-in-you-2022",
    "BV1t8411A7fu": "rise",
    "BV1Gg411W7bM": "birthday",
    "BV1n14y1p7fE": "the-ocean",
    "BV17K411X7iq": "dreaming",
    "BV1VG4y1s7JV": "missile-bell",
    "BV1oU4y1r7p6": "elephant-king",
    "BV1vW4y1U7C4": "canon-trace-bundy",
    "BV1f541197GQ": "flower-oshio",
    "BV19T4y1X71g": "felicity",
    "BV16a411k7W8": "asa-no-hikari",
    "BV1q44y177Ug": "dear",
    "BV1bF411z72n": "anger",
    "BV1kf4y1j7C9": "carrying-you",
    "BV1Rh411i71G": "loving-you",
    "BV1X64y1x77u": "okapi-blue",
    "BV1R54y1G7rn": "for-my-father",
    "BV1Rh411v7AV": "you-and-me",
    "BV1xv41177Xa": "berkley-springs",
    "BV1FX4y1V7rM": "always-with-me",
    "BV1oy4y1S74d": "indigo-love",
    "BV1n5411V7TV": "distance",
    "BV1zK4y1h7L8": "kaze-machi",
    "BV1Za4y1L7JW": "earth-angel",
    "BV1ZT4y157GF": "rylynn",
    "BV1XC4y1a7bj": "on-cloud-nine",
    "BV1jK4y1t7oK": "mother",
    "BV1SQ4y1N7Em": "utsukushiki-jinsei",
    "BV137411e7dy": "toki",
    "BV1CJ411L7kA": "the-milky-way",
    "BV1CJ41167KJ": "sakura-saku-koro",
    "BV1EJ411U7iv": "time-travel",
    "BV1BE411C7db": "sunflower",
    "BV18J411T73y": "drifting",
    "BV1c4411r7EH": "river-flows-in-you-2019",
    "BV1x4411U7Mm": "shonen-no-yume",
    "BV1mt411K74d": "kaze-no-uta-10th",
    "BV1it411n7VN": "like-a-star",
    "BV1Q4411F7WK": "gravity",
    "BV1r4411372h": "flaming",
    "BV1N4411u7Uq": "brand-new-wings",
    "BV1f4411j7MP": "first-shoes",
    "BV1cb41157ju": "kujira",
    "BV1Db41137nr": "nagareyuku-kumo",
    "BV1Xb41137rM": "kiseki-no-yama",
    "BV1Xb41137bQ": "hana-flower",
    "BV1ib41137Gq": "tasogare",
    "BV1ib41137BA": "ameagari",
    "BV1hb41137E3": "fight",
    "BV1bb411371h": "tsubasa",
    "BV1ab41137wv": "landscape",
    "BV1fb411V7Sw": "big-blue-ocean",
    "BV1Fb411574m": "ganou",
    "BV1Zb411V7kd": "hard-rain",
    "BV1Zb411V7hG": "tsuki-no-namida",
    "BV1ob411V7t2": "merry-christmas-mr-lawrence",
    "BV1Zb411V7Pf": "nayuta",
    "BV1db411V7it": "densetsu",
    "BV1Pb41157Y8": "mudai",
    "BV1wb411571Z": "over-drive",
    "BV1cb41157Nk": "passion",
    "BV1wb41157w7": "canon-oshio",
    "BV1L6JR6AEC7": "crow",
}


def get_json(url: str) -> dict:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def extract_image_urls(html: str) -> list:
    # The top album cover is not a score page. Start at the article body whenever
    # Bilibili provides its server-rendered opus content marker.
    content_pos = html.find('<div class="opus-module-content')
    if content_pos >= 0:
        html = html[content_pos:]
    matches = re.findall(
        r"hdslb\.com/bfs/(?:article|new_dyn)/[a-zA-Z0-9_]+\.(?:jpg|png|gif)",
        html,
    )
    unique_urls = []
    for m in matches:
        u = "https://i0." + m
        if u not in unique_urls:
            unique_urls.append(u)
    return unique_urls


def download_score_images(url: str) -> list:
    """Prefer Bilibili's server-rendered article HTML; use isolated Chrome as a fallback."""
    separator = "&" if "?" in url else "?"
    direct_url = f"{url}{separator}from=articleDetail"
    for candidate in (direct_url, url):
        try:
            req = urllib.request.Request(candidate, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=25) as resp:
                html = resp.read().decode("utf-8", errors="ignore")
            urls = extract_image_urls(html)
            if urls:
                return urls
        except Exception as e:
            print(f"  [WARN] Direct article fetch failed for {candidate}: {e}")

    for attempt in range(4):
        with tempfile.TemporaryDirectory(prefix="yuanzi-chrome-") as profile:
            cmd = [
                CHROME,
                "--headless=new",
                "--disable-gpu",
                "--disable-background-networking",
                f"--user-data-dir={profile}",
                "--virtual-time-budget=10000",
                "--dump-dom",
                url,
            ]
            try:
                html = subprocess.check_output(
                    cmd, stderr=subprocess.DEVNULL, timeout=45
                ).decode("utf-8", errors="ignore")
            except Exception as e:
                print(f"  [WARN] Chrome attempt {attempt + 1}/4 failed for {url}: {e}")
                html = ""

        unique_urls = extract_image_urls(html)
        if unique_urls:
            return unique_urls
        time.sleep(1 + attempt)
    print(f"  [WARN] No article images after 4 attempts: {url}")
    return []


def is_wide_banner(path: Path) -> bool:
    """Exclude article cover banners while preserving normal portrait/landscape score pages."""
    try:
        output = subprocess.check_output(
            ["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(path)],
            stderr=subprocess.DEVNULL,
        ).decode("utf-8", errors="ignore")
        width = int(re.search(r"pixelWidth:\s*(\d+)", output).group(1))
        height = int(re.search(r"pixelHeight:\s*(\d+)", output).group(1))
        return height > 0 and width / height > 1.6
    except Exception:
        return False


def save_images(song_key: str, urls: list) -> list:
    out_dir = ASSETS_DIR / song_key
    saved_paths = []
    page_idx = 1
    # Download into an isolated directory first. Only replace this song's generated
    # score_page_* files after at least one valid new page has arrived.
    with tempfile.TemporaryDirectory(prefix=f".{song_key}-", dir=ASSETS_DIR) as tmp:
        tmp_dir = Path(tmp)
        for u in urls:
            # Skip tiny icons and banners (article QR / divider < 40KB)
            ext = u.rsplit(".", 1)[-1]
            dest = tmp_dir / f"score_page_{page_idx:02d}.{ext}"
            try:
                req = urllib.request.Request(u, headers=HEADERS)
                with urllib.request.urlopen(req, timeout=20) as resp:
                    data = resp.read()
                if len(data) < 40000:
                    continue
                dest.write_bytes(data)
                if is_wide_banner(dest):
                    continue
                saved_paths.append(str((out_dir / dest.name).relative_to(ROOT)))
                page_idx += 1
            except Exception as e:
                print(f"  [ERROR] Download failed {u}: {e}")

        if not saved_paths:
            return []
        out_dir.mkdir(parents=True, exist_ok=True)
        for old_page in out_dir.glob("score_page_*"):
            old_page.unlink()
        for new_page in sorted(tmp_dir.glob("score_page_*")):
            shutil.move(str(new_page), out_dir / new_page.name)
    return saved_paths


def main():
    print("Fetching Yuanzi season archives...")
    archives = []
    for season_id in [8454696, 8454622]:
        for page_num in [1, 2]:
            url = (
                f"https://api.bilibili.com/x/polymer/web-space/seasons_archives_list"
                f"?mid=326251291&season_id={season_id}&sort_reverse=false"
                f"&page_num={page_num}&page_size=100"
            )
            data = get_json(url)
            for a in (data.get("data", {}).get("archives") or []):
                archives.append({
                    "season_id": season_id,
                    "bvid": a["bvid"],
                    "aid": a["aid"],
                    "title": a["title"],
                })
    print(f"Total videos found: {len(archives)}")

    # Fetch video details
    print("Fetching video descriptions...")
    videos = []
    for idx, arc in enumerate(archives):
        try:
            d = get_json(f"https://api.bilibili.com/x/web-interface/view?bvid={arc['bvid']}")
            data = d.get("data") or {}
            videos.append({**arc, "desc": data.get("desc", "")})
        except Exception as e:
            print(f"  [ERROR] {arc['bvid']}: {e}")
            videos.append({**arc, "desc": ""})
        time.sleep(0.06)
        if (idx + 1) % 30 == 0:
            print(f"  Fetched {idx + 1}/{len(archives)} descriptions")

    # Group by song key (strip prefixes)
    def clean_song_title(title: str) -> str:
        t = re.sub(r"^【元子弹】", "", title)
        t = re.sub(r"(?:完整|超详细)?指弹教学", "", t)
        t = re.sub(r"(?:超详细)?完整教学", "", t)
        t = re.sub(r"保姆级教程", "", t)
        t = re.sub(r"谱例同步", "", t)
        return t.strip(" ~!！")

    tutorials = [
        v for v in videos
        if v["season_id"] == 8454696
        and "详解" not in v["title"]
        and "慢速" not in v["title"]
        and "分轨" not in v["title"]
        and "辅助" not in v["title"]
    ]
    print(f"Main tutorial entries: {len(tutorials)}")

    no_download = "--no-download" in sys.argv
    only_missing = "--only-missing" in sys.argv

    def existing_score_pages(song_key: str) -> list:
        score_dir = ASSETS_DIR / song_key
        if not score_dir.exists():
            return []
        return [
            str(p.relative_to(ROOT))
            for p in sorted(score_dir.glob("score_page_*"))
            if not is_wide_banner(p)
        ]

    repertoire = []
    for v in tutorials:
        bvid = v["bvid"]
        desc = v["desc"]
        title = v["title"]
        raw_title = clean_song_title(title)

        # Extract artist and song name
        m_song = re.search(r"([^《\s]+)?\s*《([^》]+)》(.*)", raw_title)
        if m_song:
            artist = (m_song.group(1) or "").strip()
            song_name = m_song.group(2).strip()
            extra = (m_song.group(3) or "").strip()
            if extra and "版" in extra:
                song_name = f"{song_name} ({extra})"
        else:
            artist = ""
            song_name = raw_title

        for noise in ["看了都夸我细～", "新的入门已经出现 怎么能够放着不练？", "萌新难度", "细节拉满！", "没辣么难", "全网最细!", "改编", "点弦", "太阳花"]:
            artist = artist.replace(noise, "").strip()
        if "River Flows In You" in song_name and "2022" in artist:
            artist = "郑晟河"
            song_name = "River Flows In You (2022版)"

        m_diff = re.search(r"本曲难度(?:为)?[：:\s]*([^\n|]+)", desc)
        diff_raw = m_diff.group(1).strip() if m_diff else ""
        stars = diff_raw.count("★")
        if "★★+★★=★★★" in diff_raw.replace(" ", ""):
            stars = 3
        elif not stars:
            if "5+" in diff_raw or "5星" in diff_raw:
                stars = 5
            elif "River Flows In You" in song_name or "Like A Star" in song_name:
                stars = 3
        plus = ("+" in diff_raw and "★★+★★" not in diff_raw.replace(" ", "")) or "plus" in diff_raw.lower()
        star_label = ("★" * stars) + ("+" if plus else "")

        m_cv = re.search(r"cv(\d+)", desc)
        m_opus = re.search(r"opus/(\d+)", desc)
        score_url = (
            f"https://www.bilibili.com/read/cv{m_cv.group(1)}" if m_cv
            else (f"https://www.bilibili.com/opus/{m_opus.group(1)}" if m_opus else "")
        )

        # Find corresponding demo / slow-demo videos
        demo_bvid = ""
        slow_bvid = ""
        all_bvs = re.findall(r"(BV[0-9A-Za-z]+)", desc)
        for other in videos:
            if other["bvid"] in all_bvs and other["bvid"] != bvid:
                if "慢速" in other["title"]:
                    slow_bvid = other["bvid"]
                elif "分轨" not in other["title"] and "教学" not in other["title"]:
                    demo_bvid = other["bvid"]

        if not demo_bvid:
            demo_bvid = DEMO_OVERRIDES.get(bvid, "")

        song_key = SLUG_OVERRIDES.get(bvid) or (
            re.sub(r"[^a-z0-9]+", "-", song_name.lower()).strip("-") or bvid.lower()
        )

        repertoire.append({
            "key": song_key,
            "bvid": bvid,
            "videoUrl": f"https://www.bilibili.com/video/{bvid}/",
            "demoBvid": demo_bvid,
            "demoUrl": f"https://www.bilibili.com/video/{demo_bvid}/" if demo_bvid else "",
            "slowBvid": slow_bvid,
            "slowUrl": f"https://www.bilibili.com/video/{slow_bvid}/" if slow_bvid else "",
            "scoreUrl": score_url,
            "artist": artist or "指弹名曲",
            "title": song_name,
            "stars": stars,
            "plus": plus,
            "difficultyLabel": star_label,
            "builtinSongId": BUILTIN_MAP.get(bvid, None),
            "scorePages": [],
        })

    repertoire.sort(key=lambda x: (0 if x["builtinSongId"] else 1, x["stars"], 1 if x["plus"] else 0))

    if no_download:
        # Reuse already downloaded images from assets/scores/<key>/
        for item in repertoire:
            item["scorePages"] = existing_score_pages(item["key"])
    else:
        # Download score images, optionally retrying only songs without any local pages.
        for i, item in enumerate(repertoire):
            if not item["scoreUrl"]:
                continue
            existing = existing_score_pages(item["key"])
            if only_missing and existing:
                item["scorePages"] = existing
                continue
            print(f"[{i + 1}/{len(repertoire)}] Downloading score pages for {item['title']} ({item['difficultyLabel']}) from {item['scoreUrl']} ...")
            urls = download_score_images(item["scoreUrl"])
            if urls:
                item["scorePages"] = save_images(item["key"], urls)
                print(f"  Saved {len(item['scorePages'])} pages -> assets/scores/{item['key']}/")
            # A transient empty response must not erase a previously downloaded index.
            if not item["scorePages"]:
                item["scorePages"] = existing
            time.sleep(0.5)

    out_path = CONFIG_DIR / "yuanzi-repertoire.json"
    out_path.write_text(json.dumps(repertoire, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\n[OK] Generated {out_path} with {len(repertoire)} songs.")


if __name__ == "__main__":
    main()
