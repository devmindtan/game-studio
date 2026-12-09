#!/usr/bin/env python3
"""Family generator for the whirlwind tiers (whirlwind-ii, whirlwind-iii, whirlwind-iv, whirlwind-v).

One file per skill family (review 2026-11-21: the tier gen.py files were copies that only differed in a
few numbers). Each tier folder's gen.py runs this file with its own __file__; TIERS holds the numbers that
change per tier. First tier's original notes:
whirlwind-ii: bậc II của whirlwind (bậc I là sprite whirlwind). Kế thừa bậc trước và thêm một ý
(lib/tierfx.py: II quầng sáng, III tia lửa, IV vỏ năng lượng, V tia sáng + lõi trắng). Chạy: gamekit art run whirlwind-ii
"""
TIER_FILE = globals().get("TIER_FILE", __file__)   # the tier folder's gen.py, set by its stub
TIERS = {"whirlwind-ii": [2], "whirlwind-iii": [3], "whirlwind-iv": [4], "whirlwind-v": [5]}
import sys
from pathlib import Path

def _ws():
    for p in Path(TIER_FILE).resolve().parents:
        if (p / "tools/gamekit/pipeline/spritekit.py").exists():
            return p
    raise SystemExit("no workspace")

HERE = Path(TIER_FILE).resolve().parent
_V = TIERS[HERE.name]   # this tier's numbers (the rest is shared by the family)
sys.path.insert(0, str(_ws() / "tools/gamekit/pipeline"))
sys.path.insert(0, str(HERE.parents[1] / "lib"))
from tierfx import build
from sheet import export

# Tier pieces (user 2026-12-09, like Lôi tiễn): one new PVFX Foundry (CC0 1.0) piece per tier, top-down round
# pieces only (the skill is a ring of blades seen from above); hit area stays the tier's own art (fxparts masks).
TEAL = ("#1d5a52", "#3fa890", "#9ff0d8", "#e8fff8")
PIECES = {"anim": "spin", "size": (128, 128), "at": (64, 64), "stretch": True, "pieces": [
    ("fxp-whirlpool", 0, 3, "under", 0.8, TEAL),          # III: spiral wind arms swirl on the ground
    ("fxp-gravity-well", 0, 5, "under", 0.6, TEAL),       # V: lensed wind rings around it
    ("fxp-spin-slash", 0, 2, "over", 0.9, None),          # II: a ring smear sweeps round once per spin
    ("fxp-shockwave-ring", 0, 4, "over", 0.8, None)]}     # IV: a pressure ring runs out from the spin
if __name__ == "__main__":
    build(HERE, "whirlwind", _V[0], "#e8fff8", "#5fe0c0", export, pieces=PIECES)
    print("OK", HERE.name)
