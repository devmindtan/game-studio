#!/usr/bin/env python3
"""Family generator for the skills whose cast changed on 2026-11-30 (each cast pattern belongs to one class) and
that borrowed another skill's art until now (user 2026-12-01: "thiết kế chỉnh chu hơn"). One sprite per skill and
tier (<name>, <name>-ii .. -v, tierkit2), picked by the folder name.

shield-slam  Khiên chấn (Kiếm sĩ): a shield drops onto the ground at the hero, a white impact flash, a steel shock
             ring runs out with ground cracks (hit frames 4-7). Ref: shield-raise-then-slam AoE (boss slam
             telegraphs), procedural shock ring (inner/outer band); avoid the old looping spin.
arcane-drop  Cầu phép rơi (Pháp sư): a violet warning ring on the ground, an arcane orb falls with a trail, then a
             violet splash (hit frames 7-9, telegraphed). Ref: survivors-like bombardment weapons (marker, then the strike).
combo-slash  Liên trảm (Kiếm sĩ, replaces Kiếm bay 2026-12-01: "Kiếm sĩ không thể có kĩ năng kiếm bay"): three quick
             cuts in a Z on the monster (top, diagonal, bottom), each a hit (rehit), then steel sparks. Ref: melee
             combo strings (3-hit sword chains in action roguelites): readable wind-up, short arcs, last cut heaviest.
crow-dive    Quạ bóng (Sát thủ): the shadow crow dives in from the upper left, three claw rakes, feathers scatter
             (hit frames 5-7). Ref: companion birds that fly to the target, not appear on it.
Chạy: gamekit art run <tên>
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
from fxkit import FxFrames, mask_disk  # noqa: E402

NAME = HERE.name
OUT = "#14111c"
STEEL = ("#4a5468", "#9aa6bc", "#e8eef8")
SHIELD = "#3a5aa0"
GOLD = ("#c98a2a", "#f2c14e")
DUST = ("#6a5a48", "#9a8a70")
ARC = ("#3a1a6a", "#7a3ad0", "#b07aff", "#e8d8ff")
CROW = ("#1a1024", "#3a2450", "#6a4a90")
RAKE = ("#8a1a3a", "#e04a6a", "#ffd0dc")


def _shield(c, x, y, r):
    c.ellipse(int(x - r), int(y - r * 0.8), int(x + r), int(y + r * 0.8), STEEL[0])
    c.ellipse(int(x - r + 3), int(y - r * 0.8 + 3), int(x + r - 3), int(y + r * 0.8 - 3), SHIELD)
    c.ellipse(int(x - 3), int(y - 3), int(x + 3), int(y + 3), GOLD[1])
    c.line(int(x - r + 5), int(y - r * 0.4), int(x - r * 0.3), int(y - r * 0.7), STEEL[2], 1)


def _ring(c, cx, cy, r, w, col, squash=0.55):
    """A flat ground ring (an ellipse band) of radius r and width w."""
    for k in range(int(r * 6) + 12):
        a = k * math.tau / (int(r * 6) + 12)
        for j in range(w):
            rr = r - j
            if rr > 0:
                c.pixel(int(cx + math.cos(a) * rr), int(cy + math.sin(a) * rr * squash), col)


def shield_slam():
    R = 88
    W, H = 2 * R + 16, 2 * R + 16
    C = W // 2
    out, masks = [], []
    for f in range(13):
        c = Canvas(W, H)
        if f <= 2:                                            # the shield drops onto the ground
            _shield(c, C, C - 56 + f * 18, 26)
        elif f == 3:                                          # impact: white flash under the shield
            c.ellipse(C - 36, C - 18, C + 36, C + 18, STEEL[2])
            _shield(c, C, C - 4, 26)
        elif f <= 8:
            g = (f - 3) / 5.0
            r = 16 + (R - 16) * g
            _ring(c, C, C, r, max(3, 12 - f), STEEL[1])        # the shock ring runs out
            _ring(c, C, C, r - 2, 2, STEEL[2])
            _ring(c, C, C, r - 12, 2, "#6a86c8")
            for k in range(8):                                # ground cracks
                a = k * math.tau / 8 + 0.3
                r1 = min(r - 8, 14 + 40 * g)
                c.line(int(C + math.cos(a) * 10), int(C + math.sin(a) * 6), int(C + math.cos(a) * r1),
                       int(C + math.sin(a) * r1 * 0.55), DUST[0], 1)
            for k in range(10):                               # dust kicked up on the ring
                a = k * math.tau / 10 + f
                c.pixel(int(C + math.cos(a) * (r + 3)), int(C + math.sin(a) * (r + 3) * 0.55) - (f - 3), DUST[1])
            if f <= 6:
                _shield(c, C, C - 4, 26)
        else:                                                 # the ring thins out
            for k in range(0, 60, 3 if f < 11 else 6 if f < 12 else 10):
                a = k * math.tau / 60
                c.pixel(int(C + math.cos(a) * (R - 2)), int(C + math.sin(a) * (R - 2) * 0.55), STEEL[1])
        c.outline(OUT)
        out.append(c)
        masks.append(mask_disk(W, H, C, C, (16 + (R - 16) * (f - 3) / 5.0) if 4 <= f <= 7 else 0))
    return [("burst", FxFrames(out, masks), 14.0, False,
             {"hitbox": {"shape": "circle", "center": [float(C), float(C)], "radius": float(R), "active": [4, 7]}})], \
        (float(C), float(C))


def arcane_drop():
    W, H = 72, 160
    gx, gy = W // 2, H - 22                                   # where it lands (the anchor)
    out, masks = [], []
    for f in range(15):
        c = Canvas(W, H)
        if f <= 7:                                            # the warning ring on the ground
            _ring(c, gx, gy, 18 + (f % 2), 1, ARC[2] if f % 2 else ARC[1], squash=0.5)
        if 1 <= f <= 6:                                       # the orb falls with a trail
            y = 8 + (gy - 8) * (f / 7.0) ** 1.6
            for t in range(1, 6):
                c.ellipse(gx - 4 + t // 2, int(y - t * 8) - 3, gx + 4 - t // 2, int(y - t * 8) + 3, ARC[1])
            c.ellipse(gx - 8, int(y) - 8, gx + 8, int(y) + 8, ARC[1])
            c.ellipse(gx - 5, int(y) - 5, gx + 5, int(y) + 5, ARC[2])
            c.ellipse(gx - 2, int(y) - 4, gx + 2, int(y), ARC[3])
        elif f == 7:                                          # impact flash
            c.ellipse(gx - 16, gy - 10, gx + 16, gy + 10, ARC[3])
        elif f <= 11:                                         # the violet splash and sparks
            g = (f - 7) / 4.0
            _ring(c, gx, gy, 10 + 22 * g, 3, ARC[2], squash=0.5)
            _ring(c, gx, gy, 6 + 18 * g, 2, ARC[1], squash=0.5)
            for k in range(8):
                a = -math.pi * (k + 0.5) / 8
                d = 8 + 26 * g
                c.pixel(int(gx + math.cos(a) * d), int(gy + math.sin(a) * d), ARC[3])
                c.pixel(int(gx + math.cos(a) * (d - 3)), int(gy + math.sin(a) * (d - 3)), ARC[2])
        else:
            for k in range(0, 24, 3 if f < 14 else 6):
                a = k * math.tau / 24
                c.pixel(int(gx + math.cos(a) * 30), int(gy + math.sin(a) * 15), ARC[1])
        c.outline(OUT)
        out.append(c)
        masks.append(mask_disk(W, H, gx, gy, 26 if 7 <= f <= 9 else 0))
    return [("burst", FxFrames(out, masks), 14.0, False,
             {"hitbox": {"shape": "circle", "center": [float(gx), float(gy)], "radius": 26.0, "active": [7, 9]}})], \
        (float(gx), float(gy))


def _crow(c, x, y, flap, scale=1.0):
    s = scale
    c.ellipse(int(x - 7 * s), int(y - 4 * s), int(x + 7 * s), int(y + 4 * s), CROW[1])    # body
    c.ellipse(int(x + 4 * s), int(y - 5 * s), int(x + 10 * s), int(y + 1 * s), CROW[1])  # head
    c.pixel(int(x + 8 * s), int(y - 3 * s), RAKE[1])                                      # red eye
    c.line(int(x + 10 * s), int(y - 2 * s), int(x + 14 * s), int(y), "#c9a65a", 1)        # beak
    up = -9 if flap else 3
    c.line(int(x - 2 * s), int(y - 2 * s), int(x - 12 * s), int(y + up * s), CROW[2], 2)  # wings
    c.line(int(x + 1 * s), int(y - 2 * s), int(x - 6 * s), int(y + (up - 3) * s), CROW[0], 2)
    c.line(int(x - 7 * s), int(y), int(x - 14 * s), int(y + 3 * s), CROW[0], 1)          # tail


def crow_dive():
    W, H = 112, 112
    C = W // 2
    out, masks = [], []
    for f in range(13):
        c = Canvas(W, H)
        if f <= 4:                                            # the dive from the upper left
            t = f / 4.0
            x, y = 18 + (C - 10 - 18) * t, 18 + (C - 18 - 18) * t
            for k in range(1, 4):                             # shadow streaks behind it
                c.line(int(x - k * 9), int(y - k * 9), int(x - k * 9 + 4), int(y - k * 9 + 4), CROW[2], 2)
            _crow(c, x, y, f % 2 == 0, 1.8)
        elif f <= 7:                                          # three claw rakes across the target
            _crow(c, C + 18, C - 26, f % 2 == 0, 1.8)
            for k in range(3):
                o = (k - 1) * 7
                n = (f - 4) / 3.0
                x0, y0 = C - 18 + o, C - 18
                c.line(x0, y0, int(x0 + 36 * n), int(y0 + 36 * n), RAKE[1], 3)
                c.line(x0 + 1, y0, int(x0 + 1 + 32 * n), int(y0 + 32 * n), RAKE[2], 1)
        else:                                                 # it flies off, feathers fall
            g = (f - 7) / 5.0
            _crow(c, C + 20 + 18 * g, C - 28 - 18 * g, f % 2 == 0, 1.8)
            for k in range(5):
                c.line(C - 12 + k * 6, int(C - 4 + 12 * g + (k % 2) * 4), C - 9 + k * 6, int(C - 2 + 12 * g + (k % 2) * 4),
                       CROW[2], 1)
        c.outline(OUT)
        out.append(c)
        masks.append(mask_disk(W, H, C, C, 22 if 5 <= f <= 7 else 0))
    return [("burst", FxFrames(out, masks), 14.0, False,
             {"hitbox": {"shape": "circle", "center": [float(C), float(C)], "radius": 22.0, "active": [5, 7]}})], \
        (float(C), float(C))


def _cut(c, x0, y0, x1, y1, n, w, bulge=14):
    """A crescent sword cut swept n (0..1) of the way from (x0, y0) to (x1, y1): bowed by bulge px, thick in the
    middle and thin at both tips; dark rim, steel body, white edge on the outer side."""
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / L, dx / L                      # the side the arc bows to
    steps = 48
    pts = []
    for i in range(int(steps * n) + 1):
        t = i / steps
        bow = math.sin(t * math.pi)
        pts.append((x0 + dx * t + nx * bulge * bow, y0 + dy * t + ny * bulge * bow,
                    max(0.8, w * 0.5 * bow * (0.5 + 0.5 * t))))   # widest past the middle: the cut accelerates
    for layer, col, grow, off in ((0, STEEL[0], 1.5, -1.0), (1, STEEL[1], 0.0, 0.0), (2, STEEL[2], -0.6, 0.8)):
        for x, y, r in pts:
            rr = r + grow
            if rr >= 0.5:
                cx, cy = x + nx * off * r * 0.6, y + ny * off * r * 0.6
                c.ellipse(int(cx - rr), int(cy - rr), int(cx + rr), int(cy + rr), col)


def combo_slash():
    W = H = 112
    C = W // 2
    cuts = (((C - 34, C - 20), (C + 34, C - 24), 4),    # 1: top, left to right
            ((C + 30, C - 18), (C - 30, C + 18), 5),    # 2: the diagonal back
            ((C - 36, C + 22), (C + 36, C + 18), 7))    # 3: bottom, the heaviest
    out, masks = [], []
    for f in range(13):
        c = Canvas(W, H)
        for k, (a, b, w) in enumerate(cuts):            # cut k swings on frames 2k..2k+1, lingers one frame thinner
            g = f - 1 - 2 * k                           # frame 0 is the lead-in glint
            if 0 <= g <= 2:
                _cut(c, a[0], a[1], b[0], b[1], min(1.0, (g + 1) / 2.0), w if g < 2 else max(2, w - 3))
        if f == 0:                                      # lead-in: the blade glints where the combo starts
            x, y = C - 34, C - 20
            c.polygon([(x - 6, y), (x, y - 2), (x + 6, y), (x, y + 2)], STEEL[2])
            c.polygon([(x, y - 6), (x + 2, y), (x, y + 6), (x - 2, y)], STEEL[2])
        if 6 <= f <= 7:                                 # the finishing flash where the last cut lands
            L = 14 if f == 6 else 9                     # a four-point glint, not a blob
            x, y = C + 30, C + 18
            c.polygon([(x - L, y), (x, y - 3), (x + L, y), (x, y + 3)], STEEL[2])
            c.polygon([(x, y - L), (x + 3, y), (x, y + L), (x - 3, y)], STEEL[2])
        if f >= 7:                                      # steel sparks fly off
            g = (f - 7) / 5.0
            for k in range(8):
                a = k * math.tau / 8 + 0.4
                d = 10 + 34 * g
                if f < 12 or k % 2:
                    c.line(int(C + math.cos(a) * d), int(C + math.sin(a) * d), int(C + math.cos(a) * (d + 4)),
                           int(C + math.sin(a) * (d + 4)), GOLD[1] if k % 2 else STEEL[2], 1)
        c.outline(OUT)
        out.append(c)
        masks.append(mask_disk(W, H, C, C, 36 if 1 <= f <= 6 else 0))
    return [("burst", FxFrames(out, masks), 14.0, False,
             {"hitbox": {"shape": "circle", "center": [float(C), float(C)], "radius": 36.0, "active": [1, 6]}})], \
        (float(C), float(C))


MAKERS = {"shield-slam": shield_slam, "arcane-drop": arcane_drop, "crow-dive": crow_dive, "combo-slash": combo_slash}
BASE, TIER = tierkit2.split(NAME)   # <name>, <name>-ii .. -v: the I..V looks (tierkit2)
ANIM, ANCHOR = MAKERS[BASE]()
ANIM = tierkit2.tierize(ANIM, TIER)

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=ANCHOR, preview_scale=2, gif_scale=2)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
