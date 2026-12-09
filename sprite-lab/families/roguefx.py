#!/usr/bin/env python3
"""Family generator for the archer / assassin skill bursts (lib/roguefx.py, 2026-11-26). Each sprite folder's gen.py
runs this file with its own __file__; SPRITES maps the folder name to [drawing, frame size, hit radius, active].
Chạy: gamekit art run <tên>
"""
TIER_FILE = globals().get("TIER_FILE", __file__)
SPRITES = {"arrow-rain": ["arrow_rain", 112, 40, [3, 7]], "thorn-trap": ["thorn_trap", 96, 32, [4, 7]],
           "thorn-trap-i": ["thorn_trap", 80, 28, [4, 7]], "thorn-trap-ii": ["thorn_trap", 88, 30, [4, 7]],
           "thorn-trap-iii": ["thorn_trap", 96, 32, [4, 7]], "thorn-trap-iv": ["thorn_trap", 96, 34, [4, 7]],
           "thorn-trap-v": ["thorn_trap", 104, 36, [4, 7]],
           "hawk-dive": ["hawk_dive", 112, 28, [4, 6]], "smoke-bomb": ["smoke_bomb", 112, 44, [1, 5]],
           "blade-ring": ["blade_ring", 128, 50, [2, 7]], "shadow-strike": ["shadow_strike", 80, 26, [2, 5]],
           # Kết liễu's look-only burst (the kill is made by Enemies), one per tier
           # tiers of the kept skills (design/rogue-kits.md step 12): [drawing, size, radius, active, tier]
           **{f"arrow-rain-{t}": ["arrow_rain", 112 + k * 4, 36 + k * 2, [3, 7], k] for k, t in enumerate(["i", "ii", "iii", "iv", "v"])},
           **{f"smoke-bomb-{t}": ["smoke_bomb", 104 + k * 6, 40 + k * 3, [1, 5], k] for k, t in enumerate(["i", "ii", "iii", "iv", "v"])},
           **{f"shadow-strike-{t}": ["shadow_strike", 72 + k * 4, 24 + k * 2, [2, 5], k] for k, t in enumerate(["i", "ii", "iii", "iv", "v"])},
           "execute-i": ["execute_burst", 64, 20, [1, 4]], "execute-ii": ["execute_burst", 72, 22, [1, 4]],
           "execute-iii": ["execute_burst", 72, 24, [1, 4]], "execute-iv": ["execute_burst", 80, 26, [1, 4]],
           "execute-v": ["execute_burst", 80, 28, [1, 4]]}
import json
import sys
from pathlib import Path


def _ws():
    for p in Path(TIER_FILE).resolve().parents:
        if (p / "tools/gamekit/pipeline/spritekit.py").exists():
            return p
    raise SystemExit("no workspace")


HERE = Path(TIER_FILE).resolve().parent
_V = SPRITES[HERE.name]
sys.path.insert(0, str(_ws() / "tools/gamekit/pipeline"))
sys.path.insert(0, str(Path(TIER_FILE).resolve().parents[2] / "lib"))
import roguefx  # noqa: E402
from fxkit import FxFrames, mask_disk  # noqa: E402
from sheet import export  # noqa: E402

NAME = HERE.name
SIZE, RADIUS = _V[1], _V[2]
C = SIZE / 2
_FRAMES = getattr(roguefx, _V[0])(SIZE, RADIUS, *_V[4:])   # a 5th entry is the tier (0..4) for tiered drawings
if _V[0] == "smoke_bomb" and len(_V) > 4:
    # Redrawn 2026-12-09 (user: flat circles looked "cứng", make it like Lôi tiễn / Tia mặt trời): soft PVFX
    # Foundry (CC0 1.0) SMOKE pieces, one family. The bomb pops on frame 1 (first hit frame); each tier adds one
    # piece: II ground dust, III a wide smoke screen, IV a soot bang, V a curling poof. Hit disk is RADIUS as before.
    import fxparts  # noqa: E402
    from spritekit import Canvas  # noqa: E402
    SIZE = 176
    C = SIZE / 2
    GREY = ("#2a2838", "#5a5670", "#9a96a8", "#e0dce8")
    # the burst wears the colours of the smoke cloud it leaves (zone sprite smoke-cloud-<tier>), so the pop and
    # the lingering cloud read as one smoke: I-II grey, III-IV violet, V golden
    CLOUD = [("#14111c", "#3a3848", "#6a6878", "#a8a6b8"), ("#14111c", "#363448", "#64627c", "#a4a2c0"),
             ("#14111c", "#3a2c52", "#6a5888", "#ab9ccc"), ("#14111c", "#34264e", "#62508a", "#b0a0dc"),
             ("#14111c", "#4a3e2c", "#7e7058", "#c8b88e")][_V[4]]
    #        piece, start, from tier, scale, dy, side, alpha, tint
    LOOK = [("fxp-smoke-screen", 4, 2, 1, 34, "over", 0.75, None),
            ("fxp-dust-puff", 3, 1, 2, 40, "over", 0.9, None),
            ("fxp-smoke-bomb", -1, 0, 2, 40, "over", 1.0, None),
            ("fxp-soot-burst", 0, 3, 1, 10, "over", 0.85, None),
            ("fxp-polymorph-poof", 3, 4, 2, 6, "over", 0.8, GREY)]
    _FRAMES = []
    for f in range(18):
        cv = Canvas(SIZE, SIZE)
        for side in ("under", "over"):
            for name, start, ft, sc, dy, sd, al, tn in LOOK:
                if _V[4] >= ft and sd == side:
                    smoke = name != "fxp-soot-burst"   # the soot bang keeps its fire
                    fxparts.put(cv, fxparts.load(name, sc), f - start, C, C + dy, tint=CLOUD if smoke else tn, alpha=al)
        _FRAMES.append(cv)
# the damaging core is a disk of RADIUS on the active frames (rule hitbox / fx_craft: measured from a hit mask)
_MASKS = [mask_disk(SIZE, SIZE, C, C, RADIUS if _V[3][0] <= k <= _V[3][1] else 0) for k in range(len(_FRAMES))]
ANIM = [("burst", FxFrames(_FRAMES, _MASKS), 12, False, {"hitbox": {"shape": "circle", "center": [C, C], "active": _V[3]}})]

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=(C, C), preview_scale=2, gif_scale=2)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
