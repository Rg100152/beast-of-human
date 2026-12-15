#!/usr/bin/env python3
"""
BEAST OF HUMAN — Background Image Downloader
Downloads 100 level backgrounds (10 themes x 10 levels)
Uses Lorem Picsum (CC0/free), resizes to 960x600, applies theme color grading,
saves as assets/backgrounds/level-001.png ... level-100.png
"""

import os
import sys
import time
import random
import urllib.request
import urllib.error
from pathlib import Path
from io import BytesIO

try:
    from PIL import Image, ImageEnhance, ImageFilter
except ImportError:
    print("Pillow not installed. Run: pip install Pillow")
    sys.exit(1)

OUTPUT_DIR = Path(__file__).parent.parent / "assets" / "backgrounds"
TARGET_WIDTH = 960
TARGET_HEIGHT = 600
TOTAL_LEVELS = 100

THEMES = [
    "dead-forest",
    "haunted-graveyard",
    "dark-woods",
    "blood-swamp",
    "ruined-village",
    "frozen-wasteland",
    "burning-city",
    "underground-crypt",
    "nightmare-realm",
    "chaos-dimension",
]


def get_image_url(theme: str, level: int) -> str:
    seed = (THEMES.index(theme) + 1) * 1000 + level
    return f"https://picsum.photos/seed/{seed}/{TARGET_WIDTH}/{TARGET_HEIGHT}"


def apply_theme(theme: str, img: Image.Image) -> Image.Image:
    img = img.convert("RGB")

    if theme == "dead-forest":
        img = ImageEnhance.Color(img).enhance(0.5)
        img = ImageEnhance.Brightness(img).enhance(0.45)
        r, g, b = img.split()
        r = r.point(lambda p: p * 0.7)
        g = g.point(lambda p: p * 0.9)
        b = b.point(lambda p: p * 0.8)
        img = Image.merge("RGB", (r, g, b))

    elif theme == "haunted-graveyard":
        img = ImageEnhance.Color(img).enhance(0.4)
        img = ImageEnhance.Brightness(img).enhance(0.4)
        r, g, b = img.split()
        r = r.point(lambda p: p * 0.7)
        g = g.point(lambda p: p * 0.75)
        b = b.point(lambda p: p * 1.0)
        img = Image.merge("RGB", (r, g, b))

    elif theme == "dark-woods":
        img = ImageEnhance.Color(img).enhance(0.3)
        img = ImageEnhance.Brightness(img).enhance(0.35)
        r, g, b = img.split()
        r = r.point(lambda p: p * 0.6)
        g = g.point(lambda p: p * 0.85)
        b = b.point(lambda p: p * 0.6)
        img = Image.merge("RGB", (r, g, b))

    elif theme == "blood-swamp":
        img = ImageEnhance.Color(img).enhance(0.6)
        img = ImageEnhance.Brightness(img).enhance(0.5)
        r, g, b = img.split()
        r = r.point(lambda p: min(255, p * 1.3))
        g = g.point(lambda p: p * 0.5)
        b = b.point(lambda p: p * 0.5)
        img = Image.merge("RGB", (r, g, b))

    elif theme == "ruined-village":
        img = ImageEnhance.Color(img).enhance(0.3)
        img = ImageEnhance.Brightness(img).enhance(0.5)
        r, g, b = img.split()
        r = r.point(lambda p: p * 0.85)
        g = g.point(lambda p: p * 0.8)
        b = b.point(lambda p: p * 0.7)
        img = Image.merge("RGB", (r, g, b))

    elif theme == "frozen-wasteland":
        img = ImageEnhance.Color(img).enhance(0.5)
        img = ImageEnhance.Brightness(img).enhance(0.7)
        r, g, b = img.split()
        r = r.point(lambda p: p * 0.8)
        g = g.point(lambda p: p * 0.9)
        b = b.point(lambda p: min(255, p * 1.1))
        img = Image.merge("RGB", (r, g, b))

    elif theme == "burning-city":
        img = ImageEnhance.Color(img).enhance(0.8)
        img = ImageEnhance.Brightness(img).enhance(0.55)
        r, g, b = img.split()
        r = r.point(lambda p: min(255, p * 1.4))
        g = g.point(lambda p: p * 0.6)
        b = b.point(lambda p: p * 0.3)
        img = Image.merge("RGB", (r, g, b))

    elif theme == "underground-crypt":
        img = ImageEnhance.Color(img).enhance(0.3)
        img = ImageEnhance.Brightness(img).enhance(0.4)
        r, g, b = img.split()
        r = r.point(lambda p: p * 0.8)
        g = g.point(lambda p: p * 0.7)
        b = b.point(lambda p: p * 0.5)
        img = Image.merge("RGB", (r, g, b))

    elif theme == "nightmare-realm":
        img = ImageEnhance.Color(img).enhance(0.9)
        img = ImageEnhance.Brightness(img).enhance(0.5)
        r, g, b = img.split()
        r = r.point(lambda p: min(255, p * 1.2))
        g = g.point(lambda p: p * 0.5)
        b = b.point(lambda p: min(255, p * 1.4))
        img = Image.merge("RGB", (r, g, b))

    elif theme == "chaos-dimension":
        img = ImageEnhance.Color(img).enhance(1.0)
        img = ImageEnhance.Brightness(img).enhance(0.55)
        r, g, b = img.split()
        r = r.point(lambda p: p * 0.8)
        g = g.point(lambda p: min(255, p * 1.2))
        b = b.point(lambda p: min(255, p * 1.2))
        img = Image.merge("RGB", (r, g, b))

    return img


