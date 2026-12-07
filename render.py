#!/usr/bin/env python3
"""
x-editorial-card-kit — Zero-cost local HTML-to-PNG renderer for X (Twitter) creators.
Uses locally installed Chrome or Edge in headless mode. No Photoshop, no paid APIs.
"""
import argparse
import pathlib
import shutil
import subprocess
import sys
import tempfile

PRESETS = {
    "banner.html": (1500, 500),
    "article_cover.html": (2500, 1000),
    "card_00_pinned_hero.html": (1200, 900),
    "card_01_5pitfalls.html": (1200, 1500),
    "card_02_local_vs_cloud.html": (1200, 1350),
    "card_03_team_sop.html": (1200, 1350),
    "card_04_training_vs_real.html": (1200, 1300),
    "card_05_content_matrix.html": (1200, 1280),
    "card_06_roi_checklist.html": (1200, 1420),
}


def find_browser() -> str:
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
        shutil.which("msedge"),
    ]
    for c in candidates:
        if c and pathlib.Path(c).exists():
            return str(c)
    raise RuntimeError("Chrome or Edge not found. Please install Chrome/Edge or pass --browser.")


def render_one(browser: str, html_path: pathlib.Path, out_path: pathlib.Path, w: int, h: int):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as prof:
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--user-data-dir={prof}",
            f"--window-size={w},{h}",
            f"--screenshot={out_path.resolve()}",
            html_path.resolve().as_uri(),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"[OK] {html_path.name} -> {out_path} ({w}x{h})")


def main():
    parser = argparse.ArgumentParser(description="Render editorial X infographic cards locally.")
    parser.add_argument("--templates", default="templates", help="Directory containing HTML templates")
    parser.add_argument("--out", default="output", help="Output PNG directory")
    parser.add_argument("--browser", default="", help="Optional path to Chrome/Edge binary")
    args = parser.parse_args()

    browser = args.browser or find_browser()
    tpl_dir = pathlib.Path(args.templates)
    out_dir = pathlib.Path(args.out)

    html_files = sorted(tpl_dir.glob("*.html"))
    if not html_files:
        print(f"No HTML templates found in {tpl_dir}", file=sys.stderr)
        sys.exit(1)

    for hf in html_files:
        w, h = PRESETS.get(hf.name, (1200, 1350))
        render_one(browser, hf, out_dir / f"{hf.stem}.png", w, h)


if __name__ == "__main__":
    main()
