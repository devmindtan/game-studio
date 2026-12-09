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


def _fx_part(name):
    """Frames + pivot of an imported PVFX Foundry (CC0 1.0) effect in sprites/<name>/fx/ (gamekit art fx import)."""
    from PIL import Image
    d = HERE.parent / name / "fx"
    m = json.loads((d / "fx.json").read_text())[name]
    sh = Image.open(d / f"{name}.png").convert("RGBA")
    fr = [sh.crop(((i % m["cols"]) * m["w"], (i // m["cols"]) * m["h"],
                   (i % m["cols"] + 1) * m["w"], (i // m["cols"] + 1) * m["h"])) for i in range(m["n"])]
    return fr, (m["px"], m["py"])


def _put(c, part, i, x, y, gold=False):
    fr, (px, py) = part
    if not 0 <= i < len(fr):
        return
    im = fr[i]
    if gold:   # V: the white-blue core turns gold-white
        im = im.copy()
        px_ = im.load()
        for yy in range(im.height):
            for xx in range(im.width):
                r, g, b, a = px_[xx, yy]
                if a and b > r + 20:
                    lum = (r + g + b) // 3
                    px_[xx, yy] = (min(255, lum + 60), min(255, lum + 30), max(0, lum - 90), a)
    c.img.alpha_composite(im, (int(x - px), int(y - py)))


def _bolt_arrow(c, tip, ln, col):
    ang = math.radians(62)
    dx, dy = math.cos(ang), math.sin(ang)
    nx, ny = -dy, dx
    tx, ty = tip
    bx, by = tx - dx * ln, ty - dy * ln
    c.line(int(bx), int(by), int(tx - dx * 8), int(ty - dy * 8), col[1], 5)
    c.line(int(bx), int(by), int(tx - dx * 8), int(ty - dy * 8), WOOD[1], 3)
    c.polygon([(int(tx - dx * 11 + nx * 6), int(ty - dy * 11 + ny * 6)), (int(tx), int(ty)),
               (int(tx - dx * 11 - nx * 6), int(ty - dy * 11 - ny * 6))], col[2])
    c.line(int(tx - dx * 9), int(ty - dy * 9), int(tx - dx), int(ty - dy), col[3], 2)
    for s in (-1, 1):
        c.line(int(bx + nx * 5 * s), int(by + ny * 5 * s), int(bx + dx * 7), int(by + dy * 7), FEATHER[1], 2)


def thunder_arrow(tier=0):
    """Lôi tiễn, direction A of the 2026-12-09 redesign (user picked ta-dir-a over ta-dir-b): the arrow dives and
    sticks, thick PVFX Foundry (CC0 1.0) lightning pieces answer it (sprites ta-fx-strike/clap/field/cloud).
    Each tier adds one piece: I flash + crackling ring; II + the sky strike; III + a storm field; IV + a second
    strike; V + a storm cloud and a gold core. The hit circle is the same at every tier (R): looks only."""
    R = 26
    W, H = 132, 168
    C, G = W // 2, H - 26
    ZAPA = ("#3a3a8a", "#6a9aff", "#c8e8ff", "#ffffff")
    GOLDA = ("#8a5a10", "#ffb030", "#ffe070", "#fff6c0")
    col = GOLDA if tier >= 4 else ZAPA
    strike, clap, field, cloud = (_fx_part(n) for n in ("ta-fx-strike", "ta-fx-clap", "ta-fx-field", "ta-fx-cloud"))
    out = []
    for f in range(14):
        c = Canvas(W, H)
        k = f - 4
        if tier >= 2 and k >= -2 and f <= 11:      # III+: the storm field hums under the target
            _put(c, field, f, C, G + 4)
        if tier >= 4 and f <= 11:                  # V: the cloud gathers over it
            _put(c, cloud, f, C, 74)
        if f <= 3:
            p = (f + 1) / 4
            _bolt_arrow(c, (C - 40 * (1 - p), 6 + (G - 6) * p), 40, col)
        else:
            _bolt_arrow(c, (C, G), 32, col)
            if tier >= 1 and k <= 6:               # II+: the sky strike lands on the arrow
                _put(c, strike, k, C + 2, G, gold=tier >= 4)
            if tier >= 3 and k <= 8:               # IV+: a second strike one beat later
                _put(c, strike, k - 2, C - 14, G - 2, gold=tier >= 4)
            _put(c, clap, k + 1, C, G - 2, gold=tier >= 4)   # I+: the flash and the crackling ring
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