def download_image(url: str, retries: int = 3, timeout: int = 20) -> Image.Image:
    last_err = None
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "Mozilla/5.0 (BeastOfHuman/1.0)"},
            )
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                data = resp.read()
            img = Image.open(BytesIO(data))
            return img
        except Exception as e:
            last_err = e
            print(f"    attempt {attempt}/{retries} failed: {e}")
            time.sleep(1.5 * attempt)
    raise last_err


def process_level(level: int) -> bool:
    theme_index = (level - 1) // 10
    theme = THEMES[theme_index]
    url = get_image_url(theme, level)
    out_path = OUTPUT_DIR / f"level-{level:03d}.png"

    if out_path.exists():
        print(f"  skip level-{level:03d}.png (exists)")
        return True

    print(f"  level {level:3d} [{theme}]")

    try:
        img = download_image(url)
    except Exception as e:
        print(f"    download failed: {e}")
        return False

    img = img.convert("RGB")
    img_ratio = img.width / img.height
    target_ratio = TARGET_WIDTH / TARGET_HEIGHT

    if img_ratio > target_ratio:
        new_w = int(img.height * target_ratio)
        offset = (img.width - new_w) // 2
        img = img.crop((offset, 0, offset + new_w, img.height))
    else:
        new_h = int(img.width / target_ratio)
        offset = (img.height - new_h) // 2
        img = img.crop((0, offset, img.width, offset + new_h))

    img = img.resize((TARGET_WIDTH, TARGET_HEIGHT), Image.LANCZOS)
    img = apply_theme(theme, img)
    img = img.filter(ImageFilter.GaussianBlur(radius=0.4))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, "PNG", optimize=True)
    print(f"    saved {out_path.name}")
    return True


def main():
    print("BEAST OF HUMAN — Background Downloader")
    print(f"Output: {OUTPUT_DIR}")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("Testing connectivity...")
    try:
        test_img = download_image(get_image_url(THEMES[0], 1), retries=2, timeout=10)
        print(f"Internet OK — {test_img.size}")
    except Exception as e:
        print(f"Cannot reach image host: {e}")
        sys.exit(1)

    success = 0
    failed = []

    for level in range(1, TOTAL_LEVELS + 1):
        ok = process_level(level)
        if ok:
            success += 1
        else:
            failed.append(level)
        time.sleep(0.25)

    print(f"Done: {success}/{TOTAL_LEVELS}")
    if failed:
        print(f"Failed levels: {failed}")
    else:
        print("All 100 backgrounds ready!")


if __name__ == "__main__":
    main()
