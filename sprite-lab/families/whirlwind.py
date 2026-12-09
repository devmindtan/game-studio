#!/usr/bin/env python3
"""Family generator for the whirlwind tiers (whirlwind-ii, whirlwind-iii, whirlwind-iv, whirlwind-v).

One file per skill family (review 2026-11-21: the tier gen.py files were copies that only differed in a
few numbers). Each tier folder's gen.py runs this file with its own __file__; TIERS holds the numbers that
change per tier. First tier's original notes:
whirlwind-ii: bậc II của whirlwind (bậc I là sprite whirlwind). Kế thừa bậc trước và thêm một ý
(lib/tierfx.py: II quầng sáng, III tia lửa, IV vỏ năng lượng, V tia sáng + lõi trắng). Chạy: gamekit art run whirlwind-ii
"""
TIER_FILE = globals().get("TIER_FILE", __file__)   # the tier folder's gen.py, set by its stub
TIERS = {"whirlwind-ii": [2], "whirlwind-iii": [3], "whirlwind-iv": [4], "whirlwind-v": [5]}
import sys
from pathlib import Path

def _ws():
    for p in Path(TIER_FILE).resolve().parents:
        if (p / "tools/gamekit/pipeline/spritekit.py").exists():
            return p
    raise SystemExit("no workspace")

HERE = Path(TIER_FILE).resolve().parent
_V = TIERS[HERE.name]   # this tier's numbers (the rest is shared by the family)
sys.path.insert(0, str(_ws() / "tools/gamekit/pipeline"))
sys.path.insert(0, str(HERE.parents[1] / "lib"))
from tierfx import build
from sheet import export

# Tier pieces (user 2026-12-09, like Lôi tiễn): one new PVFX Foundry (CC0 1.0) piece per tier, top-down round
# pieces only (the skill is a ring of blades seen from above); hit area stays the tier's own art (fxparts masks).
# Tier look (user 2026-12-09): PVFX pieces looked "tạp nham" next to these hand-drawn blades, so each tier
# draws MORE OF THE SAME WIND with the base sprite's own blade stroke and colours (sprites/whirlwind/gen.py):
# II extra outer gusts, III a counter-rotating outer ring of thin blades, IV wind slivers flung out, V four outer
# blades. Drawn under the tier's art; the hit area stays the art's own (fxparts masks), so reach is unchanged.
import math as _m
_D = 2
CORE, EDGE, WIND, WIND_D, INK = "#ffffff", "#e8f4ff", "#cfe8ff", "#7fa6c9", "#1b2a40"


def _blade(c, cx, cy, a_head, span, r0, r1, sign=1):
    """sprites/whirlwind/gen.py blade(): thick white head, thin steel tail. sign -1 turns the other way."""
    R = int(r1) + 2
    for y in range(int(cy) - R, int(cy) + R):
        for x in range(int(cx) - R, int(cx) + R):
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            r = _m.hypot(dx, dy)
            if not (r0 <= r <= r1):
                continue
            a = _m.degrees(_m.atan2(dy, dx)) % 360
            back = ((a_head - a) * sign) % 360
            if back > span:
                continue
            t = back / span
            if r < r0 + (r1 - r0) * (t ** 0.7):
                continue
            col = CORE if (r > r1 - 1.6 * _D and t < 0.7) else EDGE if t < 0.25 else WIND if t < 0.6 else WIND_D
            c.pixel(x, y, col)


def _gust(c, cx, cy, a, length, r, col_far=WIND_D):
    for d in range(length):
        rad = _m.radians(a - d)
        for w in range(_D):
            c.pixel(round(cx + _m.cos(rad) * (r + w)), round(cy + _m.sin(rad) * (r + w)), WIND if d < length * 0.6 else col_far)


def draw_tier(big, k, n, tier, ax, ay):
    from spritekit import Canvas
    c = Canvas(big.img.width, big.img.height)
    base = k * 360 / n
    if tier >= 2:   # II: two more outer gusts, between the base sprite's two
        for o in (90, 270):
            _gust(c, ax, ay, base + o + 60, 50, 21.5 * _D)
    if tier >= 3:   # III: an outer ring of thin blades turning the other way
        blades = (0, 90, 180, 270) if tier >= 5 else (0, 180)
        for o in blades:
            _blade(c, ax, ay, -base * 1.5 + o + 30, 70, 23.5 * _D, 27 * _D, sign=-1)
    if tier >= 4:   # IV: short wind slivers flung out past the rings
        for o in (45, 165, 285):
            _gust(c, ax, ay, base + o, 18, 29.5 * _D)
    big.img.alpha_composite(c.outline(INK).img)


PIECES = {"anim": "spin", "size": (128, 128), "at": (64, 64), "pieces": [], "draw": draw_tier}
if __name__ == "__main__":
    build(HERE, "whirlwind", _V[0], "#e8fff8", "#5fe0c0", export, pieces=PIECES)
    print("OK", HERE.name)
