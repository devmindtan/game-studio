#!/usr/bin/env python3
"""fire-trail: the streak of fire Phát tên xuyên trời leaves where it flew (user 2026-12-03: "để lại hiệu ứng vệt lửa
khi nó đi qua"). A loop of three small flames licking up from a glowing scorch, flickering on their own beats; the
run lays many along the arrow's path and sizes each to its zone. Anchor: the middle of the scorch.
Chạy: gamekit art run fire-trail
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
OUT = "#2a0e06"
FIRE = ("#7a1410", "#e0502a", "#ff9a2a", "#fff2a0")
S = 40
C = S // 2


def frame(f):
    c = Canvas(S, S)
    c.ellipse(C - 12, C - 3, C + 12, C + 4, "#3a1810")       # scorched ground, glowing at the middle
    c.ellipse(C - 8, C - 1, C + 8, C + 3, FIRE[0])
    for k, (dx, base) in enumerate(((-7, 8), (0, 12), (7, 9))):
        h = base + ((f + k * 2) % 4) * 2
        sw = 1 if (f + k) % 2 else -1
        x = C + dx
        c.polygon([(x - 4, C + 1), (x + sw, C + 1 - h), (x + 4, C + 1)], FIRE[1])
        c.polygon([(x - 2, C + 1), (x + sw, C + 1 - int(h * 0.65)), (x + 2, C + 1)], FIRE[2])
        c.pixel(x, C - 1, FIRE[3])
    c.outline(OUT)
    return c


ANIM = [("loop", [frame(f) for f in range(6)], 10.0, True, {})]

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=(float(C), float(C)), preview_scale=4, gif_scale=4)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
