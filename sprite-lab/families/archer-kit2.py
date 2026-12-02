#!/usr/bin/env python3
"""Family generator for the Cung thủ's second skill set (games/bach-ai design/gdd/skills-expansion.md, 2026-11-29).
One sprite per skill and tier (<name>, <name>-ii .. -v, tierkit2), picked by the folder name.

long-arrow      Tên xuyên: a long heavy arrow with a white wake (fly_right + 16 directions, a wave through the line).
fan-arrow       Tên quạt: a light arrow (fly_right + 16 directions); the game fans several out.
frost-arrow     Tên băng: an ice-tipped arrow trailing frost (fly_right + 16 directions).
land-mine       Mìn nổ: a buried mine with a blinking light (armed look, frames 0-3), then it blows (hit 4-7).
thunder-arrow   Lôi tiễn: an arrow drops from the sky and a lightning bolt follows it down (hit frames 4-7).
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
from dirs16 import with_directions  # noqa: E402
from fxkit import FxFrames, mask_disk  # noqa: E402

NAME = HERE.name
OUT = "#14111c"
STEEL = ("#4a5468", "#9aa6bc", "#e8eef8")
WOOD = ("#4a2a14", "#8a5a2a")
FEATHER = ("#c8c2d0", "#e04a3a")
ICE = ("#2a4a7a", "#5a9ad8", "#9ee0ff", "#e8f8ff")
FIRE = ("#7a1410", "#e0502a", "#ff9a2a", "#fff2a0")
ZAP = ("#3a3a8a", "#6a9aff", "#c8e8ff", "#ffffff")


def _arrow(c, x0, x1, y, head, shaft=WOOD[1], fletch=FEATHER[1]):
    """An arrow along y from tail x0 to tip x1 (pointing right)."""
    c.line(x0, y, x1 - 5, y, shaft, 2 if x1 - x0 > 30 else 1)
    c.polygon([(x1 - 6, y - 3), (x1, y), (x1 - 6, y + 3)], head[1])
    c.line(x1 - 5, y, x1 - 1, y, head[2], 1)
    c.line(x0, y - 2, x0 + 4, y, fletch, 1)
    c.line(x0, y + 2, x0 + 4, y, fletch, 1)


def _flying(W, H, draw, tip_x, size):
    frames = []
    for f in range(4):
        c = Canvas(W, H)
        draw(c, f)
        c.outline(OUT)
        frames.append(c)
    hb = {"hitbox": {"shape": "rect", "center": [tip_x, H // 2], "active": [0, 3]}}
    out, anchor = with_directions([("fly_right", frames, 14.0, True, hb)], (float(tip_x), float(H // 2)), size)
    return [("fly",) + tuple(out[0][1:])] + out, anchor


def long_arrow():
    W, H = 64, 16
    C = H // 2

    def draw(c, f):
        for k in range(3):
            c.line(1 + (f * 4 + k * 6) % 12, C - 3 + k * 3, 16 + (f * 4 + k * 6) % 12, C - 3 + k * 3, "#ffffff" if k == 1 else STEEL[2], 1)
        _arrow(c, 14, 62, C, STEEL)
    return _flying(W, H, draw, 56, 128)


def fan_arrow():
    W, H = 36, 12
    C = H // 2

    def draw(c, f):
        c.pixel(2 + f % 2, C, STEEL[2])
        _arrow(c, 6, 34, C, STEEL, fletch="#3aa04a")
    return _flying(W, H, draw, 30, 72)


def frost_arrow():
    W, H = 44, 16
    C = H // 2

    def draw(c, f):
        for k in range(4):                                  # frost flakes falling off the trail
            c.pixel(3 + k * 5 + f % 2, C + (2 if (k + f) % 2 else -2), ICE[2] if k % 2 else ICE[3])
        _arrow(c, 10, 42, C, ICE, fletch=ICE[2])
        c.pixel(39, C - 2, ICE[3])
    return _flying(W, H, draw, 38, 88)


def land_mine(tier=0):
    """Mìn nổ (user 2026-12-03): the mine itself is the same at every tier (no tier dress, no white rim); only the
    blast grows: wider (R 34..58), more fire layers, more chunks and smoke, a darker crater. Frames 0-3: the buried
    mine, its light blinking (the run shows frame 3 while it waits); 4-7 the blast hits; then smoke and crater."""
    R = 34 + tier * 6
    S = 2 * R + 20
    C = S // 2
    out = []
    for f in range(16):
        c = Canvas(S, S)
        if f <= 3:                                           # buried: a steel lid, the light blinking
            c.ellipse(C - 9, C - 4, C + 9, C + 4, "#3a3448")
            c.ellipse(C - 7, C - 3, C + 7, C + 2, STEEL[0])
            c.ellipse(C - 2, C - 2, C + 2, C + 1, "#ff3a3a" if f % 2 else "#7a1410")
        else:
            if f >= 6:                                       # the crater, bigger with the blast
                cr = 10 + tier * 2
                c.ellipse(C - cr, C - cr // 2 + 2, C + cr, C + cr // 2 + 2, "#2a1e18")
                c.ellipse(C - cr + 4, C - cr // 2 + 4, C + cr - 4, C + cr // 2, "#14100c")
            if f == 4:                                       # the flash
                c.ellipse(C - R // 2, C - R // 3, C + R // 2, C + R // 3, FIRE[3])
            if 4 <= f <= 10:                                 # the fireball: rising, layered, breaking up
                g = min(1.0, (f - 3) / 2.5)
                r = R * g * (0.85 if f <= 8 else 0.7)
                lift = (f - 4) * (1 + tier // 2)
                for j in range(9 + tier * 2):
                    a = j * math.tau / (9 + tier * 2) + 0.4
                    d = r * (0.45 + 0.12 * (j % 2))
                    pr = int(r * (0.38 - 0.04 * (j % 3)))
                    x, y = int(C + math.cos(a) * d), int(C + math.sin(a) * d * 0.75) - lift
                    c.ellipse(x - pr, y - pr, x + pr, y + pr, FIRE[0] if f >= 9 else FIRE[1])
                    if f <= 8:
                        c.ellipse(x - pr // 2, y - pr // 2, x + pr // 2, y + pr // 2, FIRE[2])
                if f <= 7:
                    rc = int(r * (0.35 + 0.03 * tier))
                    c.ellipse(C - rc, C - rc - lift, C + rc, C + rc - lift, FIRE[3])
            if 4 <= f <= 8:                                  # the shock ring along the ground (orange, no white)
                rr = int(12 + (R - 10) * (f - 4) / 4)
                for k in range(int(rr * 6) + 8):
                    a = k * math.tau / (int(rr * 6) + 8)
                    for j in range(2 + (tier >= 2)):
                        c.pixel(int(C + math.cos(a) * (rr - j)), int(C + math.sin(a) * (rr - j) * 0.6), FIRE[2] if j == 0 else FIRE[1])
            if 5 <= f <= 12:                                 # dirt chunks thrown up and falling
                for k in range(8 + tier * 3):
                    a = k * math.tau / (8 + tier * 3) + 0.2
                    d = R * 0.7 + (f - 5) * (R / 10)   # from the fireball edge outward
                    if d < C - 3:
                        x = int(C + math.cos(a) * d)
                        y = int(C + math.sin(a) * d * 0.7 - 14 * math.sin(math.pi * min(1.0, (f - 5) / 7)) + (f - 5))
                        c.rect(x - 1, y - 1, x + 1, y + 1, "#7a5a3a" if k % 2 else "#4a3424")
            if f >= 9:                                       # smoke rolling up and thinning
                k = f - 9
                for j in range(5 + tier):
                    a = j * math.tau / (5 + tier) + k * 0.3
                    r2 = 7 + tier - k
                    if r2 > 1:
                        x, y = int(C + math.cos(a) * (8 + k * 3)), int(C - 8 - k * 3 + math.sin(a) * 4)
                        c.ellipse(x - r2, y - r2, x + r2, y + r2, "#5a5468" if j % 2 else "#3a3448")
        c.outline(OUT)
        out.append(c)
    out = FxFrames(out, [mask_disk(S, S, C, C, int(12 + (R - 10) * (k - 4) / 4) if 4 <= k <= 7 else 0) for k in range(len(out))])
    return [("burst", out, 12.0, False, {"hitbox": {"shape": "circle", "center": [C, C], "radius": float(R), "active": [4, 7]}})], (float(C), float(C))


def thunder_arrow():
    R = 26
    W, H = 2 * R + 24, 120
    C, G = W // 2, H - 22
    out = []
    for f in range(14):
        c = Canvas(W, H)
        if f <= 3:                                           # the arrow falls point down
            tip = 10 + f * (G - 10) // 3
            c.line(C, tip - 26, C, tip - 5, WOOD[1], 2)
            c.polygon([(C - 3, tip - 6), (C, tip), (C + 3, tip - 6)], ZAP[2])
            c.line(C - 2, tip - 26, C, tip - 22, FEATHER[1], 1)
            c.line(C + 2, tip - 26, C, tip - 22, FEATHER[1], 1)
            c.ellipse(C - 8, G - 3, C + 8, G + 3, ZAP[1], fill=False)          # where it will land
        else:
            k = f - 4
            c.line(C, G - 16, C, G - 2, WOOD[1], 2)                             # the arrow stuck in the ground
            if k <= 3:                                                          # the bolt
                x = C
                y = 0
                pts = [(x, y)]
                while y < G:
                    y += 10
                    x = C + ((y // 10 + k) % 3 - 1) * 5
                    pts.append((x, min(y, G)))
                for a, b in zip(pts, pts[1:]):
                    c.line(a[0], a[1], b[0], b[1], ZAP[1], 4)
                    c.line(a[0], a[1], b[0], b[1], ZAP[3], 2)
            rr = int(R * (min(1.0, (k + 1) / 2.0) if k <= 5 else max(0.0, 1.0 - (k - 5) / 4.0)))
            if rr > 2:
                c.ellipse(C - rr, G - rr // 2, C + rr, G + rr // 2, ZAP[1] if k <= 4 else ZAP[0], fill=k <= 2)
                if k <= 2:                                      # a white-hot core where the bolt hits
                    c.ellipse(C - rr * 2 // 3, G - rr // 3, C + rr * 2 // 3, G + rr // 3, ZAP[2])
                    c.ellipse(C - rr // 3, G - rr // 6, C + rr // 3, G + rr // 6, ZAP[3])
                for j in range(6):
                    a = j * math.tau / 6 + k * 0.5
                    c.pixel(int(C + math.cos(a) * (rr + 3)), int(G + math.sin(a) * (rr + 3) * 0.5), ZAP[2])
        c.outline(OUT)
        out.append(c)
    out = FxFrames(out, [mask_disk(W, H, C, G, R if 4 <= k <= 7 else 0) for k in range(len(out))])
    return [("burst", out, 12.0, False, {"hitbox": {"shape": "circle", "center": [C, G], "radius": float(R), "active": [4, 7]}})], \
        (float(C), float(G))


MAKERS = {"long-arrow": long_arrow, "fan-arrow": fan_arrow, "frost-arrow": frost_arrow, "land-mine": land_mine,
          "thunder-arrow": thunder_arrow}
BASE, TIER = tierkit2.split(NAME)   # <name>, <name>-ii .. -v: the I..V looks (tierkit2)
if BASE == "land-mine":   # its tiers change the blast, not the mine (user 2026-12-03): no tierkit2 dress
    ANIM, ANCHOR = land_mine(TIER)
else:
    ANIM, ANCHOR = MAKERS[BASE]()
    ANIM = tierkit2.tierize(ANIM, TIER)

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=ANCHOR, preview_scale=2, gif_scale=2)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
