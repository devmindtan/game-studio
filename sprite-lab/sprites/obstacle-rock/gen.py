#!/usr/bin/env python3
"""Generator cho sprite "obstacle-rock" (Sprite Lab).

Sửa file này rồi:
  gamekit art run obstacle-rock              vẽ lại + kiểm tra metadata
  gamekit art lab obstacle-rock [sheet|move] thử: mọi animation cạnh nhau / điều khiển di chuyển
  gamekit art shot obstacle-rock [sheet|move] chụp ảnh để agent tự xem
  gamekit art promote obstacle-rock <game>   khi đạt: chép strip + json vào game

File sinh ra (cạnh gen.py, trong sprite-lab/sprites/obstacle-rock/):
  obstacle-rock_strip.png   mọi frame, trái sang phải (animation nối tiếp nhau)
  obstacle-rock.json        frame_size, ĐIỂM NEO, danh sách animation {name, start, frames, fps, loop}
  obstacle-rock.png         frame đầu (icon)
  preview.png          mỗi animation một hàng, phóng to có lưới (để agent đọc)
  <animation>.gif      xem chuyển động (cho người)

Tên animation mà lab và game hiểu: idle, walk/run/fly/move, jump, attack, spell, hurt, death.
"""

import sys
from pathlib import Path


def _workspace() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "tools/gamekit/pipeline/spritekit.py").exists():
            return parent
    raise SystemExit("Không tìm thấy tools/gamekit/pipeline — chạy trong workspace game-studio")


sys.path.insert(0, str(_workspace() / "tools/gamekit/pipeline"))

from spritekit import Canvas, gif, preview, strip, write_anim_meta  # noqa: E402

NAME = "obstacle-rock"
SIZE = 32
# Vật cản Đồng cỏ (games/bach-ai design/obstacles.md): tảng đá chặn đường, neo giữa chân đá trên đất.
ANCHOR = (16.0, 27.0)

HERE = Path(__file__).resolve().parent
OUT = HERE

PALETTE = {
    "o": "#1b1726",   # outline
    "D": "#4a4a58",   # shadow side
    "d": "#6a6a7a",
    "m": "#8a8a98",   # body
    "l": "#b4b4c0",   # lit top
    "w": "#d8d8e0",   # highlight
    "g": "#3f6136",   # moss (Đồng cỏ tuft colour)
    "G": "#5a8a46",
    "s": "#00000055", # ground shadow
}
from spritekit import from_rows  # noqa: E402

ROCK = [
    "..........oooooo..............",
    "........oowwllllooo...........",
    "......oowlllllllmmmoo.........",
    ".....owlllllmmmmmmmmmo........",
    "....owllllmmmmmmmmmdmmoooo....",
    "...olllmmmmmmmmmmddmmmlllloo..",
    "...olmmmmmmmmmmmdmmmmlllllmmo.",
    "..olmmmmmmGmmmmdmmmmmmmmmmmmo.",
    "..ommmmmGGgGmmdmmmmmmmmmmmmdo.",
    ".ommmmmGggggmmdmmmmmmmmmmmddo.",
    ".ommmmmmggmmmdmmmmmmmmmmmdddo.",
    ".odmmmmmmmmmmmmmmmmmmmmmdddDo.",
    ".oddmmmmmmmmmmmmmmmmmmddddDDo.",
    ".oDddddmmmmmmmmmmmmdddddDDDo..",
    "..oDDddddddddddddddddDDDDDo...",
    "...ooDDDDDDDDDDDDDDDDDDoooo...",
    ".....oooooooooooooooooo.......",
]


def idle(i: int) -> Canvas:
    c = Canvas(SIZE, SIZE)
    c.ellipse(3, 24, 28, 30, PALETTE["s"], fill=True)   # shadow on the ground
    rock = from_rows(ROCK, PALETTE)
    c.paste(rock, 1, 27 - rock.height + 1)
    return c


VARIANTS = 8   # user 2026-12-05: "các cục đá cần có hình dạng tự do, không bị giống nhau"


