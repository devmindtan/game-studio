#!/usr/bin/env python3
"""Tier looks for a sprite drawn once (2026-11-30: the starting attacks Tên nhanh / Phi đao had one look while every
other skill has I..V). <base>-ii .. -v copy sprite-lab/sprites/<base> frame by frame through tierkit2 (light pixels
tinted, a glow rim from tier III); the drawing itself is untouched (knife-a is the user's own dagger).
Chạy: gamekit art run <base>-ii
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
from PIL import Image  # noqa: E402
from spritekit import Canvas  # noqa: E402
from sheet import export  # noqa: E402
import tierkit2  # noqa: E402

NAME = HERE.name
BASE, TIER = tierkit2.split(NAME)
SRC = HERE.parent / BASE
meta = json.loads((SRC / f"{BASE}.json").read_text())
strip = Image.open(SRC / f"{BASE}_strip.png").convert("RGBA")
w, h = meta["frame_size"]
cells = []
for k in range(int(meta["frames"])):
    c = Canvas(w, h)
    c.img = strip.crop((k * w, 0, k * w + w, h)).copy()
    cells.append(tierkit2.apply(c, TIER, rim=BASE not in tierkit2.NO_RIM))
ANIM = []
for a in meta["animations"]:
    extra = {k: v for k, v in a.items() if k not in ("name", "start", "frames", "fps", "loop")}
    ANIM.append((a["name"], cells[a["start"]:a["start"] + a["frames"]], a["fps"], a["loop"], extra))

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=tuple(meta["anchor"]), preview_scale=2, gif_scale=2)
    m = json.loads((HERE / f"{NAME}.json").read_text())
    if "px_scale" in meta:
        m["px_scale"] = meta["px_scale"]
    (HERE / f"{NAME}.json").write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
