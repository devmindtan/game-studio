#!/usr/bin/env python3
"""Family generator for Kiếm mặt trời (Kiếm sĩ, Huyền thoại; replaces the ranged Thái dương xạ, user 2026-12-02:
the knight is melee). The hero raises the sword: a beam of light shoots up (lead-in), a sun swells round the hero with
turning rays, then bursts into a ring of fire that sweeps out and burns what it touches (hit frames 4-7).
Ref: solar / holy nova bursts in action RPGs (a charge-up glow, then an expanding fire ring); avoid a projectile.
Tiers I-V by tierkit2 (sun-blade, sun-blade-ii .. -v). Chạy: gamekit art run sun-blade
"""
TIER_FILE = globals().get("TIER_FILE", __file__)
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
sys.path.insert(0, str(_ws() / "tools/gamekit/pipeline"))
sys.path.insert(0, str(Path(TIER_FILE).resolve().parents[2] / "lib"))
from spritekit import Canvas  # noqa: E402
from sheet import export  # noqa: E402
import tierkit2  # noqa: E402
from fxkit import FxFrames, mask_disk  # noqa: E402

NAME = HERE.name
OUT = "#2a1006"
SUN = ("#8a2a08", "#e0601a", "#ffa02a", "#ffd860", "#fff6c8")
R = 84
W = H = 2 * R + 16
C = W // 2


def _disc(c, r, col):
    c.ellipse(int(C - r), int(C - r), int(C + r), int(C + r), col)


def _rays(c, r0, r1, n, spin, col, w=2):
    for k in range(n):
        a = k * math.tau / n + spin
        c.line(int(C + math.cos(a) * r0), int(C + math.sin(a) * r0), int(C + math.cos(a) * r1),
               int(C + math.sin(a) * r1), col, w)


def _band(c, a0, a1, r0, r1, col):
    steps = max(3, int((a1 - a0) * r1 / 4))
    outer = [(C + math.cos(a0 + (a1 - a0) * i / steps) * r1, C + math.sin(a0 + (a1 - a0) * i / steps) * r1) for i in range(steps + 1)]
    inner = [(C + math.cos(a1 - (a1 - a0) * i / steps) * r0, C + math.sin(a1 - (a1 - a0) * i / steps) * r0) for i in range(steps + 1)]
    c.polygon([(int(round(x)), int(round(y))) for x, y in outer + inner], col)


def _fire_ring(c, r, w, f):
    """A solid ring of fire w thick at radius r, flame tongues licking outward (they shift each frame)."""
    seg = 24
    for k in range(seg):
        a0, a1 = k * math.tau / seg, (k + 1) * math.tau / seg + 0.01
        _band(c, a0, a1, r - w - 2, r, SUN[1])
        _band(c, a0, a1, r - w, r - 2, SUN[2])
        _band(c, a0, a1, r - w * 0.6, r - w * 0.3, SUN[3])
    n = 18
    for k in range(n):                                   # tongues: triangles out from the ring
        a = k * math.tau / n + f * 0.11
        ln = w * (1.2 if (k + f) % 3 == 0 else 0.7)
        hw = math.tau / n * 0.35
        pts = [(C + math.cos(a - hw) * r, C + math.sin(a - hw) * r), (C + math.cos(a) * (r + ln), C + math.sin(a) * (r + ln)),
               (C + math.cos(a + hw) * r, C + math.sin(a + hw) * r)]
        c.polygon([(int(x), int(y)) for x, y in pts], SUN[1] if k % 2 else SUN[2])


# Tier look (user 2026-12-09, Lốc xoáy lesson): each tier draws more of the same sun with this file's own
# strokes and SUN colours (no foreign pieces): II inner fire ring, III long rays, IV hilt sunburst + more embers,
# V halo. Hit masks stay mask_disk(hit_r), so reach is unchanged.
def frames():
    out, masks = [], []
    for f in range(14):
        c = Canvas(W, H)
        hit_r = 0
        if f <= 1:                                       # the sword is raised: a beam shoots up, a glow at the hilt
            h = 26 + f * 34
            c.line(C, C - 6, C, C - 6 - h, SUN[3], 5)
            c.line(C, C - 6, C, C - 6 - h, SUN[4], 2)
            if TIER >= 3:                                # IV: two slanted beams join it, a sunburst from the hilt
                for dx in (-1, 1):
                    c.line(C, C - 6, C + dx * h // 2, C - 6 - h * 3 // 4, SUN[2], 3)
                    c.line(C, C - 6, C + dx * h // 2, C - 6 - h * 3 // 4, SUN[4], 1)
            _disc(c, 6 + f * 3, SUN[3])
            _disc(c, 3 + f * 2, SUN[4])
        elif f <= 3:                                     # the sun swells round the hero, rays turning
            r = 16 + (f - 2) * 14
            if TIER >= 4:                                # V: a white-gold halo rings the swelling sun
                for d in (18, 19, 20):
                    c.ellipse(int(C - r - d), int(C - r - d), int(C + r + d), int(C + r + d), SUN[4] if d < 20 else SUN[3], fill=False)
            _rays(c, r + 2, r + 14, 12, f * 0.25, SUN[2], 3)
            _disc(c, r + 3, SUN[1])
            _disc(c, r, SUN[2])
            _disc(c, r * 0.7, SUN[3])
            _disc(c, r * 0.35, SUN[4])
        elif f <= 7:                                     # it bursts: a fire ring sweeps out, the core flashes away
            k = (f - 4) / 3.0
            r = 36 + (R - 36) * k
            if f == 4:
                _disc(c, 34, SUN[4])
            elif f == 5:
                _disc(c, 22, SUN[3])
            if TIER >= 2 and f <= 6:                     # III: long sun rays shoot out past the ring
                _rays(c, r + 4, min(r + 22, C - 3), 8, 0.2 + f * 0.05, SUN[3], 3)
                _rays(c, r + 4, min(r + 22, C - 3), 8, 0.2 + f * 0.05, SUN[4], 1)
            _rays(c, r * 0.5, r * 0.5 + 10, 12, 0.13, SUN[3], 2)
            if TIER >= 1 and f >= 5:                     # II: a second, thinner fire ring trails inside the first
                _fire_ring(c, r * 0.62, 7, f + 1)
            _fire_ring(c, r, 14 - (f - 4) * 2, f)
            hit_r = r + 4
        else:                                            # embers drift up and fade
            nq = 28 if TIER >= 3 else 14                 # IV: twice the embers
            for q in range(nq):
                if (q + f) % 2 or f < 11:
                    a = q * math.tau / nq + 0.4
                    rr = R - 6 - (q % 4) * 5
                    x, y = int(C + math.cos(a) * rr), int(C + math.sin(a) * rr) - (f - 8) * 3
                    c.ellipse(x - 1, y - 1, x + 1, y + 1, SUN[2] if f < 11 else SUN[1])
        c.outline(OUT)
        out.append(c)
        masks.append(mask_disk(W, H, C, C, hit_r))
    return [("burst", FxFrames(out, masks), 14.0, False,
             {"hitbox": {"shape": "circle", "center": [float(C), float(C)], "radius": float(R), "active": [4, 7]}})]


BASE, TIER = tierkit2.split(NAME)
ANIM = tierkit2.tierize(frames(), TIER)

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=(float(C), float(C)), preview_scale=1, gif_scale=1)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
