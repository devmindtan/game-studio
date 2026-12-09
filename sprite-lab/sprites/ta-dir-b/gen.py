#!/usr/bin/env python3
"""ta-dir-b: study for the Lôi tiễn redesign (user 2026-12-09), direction B "mũi tên làm bằng sét".
The arrow is itself a thick bolt (3 px white core, blue rim) that zigzags down at a slant; on impact a rune seal
opens on the ground. Each tier changes the arrow and the seal: I one bolt-arrow + spark star; II forked fletching +
ground cracks; III three-pronged head + the seal's rune ring; IV the arrow splits into three on impact;
V a gold spear, a double seal and a light pillar. Chạy: gamekit art run ta-dir-b
"""
import math
import random
import sys
from pathlib import Path


def _workspace() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "tools/gamekit/pipeline/spritekit.py").exists():
            return parent
    raise SystemExit("Không tìm thấy tools/gamekit/pipeline")


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(_workspace() / "tools/gamekit/pipeline"))
sys.path.insert(0, str(HERE.parents[1] / "lib"))

from spritekit import Canvas  # noqa: E402
from sheet import export  # noqa: E402

NAME = "ta-dir-b"
W, H = 132, 168
C, G = W // 2, H - 26
OUT = "#14111c"
ZAP = ("#2a2a7a", "#4a7aff", "#a8d8ff", "#ffffff")
GOLD = ("#7a4a08", "#ffa020", "#ffe070", "#fffbe0")
N = 14


def bolt_line(c, pts, col, wide):
    for a, b in zip(pts, pts[1:]):
        c.line(int(a[0]), int(a[1]), int(b[0]), int(b[1]), col[1], wide + 2)
    for a, b in zip(pts, pts[1:]):
        c.line(int(a[0]), int(a[1]), int(b[0]), int(b[1]), col[3], wide)


def bolt_arrow(c, tip, ang, ln, col, t, seed):
    """A zigzag bolt for a shaft, a bright head; III+ three prongs, II+ forked fletching."""
    rng = random.Random(seed)
    dx, dy = math.cos(ang), math.sin(ang)
    nx, ny = -dy, dx
    tx, ty = tip
    pts = []
    for i in range(6):
        d = 12 + (ln - 12) * i / 5
        j = (4 if i % 2 else -4) + rng.randint(-1, 1)
        pts.append((tx - dx * d + nx * j * (0 < i < 5), ty - dy * d + ny * j * (0 < i < 5)))
    bolt_line(c, pts, col, 3 if t < 4 else 4)
    hw = 7 if t < 4 else 9
    heads = [0] if t < 2 else [-1, 0, 1]
    for h in heads:
        a2 = ang + h * 0.35
        ex, ey = math.cos(a2), math.sin(a2)
        hx, hy = tx - dx * 4 * abs(h), ty - dy * 4 * abs(h)
        c.polygon([(int(hx - ex * 14 + nx * hw), int(hy - ey * 14 + ny * hw)), (int(hx), int(hy)),
                   (int(hx - ex * 14 - nx * hw), int(hy - ey * 14 - ny * hw))], col[2])
        c.line(int(hx - ex * 12), int(hy - ey * 12), int(hx - ex), int(hy - ey), col[3], 2)
    bx, by = pts[-1]
    for s in ((-1, 1) if t < 1 else (-2, -1, 1, 2)):
        c.line(int(bx), int(by), int(bx - dx * 8 + nx * 5 * s), int(by - dy * 8 + ny * 5 * s), col[2], 2)


def seal(c, r, col, k, t):
    ry = r // 2
    c.ellipse(C - r, G - ry, C + r, G + ry, col[1], fill=False)
    c.ellipse(C - r + 1, G - ry + 1, C + r - 1, G + ry - 1, col[2], fill=False)
    if t >= 2:   # the rune ring: ticks around the seal that turn with k
        for i in range(8):
            a = i * math.tau / 8 + k * 0.2
            x, y = C + math.cos(a) * (r - 5), G + math.sin(a) * (ry - 3)
            c.rect(int(x) - 1, int(y) - 1, int(x) + 1, int(y) + 1, col[3])
    if t >= 4:
        r2 = r + 10
        c.ellipse(C - r2, G - r2 // 2, C + r2, G + r2 // 2, col[2], fill=False)


def star(c, x, y, r, col):
    c.ellipse(int(x - r * 0.6), int(y - r * 0.3), int(x + r * 0.6), int(y + r * 0.3), col[2])
    c.ellipse(int(x - r * 0.35), int(y - r * 0.18), int(x + r * 0.35), int(y + r * 0.18), col[3])
    for i in range(8):
        a = i * math.tau / 8
        rr = r if i % 2 == 0 else r // 2
        c.line(int(x), int(y), int(x + math.cos(a) * rr), int(y + math.sin(a) * rr * 0.7), col[3] if i % 2 == 0 else col[2], 3)


def tier(t):
    col = GOLD if t == 4 else ZAP
    ang = math.radians(64)
    ln = 46 + 6 * t
    out = []
    for f in range(N):
        c = Canvas(W, H)
        rng = random.Random(f * 13 + t)
        k = f - 4
        if f <= 3:
            p = (f + 1) / 4
            bolt_arrow(c, (C - 44 * (1 - p), 4 + (G - 4) * p), ang, ln, col, t, f)
        else:
            r = int(30 * min(1.0, (k + 1) / 3)) if k <= 7 else 0
            if t >= 4 and k <= 4:            # V: a light pillar over the seal
                for y in range(0, G, 6):
                    j = 2 if (y // 6 + k) % 2 else -2
                    c.rect(C - 8 + k + j, y, C + 8 - k + j, y + 6, col[1])
                    c.rect(C - 4 + j, y, C + 4 + j, y + 6, col[2])
                    c.rect(C - 1 + j, y, C + 1 + j, y + 6, col[3])
            if r > 6:
                seal(c, r, col, k, t)
            if t >= 1 and k <= 6:            # II+: cracks run out along the ground
                for i in range(6):
                    a = i * math.tau / 6 + 0.4
                    L = 10 + 4 * k
                    x1, y1 = C + math.cos(a) * L, G + math.sin(a) * L * 0.5
                    c.line(C, G, int(x1 + rng.randint(-2, 2)), int(y1), col[1], 3)
                    c.line(C, G, int(x1), int(y1), col[2], 1)
            if t >= 3 and 1 <= k <= 5:       # IV+: the arrow splits, two small bolt-arrows fly out
                for s in (-1, 1):
                    d = 10 + 8 * k
                    bolt_arrow(c, (C + s * d, G - 6 - 2 * k), math.radians(90 - s * 70), 22, col, 0, k + s)
            if k <= 7:
                bolt_arrow(c, (C, G), ang, ln - 10, col, t, 99)
            if k <= 2:
                star(c, C, G - 2, 22 + 4 * t - 4 * k, col)
        c.outline(OUT)
        out.append(c)
    return (f"tier-{t + 1}", out, 12.0, False, {})


ANIM = [tier(t) for t in range(5)]

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=(float(C), float(G)), preview_scale=2, gif_scale=2)
    print(f"OK {NAME}")
