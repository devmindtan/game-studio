#!/usr/bin/env python3
"""mire-slime = Đỉa Mẹ (user 2026-12-03: "quái mới phải khác quái cũ", picked "Đỉa mẹ"): a big segmented swamp
leech, mud-brown with orange spots, a round toothed mouth at the front. It crawls like an inchworm (long → arched →
long) and lunges mouth-first. On death it splits into two Đỉa Con (same sprite drawn smaller, monsters.json).

Frame 24x24, side view facing right, anchor (12, 23) = middle of the belly on the ground (ground=True).
Animation: move 4 (inch: long → arch → arch → long), attack 3 (bunch up, lunge), hurt 2 (white flash),
death 4 (curls, goes flat, a puddle).  Chạy: gamekit art run mire-slime
"""

import sys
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

NAME = "mire-slime"
SIZE = 24
ANCHOR = (12.0, 23.0)
OUTLINE = "#1a120c"
PAL = {
    "m": "#6a5430",   # body (mud brown)
    "d": "#3e2e1a",   # belly shade
    "l": "#9a8452",   # back light
    "o": "#e0902e",   # orange spots
    "r": "#a8302c",   # mouth ring
    "w": "#f4e8d0",   # teeth
    "t": "#3a2a1a",   # puddle
}

# Facing right: the mouth is the right end. Last row = bottom of the body (row 21 of the frame).
SHAPES = {
    "long": [
        "......llllllllll....",
        "...lllmmdmmmdmmmll..",
        ".llmmommdmmomdmmmrr.",
        "mmmmmmmdmmmmdmmmrwwr",
        ".dmmmmmdmmmmdmmmrwwr",
        "..ddddddddddddddd.rr",
    ],
    "arch": [
        "......llll......",
        ".....lmmmml.....",
        "....lmmdmommm...",
        "...mmmdmmmdmmm..",
        "..mmmmd..dmmmm..",
        "..mmmd....dmmrr.",
        ".mmmd......mmrwr",
        ".dmd.......dmrr.",
        ".dd.........dd..",
    ],
    "gape": [   # the lunge: stretched out, mouth wide open
        ".....lllllllllllll.....",
        "...llmmmmmmmmmmmmmmlrr.",
        "..mmmmommmmommmmommrwwr",
        ".mmmmmmmmmmmmmmmmmmr..r",
        "dmmmmmmmmmmmmmmmmmmrwwr",
        ".ddddddddddddddddddd.rr",
    ],
    "curl": [
        "....llll....",
        "..llmmmmll..",
        ".lmmommmmmm.",
        "mmmm....mmmm",
        "mmd......dmm",
        ".dddddddddd.",
    ],
    "flat": [
        "....mmmmmmmmmmmm....",
        "tddddddddddddddddddt",
    ],
    "puddle": [
        "..tttttttttttttttt..",
        "tttttttttttttttttttt",
    ],
}


def shape(name: str, dx: int = 0) -> Canvas:
    art = from_rows(SHAPES[name], PAL)
    c = Canvas(SIZE, SIZE)
    c.paste(art, (SIZE - art.width) // 2 + dx, 21 - (art.height - 1))
    return c.outline(OUTLINE)


def flash(c: Canvas, amount: float = 0.75) -> Canvas:
    px = c.img.load()
    for yy in range(c.height):
        for xx in range(c.width):
            r, g, b, a = px[xx, yy]
            if a and (r, g, b) != (0x1a, 0x12, 0x0c):
                px[xx, yy] = (round(r + (255 - r) * amount), round(g + (255 - g) * amount),
                              round(b + (255 - b) * amount), a)
    return c


BOX = {"shape": "rect", "center": [12.0, 23.0]}
ANIMATIONS = [   # creature-v1: move / attack / death >= 6 frames, hurt >= 3
    ("move", [shape("long"), shape("long", 1), shape("arch", 1), shape("arch", 2), shape("arch", 2), shape("long", 1)], 8, True,
     {"durations_ms": [120, 100, 110, 120, 110, 120], "hitbox": {**BOX, "active": [0, 5]}}),
    ("attack", [shape("arch", -1), shape("arch", -1), shape("arch", -2), shape("gape", 1), shape("gape", 2), shape("long")], 10, False,
     {"durations_ms": [120, 100, 100, 120, 100, 120], "hitbox": {"shape": "circle", "center": [ANCHOR[0], ANCHOR[1]], "active": [3, 4]}}),
    ("hurt", [flash(shape("curl")), shape("curl"), shape("long")], 12, False,
     {"durations_ms": [80, 60, 100], "hitbox": {**BOX, "active": [0, 2]}}),
    ("death", [flash(shape("curl")), shape("curl"), shape("flat"), shape("flat"), shape("puddle"), shape("puddle")], 8, False,
     {"durations_ms": [90, 120, 110, 110, 200, 300], "hitbox": {**BOX, "active": [0, 5]}}),
]


def main() -> None:
    export(HERE, NAME, ANIMATIONS, anchor=ANCHOR, ground=True, body="move")
    print(f"strip: {HERE / f'{NAME}_strip.png'}")


if __name__ == "__main__":
    main()
