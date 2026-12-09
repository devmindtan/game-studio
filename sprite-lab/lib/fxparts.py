"""Thick PVFX Foundry (CC0 1.0) pieces layered onto a skill's own art, one new piece per tier (user 2026-12-09:
"Lôi tiễn… khá ổn, nâng cấp các chiêu còn lại"). A piece is imported once with `gamekit art fx import <id> <name>`
into sprites/<name>/fx/; families load it here and composite its frames over their canvases.

  part = fxparts.load("fxp-holy-smite", scale=2)      # x2 for families drawn at double density (px_scale 0.5)
  fxparts.put(canvas, part, frame_index, x, y)        # the piece's pivot lands on (x, y); out-of-range i = nothing
  fxparts.put(canvas, part, i, x, y, tint=GOLD)       # recolour the white-blue core to a palette (4 colours)

Draw pieces AFTER the hit mask is cut, so the damage area stays the family's (looks only, no balance change).
"""
import json
from pathlib import Path

from PIL import Image

SPRITES = Path(__file__).resolve().parents[1] / "sprites"
_cache = {}


def load(name, scale=1):
    key = (name, scale)
    if key not in _cache:
        d = SPRITES / name / "fx"
        m = json.loads((d / "fx.json").read_text())[name]
        sh = Image.open(d / f"{name}.png").convert("RGBA")
        fr = []
        for i in range(m["n"]):
            x, y = (i % m["cols"]) * m["w"], (i // m["cols"]) * m["h"]
            im = sh.crop((x, y, x + m["w"], y + m["h"]))
            if scale != 1:
                im = im.resize((m["w"] * scale, m["h"] * scale), Image.NEAREST)
            fr.append(im)
        _cache[key] = (fr, (m["px"] * scale, m["py"] * scale))
    return _cache[key]


def frames(part):
    return len(part[0])


def _tint(im, pal):
    """Recolour by brightness into pal (dark..light, 4 colours), keeping alpha."""
    im = im.copy()
    px = im.load()
    cols = [tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in pal]
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a:
                lum = (r * 3 + g * 6 + b) // 10
                px[x, y] = cols[min(3, lum * 4 // 256)] + (a,)
    return im


def put(c, part, i, x, y, tint=None, alpha=1.0):
    fr, (px, py) = part
    if not 0 <= i < len(fr):
        return
    im = fr[i]
    if tint:
        im = _tint(im, tint)
    if alpha < 1.0:
        im = im.copy()
        im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
    c.img.alpha_composite(im, (int(x - px), int(y - py)))
