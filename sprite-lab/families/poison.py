#!/usr/bin/env python3
"""Family generator for Độc vụ (poison-splash-i .. v and poison-pool-i .. v, design/rogue-kits.md, 2026-11-26).

poison-splash-<t>: a flask drops in, shatters and splashes (fx_craft: 12 frames, frame 0 the falling flask as the
lead-in, hits on frames 1-4 from a hit mask disk, then drops settle and fade over 0.5 s).
poison-pool-<t>: the pool left behind, a looping 6-frame bubbling puddle drawn under the monsters (the run sizes it to
the zone radius). Each tier: a wider splash, more bubbles; toxic green, violet, then gold-green.
Chạy: gamekit art run poison-splash-i ; gamekit art run poison-pool-i
"""
TIER_FILE = globals().get("TIER_FILE", __file__)
# tier: [splash radius, liquid (dark, mid, light), glass]
TIERS = {"i": [30, ("#1e4a1e", "#3a8a2a", "#8ae05a"), "#c8f0ff"], "ii": [33, ("#1e4a2a", "#2a9a4a", "#9af07a"), "#c8f0ff"],
         "iii": [36, ("#3a1660", "#7a3ab8", "#c38df5"), "#e0d0ff"], "iv": [39, ("#3a1660", "#9a4ad0", "#e0b8ff"), "#ffffff"],
         "v": [42, ("#3a4a10", "#8ab020", "#f0ff8a"), "#fff4b0"]}
import json
import math
import sys
from pathlib import Path


def _ws():
    for p in Path(TIER_FILE).resolve().parents:
        if (p / "tools/gamekit/pipeline/spritekit.py").exists():
            return p
    raise SystemExit("no workspace")


HERE = Path(TIER_FILE).resolve().parent
TIER = HERE.name.rsplit("-", 1)[1]
TN = "i ii iii iv v".split().index(TIER)
R, (D, M, L), GLASS = TIERS[TIER]
sys.path.insert(0, str(_ws() / "tools/gamekit/pipeline"))
sys.path.insert(0, str(Path(TIER_FILE).resolve().parents[2] / "lib"))
from spritekit import Canvas  # noqa: E402
from fxkit import FxFrames, mask_disk  # noqa: E402
from sheet import export  # noqa: E402

NAME = HERE.name
OUT = "#14111c"


def splash():
    S = 2 * R + 20
    C = S // 2
    out = []
    for f in range(12):
        c = Canvas(S, S)
        if f == 0:                                           # the flask, falling in
            c.ellipse(C - 4, C - 14, C + 4, C - 6, M)
            c.rect(C - 1, C - 18, C + 1, C - 14, GLASS)
            c.pixel(C - 2, C - 12, L)
        else:
            g = min(1.0, f / 4.0)
            r = R * g
            fade = f >= 8
            c.ellipse(int(C - r), int(C - r * 0.55), int(C + r), int(C + r * 0.55), D if fade else M)
            if not fade:
                c.ellipse(int(C - r * 0.6), int(C - r * 0.3), int(C + r * 0.6), int(C + r * 0.3), L)
            for k in range(6 + TN * 2):                       # droplets thrown out, then falling back
                a = k * math.tau / (6 + TN * 2) + 0.3
                d = r + 4 + (f if f < 6 else 12 - f) * 2
                if d < S // 2 - 2:
                    c.rect(int(C + math.cos(a) * d), int(C + math.sin(a) * d * 0.55) - 1,
                           int(C + math.cos(a) * d) + 1, int(C + math.sin(a) * d * 0.55), L if f < 6 else M)
            if f <= 3:                                        # glass shards
                for k in range(4):
                    a = k * math.tau / 4 + 0.8
                    c.pixel(int(C + math.cos(a) * (6 + f * 4)), int(C + math.sin(a) * (4 + f * 3)), GLASS)
            if f >= 10 and f % 2:
                c = Canvas(S, S)
        c.outline(OUT)
        out.append(c)
    masks = [mask_disk(S, S, C, C, R if 1 <= k <= 4 else 0) for k in range(12)]
    return S, FxFrames(out, masks), [("burst", None, 12.0, False, {"hitbox": {"shape": "circle", "center": [C, C], "active": [1, 4]}})]


