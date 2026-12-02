#!/usr/bin/env python3
"""Family generator for the Pháp sư's second skill set (games/bach-ai design/gdd/skills-expansion.md, 2026-11-29).
One sprite per skill and tier (<name>, <name>-ii .. -v, tierkit2), picked by the folder name.

ice-spikes      Gai băng: a cluster of ice spikes ripping forward along the ground (fly_right + 16 directions, a wave).
arcane-orbs     Cầu phép xoay: three glowing arcane orbs circling the hero (looping "spin").
chain-bolt      Xích sét: a crackling ball of lightning (fly + 16 directions; the game bounces it between monsters).
fire-wall       Tường lửa: a row of flames rises, roars and sinks (hit frames 2-7); the game leaves burning ground.
black-hole      Hố đen: a dark core with a violet disc swirling in, then collapsing (hit frames 2-12; pulls monsters).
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
ICE = ("#2a4a7a", "#5a9ad8", "#9ee0ff", "#e8f8ff")
ARC = ("#2a1a5a", "#5a3ab8", "#8a7af0", "#d8d0ff")
ZAP = ("#3a3a8a", "#6a9aff", "#c8e8ff", "#ffffff")
FIRE = ("#7a1410", "#e0502a", "#ff9a2a", "#fff2a0")
VOID = ("#08040e", "#3a1660", "#7a3ab8", "#e0b8ff")


def _spike(c, x, base, h, w):
    c.polygon([(x - w, base), (x, base - h), (x + w, base)], ICE[1])
    c.line(x, base - h + 1, x - w // 2, base - 1, ICE[3], 1)
    c.pixel(x, base - h, "#ffffff")


def ice_spikes():
    W, H = 56, 36
    B = H - 8
    frames = []
    for f in range(4):
        c = Canvas(W, H)
        for k, (x, h) in enumerate([(8, 8), (16, 13), (24, 18), (32, 24), (41, 18), (48, 11)]):
            hh = h + (1 if (k + f) % 2 else 0)
            _spike(c, x, B, hh, 4)
        c.line(2, B + 1, W - 4, B + 1, ICE[0], 2)                      # frost on the ground
        for k in range(5):
            c.pixel(4 + (k * 11 + f * 3) % (W - 8), B + 3, ICE[2])
        c.outline(OUT)
        frames.append(c)
    hb = {"hitbox": {"shape": "rect", "center": [30, B - 10], "active": [0, 3]}}
    out, anchor = with_directions([("fly_right", frames, 12.0, True, hb)], (30.0, float(B - 10)), 96)
    return [("fly",) + tuple(out[0][1:])] + out, anchor


def _orb(c, x, y, r, f):
    c.ellipse(int(x - r - 2), int(y - r - 2), int(x + r + 2), int(y + r + 2), ARC[1])
    c.ellipse(int(x - r), int(y - r), int(x + r), int(y + r), ARC[2])
    c.ellipse(int(x - r // 2), int(y - r // 2), int(x + r // 2), int(y + r // 2), ARC[3])
    c.pixel(int(x - r // 2), int(y - r // 2), "#ffffff")
    if f % 2:
        c.pixel(int(x + r + 3), int(y), ARC[3])


def arcane_orbs():
    R, N = 38, 3
    S = 2 * R + 28
    C = S // 2
    out = []
    for f in range(12):
        c = Canvas(S, S)
        for k in range(N):
            a = f * math.tau / 12 + k * math.tau / N
            for t in range(1, 7):
                b = a - t * 0.07
                c.pixel(int(C + math.cos(b) * R), int(C + math.sin(b) * R), ARC[2] if t < 3 else ARC[1])
            _orb(c, C + math.cos(a) * R, C + math.sin(a) * R, 5, f + k)
        c.outline(OUT)
        out.append(c)
    return [("spin", out, 14.0, True, {"hitbox": {"shape": "circle", "center": [float(C), float(C)], "active": [0, 11],
                                                 "radius": float(R + 10), "inner": float(R - 10)}})], (float(C), float(C))


def chain_bolt():
    S = 28
    C = S // 2
    frames = []
    for f in range(4):
        c = Canvas(S, S)
        c.ellipse(C - 6, C - 6, C + 6, C + 6, ZAP[1])
        c.ellipse(C - 4, C - 4, C + 4, C + 4, ZAP[2])
        c.ellipse(C - 2, C - 2, C + 2, C + 2, ZAP[3])
        for k in range(4):                                          # little arcs crackling off
            a = k * math.tau / 4 + f * 0.7
            x1, y1 = C + math.cos(a) * 7, C + math.sin(a) * 7
            x2, y2 = C + math.cos(a + 0.4) * 11, C + math.sin(a + 0.4) * 11
            c.line(int(x1), int(y1), int(x2), int(y2), ZAP[2], 1)
        c.outline(OUT)
        frames.append(c)
    hb = {"hitbox": {"shape": "rect", "center": [C, C], "active": [0, 3]}}
    anims = [(n, frames, 16.0, True, dict(hb)) for n in ("fly", "fly_right", "fly_left", "fly_up", "fly_down")]
    anims += [("fly_%03d" % round(k * 22.5), frames, 16.0, True, dict(hb)) for k in range(16)]
    return anims, (float(C), float(C))


def _flame(c, x, base, h, f, k):
    w = 5
    sway = (1 if (f + k) % 2 else -1)
    c.polygon([(x - w, base), (x + sway, base - h), (x + w, base)], FIRE[1])
    c.polygon([(x - w + 2, base), (x + sway, base - int(h * 0.7)), (x + w - 2, base)], FIRE[2])
    c.polygon([(x - 1, base), (x + sway, base - int(h * 0.35)), (x + 1, base)], FIRE[3])


def fire_wall():
    """Tường lửa (user 2026-12-02: "phải ngang, tồn tại một khoảng thời gian, sát thương duy trì và thiêu đốt"; 2026-12-03:
    "cast theo hướng của quái vật… linh hoạt ngang dọc chéo"): a long low wall of flames laid ACROSS the way to the
    monster, so fly_<deg> (the direction to it, 8 ways) draws the strip square to <deg>; flames always rise upward.
    It burns as a loop the game keeps "duration" s, hitting every rehit s (a "line" hitbox turned with the strip)."""
    R = 72
    S = 192
    C = S // 2
    n = 8
    anims = []
    for deg in (0, 45, 90, 135, 180, 225, 270, 315):
        wa = math.radians(deg + 90)                                      # the wall's own axis
        ux, uy = math.cos(wa), math.sin(wa)
        px, py = -uy, ux
        out, masks = [], []
        for f in range(n):
            c = Canvas(S, S)
            def band(hw, col):
                c.polygon([(int(C - ux * R + px * hw), int(C - uy * R + py * hw)), (int(C + ux * R + px * hw), int(C + uy * R + py * hw)),
                           (int(C + ux * R - px * hw), int(C + uy * R - py * hw)), (int(C - ux * R - px * hw), int(C - uy * R - py * hw))], col)
            band(5, "#3a1810")                                           # the scorched strip
            band(2, FIRE[0])
            spots = sorted(range(15), key=lambda k: uy * (k - 7))        # back flames first (higher on screen)
            for k in spots:
                s_ = -R + 6 + k * (2 * R - 12) / 14
                x, y = int(C + ux * s_), int(C + uy * s_)
                h = 16 + ((k * 7 + f) % 5) * 4
                _flame(c, x, y + 2, h, f, k)
            for k in range(7):                                           # embers rising off it
                s_ = -R + 10 + k * (2 * R - 20) / 6
                c.pixel(int(C + ux * s_), int(C + uy * s_) - 26 - ((f * 3 + k * 5) % 12), FIRE[2 + (k % 2)])
            c.outline(OUT)
            out.append(c)
            m = Canvas(S, S)
            m.polygon([(int(C - ux * R + px * 12), int(C - uy * R + py * 12)), (int(C + ux * R + px * 12), int(C + uy * R + py * 12)),
                       (int(C + ux * R - px * 12), int(C + uy * R - py * 12)), (int(C - ux * R - px * 12), int(C - uy * R - py * 12))], "#ffffff")
            masks.append(m)
        anims.append(("fly_%03d" % deg, FxFrames(out, masks), 12.0, True,
                      {"hitbox": {"shape": "line", "center": [C, C], "dir_deg": float(deg + 90) % 360.0, "active": [0, n - 1]}}))
    return anims, (float(C), float(C))


def black_hole():
    """Hố đen (user 2026-12-02: "ngoài gây sát thương phải có lực hút quái vào trung tâm trong thời gian tồn tại"):
    opens, swirls for ~2.5 s (the game pulls monsters in and grinds them every rehit s), then collapses."""
    R = 40
    S = 2 * R + 20
    C = S // 2
    n = 8                                                           # a loop; the game keeps it "duration" s
    out = []
    for f in range(n):
        c = Canvas(S, S)
        if True:
            g = 1.0
            r = int(R * g)
            c.ellipse(C - r, int(C - r * 0.8), C + r, int(C + r * 0.8), VOID[0] if f % 2 else "#0e0818", fill=False)
            for k in range(4):                                      # four spiral arms swirling in
                for j in range(30):
                    t = j / 30
                    a = k * math.tau / 4 + t * 4.6 - f * math.tau / 16   # a quarter turn per loop: seamless
                    d = r * (1.0 - t * 0.85)
                    col = VOID[3] if j > 22 else VOID[2] if j > 8 else VOID[1]
                    c.ellipse(int(C + math.cos(a) * d) - 1, int(C + math.sin(a) * d * 0.8) - 1,
                              int(C + math.cos(a) * d) + 1, int(C + math.sin(a) * d * 0.8) + 1, col)
            core = max(4, int(11 * g))
            c.ellipse(C - core - 3, C - core - 3, C + core + 3, C + core + 3, VOID[2])
            c.ellipse(C - core, C - core, C + core, C + core, VOID[0])
            c.ellipse(C - 2, C - 2, C + 2, C + 2, "#000000")
        else:                                                       # it collapses with a flash and a last ring
            k = f - 32
            if k < 2:
                c.ellipse(C - 7 + k * 2, C - 7 + k * 2, C + 7 - k * 2, C + 7 - k * 2, "#ffffff")
            r = 12 + k * 8
            for j in range(0, 40, 1 if k < 2 else 2):
                a = j * math.tau / 40
                c.pixel(int(C + math.cos(a) * r), int(C + math.sin(a) * r * 0.8), VOID[3] if k < 2 else VOID[2])
        c.outline(OUT)
        out.append(c)
    out = FxFrames(out, [mask_disk(S, S, C, C, R) for _ in range(len(out))])
    return [("burst", out, 12.0, True, {"hitbox": {"shape": "circle", "center": [C, C], "radius": float(R), "active": [0, n - 1]}})], (float(C), float(C))

MAKERS = {"ice-spikes": ice_spikes, "arcane-orbs": arcane_orbs, "chain-bolt": chain_bolt, "fire-wall": fire_wall,
          "black-hole": black_hole}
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
