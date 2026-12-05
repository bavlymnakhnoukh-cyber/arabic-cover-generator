# arabic-cover-generator

A small script that turns one Arabic headline into a clean 1200x630 cover
image: dark gradient, thin border, right-aligned text. I made it for freelance
service listings and sample covers, where the image has to look tidy and the
Arabic has to be shaped correctly.

## Why it exists

Most quick image tools break Arabic: letters come out disconnected or the line
reads left to right. Pillow handles it when it is built with **libraqm**, so
this script just asks for `direction="rtl"` and right-anchored text.

## Usage

```bash
pip install Pillow
python3 make_cover.py --title "10 مقالات عربية" \
    --subtitle "جاهزة للنشر" \
    --footer "تسليم في 4 أيام" \
    --out cover.png
```

Everything is optional except `--title`. The output is a plain PNG; nothing is
uploaded anywhere.

## Requirements

- Python 3.9+
- Pillow with libraqm (check with `python3 -c "from PIL import features;
  print(features.check('raqm'))"`; if it prints `False`, install a Pillow wheel
  that bundles it, or the system `libraqm` package)

If Arabic comes out as isolated letters, libraqm is missing. That is the one
failure mode worth checking first.

## Example

Running the command above writes a 1200x630 PNG, the same layout used for the
covers on my service listings.

## How this was built

AI-assisted: written and reviewed with an AI assistant, then checked by eye on
the generated image before use.
