#!/usr/bin/env python3
"""Family generator for Phát tên xuyên trời (Cung thủ; replaces Tên tích lực's plain arrow, user 2026-12-03).
charge: the arrow nocked and drawn back, light gathering at its tip (8 frames).
arrow:  (redrawn 2026-12-03, user: "giống chưởng quá, không giống tên") a real big arrow, steel broadhead, wooden
        shaft, red fletching, wind rings tearing off its head and speed streaks; the run flies it fast along the line.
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


WOOD = ("#4a2a14", "#8a5a2c", "#c08a4a")
STEEL = ("#4a5468", "#9aa6bc", "#e8eef8")
FEATHER = ("#7a1a2a", "#d04a5a", "#ffd0d8")


def _arrow(c, x, y, L, glint):
    """A big arrow facing right, its tip at (x, y): steel broadhead, wooden shaft L long, red fletching."""
    c.rect(x - L, y - 1, x - 14, y + 1, WOOD[1])                       # shaft
    c.line(x - L, y - 1, x - 14, y - 1, WOOD[2], 1)
    for k in range(3):                                               # fletching: three swept vanes
        bx = x - L + 4 + k * 5
        c.polygon([(bx, y - 1), (bx - 8, y - 7), (bx - 3, y - 1)], FEATHER[1])
        c.polygon([(bx, y + 1), (bx - 8, y + 7), (bx - 3, y + 1)], FEATHER[0])
    c.line(x - L + 2, y - 6, x - L + 10, y - 2, FEATHER[2], 1)
    c.polygon([(x - 16, y - 7), (x, y), (x - 16, y + 7), (x - 12, y)], STEEL[1])   # broadhead
    c.polygon([(x - 14, y - 4), (x - 2, y), (x - 14, y)], STEEL[2])
    if glint:
        c.pixel(x - 6, y - 2, "#ffffff")


def charge():
    """The draw: the arrow nocked and pulled back, light gathering at its tip (8 frames)."""
    out = []
    for f in range(8):
        c = Canvas(S, S)
        pull = int(f * 1.5)
        _arrow(c, C + 26 - pull, C, 52, f % 2 == 0)
        g = 2 + f // 2                                               # the tip glows brighter as it is drawn
        c.ellipse(C + 26 - pull - g, C - g, C + 26 - pull + g, C + g, GOLD[2])
        c.pixel(C + 26 - pull, C, "#ffffff")
        c.outline(OUT)
        out.append(c)
    return out


FLAME = ("#7a1410", "#e0502a", "#ff9a2a", "#ffd860", "#fff6c8")


def _plume(c, x0, x1, y, w0, w1, f, dense=1.0, flat=None):
    """A blazing meteor plume from x0 (hot, narrow, w0) back to x1 (cool, wide, w1): speckled flame, white-yellow near
    the arrow to red at the end, ragged and flickering per frame (like Mưa thiên thạch's tail)."""
    seed = 977 + f * 131
    span = max(1, x0 - x1)
    for x in range(x1, x0 + 1):
        k = (x0 - x) / span if flat is None else flat     # 0 at the arrow, 1 at the tail's end (flat: one heat, tiles)
        half = w0 + (w1 - w0) * k
        for yy in range(int(y - half), int(y + half) + 1):
            seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
            edge = abs(yy - y) / max(1.0, half)
            keep = (1.0 - k * 0.55) * (1.0 - edge * 0.6) * dense
            if (seed % 1000) / 1000.0 > keep:
                continue
            heat = k + edge * 0.5
            col = FLAME[4] if heat < 0.2 else FLAME[3] if heat < 0.45 else FLAME[2] if heat < 0.7 else FLAME[1] if heat < 0.95 else FLAME[0]
            c.pixel(x, yy, col)


def arrow():
    """In flight (the run moves and turns it), user 2026-12-03 ("phải hừng hực giống như thiên thạch"): the arrow
    ablaze, a dense meteor plume streaming back from its head, sparks flying off (4-frame loop)."""
    out = []
    for f in range(4):
        c = Canvas(S, S)
        tip = C + 40
        _plume(c, tip - 10, 0, C, 3, 13, f)
        _arrow(c, tip, C, 50, f % 2 == 0)
        _plume(c, tip - 4, tip - 30, C, 2, 6, f + 7, 0.8)   # flames licking the shaft itself
        for q in range(5):                                   # sparks flung off
            seed = (q * 37 + f * 11) % 23
            c.pixel(tip - 20 - seed * 2, C - 14 + (q * 7 + f * 3) % 28, FLAME[3])
        c.outline(OUT)
        out.append(c)
    return out


def tail():
    """One 96 px stretch of the blazing streak the arrow leaves (the run lays it along the path behind the arrow and
    fades it): a ragged band of meteor flame (4-frame loop)."""
    out = []
    for f in range(4):
        c = Canvas(S, S)
        _plume(c, S - 1, 0, C, 9, 9, f, 1.1, flat=0.35)
        out.append(c)
    return out


BASE, TIER = tierkit2.split(NAME)
_HB = {"hitbox": {"shape": "circle", "center": [float(C), float(C)], "radius": 6.0, "inner": 0.0, "active": [0, 0]}}   # the beam's damage is the run's line, not these
ANIM = tierkit2.tierize([("charge", charge(), 10.0, True, _HB),
                         ("arrow", arrow(), 16.0, True, {"hitbox": {"shape": "circle", "center": [float(C + 34), float(C)], "radius": 10.0, "inner": 0.0, "active": [0, 3]}}),
                         ("tail", tail(), 16.0, True, _HB)], TIER)

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=(float(C), float(C)), preview_scale=2, gif_scale=2)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
