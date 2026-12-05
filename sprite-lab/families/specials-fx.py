#!/usr/bin/env python3
"""Family generator for the class special cards (level milestone rewards) that hit monsters (user 2026-12-01:
"thiết kế chỉnh chu hơn": they borrowed a lightning bolt / a shared ring until now). One sprite each, no tiers
(a special card has one level).

arrow-drop    Mưa tên (Cung thủ): an arrow drops from the sky, sticks in the ground, a puff of dust. Anchor: the tip.
snipe-mark    Bắn tỉa (Cung thủ): a crosshair closes on the far monster, a white streak lands, a ring flash.
shadow-cut    Ám sát (Sát thủ): two crossing violet-black cuts (an X) with an afterimage, then shadow wisps.
knife-burst   Vòng dao (Sát thủ): eight daggers spin open on a ring with shadow arcs, a slash circle, sparks.
war-roar      Chiến hống (Kiếm sĩ): a jagged red-orange roar ring with dizzy stars (stun), unlike the round gold
              Tiếng hét chiến skill ring.
Refs (web, 2026-12-01): survivors-like FX packs (impact, shockwave), Vampire Survivors bombardment weapons.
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

NAME = HERE.name
OUT = "#14111c"
WOOD = ("#5a3a1e", "#8a5a2e")
STEEL = ("#6a7488", "#c8d2e4", "#ffffff")
FLETCH = ("#3a7a3a", "#7ac04a")
DUST = ("#7a6a54", "#b0a080")
SCOPE = ("#c0283a", "#ff6a6a", "#ffe0e0")
SHADE = ("#1a0e28", "#4a2470", "#9a5ae0", "#e0c8ff")
ROAR = ("#7a1a10", "#d0441c", "#ff9a3a", "#ffe08a")


def _hb(cx, cy, r, a0, a1):
    return {"hitbox": {"shape": "circle", "center": [float(cx), float(cy)], "radius": float(r), "active": [a0, a1]}}


def _arrow(c, x, y, slant):
    """An arrow standing point down with its tip at (x, y); slant leans the tail left."""
    tx, ty = int(x - slant), int(y - 52)
    c.line(tx, ty, int(x), int(y) - 8, WOOD[0], 4)                  # shaft
    c.line(tx + 1, ty, int(x) + 1, int(y) - 8, WOOD[1], 2)
    c.polygon([(int(x) - 5, int(y) - 11), (int(x) + 5, int(y) - 11), (int(x), int(y))], STEEL[1])   # head
    c.line(int(x), int(y) - 10, int(x), int(y) - 2, STEEL[2], 1)
    c.polygon([(tx - 6, ty - 2), (tx, ty + 10), (tx, ty - 4)], FLETCH[1])                         # fletching
    c.polygon([(tx + 6, ty - 2), (tx, ty + 10), (tx, ty - 4)], FLETCH[0])


def arrow_drop():
    W, H = 48, 140
    tx, ty = W // 2, H - 14                                   # the tip in the ground
    out = []
    for f in range(12):
        c = Canvas(W, H)
        if f <= 4:                                            # falling, a little slanted, with a speed line
            y = 60 + (ty - 60) * (f / 4.0)
            x = tx + 4 * (1 - f / 4.0)
            if f < 4:
                c.line(int(x - 10), int(y - 70), int(x - 4), int(y - 20), STEEL[2], 1)
            _arrow(c, x, y, 6)
        else:                                                 # stuck in the ground, quivering, dust
            q = (2 if f % 2 else -2) if f <= 7 else 0
            _arrow(c, tx, ty + 6, 6 + q)
            g = (f - 4) / 7.0
            if f <= 9:
                for k in range(7):
                    a = math.pi + k * math.pi / 6
                    d = 5 + 16 * g
                    c.ellipse(int(tx + math.cos(a) * d) - 1, int(ty + 2 + math.sin(a) * d * 0.4) - 1,
                              int(tx + math.cos(a) * d) + 1, int(ty + 2 + math.sin(a) * d * 0.4) + 1, DUST[1 if k % 2 else 0])
            c.ellipse(tx - 8, ty, tx + 8, ty + 5, DUST[0])
        c.outline(OUT)
        out.append(c)
    return [("burst", out, 14.0, False, _hb(tx, ty - 6, 14, 4, 6))], (float(tx), float(ty))


def snipe_mark():
    S = 72
    C = S // 2
    out = []
    for f in range(13):
        c = Canvas(S, S)
        if f <= 5:                                            # the crosshair closes in
            r = int(30 - f * 3.5)
            c.ellipse(C - r, C - r, C + r, C + r, SCOPE[1], fill=False)
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                c.line(C + dx * (r - 4), C + dy * (r - 4), C + dx * (r + 6), C + dy * (r + 6), SCOPE[0], 2)
        elif f <= 7:                                          # the shot lands: a white streak and a flash
            c.line(0, C - 2, C, C, STEEL[2], 2)
            c.ellipse(C - 10, C - 10, C + 10, C + 10, SCOPE[2])
            c.ellipse(C - 5, C - 5, C + 5, C + 5, STEEL[2])
        else:                                                 # a ring opens and fades
            r = 10 + (f - 7) * 5
            for k in range(0, 40, 2 if f < 11 else 4):
                a = k * math.tau / 40
                c.pixel(int(C + math.cos(a) * r), int(C + math.sin(a) * r), SCOPE[1])
        c.outline(OUT)
        out.append(c)
    return [("burst", out, 14.0, False, _hb(C, C, 12, 6, 7))], (float(C), float(C))


def shadow_cut():
    S = 80
    C = S // 2
    out = []
    for f in range(13):
        c = Canvas(S, S)
        n = min(1.0, f / 3.0)
        for k, (sx, sy) in enumerate(((-1, -1), (1, -1))):    # the X: two cuts, the second a frame later
            m = min(1.0, max(0.0, (f - k) / 3.0))
            if f <= 8 and m > 0:
                x0, y0 = C + sx * 26, C + sy * 26
                x1, y1 = int(x0 + (C - sx * 26 - x0) * m), int(y0 + (C + 26 - y0) * m)
                c.line(x0 + 3, y0 + 3, x1 + 3, y1 + 3, SHADE[1], 4)      # afterimage
                c.line(x0, y0, x1, y1, SHADE[2], 3)
                c.line(x0, y0, x1, y1, SHADE[3], 1)
        if f >= 6:                                            # shadow wisps rise
            g = (f - 6) / 6.0
            for k in range(6):
                x = C - 15 + k * 6
                c.line(x, int(C + 10 - 24 * g - (k % 2) * 6), x + 1, int(C + 6 - 24 * g - (k % 2) * 6), SHADE[1], 2)
        c.outline(OUT)
        out.append(c)
    _ = n
    return [("burst", out, 14.0, False, _hb(C, C, 18, 2, 5))], (float(C), float(C))


def _dagger(c, x, y, a, glint):
    """A small dagger lying along angle a with its tip at (x, y): steel blade, gold guard, dark grip."""
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    def at(t, w):
        return (int(round(x - ux * t + px * w)), int(round(y - uy * t + py * w)))
    c.polygon([at(0, 0), at(5, 3), at(14, 3), at(14, -3), at(5, -3)], STEEL[1])     # blade
    c.line(*at(2, 0), *at(13, 0), STEEL[2] if glint else STEEL[0], 1)               # fuller / glint
    c.line(*at(15, 5), *at(15, -5), "#c8a040", 2)                                    # guard
    c.line(*at(17, 0), *at(22, 0), SHADE[1], 3)                                      # grip
    c.pixel(*at(23, 0), SHADE[2])


def knife_burst():
    """Redesign 2026-12-05 (user: "thiết kế lại hiệu ứng vòng dao"): was 8 straight bars flying out. Now eight
    daggers lie tangent on a ring that spins open, each dragging a violet shadow arc, the ring flashes a slash
    circle at full size, then the daggers break into violet sparks."""
    S = 96
    C = S // 2
    N = 8
    out = []
    for f in range(12):
        c = Canvas(S, S)
        if f <= 1:                                              # crit spark: a violet star
            r = 5 + 4 * f
            for k in range(4):
                a = k * math.tau / 4 + math.pi / 4 * f
                c.line(C, C, int(C + math.cos(a) * r), int(C + math.sin(a) * r), SHADE[2], 2)
            c.ellipse(C - 3, C - 3, C + 3, C + 3, SHADE[3])
        if 1 <= f <= 8:
            g = min(1.0, (f - 1) / 5.0)
            d = 14 + 22 * (1 - (1 - g) ** 2)                    # ease out
            spin = 0.15 + f * 0.32
            for k in range(N):
                a = k * math.tau / N + spin
                for j in range(3, 9):                           # shadow arc behind the dagger
                    b = a - j * 0.09
                    col = SHADE[2] if j < 6 else SHADE[1]
                    c.pixel(int(C + math.cos(b) * d), int(C + math.sin(b) * d), col)
                    c.pixel(int(C + math.cos(b) * (d - 1)), int(C + math.sin(b) * (d - 1)), col)
                x, y = C + math.cos(a) * d, C + math.sin(a) * d
                _dagger(c, x, y, a + math.pi / 2, (k + f) % 3 == 0)
        if f in (6, 7):                                         # slash circle at full size
            r = 36 + (f - 6) * 3
            for i in range(90):
                b = i * math.tau / 90
                c.pixel(int(C + math.cos(b) * r), int(C + math.sin(b) * r), SHADE[3] if f == 6 else SHADE[2])
        if f >= 9:                                              # daggers break into sparks
            g = (f - 9) / 3.0
            for k in range(N):
                a = k * math.tau / N + 0.15 + 9 * 0.32
                for m in (-0.12, 0.12):
                    r = 37 + 5 * g + (m > 0) * 2
                    col = SHADE[3] if f == 9 else (SHADE[2] if f == 10 else SHADE[1])
                    c.pixel(int(C + math.cos(a + m) * r), int(C + math.sin(a + m) * r), col)
                    if f < 11:
                        sx, sy = int(C + math.cos(a + m) * r), int(C + math.sin(a + m) * r)
                        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                            c.pixel(sx + dx, sy + dy, col)
        c.outline(OUT)
        out.append(c)
    return [("burst", out, 14.0, False, _hb(C, C, 40, 2, 6))], (float(C), float(C))


def war_roar():
    R = 90
    S = 2 * R + 12
    C = S // 2
    out = []
    for f in range(13):
        c = Canvas(S, S)
        if f <= 7:
            g = min(1.0, (f + 1) / 6.0)
            for j, col in ((0, ROAR[1]), (6, ROAR[2]), (12, ROAR[3])):
                r = R * g - j
                if r > 6:
                    pts = []
                    for k in range(33):                       # a jagged ring: the roar
                        a = k * math.tau / 32
                        rr = r + (5 if k % 2 else -4)
                        pts.append((int(C + math.cos(a) * rr), int(C + math.sin(a) * rr)))
                    for p, q in zip(pts, pts[1:]):
                        c.line(p[0], p[1], q[0], q[1], col, 2 if j == 0 else 1)
        if 3 <= f:                                            # dizzy stars over the stunned ring
            for k in range(6):
                a = k * math.tau / 6 + f * 0.25
                x, y = int(C + math.cos(a) * R * 0.6), int(C + math.sin(a) * R * 0.6)
                if f < 12 or k % 2:
                    c.line(x - 3, y, x + 3, y, ROAR[3], 1)
                    c.line(x, y - 3, x, y + 3, ROAR[3], 1)
        c.outline(OUT)
        out.append(c)
    return [("burst", out, 14.0, False, _hb(C, C, R, 2, 6))], (float(C), float(C))


MAKERS = {"arrow-drop": arrow_drop, "snipe-mark": snipe_mark, "shadow-cut": shadow_cut, "knife-burst": knife_burst,
          "war-roar": war_roar}
ANIM, ANCHOR = MAKERS[NAME]()

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=ANCHOR, preview_scale=2, gif_scale=2)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
