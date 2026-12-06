#!/usr/bin/env python3
"""blade-orbit-3d-iii: pixel effect drawn with three.js in fx3d/scene.js (gamekit art fx3d).
`gamekit art fx3d render blade-orbit-3d-iii` renders it to fx/blade-orbit-3d-iii.png + fx/fx.json; this file slices that sheet into the lab's
strip + json (anchor = config.pivot). three.js is MIT (tools/gamekit/vendor/three/LICENSE): no in-game credit needed.
Chạy: gamekit art fx3d render blade-orbit-3d-iii && gamekit art run blade-orbit-3d-iii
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

NAME = "blade-orbit-3d-iii"
meta = json.loads((HERE / "fx" / "fx.json").read_text())[NAME]
sheet = Image.open(HERE / "fx" / f"{NAME}.png").convert("RGBA")
frames = []
for i in range(meta["n"]):
    x, y = (i % meta["cols"]) * meta["w"], (i // meta["cols"]) * meta["h"]
    c = Canvas(meta["w"], meta["h"])
    c.img.alpha_composite(sheet.crop((x, y, x + meta["w"], y + meta["h"])))
    frames.append(c)

# config.anim names the animation the game plays (default "play"); config.hitbox (spritekit hitbox dict) is checked
# against the pixels by `gamekit art run`
extra = {"hitbox": meta["hitbox"]} if meta.get("hitbox") else {}
ANIMATIONS = [(meta.get("anim", "play"), frames, round(1000 / meta["ms"], 2), bool(meta["loop"]), extra)]

if __name__ == "__main__":
    export(HERE, NAME, ANIMATIONS, anchor=(float(meta["px"]), float(meta["py"])), preview_scale=2, gif_scale=2)
    print(f"OK {NAME}")