def variant(v: int) -> Canvas:
    """A rock of its own shape from seed v (user 2026-12-05: "hình dạng tự do, không bị giống nhau"): a lopsided
    closed outline (a round boulder, a long slab or a pointed stone), its foot squashed onto the ground line, shaded
    from the top left by its own slope, a crack and moss or not. Width stays near the old rock's (radius 13)."""
    import math
    import random
    rng = random.Random(1000 + v * 7919)
    kind = ("boulder", "slab", "pointed")[v % 3]
    rx = {"boulder": rng.uniform(9.5, 12.0), "slab": rng.uniform(12.0, 14.0), "pointed": rng.uniform(9.0, 11.5)}[kind]
    ry = {"boulder": rng.uniform(9.0, 11.5), "slab": rng.uniform(6.0, 7.5), "pointed": rng.uniform(10.0, 13.0)}[kind]
    foot = 27.0
    cx = 16.0 + rng.uniform(-1.0, 1.0)
    cy = foot - ry * 0.85
    n = rng.randint(9, 13)
    pts = []
    peak = rng.uniform(0.35, 0.65) * math.pi   # pointed: where the tip leans
    for k in range(n):
        a = 2 * math.pi * k / n + rng.uniform(-0.15, 0.15)
        r = rng.uniform(0.82, 1.08)
        if kind == "pointed":   # sharpen toward the tip
            r *= 1.0 + 0.45 * max(0.0, math.cos(a - peak) if math.sin(a) > 0 else 0.0)
        x = cx + math.cos(a) * rx * r
        y = cy - math.sin(a) * ry * r
        pts.append((x, min(y, foot)))       # the lower half squashed flat onto the ground
    c = Canvas(SIZE, SIZE)
    c.ellipse(int(cx - rx), 25, int(cx + rx + 1), 30, PALETTE["s"], fill=True)   # ground shadow
    body = Canvas(SIZE, SIZE)
    body.polygon([(round(x), round(y)) for x, y in pts], PALETTE["m"], fill=True)
    for y in range(SIZE):                    # shade by the slope: (dx, dy) from the centre, light from the top left
        for x in range(SIZE):
            if body.get(x, y)[3] == 0:
                continue
            nx = (x - cx) / rx
            ny = (y - cy) / ry
            k = 0.62 + 0.38 * nx + 0.42 * ny + rng.uniform(-0.04, 0.04)   # darker overall, like the first rock
            if y >= foot - 1:
                k += 0.2
            col = "w" if k < 0.12 else "l" if k < 0.34 else "m" if k < 0.62 else "d" if k < 0.82 else "D"
            body.pixel(x, y, PALETTE[col])
    top = min(y for _, y in pts)
    if rng.random() < 0.75:                  # a crack down from the top
        x0 = int(cx + rng.uniform(-rx * 0.35, rx * 0.35))
        y0 = int(top + 2)
        for _ in range(rng.randint(3, 6)):
            if body.get(x0, y0)[3] == 0:
                break
            body.pixel(x0, y0, PALETTE["D"])
            x0 += rng.choice((-1, 0, 0, 1))
            y0 += 1
    if rng.random() < 0.6:                   # moss on the lit top
        mx = int(cx + rng.uniform(-rx * 0.6, rx * 0.1))
        my = int(top + rng.uniform(1, 3))
        for dx, dy in ((0, 0), (1, 0), (-1, 1), (0, 1), (1, 1), (2, 1)):
            if body.get(mx + dx, my + dy)[3] != 0:
                body.pixel(mx + dx, my + dy, PALETTE["G" if dy == 0 else "g"])
    body.outline(PALETTE["o"])
    c.paste(body, 0, 0)
    return c


ANIMATIONS = [
    ("idle", [idle(0)], 1, True),
    # the game draws frame v of "variants" for a rock (Obstacles picks v from the stage seed)
    ("variants", [variant(v) for v in range(VARIANTS)], 1, False),
]


def main() -> None:
    flat = [f for _, frames, _, _ in ANIMATIONS for f in frames]
    strip(flat).save(OUT / f"{NAME}_strip.png")
    flat[0].save(OUT / f"{NAME}.png")
    # Preview: mỗi animation một hàng.
    cols = max(len(frames) for _, frames, _, _ in ANIMATIONS)
    sheet = Canvas(cols * SIZE, len(ANIMATIONS) * SIZE)
    for row, (_, frames, _, _) in enumerate(ANIMATIONS):
        sheet.paste(strip(frames), 0, row * SIZE)
    preview([sheet], HERE / "preview.png", scale=max(2, 256 // SIZE))
    for anim, frames, fps, _ in ANIMATIONS:
        gif(frames, HERE / f"{anim}.gif", fps=fps, scale=max(1, 128 // SIZE))
    write_anim_meta(OUT / f"{NAME}.json",
                    [{"name": n, "frames": f, "fps": fps, "loop": loop} for n, f, fps, loop in ANIMATIONS],
                    anchor=ANCHOR)
    print(f"strip:   {OUT / f'{NAME}_strip.png'}")
    print(f"preview: {HERE / 'preview.png'}")


if __name__ == "__main__":
    main()
