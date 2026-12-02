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
S = 112   # 2026-12-03: room for the heavy dive impact (the bird stays the same size)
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


def dive():
    """The stoop (user 2026-12-03: "bay từ trên trời chéo xuống"): wings folded back, the hawk a dart pointing down
    and to the right, talons forward, speed streaks trailing up-left; 4 frames, the streaks flicker."""
    out = []
    for f in range(4):
        c = Canvas(S, S)
        ux, uy = 0.7071, 0.7071                          # heading: down-right
        px, py = -uy, ux
        for k in range(5):                               # speed streaks behind
            o = (k - 2) * 4 + (1 if (k + f) % 2 else -1)
            ln = 18 + ((k * 7 + f * 3) % 10)
            x0, y0 = C - ux * 12 + px * o, C - uy * 12 + py * o
            c.line(int(x0), int(y0), int(x0 - ux * ln), int(y0 - uy * ln), L if k % 2 else M, 1)
        for side, col in ((1, D), (-1, M)):              # folded wings: long swept triangles
            c.polygon([(int(C + px * 3 * side), int(C + py * 3 * side)),
                       (int(C - ux * (16 + SPAN) + px * (7 + SPAN // 3) * side), int(C - uy * (16 + SPAN) + py * (7 + SPAN // 3) * side)),
                       (int(C - ux * 6 + px * 2 * side), int(C - uy * 6 + py * 2 * side))], col)
        c.polygon([(int(C - ux * 12 + px * 3), int(C - uy * 12 + py * 3)), (int(C + ux * 8 + px * 4), int(C + uy * 8 + py * 4)),
                   (int(C + ux * 12), int(C + uy * 12)), (int(C + ux * 8 - px * 4), int(C + uy * 8 - py * 4)),
                   (int(C - ux * 12 - px * 3), int(C - uy * 12 - py * 3))], M)     # body
        c.line(int(C - ux * 8), int(C - uy * 8), int(C + ux * 8), int(C + uy * 8), L, 2)
        hx, hy = C + ux * 13, C + uy * 13                # head and hooked beak
        c.ellipse(int(hx - 4), int(hy - 4), int(hx + 4), int(hy + 4), L)
        c.polygon([(int(hx + ux * 3 - px * 2), int(hy + uy * 3 - py * 2)), (int(hx + ux * 8), int(hy + uy * 8)),
                   (int(hx + ux * 3 + px * 2), int(hy + uy * 3 + py * 2))], BEAK)
        c.pixel(int(hx + px * 1), int(hy + py * 1) - 1, OUT)
        for side in (1, -1):                             # talons thrust forward
            tx, ty = C + ux * 6 + px * 5 * side, C + uy * 6 + py * 5 * side
            c.line(int(tx), int(ty), int(tx + ux * 7), int(ty + uy * 7), BEAK, 1)
        if GLOW:
            c.line(int(C - ux * 30), int(C - uy * 30), int(C - ux * 14), int(C - uy * 14), GLOW, 2)
        c.outline(OUT)
        out.append(c)
    return out


def strike(R):
    """The dive lands (user 2026-12-03: "sát thương cực lớn"; must not look like Quạ bóng's rakes): a white flash, a
    shock ring running out to R, a crater with the talon print pressed in, dust and spinning feathers, then it settles."""
    out = []
    for f in range(12):
        c = Canvas(S, S)
        if f == 1:
            c.ellipse(C - 16, C - 12, C + 16, C + 12, "#ffffff")
        if 2 <= f <= 7:                                  # a dust cloud thrown up where it hit
            r = int(8 + (R * 0.55) * (f - 2) / 5)
            c.ellipse(C - r, C - int(r * 0.7), C + r, C + int(r * 0.7), "#8a7a62" if f < 6 else "#6a5a48")
            c.ellipse(C - r + 4, C - int(r * 0.7) + 2, C + r - 6, C, "#b0a080" if f < 6 else "#8a7a62")
        if 1 <= f <= 6:                                  # the shock ring, thick and bright
            r = int(12 + (R - 12) * (f - 1) / 5)
            for k in range(int(r * 6) + 8):
                a = k * math.tau / (int(r * 6) + 8)
                for j in range(5 if f < 4 else 3):
                    c.pixel(int(C + math.cos(a) * (r - j)), int(C + math.sin(a) * (r - j) * 0.7), "#ffffff" if j == 0 else "#ffd860" if j < 3 else "#e0601a")
        if 1 <= f <= 9:                                  # a crater and the talon print pressed in (not the crow's rakes)
            c.ellipse(C - 14, C - 8, C + 14, C + 8, "#3a2a1a")
            c.ellipse(C - 10, C - 5, C + 10, C + 4, "#24180e")
            for sx in (-6, 6):                           # two feet, three toes forward and one back each
                for a, ln in ((-2.2, 9), (-1.57, 10), (-0.9, 9), (1.57, 6)):
                    x1, y1 = C + sx + math.cos(a) * ln, C + math.sin(a) * ln * 0.7
                    c.line(C + sx, C, int(x1), int(y1), "#ffd860" if f < 4 else BEAK, 2)
        if 3 <= f <= 10:                                 # feathers spun off the impact
            for k in range(6 + (SPAN - 8)):
                a = k * math.tau / (6 + (SPAN - 8)) + 0.5
                d = 14 + (f - 3) * (R / 6)
                x, y = C + math.cos(a) * d, C + math.sin(a) * d * 0.7 - (f - 3) * 2
                ax, ay = math.cos(a + f * 0.6) * 3, math.sin(a + f * 0.6) * 3
                c.line(int(x - ax), int(y - ay), int(x + ax), int(y + ay), L if k % 2 else M, 2)
        if f >= 2:                                       # dust and feathers flung out
            n = 10 + (SPAN - 8) * 2
            for k in range(n):
                a = k * math.tau / n + 0.3
                d = 10 + (f - 2) * (R / 7)
                if d < C - 3:
                    x, y = int(C + math.cos(a) * d), int(C + math.sin(a) * d * 0.7) - (f - 2)
                    c.ellipse(x - 1, y - 1, x + 1, y + 1, (M if k % 2 else D) if f < 10 else D)
        c.outline(OUT)
        out.append(c)
    return out


R = 34 + (SPAN - 8) * 4
_ST = strike(R)
ANIM = [("fly", fly(), 10.0, True, {"hitbox": {"shape": "circle", "center": [C, C], "active": [0, 3], "radius": 8.0, "inner": 0.0}}),
        ("strike", FxFrames(_ST, [mask_disk(S, S, C, C, R if 1 <= k <= 6 else 0) for k in range(12)]), 12.0, False,
         {"hitbox": {"shape": "circle", "center": [C, C], "active": [1, 6]}}),
        ("dive", dive(), 14.0, True, {"hitbox": {"shape": "circle", "center": [C + 8, C + 8], "active": [0, 3], "radius": 8.0, "inner": 0.0}})]

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=(float(C), float(C)), preview_scale=2, gif_scale=2)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
