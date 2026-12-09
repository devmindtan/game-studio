#!/usr/bin/env python3
"""Family generator for Mưa phi tiêu (Sát thủ; replaces Lốc phi tiêu, which spun round the hero like Lốc dao, user
2026-12-03). drop: one shuriken falls spinning from above (lead-in), bites into the ground with a spark (hit frames
3-4), stays stuck a moment and fades; the run rains many of them over a crowd for the skill's time.
Ref: "rain of blades" area skills (a cloud of small projectiles over a zone, each its own small hit); avoid an orbit.
Tiers by tierkit2 (shuriken-rain, -ii .. -v). Chạy: gamekit art run shuriken-rain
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
RED = "#c8304a"
S = 64
C = S // 2
G = C + 10            # where it lands (the anchor)


_, T = tierkit2.split(NAME)                  # 0..4 = I..V (user 2026-12-09: "chưa thấy sự khác biệt giữa các cấp")
GOLD = ("#7a5418", "#e0a838", "#fff0b0")
BLADE = GOLD if T >= 4 else STEEL
R = 7 + (1 if T >= 2 else 0) + (1 if T >= 4 else 0)   # III bigger, V bigger still


def star(c, x, y, r, spin, pal=None):
    """A four-point throwing star seen from above, turned by spin (rad), a red-wrapped hub."""
    pal = pal or BLADE
    pts = []
    for k in range(8):
        a = spin + k * math.pi / 4
        rr = r if k % 2 == 0 else r * 0.35
        pts.append((int(round(x + math.cos(a) * rr)), int(round(y + math.sin(a) * rr))))
    c.polygon(pts, pal[1])
    for k in range(0, 8, 2):                             # lit edge on each blade
        a = spin + k * math.pi / 4
        c.line(int(x), int(y), int(x + math.cos(a) * r * 0.9), int(y + math.sin(a) * r * 0.9), pal[2], 1)
    c.ellipse(int(x - 2), int(y - 2), int(x + 2), int(y + 2), RED)


def drop():
    out, masks = [], []
    for f in range(12):
        c = Canvas(S, S)
        if f <= 2:                                       # falling from above, spinning, a motion streak behind
            y = G - 30 + f * 12
            if T >= 1:                                   # II: two after-images trail it
                for g, back in enumerate((16, 9)):
                    star(c, C, y - back, R - 3 + g, f * 0.9 - 0.5 * (2 - g), ("#3a4458", "#6a7690", "#9aa6bc"))
            else:
                c.line(C, y - 14, C, y - 4, STEEL[1], 1)
            star(c, C, y, R, f * 0.9)
        elif f <= 4:                                     # it bites in: sparks
            if T >= 3:                                   # IV: the ground cracks in an X where it bites
                for sx in (-1, 1):
                    c.line(C - 9 * sx, G - 2, C + 9 * sx, G + 4, "#3a2a1a", 1)
            star(c, C, G - 2, R, 0.4)
            n, arc = (12, 2 * math.pi) if T >= 4 else ((9, math.pi) if T >= 2 else (6, math.pi))
            for k in range(n):                           # III: more sparks, further; V: a full ring
                a = math.pi + k * arc / (n - 1 if arc < 6 else n)
                d = 6 + (f - 3) * (8 if T >= 2 else 5)
                col = "#ffe8a0" if T < 4 else ("#fff0b0" if k % 2 else "#e0a838")
                c.pixel(int(C + math.cos(a) * d), int(G + math.sin(a) * d * 0.5), col)
                if T >= 2:
                    c.pixel(int(C + math.cos(a) * (d - 2)), int(G + math.sin(a) * (d - 2) * 0.5), col)
        elif f <= 9:                                     # stuck in the ground, tilted, a small crack
            c.line(C - 6, G + 2, C + 6, G + 2, "#3a2a1a", 1)
            if T >= 3:
                for sx in (-1, 1):
                    c.line(C - 9 * sx, G - 2, C + 9 * sx, G + 4, "#3a2a1a", 1)
            star(c, C, G - 2, R, 0.4)
        else:                                            # fades: a glint, then gone
            if f == 10:
                c.pixel(C + 2, G - 5, "#ffffff")
                c.ellipse(C - 2, G - 4, C + 2, G, BLADE[1])
        c.outline(OUT)
        out.append(c)
        masks.append(mask_disk(S, S, C, G - 2, 14 if 3 <= f <= 4 else 0))
    return out, masks


BASE, TIER = tierkit2.split(NAME)
_D, _M = drop()
ANIM = tierkit2.tierize([("drop", FxFrames(_D, _M), 14.0, False,
                          {"hitbox": {"shape": "circle", "center": [float(C), float(G - 2)], "active": [3, 4]}})], TIER)

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=(float(C), float(G)), preview_scale=3, gif_scale=3)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
