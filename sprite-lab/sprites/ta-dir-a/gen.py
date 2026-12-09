#!/usr/bin/env python3
"""ta-dir-a: study for the Lôi tiễn redesign (user 2026-12-09), direction A "ghép mảnh sét dày".
The arrow dives and sticks; the thick PVFX Foundry (CC0 1.0) pieces imported as ta-fx-* answer it.
Each tier adds one piece: I clap flash + ring; II + the sky strike; III + a storm field; IV + a second strike;
V + a storm cloud over it and a gold core. One animation per tier so the five sit side by side.
Chạy: gamekit art run ta-dir-a
"""
import json
import math
import sys
from pathlib import Path


def _workspace() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "tools/gamekit/pipeline/spritekit.py").exists():
            return parent
    raise SystemExit("Không tìm thấy tools/gamekit/pipeline")


HERE = Path(__file__).resolve().parent
SPRITES = HERE.parent
sys.path.insert(0, str(_workspace() / "tools/gamekit/pipeline"))
sys.path.insert(0, str(HERE.parents[1] / "lib"))

from PIL import Image  # noqa: E402
from spritekit import Canvas  # noqa: E402
from sheet import export  # noqa: E402

NAME = "ta-dir-a"
W, H = 132, 168
C, G = W // 2, H - 26          # the ground point the arrow sticks in (= anchor, = hit centre)
OUT = "#14111c"
ZAP = ("#3a3a8a", "#6a9aff", "#c8e8ff", "#ffffff")
GOLD = ("#8a5a10", "#ffb030", "#ffe070", "#fff6c0")
WOOD = "#6a4026"
N = 14


def part(name):
    m = json.loads((SPRITES / name / "fx" / "fx.json").read_text())[name]
    sh = Image.open(SPRITES / name / "fx" / f"{name}.png").convert("RGBA")
    fr = [sh.crop(((i % m["cols"]) * m["w"], (i // m["cols"]) * m["h"],
                   (i % m["cols"] + 1) * m["w"], (i // m["cols"] + 1) * m["h"])) for i in range(m["n"])]
    return fr, (m["px"], m["py"])


STRIKE, CLAP, FIELD, CLOUD = part("ta-fx-strike"), part("ta-fx-clap"), part("ta-fx-field"), part("ta-fx-cloud")


def put(c, p, i, x, y, gold=False):
    fr, (px, py) = p
    if not 0 <= i < len(fr):
        return
    im = fr[i]
    if gold:   # V: recolour the white-blue core to gold-white
        px_ = im.load()
        im = im.copy()
        px_ = im.load()
        for yy in range(im.height):
            for xx in range(im.width):
                r, g, b, a = px_[xx, yy]
                if a and b > r + 20:
                    lum = (r + g + b) // 3
                    px_[xx, yy] = (min(255, lum + 60), min(255, lum + 30), max(0, lum - 90), a)
    c.img.alpha_composite(im, (int(x - px), int(y - py)))


def arrow(c, tip, ln, col):
    ang = math.radians(62)
    dx, dy = math.cos(ang), math.sin(ang)
    nx, ny = -dy, dx
    tx, ty = tip
    bx, by = tx - dx * ln, ty - dy * ln
    c.line(int(bx), int(by), int(tx - dx * 8), int(ty - dy * 8), col[1], 5)
    c.line(int(bx), int(by), int(tx - dx * 8), int(ty - dy * 8), WOOD, 3)
    c.polygon([(int(tx - dx * 11 + nx * 6), int(ty - dy * 11 + ny * 6)), (int(tx), int(ty)),
               (int(tx - dx * 11 - nx * 6), int(ty - dy * 11 - ny * 6))], col[2])
    c.line(int(tx - dx * 9), int(ty - dy * 9), int(tx - dx), int(ty - dy), col[3], 2)
    for s in (-1, 1):
        c.line(int(bx + nx * 5 * s), int(by + ny * 5 * s), int(bx + dx * 7), int(by + dy * 7), "#e8e0d0", 2)


def tier(t):
    col = GOLD if t == 4 else ZAP
    out = []
    for f in range(N):
        c = Canvas(W, H)
        k = f - 4
        if t >= 2 and k >= -2 and f <= 11:                        # III+: the storm field hums under the target
            put(c, FIELD, f, C, G + 4)
        if t >= 4 and f <= 11:                        # V: the cloud gathers over it
            put(c, CLOUD, f, C, 74)
        if f <= 3:
            p = (f + 1) / 4
            arrow(c, (C - 40 * (1 - p), 6 + (G - 6) * p), 40, col)
        else:
            arrow(c, (C, G), 32, col)
            if t >= 1 and k <= 6:                     # II+: the sky strike lands on the arrow
                put(c, STRIKE, k, C + 2, G, gold=t == 4)
            if t >= 3 and k <= 8:                     # IV+: a second strike one beat later
                put(c, STRIKE, k - 2, C - 14, G - 2, gold=t == 4)
            put(c, CLAP, k + 1, C, G - 2, gold=t == 4)  # I+: the flash and the crackling ring
        c.outline(OUT)
        out.append(c)
    return (f"tier-{t + 1}", out, 12.0, False, {})


ANIM = [tier(t) for t in range(5)]

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=(float(C), float(G)), preview_scale=2, gif_scale=2)
    print(f"OK {NAME}")
