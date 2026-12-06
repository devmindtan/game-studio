#!/usr/bin/env python3
"""decor-wildflower: pixel effect drawn with three.js in fx3d/scene.js (gamekit art fx3d).
`gamekit art fx3d render decor-wildflower` renders it to fx/decor-wildflower.png + fx/fx.json; this file slices that sheet into the lab's
strip + json (anchor = config.pivot). three.js is MIT (tools/gamekit/vendor/three/LICENSE): no in-game credit needed.
Chạy: gamekit art fx3d render decor-wildflower && gamekit art run decor-wildflower
"""
import json
import sys
from pathlib import Path


def _workspace() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "tools/gamekit/pipeline/spritekit.py").exists():
            return parent
    raise SystemExit("Không tìm thấy tools/gamekit/pipeline")


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(_workspace() / "tools/gamekit/pipeline"))
sys.path.insert(0, str(HERE.parents[1] / "lib"))

from PIL import Image  # noqa: E402
from spritekit import Canvas  # noqa: E402
from sheet import export  # noqa: E402

NAME = "decor-wildflower"
meta = json.loads((HERE / "fx" / "fx.json").read_text())[NAME]
sheet = Image.open(HERE / "fx" / f"{NAME}.png").convert("RGBA")
frames = []
for i in range(meta["n"]):
    x, y = (i % meta["cols"]) * meta["w"], (i // meta["cols"]) * meta["h"]
    c = Canvas(meta["w"], meta["h"])
    c.img.alpha_composite(sheet.crop((x, y, x + meta["w"], y + meta["h"])))
    frames.append(c)

ANIMATIONS = [("play", frames, round(1000 / meta["ms"], 2), bool(meta["loop"]), {})]

if __name__ == "__main__":
    export(HERE, NAME, ANIMATIONS, anchor=(float(meta["px"]), float(meta["py"])), preview_scale=2, gif_scale=2)
    print(f"OK {NAME}")
