#!/usr/bin/env python3
"""Family generator for the Cung thủ's second skill set (games/bach-ai design/gdd/skills-expansion.md, 2026-11-29).
One sprite per skill and tier (<name>, <name>-ii .. -v, tierkit2), picked by the folder name.

long-arrow      Tên xuyên: a long heavy arrow with a white wake (fly_right + 16 directions, a wave through the line).
fan-arrow       Tên quạt: a light arrow (fly_right + 16 directions); the game fans several out.
frost-arrow     Tên băng: an ice-tipped arrow trailing frost (fly_right + 16 directions).
land-mine       Mìn nổ: a buried mine with a blinking light (armed look, frames 0-3), then it blows (hit 4-7).
thunder-arrow   Lôi tiễn: Tên dẫn sét, an arrow dives in and arcs crawl along the ground (hit frames 4-7).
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


def _arrow_slant(c, tip, ang, ln, glow=True):
    """An arrow with its tip at [tip] pointing along [ang], [ln] px long: shaft, fletching, a big glowing head."""
    dx, dy = math.cos(ang), math.sin(ang)
    nx, ny = -dy, dx
    tx, ty = tip
    bx, by = tx - dx * ln, ty - dy * ln
    if glow:
        c.line(int(bx), int(by), int(tx - dx * 6), int(ty - dy * 6), ZAP[1], 4)
    c.line(int(bx), int(by), int(tx - dx * 6), int(ty - dy * 6), WOOD[1], 2)
    c.polygon([(int(tx - dx * 8 + nx * 4), int(ty - dy * 8 + ny * 4)), (int(tx), int(ty)),
               (int(tx - dx * 8 - nx * 4), int(ty - dy * 8 - ny * 4))], ZAP[2])
    c.line(int(tx - dx * 6), int(ty - dy * 6), int(tx - dx), int(ty - dy), ZAP[3], 1)
    for s in (-1, 1):
        c.line(int(bx + nx * 3 * s), int(by + ny * 3 * s), int(bx + dx * 5), int(by + dy * 5), FEATHER[1], 1)


def _arc(c, x0, y0, x1, y1, rng, col, core, steps=4, jit=3):
    pts = [(x0, y0)]
    for i in range(1, steps):
        t = i / steps
        pts.append((x0 + (x1 - x0) * t + rng.randint(-jit, jit), y0 + (y1 - y0) * t + rng.randint(-jit, jit)))
    pts.append((x1, y1))
    for a, b in zip(pts, pts[1:]):
        c.line(int(a[0]), int(a[1]), int(b[0]), int(b[1]), col, 2)
        c.line(int(a[0]), int(a[1]), int(b[0]), int(b[1]), core, 1)


def _fork(c, x0, y0, x1, y1, rng, col, core, branch, spark):
    """A ground arc from (x0,y0) to (x1,y1); [branch]: a side fork off its middle; [spark]: a star at its end."""
    _arc(c, x0, y0, x1, y1, rng, col, core)
    if branch:
        mx, my = x0 + (x1 - x0) * 0.55, y0 + (y1 - y0) * 0.55
        a = math.atan2(y1 - y0, x1 - x0) + rng.choice((-0.9, 0.9))
        ln = math.hypot(x1 - x0, y1 - y0) * 0.45
        _arc(c, mx, my, mx + math.cos(a) * ln, my + math.sin(a) * ln * 0.6, rng, col, core, steps=2, jit=2)
    if spark:
        c.pixel(int(x1), int(y1), "#ffffff")
        for ox, oy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            c.pixel(int(x1) + ox, int(y1) + oy, core)


def _sky_bolt(c, x, y_top, y_bot, rng, col, core, width):
    """A bolt from the sky straight down onto (x, y_bot), zig-zagging."""
    pts, y = [(x + rng.randint(-4, 4), y_top)], y_top
    while y < y_bot - 10:
        y += rng.randint(8, 13)
        pts.append((x + rng.randint(-6, 6), min(y, y_bot - 6)))
    pts.append((x, y_bot))
    for a, b in zip(pts, pts[1:]):
        c.line(int(a[0]), int(a[1]), int(b[0]), int(b[1]), col, width + 2)
    for a, b in zip(pts, pts[1:]):
        c.line(int(a[0]), int(a[1]), int(b[0]), int(b[1]), core, width)


def _cloud(c, cx, y, w, f):
    """A storm cloud: a dark lumpy band with a lit underside (tier V)."""
    for k in range(5):
        bx = cx - w // 2 + k * w // 4
        r = 7 + (k % 2) * 3
        c.ellipse(bx - r, y - r // 2 + (k % 2), bx + r, y + r // 2 + 2, "#2a2440")
    c.line(cx - w // 2, y + 5, cx + w // 2, y + 5, "#4a4270", 1)
    if f % 3 == 0:
        c.line(cx - w // 3, y + 6, cx + w // 4, y + 6, ZAP[2], 1)


def thunder_arrow(tier=0):
    """Tên dẫn sét (user 2026-12-08 picked direction 1 of lt-dir*, the old sky bolt looked like the mage's Sét đánh):
    a big arrow wrapped in sparks dives in at a slant, sticks, and arcs crawl out along the ground.
    Tiers (user 2026-12-08: "không thấy gì khác biệt ngoài sáng sáng"): each tier adds a new part, no tierkit2 aura.
    I arrow + 6 arcs; II + a sky bolt on impact, 8 arcs; III forked arcs with sparks, scorched ground;
    IV bigger arrow coiled in sparks, an electric ring rolls out; V storm cloud, a double sky bolt,
    two rings, 12 forked arcs, a gold-white core."""
    import random
    R = 26   # the same hit radius at every tier: the game deals damage by this hitbox; tiers change the look only
    W, H = 2 * R + 24, 120
    C, G = W // 2, H - 22
    ang = math.radians(62)
    dx, dy = math.cos(ang), math.sin(ang)
    core = "#fff6c0" if tier >= 4 else ZAP[3]
    hot = "#ffe070" if tier >= 4 else ZAP[2]
    n_arcs = (6, 8, 8, 10, 12)[tier]
    ln = 30 + (6 if tier >= 3 else 0)
    out = []
    for f in range(14):
        rng = random.Random(f * 7 + 1)
        c = Canvas(W, H)
        if tier >= 4 and f <= 10:                                   # V: the storm gathers, then thins out
            _cloud(c, C, 9, (W // 2 + 8) if f <= 8 else W // 3, f)
        if f <= 3:
            t = (f + 1) / 4
            tip = (C - 30 * (1 - t), 8 + (G - 8) * t)
            _arrow_slant(c, tip, ang, ln)
            step = 3 if tier >= 3 else 5
            for k in range(0, ln, step):                           # sparks wrapped round the shaft (IV+: a coil)
                s = 3 if (k // step + f) % 2 else -3
                c.pixel(int(tip[0] - dx * k - dy * s), int(tip[1] - dy * k + dx * s), core if rng.random() < 0.5 else hot)
            c.ellipse(C - 7, G - 3, C + 7, G + 3, ZAP[1], fill=False)
        else:
            k = f - 4
            if tier >= 2 and k <= 7:                                 # III+: scorched ground under the strike
                c.ellipse(C - R + 6, G - (R - 6) // 2, C + R - 6, G + (R - 6) // 2, "#2a2228")
            if tier >= 1 and k <= 1:                                 # II+: the sky answers the arrow
                _sky_bolt(c, C, 18 if tier >= 4 else 0, G, rng, ZAP[1], core, 2 if tier >= 4 else 1)
                if tier >= 4:
                    _sky_bolt(c, C - 9, 18, G - 4, random.Random(f + 50), ZAP[1], hot, 1)
            _arrow_slant(c, (C, G), ang, ln - 8, glow=k <= 5)        # stuck in the ground
            rr = int(R * min(1.0, (k + 1) / 3.0)) if k <= 6 else int(R * max(0.0, 1 - (k - 6) / 4))
            if k <= 6:
                c.ellipse(C - 4, G - 2, C + 4, G + 2, core)
            if tier >= 3 and 1 <= k <= 6:                            # IV+: an electric ring rolls out
                for q in range(1 + (tier >= 4)):
                    r2 = int(R * (k - q * 2) / 6)
                    if r2 > 6:
                        c.ellipse(C - r2, G - r2 // 2, C + r2, G + r2 // 2, hot if q == 0 else ZAP[1], fill=False)
            if rr > 4:                                               # arcs crawl out along the ground
                for j in range(n_arcs):
                    a = j * math.tau / n_arcs + 0.3
                    live = k <= 5
                    _fork(c, C, G, C + math.cos(a) * rr, G + math.sin(a) * rr * 0.5, rng,
                          hot if live else ZAP[1], core if live else ZAP[2], tier >= 2 and k >= 1, tier >= 2 and live)
            if k <= 1:
                c.ellipse(C - 10, G - 5, C + 10, G + 5, hot, fill=False)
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
elif BASE == "thunder-arrow":   # each tier draws new parts (user 2026-12-08): no tierkit2 dress
    ANIM, ANCHOR = thunder_arrow(TIER)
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
