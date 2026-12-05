#!/usr/bin/env python3
"""Generate a simple Arabic cover image for a service or product listing.

Draws a dark gradient card with a right-aligned Arabic headline, a subtitle and
an optional footer line. Arabic shaping needs Pillow built with libraqm; if the
text comes out as disconnected letters, that is what is missing.

Example:
    python3 make_cover.py --title "10 مقالات عربية" --subtitle "جاهزة للنشر" \
        --footer "تسليم في 4 أيام" --out cover.png
"""
from __future__ import annotations

import argparse

from PIL import Image, ImageDraw, ImageFont

SIZE = (1200, 630)
PALETTE = ((18, 22, 34), (32, 52, 84))
FONT_CANDIDATES = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
)


def load_font(size: int) -> ImageFont.FreeTypeFont:
    for path in FONT_CANDIDATES:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def gradient(size: tuple[int, int], top: tuple[int, int, int], bottom: tuple[int, int, int]) -> Image.Image:
    width, height = size
    base = Image.new("RGB", size, top)
    draw = ImageDraw.Draw(base)
    for y in range(height):
        ratio = y / max(height - 1, 1)
        color = tuple(int(top[i] + (bottom[i] - top[i]) * ratio) for i in range(3))
        draw.line([(0, y), (width, y)], fill=color)
    return base


def right_text(draw: ImageDraw.ImageDraw, xy: tuple[int, int], text: str, font, fill, rtl: bool = True) -> None:
    kwargs = {"direction": "rtl"} if rtl else {}
    draw.text(xy, text, font=font, fill=fill, anchor="ra", **kwargs)


def build(title: str, subtitle: str, footer: str, out: str) -> None:
    image = gradient(SIZE, *PALETTE)
    draw = ImageDraw.Draw(image)
    width, height = SIZE

    draw.rounded_rectangle([60, 60, width - 60, height - 60], radius=28, outline=(90, 130, 200), width=3)
    right_text(draw, (width - 110, 190), title, load_font(84), (245, 248, 255))
    if subtitle:
        right_text(draw, (width - 110, 320), subtitle, load_font(46), (170, 200, 240))
    if footer:
        right_text(draw, (width - 110, height - 150), footer, load_font(38), (140, 170, 210))
    image.save(out)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate an Arabic cover image.")
    parser.add_argument("--title", required=True)
    parser.add_argument("--subtitle", default="")
    parser.add_argument("--footer", default="")
    parser.add_argument("--out", default="cover.png")
    args = parser.parse_args()
    build(args.title, args.subtitle, args.footer, args.out)
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