def pool():
    """The pool left on the ground (user 2026-12-02: "đẹp hơn, giống một vũng độc"): an uneven puddle of lobes with a
    dark rim, a glossy surface sheen, bubbles that swell and pop into rings, stray droplets and rising fumes; 8-frame loop."""
    S = 96
    C = S // 2
    lobes = [(0, 0, 26, 13), (-20, -5, 16, 10), (19, 4, 17, 10), (-6, 9, 15, 8), (12, -9, 13, 7), (-33, 5, 8, 6), (34, -3, 7, 5)]
    drops = [(-44, -10, 2), (44, -13, 2), (38, 19, 3), (-38, 19, 2), (4, -24, 2), (-14, 23, 2)]
    out = []
    for f in range(8):
        c = Canvas(S, S)
        for dx, dy, rx, ry in lobes:                          # the dark rim, a bit bigger than the body
            c.ellipse(C + dx - rx - 3, C + dy - ry - 2, C + dx + rx + 3, C + dy + ry + 2, D)
        for dx, dy, rx, ry in lobes:                          # the liquid
            c.ellipse(C + dx - rx, C + dy - ry, C + dx + rx, C + dy + ry, M)
        c.ellipse(C - 14, C - 3, C + 12, C + 7, D)            # the deep middle, darker
        for x, y, r in drops:                                 # splashed droplets round it
            c.ellipse(C + x - r, C + y - r, C + x + r, C + y + r, D)
            c.pixel(C + x, C + y - 1, M)
        w = 2 if f % 4 < 2 else 3                             # the glossy sheen, shimmering
        c.ellipse(C - 24, C - 11, C - 4, C - 11 + w, L)
        c.ellipse(C + 8, C - 4, C + 22, C - 4 + w - 1, L)
        for k in range(3 + TN):                               # bubbles: swell, pop into a ring, gone
            x = C - 26 + (k * 19 + TN * 5) % 52
            y = C - 4 + (k * 11) % 14
            ph = (f + k * 3) % 8
            if ph < 3:
                r = 1 + ph
                c.ellipse(x - r, y - r, x + r, y + r, L)
                c.pixel(x - r + 1, y - r + 1, "#ffffff")
            elif ph == 3:
                c.ellipse(x - 4, y - 3, x + 4, y + 3, L, fill=False)
        for k in range(3):                                    # fumes drifting up off it
            ph = (f + k * 3) % 8
            x = C - 20 + k * 20 + (1 if ph % 4 < 2 else -1)
            y = C - 14 - ph * 3
            if ph < 6:
                c.pixel(x, y, L)
                c.pixel(x + 1, y - 1, L)
                if ph < 3:
                    c.pixel(x - 1, y - 2, M)
        c.outline(OUT)
        out.append(c)
    return S, out

def soft_splash():
    """Redrawn 2026-12-09 (user: like Lôi tiễn / Bom khói): soft PVFX Foundry (CC0 1.0) toxic pieces in this tier's
    liquid colours (the pool's own D/M/L, so the splash and the pool it leaves are one poison), laid round the
    point it breaks on. Hit disk R on frames 1-4 as before; each tier adds one piece."""
    import fxparts
    S = 2 * R + 70
    C = S // 2
    PAL = (OUT, D, M, L)

    def centred(name, sc=1):   # the piece's body (not its foot) on a point
        part = fxparts.load(name, sc)
        bb = part[0][min(3, len(part[0]) - 1)].getbbox()
        return part, part[1][0] - (bb[0] + bb[2]) / 2, part[1][1] - (bb[1] + bb[3]) / 2

    def ring(c, f, name, start, n, rad, rot=0.3):
        part, ox, oy = centred(name)
        pts = [(C + math.cos(rot + k * math.tau / n) * rad, C + math.sin(rot + k * math.tau / n) * rad * 0.6, k) for k in range(n)]
        for x, y, k in sorted(pts, key=lambda q: q[1]):
            fxparts.put(c, part, f - start - k % 2, x + ox, y + oy, tint=PAL)

    out = []
    for f in range(12):
        c = Canvas(S, S)
        if TN >= 2:   # III: toxic bubbles swell and pop round the middle
            ring(c, f, "fxp-bubble-burst", 1, 3, R * 0.55)
        part, ox, oy = centred("fxp-toxic-explosion")
        fxparts.put(c, part, f, C + ox, C + oy, tint=PAL)            # I: the flask bursts into a toxic bloom
        if TN >= 1:   # II: drops splash down round its edge
            ring(c, f, "fxp-drip-splash", 2, 4, R)
        if TN >= 3:   # IV: spores puff out at the edge
            ring(c, f, "fxp-spore-burst", 2, 4, R * 0.9, 1.1)
        if TN >= 4:   # V: an outer crown of six splashes
            ring(c, f, "fxp-drip-splash", 4, 6, R + 14, 0.0)
        out.append(c)
    masks = [mask_disk(S, S, C, C, R if 1 <= k <= 4 else 0) for k in range(12)]
    return S, FxFrames(out, masks), [("burst", None, 12.0, False, {"hitbox": {"shape": "circle", "center": [C, C], "active": [1, 4]}})]


if HERE.name.startswith("poison-splash"):
    S, FR, spec = soft_splash()
    C = S / 2
    ANIM = [(spec[0][0], FR, spec[0][2], spec[0][3], spec[0][4])]
else:
    S, FR = pool()
    C = S / 2
    ANIM = [("loop", FR, 8.0, True, {})]

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=(C, C), preview_scale=2, gif_scale=2)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
