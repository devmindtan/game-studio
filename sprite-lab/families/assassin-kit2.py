#!/usr/bin/env python3
"""Family generator for the Sát thủ's second skill set (games/bach-ai design/gdd/skills-expansion.md, 2026-11-29).
One sprite per skill and tier (<name>, <name>-ii .. -v, tierkit2), picked by the folder name; levels change count / size in the game, not the picture.

throw-star      Phi tiêu: a four-point star spinning in flight (fly + 16 fly_ directions, all the same spin).
knife-venom     Dao độc: a dagger with a green-dripping blade, turned to 16 directions.
bomb-blast      Bom nổ: a fuse bomb drops, flashes and blows up (hit frames 3-6).
steel-wire      Dây thép: two pegs with a slack wire (armed look, frames 0-3), the wire snaps tight and cuts (4-6).
flurry-cuts     Liên trảm: five quick cuts criss-cross the target one after another (hit frames 1-9).
shuriken-storm  Lốc phi tiêu: five stars circle the hero on a widening ring (looping "spin").
curse-sigil     Ấn tử: a violet sigil draws itself under a monster for 0.8 s, then bursts (hit frames 10-12).
shadow-crow     Quạ bóng: a shadow crow companion (fly, 4-frame beat) and its peck-and-tear strike.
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
VENOM = ("#1e4a1e", "#3a8a2a", "#8ae05a")
FIRE = ("#7a1410", "#e0502a", "#ff9a2a", "#fff2a0")
VOID = ("#14081e", "#3a1660", "#7a3ab8", "#e0b8ff")
CROW = ("#0e0a16", "#241a34", "#4a3a64", "#a68ad8")


def star(c, x, y, r, turn):
    """A four-point throwing star centred at (x, y), radius r, turned by turn (radians)."""
    pts = []
    for k in range(8):
        a = turn + k * math.pi / 4
        d = r if k % 2 == 0 else r * 0.38
        pts.append((x + math.cos(a) * d, y + math.sin(a) * d))
    c.polygon([(int(round(px)), int(round(py))) for px, py in pts], STEEL[1])
    for k in range(0, 8, 2):
        a = turn + k * math.pi / 4
        c.line(int(x), int(y), int(x + math.cos(a) * r * 0.8), int(y + math.sin(a) * r * 0.8), STEEL[2], 1)
    c.pixel(int(x), int(y), OUT)


def throw_star():
    S = 24
    C = S // 2
    frames = []
    for f in range(4):
        c = Canvas(S, S)
        star(c, C, C, 8, f * math.pi / 8)
        c.outline(OUT)
        frames.append(c)
    hb = {"hitbox": {"shape": "rect", "center": [C, C], "active": [0, 3]}}
    anims = [(n, frames, 16.0, True, dict(hb)) for n in ("fly", "fly_right", "fly_left", "fly_up", "fly_down")]
    anims += [("fly_%03d" % round(k * 22.5), frames, 16.0, True, dict(hb)) for k in range(16)]
    return anims, (float(C), float(C))


def knife_venom():
    S = 28
    C = S // 2
    c = Canvas(S, S)
    L = 20
    tx, hx = C + L // 2, C - L // 2
    mx = C - 3
    c.line(mx, C, tx, C, VENOM[1], 3)
    c.line(mx, C, tx - 1, C, VENOM[2], 1)
    c.pixel(tx, C, STEEL[2])
    c.line(hx, C, mx, C, "#5a3a22", 2)
    c.line(mx, C - 3, mx, C + 3, STEEL[1], 1)
    c.pixel(C + 3, C + 2, VENOM[2])                     # drips
    c.pixel(C + 6, C + 3, VENOM[1])
    c.outline(OUT)
    anims = [("fly_right", [c], 12.0, True, {"hitbox": {"shape": "rect", "center": [tx - 2, C], "active": [0, 0]}})]
    out, anchor = with_directions(anims, (float(tx - 2), float(C)), 36)
    return [("fly",) + tuple(out[0][1:])] + out, anchor


def bomb_blast():
    R = 34
    S = 2 * R + 16
    C = S // 2
    out = []
    for f in range(12):
        c = Canvas(S, S)
        if f <= 2:                                          # the bomb lands, its fuse spits
            y = C - 10 + f * 5
            c.ellipse(C - 6, y - 6, C + 6, y + 6, "#2a2438")
            c.pixel(C - 2, y - 3, "#6a6480")
            c.line(C + 3, y - 6, C + 6, y - 10, "#8a6a3a", 1)
            c.pixel(C + 6, y - 11, FIRE[3] if f % 2 else FIRE[2])
        elif f <= 8:                                          # puffs of flame, ragged, burning out to embers
            g = min(1.0, (f - 2) / 3.0)
            r = R * g
            hot = f <= 5
            for j in range(9):
                a = j * math.tau / 9 + (j % 3) * 0.4
                d = r * (0.45 + 0.15 * (j % 2))
                pr = int(r * (0.42 - 0.05 * (j % 3)) * (1.0 if f <= 6 else 0.8))
                x, y = int(C + math.cos(a) * d), int(C + math.sin(a) * d)
                c.ellipse(x - pr, y - pr, x + pr, y + pr, FIRE[1] if hot else ("#5a5468" if f >= 7 else FIRE[0]))
                if f <= 6:
                    c.ellipse(x - pr // 2, y - pr // 2, x + pr // 2, y + pr // 2, FIRE[2])
            if f <= 5:
                rc = int(r * 0.45)
                c.ellipse(C - rc, C - rc, C + rc, C + rc, FIRE[3])
            for k in range(10):                              # sparks flung out
                a = k * math.tau / 10 + 0.2
                d = r + 3 + (f - 3) * 2
                if d < C - 1:
                    c.rect(int(C + math.cos(a) * d), int(C + math.sin(a) * d), int(C + math.cos(a) * d) + 1,
                           int(C + math.sin(a) * d) + 1, FIRE[3] if f < 6 else FIRE[2])
        else:                                                 # smoke left, thinning
            k = f - 8
            for j in range(5):
                a = j * math.tau / 5 + k * 0.3
                d = 8 + k * 4
                r2 = 7 - k
                if r2 > 1:
                    c.ellipse(int(C + math.cos(a) * d) - r2, int(C + math.sin(a) * d) - r2, int(C + math.cos(a) * d) + r2,
                              int(C + math.sin(a) * d) + r2, "#5a5468" if j % 2 else "#3a3448")
        c.outline(OUT)
        out.append(c)
    out = FxFrames(out, [mask_disk(S, S, C, C, R if 3 <= k <= 6 else 0) for k in range(len(out))])
    return [("burst", out, 12.0, False, {"hitbox": {"shape": "circle", "center": [C, C], "radius": float(R), "active": [3, 6]}})], (float(C), float(C))


def steel_wire():
    R = 30
    S = 2 * R + 16
    C = S // 2
    out = []
    for f in range(14):
        c = Canvas(S, S)
        for px in (C - R, C + R):                             # the pegs
            c.rect(px - 2, C - 2, px + 2, C + 4, "#5a3a22")
            c.rect(px - 1, C - 3, px + 1, C - 2, STEEL[2])
        if f <= 3:                                            # slack wire, a glint running along it
            for x in range(C - R, C + R + 1):
                t = (x - (C - R)) / (2 * R)
                y = C + int(round(math.sin(t * math.pi) * 5))
                c.pixel(x, y, STEEL[2] if abs(x - (C - R + f * 2 * R // 4)) < 3 else STEEL[1])
        elif f <= 7:                                          # snapped tight: a bright cutting line and sparks
            c.line(C - R, C, C + R, C, STEEL[2], 2 if f <= 5 else 1)
            for k in range(6):
                x = C - R + 6 + k * (2 * R - 12) // 5
                dy = (f - 3) * 2
                c.pixel(x, C - dy, "#ffffff")
                c.pixel(x + 1, C + dy, STEEL[2])
        elif f < 13 or True:
            sag = min(6, f - 6)
            c.line(C - R, C + 3, C - 4, C + 3 + sag, STEEL[0], 1)   # the cut wire hangs and drops
            c.line(C + 4, C + 3 + sag, C + R, C + 3, STEEL[0], 1)
        if f >= 12 and f % 2:
            c = Canvas(S, S)
        c.outline(OUT)
        out.append(c)
    out = FxFrames(out, [mask_disk(S, S, C, C, R if 4 <= k <= 6 else 0) for k in range(len(out))])
    return [("burst", out, 12.0, False, {"hitbox": {"shape": "circle", "center": [C, C], "radius": float(R), "active": [4, 6]}})], (float(C), float(C))


def flurry_cuts():
    R = 30
    S = 2 * R + 12
    C = S // 2
    cuts = [(-0.6, 0), (0.7, 1), (0.0, 2), (-1.2, 3), (1.3, 4)]
    out = []
    for f in range(16):
        c = Canvas(S, S)
        if f >= 10:                                           # sparks drift off and fade
            for j in range(8):
                a = j * math.tau / 8 + 0.3
                d = 8 + (f - 9) * 4
                if d < C - 2 and (f < 14 or j % 2):
                    c.pixel(int(C + math.cos(a) * d), int(C + math.sin(a) * d), VOID[3] if f < 12 else VOID[2])
        for ang, k in cuts:
            age = f - 1 - k * 1.6
            if 0 <= age <= 5:
                L = int(R * min(1.0, (age + 1) / 2.0))
                dx, dy = math.cos(ang) * L, math.sin(ang) * L
                col = "#ffffff" if age < 2 else (STEEL[2] if age < 4 else STEEL[1])
                c.line(int(C - dx), int(C - dy), int(C + dx), int(C + dy), VOID[2] if age >= 3 else VOID[3], 3)
                c.line(int(C - dx), int(C - dy), int(C + dx), int(C + dy), col, 1)
        c.outline(OUT)
        out.append(c)
    out = FxFrames(out, [mask_disk(S, S, C, C, R if 1 <= k <= 9 else 0) for k in range(len(out))])
    return [("burst", out, 14.0, False, {"hitbox": {"shape": "circle", "center": [C, C], "radius": float(R), "active": [1, 9]}})], (float(C), float(C))


def shuriken_storm():
    R0, R1, N = 26, 44, 5
    S = 2 * R1 + 24
    C = S // 2
    out = []
    for f in range(10):
        c = Canvas(S, S)
        r = R0 + (R1 - R0) * (0.5 - 0.5 * math.cos(f * math.tau / 10))   # breathes out and in
        for k in range(N):
            a = f * math.tau / 10 + k * math.tau / N
            for t in range(1, 5):                                          # a short trail
                b = a - t * 0.09
                c.pixel(int(C + math.cos(b) * r), int(C + math.sin(b) * r), VOID[2])
            star(c, C + math.cos(a) * r, C + math.sin(a) * r, 6, f * math.pi / 5)
        c.outline(OUT)
        out.append(c)
    return [("spin", out, 14.0, True, {"hitbox": {"shape": "circle", "center": [float(C), float(C)], "active": [0, 9],
                                                 "radius": float(R1 + 6), "inner": float(R0 - 8)}})], (float(C), float(C))


def curse_sigil():
    R = 26
    S = 2 * R + 20
    C = S // 2
    out = []
    for f in range(17):
        c = Canvas(S, S)
        if f < 10:                                              # the sigil draws itself round the ring, then pulses
            g = min(1.0, (f + 1) / 6.0)
            steps = int(48 * g)
            for k in range(steps):
                a = -math.pi / 2 + k * math.tau / 48
                c.pixel(int(C + math.cos(a) * R), int(C + math.sin(a) * R * 0.55), VOID[2])
            if f >= 5:
                for k in range(3):                              # a triangle inside the ring
                    a0 = -math.pi / 2 + k * math.tau / 3
                    a1 = a0 + math.tau / 3
                    c.line(int(C + math.cos(a0) * R * 0.8), int(C + math.sin(a0) * R * 0.44),
                           int(C + math.cos(a1) * R * 0.8), int(C + math.sin(a1) * R * 0.44), VOID[3] if f % 2 else VOID[2], 1)
        else:                                                   # it bursts upward in violet flame, then dies down
            k = min(f - 10, 3) if f <= 12 else max(0, 15 - f)
            r = int(R * (0.7 + k * 0.15))
            c.ellipse(C - r, C - int(r * 0.6), C + r, C + int(r * 0.6), VOID[1])
            c.ellipse(C - r // 2, C - int(r * 0.35), C + r // 2, C + int(r * 0.35), VOID[3] if k < 2 else VOID[2])
            for j in range(6):
                x = C - r + 4 + j * (2 * r - 8) // 5
                c.line(x, C, x + (j % 2) * 2 - 1, C - 8 - k * 4 - (j % 3) * 3, VOID[2] if k < 3 else VOID[1], 2)
        c.outline(OUT)
        out.append(c)
    out = FxFrames(out, [mask_disk(S, S, C, C, R if 10 <= k <= 12 else 0) for k in range(len(out))])
    return [("burst", out, 12.0, False, {"hitbox": {"shape": "circle", "center": [C, C], "radius": float(R), "active": [10, 12]}})], (float(C), float(C))


def _crow(c, x, y, beat):
    lift = (-7, -3, 4, -3)[beat]
    c.polygon([(x - 7, y - 1), (x + 5, y - 2), (x + 8, y + 1), (x + 2, y + 3), (x - 8, y + 2)], CROW[1])
    c.polygon([(x - 8, y), (x - 14, y - 3), (x - 13, y + 1), (x - 14, y + 4)], CROW[0])
    c.polygon([(x - 2, y - 1), (x - 7, y + lift), (x + 3, y + lift // 2), (x + 3, y - 1)], CROW[2])
    c.ellipse(x + 3, y - 5, x + 8, y, CROW[1])
    c.polygon([(x + 8, y - 3), (x + 12, y - 2), (x + 8, y)], "#8a8498")
    c.pixel(x + 6, y - 3, VOID[3])                               # the violet eye


def shadow_crow():
    S = 40
    C = S // 2
    fly = []
    for f in range(4):
        c = Canvas(S, S)
        for t in range(1, 4):                                    # a wisp of shadow behind it
            c.pixel(C - 14 - t * 2, C + (t + f) % 3 - 1, CROW[3] if t == 1 else CROW[2])
        _crow(c, C, C + (1 if f % 2 else 0), f)
        c.outline(OUT)
        fly.append(c)
    R = 18
    strike = []
    for f in range(14):
        c = Canvas(S, S)
        if 1 <= f <= 6:
            L = int(R * min(1.0, f / 2.0))
            for d in (-5, 0, 5):
                c.line(C - L // 2 + d, C - L // 2, C + L // 2 + d, C + L // 2, CROW[2], 3)
                c.line(C - L // 2 + d, C - L // 2, C + L // 2 + d, C + L // 2, VOID[3] if f < 4 else CROW[3], 1)
        if f >= 3:
            for k in range(5):
                a = k * math.tau / 5 + f * 0.2
                d = 6 + (f - 3) * 2
                if d < C - 2 and (f < 11 or k % 2):
                    c.pixel(int(C + math.cos(a) * d), int(C + math.sin(a) * d), CROW[3])
        c.outline(OUT)
        strike.append(c)
    strike = FxFrames(strike, [mask_disk(S, S, C, C, R if 1 <= k <= 5 else 0) for k in range(len(strike))])
    return [("fly", fly, 10.0, True, {"hitbox": {"shape": "circle", "center": [C, C], "active": [0, 3], "radius": 8.0, "inner": 0.0}}),
            ("strike", strike, 14.0, False, {"hitbox": {"shape": "circle", "center": [C, C], "radius": float(R), "active": [1, 5]}})], \
        (float(C), float(C))


MAKERS = {"throw-star": throw_star, "knife-venom": knife_venom, "bomb-blast": bomb_blast, "steel-wire": steel_wire,
          "flurry-cuts": flurry_cuts, "shuriken-storm": shuriken_storm, "curse-sigil": curse_sigil, "shadow-crow": shadow_crow}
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
