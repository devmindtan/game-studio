#!/usr/bin/env python3
"""Lôi tiễn redesign (user 2026-12-08: "thiết kế lại lôi tiễn nhìn nó giống sét đánh của pháp sư"): three directions,
none with a zigzag bolt from the sky (that is the Pháp sư's Sét đánh). Same frame, anchor and hit frames (4-7) as
thunder-arrow, so the chosen one drops into archer-kit2 as is.

lt-dir1  Tên dẫn sét: a big arrow wrapped in sparks dives in at a slant, sticks, arcs crawl out along the ground.
lt-dir2  Mũi tên quang điện: the arrow is light itself, a straight beam wake; it lands as a chevron flash.
lt-dir3  Tên sấm nổ: the arrow sticks, a crackling sphere swells round it, arcs inside, then pops.
Chạy: gamekit art run <tên>
"""
TIER_FILE = globals().get("TIER_FILE", __file__)
import json
import math
import random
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
from fxkit import FxFrames, mask_disk  # noqa: E402

NAME = HERE.name
OUT = "#14111c"
WOOD = ("#4a2a14", "#8a5a2a")
FEATHER = ("#c8c2d0", "#e04a3a")
ZAP = ("#3a3a8a", "#6a9aff", "#c8e8ff", "#ffffff")
GOLD = "#ffe27a"
R = 26
W, H = 2 * R + 24, 120
C, G = W // 2, H - 22


def _arrow_slant(c, tip, ang, ln, head=ZAP, glow=True):
    """An arrow with its tip at [tip], pointing along [ang], [ln] px long: shaft, fletching, a big glowing head."""
    dx, dy = math.cos(ang), math.sin(ang)
    tx, ty = tip
    bx, by = tx - dx * ln, ty - dy * ln
    if glow:
        c.line(int(bx), int(by), int(tx - dx * 6), int(ty - dy * 6), ZAP[1], 4)
    c.line(int(bx), int(by), int(tx - dx * 6), int(ty - dy * 6), WOOD[1], 2)
    nx, ny = -dy, dx
    c.polygon([(int(tx - dx * 8 + nx * 4), int(ty - dy * 8 + ny * 4)), (int(tx), int(ty)),
               (int(tx - dx * 8 - nx * 4), int(ty - dy * 8 - ny * 4))], head[2])
    c.line(int(tx - dx * 6), int(ty - dy * 6), int(tx - 1 * dx), int(ty - dy), head[3], 1)
    for s in (-1, 1):
        c.line(int(bx + nx * 3 * s), int(by + ny * 3 * s), int(bx + dx * 5), int(by + dy * 5), FEATHER[1], 1)


