#!/usr/bin/env python3
"""Family generator for the proc effects of the class buff cards (user 2026-12-01: "thiết kế chỉnh chu hơn": they
shared the old item "ward-*" sparkles or showed nothing). One "cast" animation each, drawn on the hero's body.

leaf-ward     Áo lá (Cung thủ, standing still): green leaves swirl up round the hero and settle into a ring.
hunt-pulse    Nhịp săn (Cung thủ, kills): a red hunter's mark (chevrons) pulses out twice.
prey-shroud   Săn mồi (Sát thủ, kills): a dark cloak of shadow closes round the hero, then thins.
shade-step    Bước ảnh (Sát thủ, dash): violet afterimage streaks behind the hero.
shade-reset   Ảnh tốc (Sát thủ, dash): a violet clock ring with its hand spinning back.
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
LEAF = ("#2a5a2a", "#4a9a3a", "#9ad05a")
HUNT = ("#7a1020", "#d0303a", "#ff9a9a")
SHADE = ("#1a0e28", "#3a2058", "#7a4ac0", "#d0b0ff")
S = 112
C = S // 2


def _leaf(c, x, y, a, col):
    dx, dy = math.cos(a) * 4, math.sin(a) * 4
    c.line(int(x - dx), int(y - dy), int(x + dx), int(y + dy), col, 3)
    c.pixel(int(x + dx), int(y + dy), LEAF[2])


def leaf_ward():
    out = []
    for f in range(12):
        c = Canvas(S, S)
        for k in range(8):
            a = k * math.tau / 8 + f * 0.45
            r = 30 - min(f, 8) * 0.8
            y = C + 26 - f * 4 + math.sin(a) * 8 if f < 8 else C + math.sin(a) * r * 0.5
            x = C + math.cos(a) * r
            if f < 11 or k % 2:
                _leaf(c, x, y, a + f, LEAF[1] if k % 2 else LEAF[0])
        c.outline(OUT)
        out.append(c)
    return out


def hunt_pulse():
    out = []
    for f in range(12):
        c = Canvas(S, S)
        for wave in (0, 5):
            g = (f - wave) / 6.0
            if 0 <= g <= 1:
                r = 10 + 34 * g
                col = HUNT[1] if g < 0.6 else HUNT[0]
                for k in range(4):                            # four chevrons point in at the hero
                    a = k * math.tau / 4 + math.pi / 4
                    x, y = C + math.cos(a) * r, C + math.sin(a) * r
                    for s in (-1, 1):
                        b = a + s * 0.5
                        c.line(int(x), int(y), int(x + math.cos(b) * 8), int(y + math.sin(b) * 8), col, 2)
        if f <= 3:
            c.ellipse(C - 4, C - 4, C + 4, C + 4, HUNT[2])
        c.outline(OUT)
        out.append(c)
    return out


def prey_shroud():
    out = []
    for f in range(12):
        c = Canvas(S, S)
        g = min(1.0, f / 5.0) if f <= 7 else 1.0 - (f - 7) / 5.0
        for k in range(14):                                   # shadow tongues closing round the body
            a = k * math.tau / 14 + f * 0.12
            r0 = 40 - 18 * g
            r1 = r0 + 10
            col = SHADE[1] if k % 2 else SHADE[2]
            if g > 0.05:
                c.line(int(C + math.cos(a) * r0), int(C + math.sin(a) * r0 * 1.2), int(C + math.cos(a) * r1),
                       int(C + math.sin(a) * r1 * 1.2), col, 3)
        c.outline(OUT)
        out.append(c)
    return out


def shade_step():
    out = []
    for f in range(12):
        c = Canvas(S, S)
        for k in range(5):                                    # afterimage streaks trailing left
            g = max(0.0, 1.0 - f / 10.0)
            if g <= 0:
                continue
            y = C - 20 + k * 10
            L = int((14 + k % 3 * 8) * g)
            x0 = C - 8 - f * 2
            c.line(x0 - L, y, x0, y, SHADE[2] if k % 2 else SHADE[3], 2)
        if f <= 4:                                            # the ghost outline of the hero
            c.ellipse(C - 18 - f * 3, C - 22, C - 2 - f * 3, C + 22, SHADE[1], fill=False)
        c.outline(OUT)
        out.append(c)
    return out


def shade_reset():
    out = []
    for f in range(12):
        c = Canvas(S, S)
        R = 34
        if f <= 9:
            for k in range(0, 48, 2):
                a = k * math.tau / 48
                c.pixel(int(C + math.cos(a) * R), int(C + math.sin(a) * R), SHADE[2])
            for k in range(12):                               # hour ticks
                a = k * math.tau / 12
                c.line(int(C + math.cos(a) * (R - 5)), int(C + math.sin(a) * (R - 5)), int(C + math.cos(a) * R),
                       int(C + math.sin(a) * R), SHADE[3], 1)
            a = -math.pi / 2 - f * math.tau / 8                # the hand spins back
            c.line(C, C, int(C + math.cos(a) * (R - 6)), int(C + math.sin(a) * (R - 6)), SHADE[3], 2)
            c.ellipse(C - 2, C - 2, C + 2, C + 2, SHADE[3])
        else:
            for k in range(0, 48, 6):
                a = k * math.tau / 48
                c.pixel(int(C + math.cos(a) * (R + (f - 9) * 3)), int(C + math.sin(a) * (R + (f - 9) * 3)), SHADE[2])
        c.outline(OUT)
        out.append(c)
    return out


MAKERS = {"leaf-ward": leaf_ward, "hunt-pulse": hunt_pulse, "prey-shroud": prey_shroud, "shade-step": shade_step,
          "shade-reset": shade_reset}

if __name__ == "__main__":
    export(HERE, NAME, [("cast", MAKERS[NAME](), 14.0, False, {})], anchor=(float(C), float(C)), preview_scale=2, gif_scale=2)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
