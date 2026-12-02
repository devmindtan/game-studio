#!/usr/bin/env python3
"""Family generator for Phát tên xuyên trời (Cung thủ; replaces Tên tích lực's plain arrow, user 2026-12-03).
charge: light gathers round the bow, rings closing in, sparks drawn in (8 frames, centred on the hero).
beam:   one 96 px segment of the shot, facing right: a white-hot core, gold edges, flickering streaks (6-frame loop);
        the run repeats it along the line and turns it to the shot's direction.
head:   the arrowhead of energy at the far end (6-frame loop).
Ref: charged "piercing shot" lines in action games (Rangers' charged volley): a held draw, then one long screen-wide
line; avoid a slightly bigger normal arrow. Tiers by tierkit2. Chạy: gamekit art run sky-arrow
"""
TIER_FILE = globals().get("TIER_FILE", __file__)
import json
import math
import sys
from pathlib import Path


def _ws():
    for p in Path(TIER_FILE).resolve().parents:
        if (p / "tools/gamekit/pipeline/spritekit.py").exists():
            return p
    raise SystemExit("no workspace")


HERE = Path(TIER_FILE).resolve().parent
sys.path.insert(0, str(_ws() / "tools/gamekit/pipeline"))
sys.path.insert(0, str(Path(TIER_FILE).resolve().parents[2] / "lib"))
from spritekit import Canvas  # noqa: E402
from sheet import export  # noqa: E402
import tierkit2  # noqa: E402

NAME = HERE.name
OUT = "#2a1a06"
GOLD = ("#8a5a10", "#e0a030", "#ffd860", "#fff6c8")
S = 96
C = S // 2


def charge():
    out = []
    for f in range(8):
        c = Canvas(S, S)
        k = f / 7.0
        r = int(40 - 30 * k)
        for q in range(int(r * 5) + 6):                  # a ring closing in
            a = q * math.tau / (int(r * 5) + 6)
            c.pixel(int(C + math.cos(a) * r), int(C + math.sin(a) * r), GOLD[2] if q % 3 else GOLD[3])
        for q in range(8):                               # sparks drawn in toward the bow
            a = q * math.tau / 8 + f * 0.3
            d = 44 - f * 5
            if d > 6:
                x, y = C + math.cos(a) * d, C + math.sin(a) * d
                c.line(int(x), int(y), int(x - math.cos(a) * 5), int(y - math.sin(a) * 5), GOLD[2], 1)
        g = 3 + int(7 * k)                               # the glow at the bow, swelling
        c.ellipse(C - g, C - g, C + g, C + g, GOLD[2])
        c.ellipse(C - g // 2, C - g // 2, C + g // 2, C + g // 2, GOLD[3])
        c.outline(OUT)
        out.append(c)
    return out


def beam():
    out = []
    for f in range(6):
        c = Canvas(S, S)
        c.rect(0, C - 7, S - 1, C + 7, GOLD[1])
        c.rect(0, C - 4, S - 1, C + 4, GOLD[2])
        c.rect(0, C - 2, S - 1, C + 2, GOLD[3])
        for q in range(5):                               # streaks running along it
            x = (q * 23 + f * 16) % S
            c.line(x, C - 6 + (q % 3) * 6, min(S - 1, x + 12), C - 6 + (q % 3) * 6, "#ffffff", 1)
        for q in range(4):                               # sparks off the edges
            x = (q * 29 + f * 11) % S
            y = C - 9 - (f + q) % 3 if q % 2 else C + 9 + (f + q) % 3
            c.pixel(x, y, GOLD[2])
        out.append(c)
    return out


def head():
    out = []
    for f in range(6):
        c = Canvas(S, S)
        g = 1 if f % 2 else 0
        c.polygon([(C - 30, C - 12 - g), (C + 22, C), (C - 30, C + 12 + g), (C - 20, C)], GOLD[1])
        c.polygon([(C - 22, C - 7), (C + 16, C), (C - 22, C + 7), (C - 14, C)], GOLD[2])
        c.polygon([(C - 14, C - 3), (C + 10, C), (C - 14, C + 3)], GOLD[3])
        c.outline(OUT)
        out.append(c)
    return out


BASE, TIER = tierkit2.split(NAME)
_HB = {"hitbox": {"shape": "circle", "center": [float(C), float(C)], "radius": 6.0, "inner": 0.0, "active": [0, 0]}}   # the beam's damage is the run's line, not these
ANIM = tierkit2.tierize([("charge", charge(), 10.0, True, _HB),
                         ("beam", beam(), 16.0, True, {"hitbox": {"shape": "rect", "center": [float(C), float(C)], "half_w": 48.0, "half_h": 7.0, "active": [0, 5]}}),
                         ("head", head(), 16.0, True, _HB)], TIER)

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=(float(C), float(C)), preview_scale=2, gif_scale=2)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