def _spark_wrap(c, tip, ang, ln, f, rng):
    dx, dy = math.cos(ang), math.sin(ang)
    nx, ny = -dy, dx
    for k in range(0, ln, 5):
        s = 3 if (k // 5 + f) % 2 else -3
        x, y = tip[0] - dx * k + nx * s, tip[1] - dy * k + ny * s
        c.pixel(int(x), int(y), ZAP[3] if rng.random() < 0.5 else ZAP[2])


def _arc(c, x0, y0, x1, y1, rng, col=ZAP[2], core=ZAP[3], steps=4, jit=3):
    pts = [(x0, y0)]
    for i in range(1, steps):
        t = i / steps
        pts.append((x0 + (x1 - x0) * t + rng.randint(-jit, jit), y0 + (y1 - y0) * t + rng.randint(-jit, jit)))
    pts.append((x1, y1))
    for a, b in zip(pts, pts[1:]):
        c.line(int(a[0]), int(a[1]), int(b[0]), int(b[1]), col, 2)
        c.line(int(a[0]), int(a[1]), int(b[0]), int(b[1]), core, 1)


def dir1():
    out = []
    ang = math.radians(62)                       # dives in from the upper left
    for f in range(14):
        rng = random.Random(f * 7 + 1)
        c = Canvas(W, H)
        if f <= 3:
            t = (f + 1) / 4
            tip = (C - 30 * (1 - t), 8 + (G - 8) * t)
            _arrow_slant(c, tip, ang, 30)
            _spark_wrap(c, tip, ang, 30, f, rng)
            c.ellipse(C - 7, G - 3, C + 7, G + 3, ZAP[1], fill=False)
        else:
            k = f - 4
            _arrow_slant(c, (C, G), ang, 22, glow=k <= 5)           # stuck, half in the ground
            rr = int(R * min(1.0, (k + 1) / 3.0)) if k <= 6 else int(R * max(0.0, 1 - (k - 6) / 4))
            if k <= 6:
                c.ellipse(C - 4, G - 2, C + 4, G + 2, ZAP[3])
            for j in range(6):                                       # arcs crawl out along the ground
                a = j * math.tau / 6 + 0.3
                if rr > 4:
                    _arc(c, C, G, C + math.cos(a) * rr, G + math.sin(a) * rr * 0.5, rng,
                         col=ZAP[2] if k <= 5 else ZAP[1], core=ZAP[3] if k <= 5 else ZAP[2])
            if k <= 1:
                c.ellipse(C - 10, G - 5, C + 10, G + 5, ZAP[2], fill=False)
        c.outline(OUT)
        out.append(c)
    return out


def dir2():
    out = []
    for f in range(14):
        rng = random.Random(f * 11 + 3)
        c = Canvas(W, H)
        if f <= 3:
            tip = G * (f + 1) // 4
            top = max(0, tip - 46)
            c.line(C, top, C, tip - 8, ZAP[1], 5)                     # straight light wake, no zigzag
            c.line(C, top + 6, C, tip - 8, ZAP[2], 3)
            c.line(C, top + 14, C, tip - 8, ZAP[3], 1)
            c.polygon([(C - 7, tip - 12), (C, tip), (C + 7, tip - 12), (C, tip - 7)], ZAP[2])   # a light arrowhead
            c.polygon([(C - 4, tip - 10), (C, tip - 2), (C + 4, tip - 10)], ZAP[3])
            c.ellipse(C - 7, G - 3, C + 7, G + 3, ZAP[1], fill=False)
        else:
            k = f - 4
            s = min(1.0, (k + 1) / 2.5) if k <= 5 else max(0.0, 1 - (k - 5) / 4)
            w = int(R * s)
            if w > 3:                                                  # chevron flash pointing down
                for o, col in ((0, ZAP[1]), (3, ZAP[2]), (6, ZAP[3])):
                    c.line(C - w + o, G - w // 2 - 4, C, G - 2 - o // 2, col, 3)
                    c.line(C + w - o, G - w // 2 - 4, C, G - 2 - o // 2, col, 3)
                c.ellipse(C - w, G - w // 3, C + w, G + w // 3, ZAP[1] if k > 2 else ZAP[2], fill=k <= 2)
            for j in range(8):                                         # sparks fly up and out
                a = math.pi + j * math.pi / 7
                d = 6 + k * 4
                if k <= 8:
                    c.pixel(int(C + math.cos(a) * d), int(G + math.sin(a) * d * 0.8), ZAP[3] if j % 2 else GOLD)
        c.outline(OUT)
        out.append(c)
    return out


def dir3():
    out = []
    for f in range(14):
        rng = random.Random(f * 5 + 9)
        c = Canvas(W, H)
        if f <= 3:
            tip = 10 + f * (G - 10) // 3
            _arrow_slant(c, (C, tip), math.pi / 2, 26)
            c.ellipse(C - 7, G - 3, C + 7, G + 3, ZAP[1], fill=False)
        else:
            k = f - 4
            _arrow_slant(c, (C, G), math.pi / 2, 16, glow=False)
            r = int(R * min(1.0, (k + 1) / 3.0)) if k <= 6 else 0
            cy = G - r // 2
            if r > 3:                                                   # the crackling sphere
                c.ellipse(C - r, cy - r, C + r, cy + r, ZAP[0], fill=True)
                c.ellipse(C - r + 3, cy - r + 3, C + r - 3, cy + r - 3, ZAP[1], fill=True)
                c.ellipse(C - r // 2, cy - r // 2 - 3, C + r // 3, cy - r // 4, ZAP[2], fill=True)
                for j in range(3):
                    a0 = rng.random() * math.tau
                    a1 = a0 + math.pi * (0.6 + rng.random() * 0.6)
                    _arc(c, C + math.cos(a0) * r * 0.8, cy + math.sin(a0) * r * 0.8,
                         C + math.cos(a1) * r * 0.8, cy + math.sin(a1) * r * 0.8, rng, steps=5, jit=4)
            elif k > 6:                                                 # it pops: a ring of sparks
                d = R + (k - 6) * 4
                for j in range(12):
                    a = j * math.tau / 12
                    c.pixel(int(C + math.cos(a) * d * 0.9), int(G - R // 2 + math.sin(a) * d * 0.7),
                            ZAP[3] if k < 10 else ZAP[1])
        c.outline(OUT)
        out.append(c)
    return out


MAKERS = {"lt-dir1": dir1, "lt-dir2": dir2, "lt-dir3": dir3}

if __name__ == "__main__":
    fr = MAKERS[NAME]()
    fr = FxFrames(fr, [mask_disk(W, H, C, G, R if 4 <= k <= 7 else 0) for k in range(len(fr))])
    anim = [("burst", fr, 12.0, False, {"hitbox": {"shape": "circle", "center": [C, G], "radius": float(R), "active": [4, 7]}})]
    export(HERE, NAME, anim, anchor=(float(C), float(G)), preview_scale=2, gif_scale=2)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
