#!/usr/bin/env python3
"""Family generator for the cloud Bom khói leaves (user 2026-12-02: "bom khói thì phải tồn tại lâu và lan dần ra").
smoke-cloud-<t>: a looping 8-frame cloud of overlapping puffs rolling slowly round its middle, a dark core and pale
tops; the run draws it over the monsters, sized to the zone radius, and grows that radius over the zone's spread time.
Ref: pixel smoke packs on OpenGameArt / Kenney's particle guide: a cloud = many round puffs merged, looping seamlessly
(learn); avoid a flat disc (avoid); decision: grey-violet puffs on two rings turning opposite ways, a few wisps.
Tiers: more puffs and a colder/darker tint (iii-iv violet, v ash-gold).
Chạy: gamekit art run smoke-cloud-i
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

NAME = HERE.name
TIER = NAME.rsplit("-", 1)[1]
TN = "i ii iii iv v".split().index(TIER)
# dark, mid, light per tier
TINT = [("#3a3848", "#6a6878", "#a8a6b8"), ("#363448", "#64627c", "#a4a2c0"), ("#3a2c52", "#6a5888", "#ab9ccc"),
        ("#34264e", "#62508a", "#b0a0dc"), ("#4a3e2c", "#7e7058", "#c8b88e")][TN]
OUT = "#14111c"
S = 112
C = S // 2


def frame(f):
    c = Canvas(S, S)
    ph = f * math.tau / 8
    puffs = []
    n_out, n_in = 9 + TN, 5 + TN // 2
    for k in range(n_out):                               # the outer ring: big puffs turning one way
        a = k * math.tau / n_out + ph / n_out * 1.0
        r = 12 + (k * 7) % 5 + int(1.5 * math.sin(ph + k))
        j = ((k * 13) % 7) - 3
        puffs.append((C + math.cos(a) * (31 + j), C + math.sin(a) * (24 + j), r))
    for k in range(n_in):                                # the inner ring: turning the other way
        a = -k * math.tau / n_in - ph / n_in
        puffs.append((C + math.cos(a) * 13 + (k % 3) - 1, C + math.sin(a) * 10, 12 + (k * 5) % 4))
    puffs.append((C, C, 16))
    puffs.sort(key=lambda q: q[1])                       # back to front: lower puffs overlap the ones behind
    for x, y, r in puffs:                                # each puff: shadow, body, then a lit cap that merges
        c.ellipse(int(x - r), int(y - r + 2), int(x + r), int(y + r + 2), TINT[0])
        c.ellipse(int(x - r * 0.9), int(y - r), int(x + r * 0.9), int(y + r * 0.6), TINT[1])
        c.ellipse(int(x - r * 0.75), int(y - r * 0.95), int(x + r * 0.45), int(y - r * 0.15), TINT[2])
    for k in range(4):                                   # wisps curling off the edge
        q = (f + k * 2) % 8
        a = k * math.tau / 4 + 0.6
        x, y = C + math.cos(a) * (46 + q), C + math.sin(a) * (38 + q) - q
        if q < 6:
            c.ellipse(int(x - 3), int(y - 2), int(x + 3), int(y + 2), TINT[2] if q < 3 else TINT[1])
    c.outline(OUT)
    return c


# Redrawn 2026-12-09 (user: "nâng cấp cho đồng bộ" with the new Bom khói burst): the same soft PVFX Foundry
# (CC0 1.0) smoke puff as the burst, in this tier's colours. Each puff loops the piece's held-cloud frames 4-11
# (8 frames, phase-shifted per puff) and the puffs sit on two rings turning opposite ways, back ones first.
# frame() above is the old flat-circle look, kept for reference.
import fxparts  # noqa: E402
S = 128
C = S // 2
PAL = (OUT,) + TINT
HELD = [4, 5, 6, 7, 8, 7, 6, 5]   # ping-pong over the held cloud (frame 11 starts to tear: a seam)


def soft_frame(f):
    """One big soft puff (x2) churning through the piece's held frames: many small puffs read as gravel."""
    c = Canvas(S, S)
    part = fxparts.load("fxp-smoke-bomb", 2)
    fr, (px, py) = part
    bb = fr[HELD[0]].getbbox()                     # centre the cloud's body (not its foot) on the zone centre,
    cy = py - (bb[1] + bb[3]) / 2                  # so the hero stands inside it (user: smoke surrounds the hero)
    cx = px - (bb[0] + bb[2]) / 2
    fxparts.put(c, part, HELD[f % 8], C + cx, C + cy, tint=PAL)
    return c


ANIM = [("loop", [soft_frame(f) for f in range(8)], 6.0, True, {})]

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=(C, C), preview_scale=2, gif_scale=2)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
