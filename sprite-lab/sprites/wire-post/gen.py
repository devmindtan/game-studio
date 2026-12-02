#!/usr/bin/env python3
"""wire-post: a stake for Dây thép (Sát thủ, user 2026-12-02: "bẫy dây giăng"). Two stakes hold a steel wire across
the monsters' path; the game draws the wire between their tops. "set": the stake drives into the ground; "idle": it
stands, a glint running over the steel coil at its top. Anchor: the foot of the stake on the ground.
Ref: survivors-like trap weapons (a readable post, the hazard drawn between). Chạy: gamekit art run wire-post
"""
import json
import sys
from pathlib import Path


def _ws():
    for p in Path(__file__).resolve().parents:
        if (p / "tools/gamekit/pipeline/spritekit.py").exists():
            return p
    raise SystemExit("no workspace")


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(_ws() / "tools/gamekit/pipeline"))
sys.path.insert(0, str(HERE.parents[1] / "lib"))
from spritekit import Canvas  # noqa: E402
from sheet import export  # noqa: E402

NAME = HERE.name
OUT = "#14111c"
WOOD = ("#3a2416", "#6a4428", "#9a6a3c")
STEEL = ("#4a5468", "#9aa6bc", "#e8eef8")
W, H = 24, 44
C, G = W // 2, H - 4                 # foot of the stake


def stake(c, sink):
    top = 8 + sink
    c.polygon([(C - 3, top), (C + 3, top), (C + 3, G - 3), (C, G), (C - 3, G - 3)], WOOD[1])
    c.line(C - 2, top + 1, C - 2, G - 4, WOOD[2], 1)
    c.line(C + 2, top + 1, C + 2, G - 4, WOOD[0], 1)
    for k in range(3):                                   # the steel coil wound at the top
        y = top + 2 + k * 3
        c.line(C - 5, y, C + 5, y + 1, STEEL[1], 2)
    return top


def frames(n, sink_of, glint_of):
    out = []
    for f in range(n):
        c = Canvas(W, H)
        c.ellipse(C - 6, G - 2, C + 6, G + 2, "#2a2018")    # the hole / dirt round the foot
        top = stake(c, sink_of(f))
        g = glint_of(f)
        if g is not None:
            c.pixel(C - 4 + g * 3, top + 2 + g, STEEL[2])
            c.pixel(C - 3 + g * 3, top + 2 + g, STEEL[2])
        c.outline(OUT)
        out.append(c)
    return out


ANIM = [("set", frames(4, lambda f: [-6, -3, 1, 0][f], lambda f: None), 16.0, False, {}),
        ("idle", frames(4, lambda f: 0, lambda f: f), 6.0, True, {})]

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=(float(C), float(G)), preview_scale=4, gif_scale=4)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
