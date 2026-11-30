#!/usr/bin/env python3
"""Family generator for the Cung thủ's companion hawk (hawk-pet-i .. hawk-pet-v, design/rogue-kits.md, 2026-11-26).
fly: a 4-frame wing beat seen from the side, facing right (the run flips it); strike: the claw rake where it dives
(12 frames, hit mask on the hit frames). Each tier: bigger wingspan, plumage from brown to gold, tier V trails light.
Chạy: gamekit art run hawk-pet-i
"""
TIER_FILE = globals().get("TIER_FILE", __file__)
# tier: [wing span, body (dark, mid, light), beak / claw, glow or None]
TIERS = {"hawk-pet-i": [8, ("#3a2414", "#6a4020", "#a8703a"), "#f2c14e", None],
         "hawk-pet-ii": [9, ("#3a2414", "#7a4a26", "#c08a4a"), "#f2c14e", None],
         "hawk-pet-iii": [10, ("#2a2a3a", "#5a5a70", "#a0a8c0"), "#fff4b0", None],
         "hawk-pet-iv": [11, ("#3a2a10", "#a87020", "#e8c060"), "#ffffff", "#fff4b0"],
         "hawk-pet-v": [12, ("#7a4a10", "#e0a030", "#fff0a0"), "#ffffff", "#ffffff"]}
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
_V = TIERS[HERE.name]
sys.path.insert(0, str(_ws() / "tools/gamekit/pipeline"))
sys.path.insert(0, str(Path(TIER_FILE).resolve().parents[2] / "lib"))
from spritekit import Canvas  # noqa: E402
from fxkit import FxFrames, mask_disk  # noqa: E402
from sheet import export  # noqa: E402

NAME = HERE.name
S = 64
C = S // 2
OUT = "#14111c"
SPAN, (D, M, L), BEAK, GLOW = _V


def _wing(c, x, y, tip_dx, tip_dy, spread, far):
    """One wing from the shoulder (x, y) to its tip (x + tip_dx, y + tip_dy): a covert block, then four primaries
    fanned out like fingers (spread px apart), lit on top; the far wing is a shade darker."""
    top, mid, low = (M, D, D) if far else (L, M, D)
    ex, ey = x + tip_dx, y + tip_dy
    c.polygon([(x - 3, y), (x + 3, y - 1), (round(x + tip_dx * 0.6) + 2, round(y + tip_dy * 0.6)),
               (round(x + tip_dx * 0.6) - 3, round(y + tip_dy * 0.6) + 2)], mid)
    for k in range(4):                                   # primaries, longest at the front
        off = (k - 1.5) * spread
        fx, fy = round(ex - off * 0.35 - k * 1.5), round(ey + off)
        bx, by = round(x + tip_dx * 0.55), round(y + tip_dy * 0.55)
        c.line(bx - 1 - k, by + 1, fx, fy, low, 3)
        c.line(bx - 1 - k, by, fx, fy, top if k < 2 else mid, 1)
    c.line(x - 2, y - 1, round(x + tip_dx * 0.55), round(y + tip_dy * 0.55), top, 2)   # the leading edge, lit


def bird(c, x, y, beat):
    """The hawk side-on facing right, centre (x, y), redrawn 2026-11-30 (user: "chim ưng thiết kế kì vậy"): a full
    body with a pale streaked belly, a fanned tail, a light head with an eye stripe and a hooked beak, and broad
    wings with four finger primaries; beat 0..3 = wings up, level, down, level."""
    w = SPAN * 2 + 6                                     # wing length grows by tier
    pose = [(-6, -w), (-w // 2 - 4, -6), (-6, w // 2 + 2), (-w // 2 - 4, -6)][beat]
    if GLOW:
        for k in range(1, 5):
            c.pixel(x - 18 - k * 3, y + 1 + (k % 2), GLOW)
    _wing(c, x + 1, y - 2, pose[0] + 4, pose[1] + (2 if beat != 2 else -2), 3, True)    # far wing, behind
    c.polygon([(x - 17, y - 2), (x - 9, y - 1), (x - 9, y + 3), (x - 17, y + 5), (x - 19, y + 2)], D)   # tail fan
    c.line(x - 18, y, x - 10, y + 1, M, 1)
    c.line(x - 18, y + 3, x - 10, y + 2, M, 1)
    c.ellipse(x - 13, y - 4, x + 8, y + 4, M)                                         # body, long and lean
    c.ellipse(x - 8, y + 1, x + 6, y + 4, L)                                          # pale belly
    for k in range(3):
        c.pixel(x - 5 + k * 4, y + 2 + (k % 2), D)                                    # belly streaks
    c.ellipse(x + 5, y - 8, x + 13, y, L)                                             # head, small
    c.line(x + 7, y - 5, x + 12, y - 5, D, 1)                                         # eye stripe
    c.pixel(x + 10, y - 6, OUT)
    c.pixel(x + 10, y - 7, "#ffffff")
    c.polygon([(x + 12, y - 6), (x + 17, y - 4), (x + 15, y - 1), (x + 12, y - 3)], BEAK)   # hooked beak
    c.pixel(x + 15, y - 2, D)
    c.line(x - 2, y + 5, x - 1, y + 8, BEAK, 1)                                       # tucked talons
    c.line(x + 2, y + 5, x + 3, y + 8, BEAK, 1)
    _wing(c, x - 1, y - 1, pose[0], pose[1], 4, False)                                # near wing, in front


def fly():
    out = []
    for f in range(4):
        c = Canvas(S, S)
        bird(c, C, C + (1 if f % 2 else 0), f)
        c.outline(OUT)
        out.append(c)
    return out


def strike(R):
    """Three claw rakes slash down across the target, sparks fly, fade."""
    out = []
    for f in range(12):
        c = Canvas(S, S)
        if f >= 1 and f <= 7:
            L_ = int(R * min(1.0, f / 2.0))
            for d in (-6, 0, 6):
                c.line(C - L_ // 2 + d, C - L_, C + L_ // 2 + d, C + L_ // 2, D, 3)
                c.line(C - L_ // 2 + d, C - L_, C + L_ // 2 + d, C + L_ // 2, BEAK if f < 4 else L, 1)
        if f >= 3:
            for k in range(6 + (SPAN - 8) * 2):
                a = k * math.tau / (6 + (SPAN - 8) * 2)
                d = 6 + (f - 3) * 3
                if d < C - 2:
                    c.pixel(int(C + math.cos(a) * d), int(C + math.sin(a) * d), BEAK if f < 9 else D)
        c.outline(OUT)
        out.append(c)
    return out


R = 18 + (SPAN - 8) * 2
_ST = strike(R)
ANIM = [("fly", fly(), 10.0, True, {"hitbox": {"shape": "circle", "center": [C, C], "active": [0, 3], "radius": 8.0, "inner": 0.0}}),
        ("strike", FxFrames(_ST, [mask_disk(S, S, C, C, R if 1 <= k <= 6 else 0) for k in range(12)]), 12.0, False,
         {"hitbox": {"shape": "circle", "center": [C, C], "active": [1, 6]}})]

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=(float(C), float(C)), preview_scale=2, gif_scale=2)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
