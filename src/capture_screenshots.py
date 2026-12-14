"""Render illustrative UI screenshots for the DOJO site.

Each `src/screenshots/<name>.html` mockup (960x640 CSS px) is rendered with
headless Chromium at 2x, then exported as optimized WebP + JPEG fallbacks in
two widths into `assets/img/screens/`.

Usage:  python3 src/capture_screenshots.py [name ...]
Requires: chromium (or google-chrome) on PATH and Pillow.
These images are committed, so the regular `src/build.py` does not need this.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src" / "screenshots"
OUT_DIR = ROOT / "assets" / "img" / "screens"
VIEWPORT = (960, 640)
SCALE = 2
WIDTHS = (1200, 720)


def find_browser() -> str:
    for name in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable"):
        path = shutil.which(name)
        if path:
            return path
    sys.exit("Chromium / Chrome not found on PATH.")


def render(browser: str, html_file: Path, png_out: Path) -> None:
    subprocess.run(
        [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--hide-scrollbars",
            f"--force-device-scale-factor={SCALE}",
            f"--window-size={VIEWPORT[0]},{VIEWPORT[1]}",
            "--virtual-time-budget=4000",
            f"--screenshot={png_out}",
            html_file.as_uri(),
        ],
        check=True,
        capture_output=True,
        timeout=120,
    )


def export(png: Path, name: str) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    im = Image.open(png).convert("RGB")
    for w in WIDTHS:
        h = round(im.height * w / im.width)
        resized = im.resize((w, h), Image.LANCZOS)
        resized.save(OUT_DIR / f"{name}-{w}.webp", "WEBP", quality=80, method=6)
        resized.save(OUT_DIR / f"{name}-{w}.jpg", "JPEG", quality=80, optimize=True, progressive=True)


def main() -> None:
    browser = find_browser()
    names = sys.argv[1:] or sorted(p.stem for p in SRC_DIR.glob("*.html") if not p.stem.startswith("_"))
    # Snap-packaged Chromium cannot write to /tmp, so keep temp output inside the repo.
    with tempfile.TemporaryDirectory(dir=SRC_DIR) as tmp:
        for name in names:
            png = Path(tmp) / f"{name}.png"
            render(browser, SRC_DIR / f"{name}.html", png)
            export(png, name)
            sizes = ", ".join(
                f"{p.name}={p.stat().st_size // 1024}KB" for p in sorted(OUT_DIR.glob(f"{name}-*"))
            )
            print(f"{name}: {sizes}")


if __name__ == "__main__":
    main()
