#!/usr/bin/env python3
"""Family generator for Tên nhanh's arrow tiers arrow-a-ii .. arrow-a-v (user 2026-12-03: the tier-tint aura made a
pill-shaped blob round the tiny arrow). Each tier is its own arrow drawn by lib/arrowfx.arrow_tier at every flight
angle (16 + 4 named), head at the centre, double density. Chạy: gamekit art run arrow-a-iii
"""
TIER_FILE = globals().get("TIER_FILE", __file__)
import json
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
import arrowfx  # noqa: E402
from sheet import export  # noqa: E402

NAME = HERE.name
TIER = {"arrow-a-ii": 2, "arrow-a-iii": 3, "arrow-a-iv": 4, "arrow-a-v": 5}[NAME]
SIZE = 56
C = SIZE / 2
FPS = 12.0
HB = {"shape": "rect", "center": [C, C], "active": [0, 3]}
DIRS = [("fly", 0), ("fly_right", 0), ("fly_left", 180), ("fly_up", 270), ("fly_down", 90)] + \
    [("fly_%03d" % round(k * 22.5), k * 22.5) for k in range(16)]
ANIM = [(n, arrowfx.arrow_tier(TIER, SIZE, d), FPS, True, {"hitbox": dict(HB)}) for n, d in DIRS]

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=(C, C), preview_scale=2, gif_scale=2)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
