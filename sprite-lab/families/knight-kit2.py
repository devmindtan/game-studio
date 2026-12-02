#!/usr/bin/env python3
"""Family generator for the Kiếm sĩ's second skill set (games/bach-ai design/gdd/skills-expansion.md, 2026-11-29).
One sprite per skill and tier (<name>, <name>-ii .. -v, tierkit2), picked by the folder name.

spear-thrust   Thương đâm: a long steel lance with a white speed trail (fly_right + 16 fly_ directions, a wave).
shield-orbit   Khiên xoay: three round shields circling the hero (looping "spin").
war-cry        Tiếng hét chiến: a gold shout ring bursting out from the hero (hit frames 2-5).
flying-sword   Kiếm bay: a glowing short sword flying point first (fly_right + 16 directions).
judgement      Phán quyết: a sword of light drops point down, sticks, then bursts (telegraphed, hit frames 11-13).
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
GOLD = ("#7a4a10", "#c98a2a", "#f2c14e", "#fff4b0")
LIGHT = ("#c98a2a", "#f2d27a", "#fff4c8", "#ffffff")
WOOD = ("#4a2a14", "#7a4a22")


def spear_thrust():
    W, H = 64, 20
    C = H // 2
    frames = []
    for f in range(4):
        c = Canvas(W, H)
        for k in range(3):                                  # speed lines behind the head
            y = C - 4 + k * 4
            c.line(2 + (f * 3 + k * 5) % 10, y, 22 + (f * 3 + k * 5) % 10, y, "#ffffff" if k == 1 else STEEL[2], 1)
        c.line(14, C, 48, C, WOOD[1], 3)                     # shaft
        c.line(14, C - 1, 48, C - 1, WOOD[0], 1)
        c.polygon([(48, C - 4), (61, C), (48, C + 4)], STEEL[1])   # the lance head
        c.line(49, C - 1, 59, C, STEEL[2], 1)
        c.rect(46, C - 3, 47, C + 3, GOLD[2])
        c.outline(OUT)
        frames.append(c)
    hb = {"hitbox": {"shape": "rect", "center": [54, C], "active": [0, 3]}}
    out, anchor = with_directions([("fly_right", frames, 14.0, True, hb)], (54.0, float(C)), 120)
    return [("fly",) + tuple(out[0][1:])] + out, anchor


def _shield(c, x, y, r):
    c.ellipse(int(x - r), int(y - r), int(x + r), int(y + r), STEEL[0])
    c.ellipse(int(x - r + 2), int(y - r + 2), int(x + r - 2), int(y + r - 2), "#3a5aa0")
    c.ellipse(int(x - 2), int(y - 2), int(x + 2), int(y + 2), GOLD[2])
    c.pixel(int(x - r + 3), int(y - r + 3), STEEL[2])


def shield_orbit():
    R, N = 36, 3
    S = 2 * R + 28
    C = S // 2
    out = []
    for f in range(10):
        c = Canvas(S, S)
        for k in range(N):
            a = f * math.tau / 10 / N * 3 + k * math.tau / N
            for t in range(1, 6):
                b = a - t * 0.08
                c.pixel(int(C + math.cos(b) * R), int(C + math.sin(b) * R), "#9ab8f0")
            _shield(c, C + math.cos(a) * R, C + math.sin(a) * R, 8)
        c.outline(OUT)
        out.append(c)
    return [("spin", out, 14.0, True, {"hitbox": {"shape": "circle", "center": [float(C), float(C)], "active": [0, 9],
                                                 "radius": float(R + 10), "inner": float(R - 10)}})], (float(C), float(C))


def war_cry():
    R = 46
    S = 2 * R + 16
    C = S // 2
    out = []
    for f in range(14):
        c = Canvas(S, S)
        if f == 0:
            c.ellipse(C - 6, C - 6, C + 6, C + 6, GOLD[3])
        elif f <= 9:
            g = min(1.0, f / 5.0)
            for j, w in ((0, GOLD[1]), (4, GOLD[2]), (8, GOLD[3])):  # three rings, the outer leading
                r = int(R * g) - j
                if r > 3:
                    c.ellipse(C - r, C - r, C + r, C + r, w, fill=False)
                    if f <= 6:
                        c.ellipse(C - r + 1, C - r + 1, C + r - 1, C + r - 1, w, fill=False)
            for k in range(12):                                 # shout streaks
                a = k * math.tau / 12 + 0.13
                r0, r1 = int(R * g * 0.4), int(R * g * 0.75)
                if f <= 7:
                    c.line(int(C + math.cos(a) * r0), int(C + math.sin(a) * r0), int(C + math.cos(a) * r1),
                           int(C + math.sin(a) * r1), GOLD[3] if k % 2 else GOLD[2], 1)
        else:                                                    # the ring thins and fades
            r = R - 2
            for k in range(0, 48, 2 if f < 12 else 4):
                a = k * math.tau / 48
                c.pixel(int(C + math.cos(a) * r), int(C + math.sin(a) * r), GOLD[1])
        c.outline(OUT)
        out.append(c)
    out = FxFrames(out, [mask_disk(S, S, C, C, R * min(1.0, k / 5.0) if 2 <= k <= 5 else 0) for k in range(len(out))])
    return [("burst", out, 14.0, False, {"hitbox": {"shape": "circle", "center": [C, C], "radius": float(R), "active": [2, 5]}})], (float(C), float(C))


def flying_sword():
    W, H = 40, 16
    C = H // 2
    frames = []
    for f in range(4):
        c = Canvas(W, H)
        for k in range(4):                                      # a light trail
            c.pixel(2 + k * 3 + f % 2, C + (k % 2), LIGHT[1])
        c.line(8, C, 14, C, WOOD[1], 2)                          # grip
        c.rect(14, C - 4, 15, C + 4, GOLD[2])                    # guard
        c.polygon([(16, C - 2), (33, C - 2), (37, C), (33, C + 2), (16, C + 2)], STEEL[1])
        c.line(16, C, 35, C, STEEL[2] if f % 2 else "#ffffff", 1)
        c.outline(OUT)
        frames.append(c)
    hb = {"hitbox": {"shape": "rect", "center": [30, C], "active": [0, 3]}}
    out, anchor = with_directions([("fly_right", frames, 14.0, True, hb)], (30.0, float(C)), 72)
    return [("fly",) + tuple(out[0][1:])] + out, anchor


def judgement():
    """Phán quyết (user 2026-12-02: "một thanh kiếm to cắm xuống đất gây chấn động, sao có cột thánh quang"):
    a warning mark, a big steel sword drops and plunges in, a white flash, a quake ring with radial cracks and
    dust; the sword shakes, then fades. No light column."""
    R = 56
    W, H = 2 * R + 24, 176
    C, G = W // 2, H - 34                                    # centre x, ground y
    STL = ("#4a5468", "#9aa6bc", "#e8eef8")
    DST = ("#6a5a48", "#9a8a70")
    out = []
    hit = (8, 10)
    def sword(tipy, dx=0):
        x = C + dx
        top = tipy - 96
        c.polygon([(x - 8, top + 22), (x + 8, top + 22), (x + 8, tipy - 12), (x, tipy), (x - 8, tipy - 12)], STL[1])
        c.polygon([(x - 8, top + 22), (x - 2, top + 22), (x - 2, tipy - 8), (x - 8, tipy - 12)], STL[0])
        c.line(x + 3, top + 24, x + 3, tipy - 10, STL[2], 1)
        c.rect(x - 20, top + 16, x + 20, top + 21, GOLD[1])                        # the cross-guard
        c.rect(x - 20, top + 19, x + 20, top + 21, GOLD[0])
        c.rect(x - 3, top, x + 3, top + 15, "#5a3a1e")                             # the grip
        c.ellipse(x - 5, top - 6, x + 5, top + 3, GOLD[1])                         # the pommel
    for f in range(16):
        c = Canvas(W, H)
        if f <= 7:                                                                  # the mark on the ground
            rr = R - 6
            c.ellipse(C - rr, G - rr // 2, C + rr, G + rr // 2, GOLD[1] if f % 2 else GOLD[0], fill=False)
        if f <= 6:                                                                  # it falls, faster and faster
            tip = int(4 + (G + 10 - 4) * (f / 6.0) ** 1.7) - 10
            if f >= 3:
                c.line(C, max(0, tip - 150), C, tip - 100, STL[2], 1)               # a speed streak above it
            sword(min(tip, G + 6))
        else:
            k = f - 7
            if k <= 1:                                                              # impact flash
                c.ellipse(C - 34, G - 14, C + 34, G + 14, STL[2])
            if 1 <= k <= 6:                                                         # the quake ring runs out
                g = min(1.0, k / 3.0)
                r = 14 + (R - 14) * g
                for w, col in ((5, DST[0]), (3, STL[1]), (1, STL[2])):
                    c.ellipse(int(C - r), int(G - r / 2), int(C + r), int(G + r / 2), col, fill=False)
                    r -= w / 2
                for j in range(8):                                                  # dust thrown up on the ring
                    a = j * math.tau / 8 + k * 0.3
                    c.pixel(int(C + math.cos(a) * (R * g + 3)), int(G + math.sin(a) * (R * g + 3) / 2) - k, DST[1])
            for j in range(7):                                                      # radial cracks
                a = j * math.tau / 7 + 0.3
                L = min(R - 6, 10 + k * 12)
                mx, my = C + math.cos(a) * L * 0.5 + (3 if j % 2 else -3), G + math.sin(a) * L * 0.25
                if k < 8 or j % 2:
                    c.line(C, G, int(mx), int(my), DST[0], 2)
                    c.line(int(mx), int(my), int(C + math.cos(a) * L), int(G + math.sin(a) * L / 2), DST[0], 2)
            if k <= 6:                                                              # stuck in, shaking
                sword(G + 6, (1 if k % 2 else -1) if k <= 3 else 0)
        c.outline(OUT)
        out.append(c)
    out = FxFrames(out, [mask_disk(W, H, C, G, R if hit[0] <= i <= hit[1] else 0) for i in range(len(out))])
    return [("burst", out, 14.0, False, {"hitbox": {"shape": "circle", "center": [C, G], "radius": float(R),
                                                   "active": list(hit)}})], (float(C), float(G))

MAKERS = {"spear-thrust": spear_thrust, "shield-orbit": shield_orbit, "war-cry": war_cry, "flying-sword": flying_sword,
          "judgement": judgement}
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
