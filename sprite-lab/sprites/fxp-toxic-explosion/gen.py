#!/usr/bin/env python3
"""fxp-toxic-explosion: effect explosions/toxic-explosion from PVFX Foundry (CC0 1.0), imported by `gamekit art fx import` (tools/spritecast fxpack.py).
The sheet in fx/ is the pack's art, unchanged except --scale/--palette/--hue at import; this file slices it into the lab's
strip + json (anchor = the effect's pivot). Credit: "PVFX Foundry (CC0 1.0)" - see fx/fx.json "src".
Chạy: gamekit art run fxp-toxic-explosion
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

NAME = "fxp-toxic-explosion"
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
