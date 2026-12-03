#!/usr/bin/env python3
"""marsh-bat = Chuồn Chuồn Đầm (user 2026-12-03: "quái mới phải khác quái cũ", picked "Chuồn chuồn đầm"): a teal swamp
dragonfly with a big red compound eye and a long banded abdomen; pale see-through wings. In the game it darts aside
when a projectile flies at it (dodge).

Frame 24x24, flying: anchor (12, 12) at the body centre (no ground), side view facing right.
Animation: move 4 (wings up → level → down → level), attack 3 (wings back, dart), hurt 2 (white flash),
death 4 (wings folded, falls).  Chạy: gamekit art run marsh-bat
"""

import sys
import json
from pathlib import Path


def _workspace() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "tools/gamekit/pipeline/spritekit.py").exists():
            return parent
    raise SystemExit("Không tìm thấy tools/gamekit/pipeline — chạy trong workspace game-studio")


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(_workspace() / "tools/gamekit/pipeline"))
sys.path.insert(0, str(HERE.parents[1] / "lib"))

from spritekit import Canvas, from_rows  # noqa: E402
from sheet import export  # noqa: E402

NAME = "marsh-bat"
SIZE = 24
ANCHOR = (12.0, 12.0)
OUTLINE = "#14202a"
PAL = {
    "b": "#2a8a9a",   # thorax / head (teal)
    "d": "#1a4a5a",   # abdomen bands
    "l": "#1a2a30",   # legs
    "e": "#e8503a",   # compound eye
    "g": "#fff0c0",   # eye glint
    "w": "#c8f0f0",   # wing membrane (pale, see-through look)
    "k": "#5a9aa8",   # wing veins / edge
}

# 24-wide rows, facing right: big red eye on the right, the long banded abdomen trailing left.
BODY = [
    "................ee......",
    "..............bbeege....",
    ".............bbbeeee....",
    "..dbdbdbdbdbbbbbeee.....",
    ".dbdbdbdbdbdbbbb........",
    "...........l.l..........",
]
WINGS = {   # [rows, row offset from the body top]
    "up": ([
        "......kkkk..kkk.........",
        ".....kwwwwkkwwwk........",
        "......kwwwwkwwk.........",
        "........kkkkkk..........",
    ], -3),
    "mid": ([
        "..kkkkkkkkkk............",
        ".kwwwwwwwwwwk...........",
        "..kkkkkkkkwkk...........",
    ], -2),
    "down": ([
        "........kkkkk...........",
        ".......kwwwwk...........",
        "......kwwwwk............",
        "......kkkk..............",
    ], 4),
    "folded": ([
        "......kkkkkkk...........",
    ], 0),
}


def frame(wings: str, dy: int = 0, dx: int = 0) -> Canvas:
    c = Canvas(SIZE, SIZE)
    rows, off = WINGS[wings]
    w = from_rows(rows, PAL)
    b = from_rows(BODY, PAL)
    top = 9 + dy                      # body rows 9..14, centre ~12
    c.paste(b, dx, top)
    c.paste(w, dx, top + off)         # wings over the body (seen through, pale)
    return c.outline(OUTLINE)


def flash(c: Canvas, amount: float = 0.75) -> Canvas:
    px = c.img.load()
    for yy in range(c.height):
        for xx in range(c.width):
            r, g, b, a = px[xx, yy]
            if a and (r, g, b) != (0x14, 0x20, 0x2a):
                px[xx, yy] = (round(r + (255 - r) * amount), round(g + (255 - g) * amount),
                              round(b + (255 - b) * amount), a)
    return c


BOX = {"shape": "rect", "center": [12.0, 12.0]}
ANIMATIONS = [   # creature-v1: move / attack / death >= 6 frames, hurt >= 3
    ("move", [frame("up", -1), frame("mid"), frame("down", 1), frame("mid"), frame("up", -1, 1), frame("mid", 0, 1)], 14, True,
     {"hitbox": {**BOX, "active": [0, 5]}}),
    ("attack", [frame("up", -2), frame("up", -2, -1), frame("folded", -1, -1), frame("folded", 0, 2), frame("folded", 0, 3),
                frame("mid", 0, 1)], 12, False,
     {"durations_ms": [120, 80, 70, 90, 90, 100], "hitbox": {"shape": "circle", "center": [ANCHOR[0], ANCHOR[1]], "active": [3, 4]}}),
    ("hurt", [flash(frame("mid")), frame("mid", 0, -1), frame("mid")], 12, False,
     {"durations_ms": [80, 80, 80], "hitbox": {**BOX, "active": [0, 2]}}),
    ("death", [flash(frame("folded")), frame("folded", 1), frame("folded", 2), frame("folded", 4), frame("folded", 6),
               frame("folded", 8)], 10, False,
     {"durations_ms": [80, 70, 70, 80, 90, 260], "hitbox": {**BOX, "active": [0, 5]}}),
]


def main() -> None:
    export(HERE, NAME, ANIMATIONS, anchor=ANCHOR, ground=False, body="move")
    print(f"strip: {HERE / f'{NAME}_strip.png'}")


if __name__ == "__main__":
    main()
