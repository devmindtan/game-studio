#!/usr/bin/env python3
"""V9 store art: the key art (made by the user with Gemini from the prompt, 2026-12-04) + the user's hand-drawn logo,
cut to every landscape Steam / Google Play size. Usage: store_export.py <out dir>

- The Gemini sparkle in the bottom-right corner is covered with the rocks just left of it.
- The logo is scaled by whole steps of its 6 px letter blocks (blocks stay square) and set in the empty sky, upper left.
- Each size is a cover crop that keeps the heroes and the gate; the bottom rocks go first.
"""
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
ART = HERE / "assets/store/keyart-gemini.png"
LOGO = HERE / "assets/store/logo.png"
BLOCK = 6   # screen px per letter pixel in logo.png

# name: (w, h, logo width as a share of w, logo top as a share of h)
SIZES = {
    "steam-header-920x430": (920, 430, 0.50, 0.07),
    "steam-small-462x174": (462, 174, 0.52, 0.12),
    "steam-main-1232x706": (1232, 706, 0.46, 0.07),
    "google-play-feature-1024x500": (1024, 500, 0.48, 0.07),
}


def clean(img):
    """Cover the generator's sparkle mark (bottom-right) with the patch of rocks to its left."""
    w, h = img.size
    box = (w - 240, h - 200, w, h)
    patch = img.crop((w - 480, h - 200, w - 240, h))
    img.paste(patch, box[:2])
    return img


def cover(img, w, h):
    """Scale to fill w x h; crop the sides evenly and the bottom first (keep the sky for the logo)."""
    s = max(w / img.width, h / img.height)
    big = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = (big.width - w) // 2
    y = min(big.height - h, round((big.height - h) * 0.2))
    return big.crop((x, y, x + w, y + h))


def put_logo(img, logo, share, top):
    w = img.width
    letter = max(1, round(share * w / (logo.width / BLOCK)))   # screen px per letter pixel, whole number
    k = letter / BLOCK
    lg = logo.resize((round(logo.width * k), round(logo.height * k)), Image.NEAREST)
    x = round(w * 0.04)
    img.alpha_composite(lg, (x, round(img.height * top)))
    return img


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    art = clean(Image.open(ART).convert("RGBA"))
    logo = Image.open(LOGO).convert("RGBA")
    art.convert("RGB").save(out / "keyart-clean.png")
    for name, (w, h, share, top) in SIZES.items():
        put_logo(cover(art, w, h), logo, share, top).convert("RGB").save(out / f"{name}.png")
        print("OK", name)


if __name__ == "__main__":
    main()
