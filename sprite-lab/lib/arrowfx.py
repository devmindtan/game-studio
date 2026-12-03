"""arrowfx: the Cung thủ's arrow drawn straight at each flight angle (no image rotation: stays crisp), double
density (px_scale 0.5), head at the canvas centre (anchor = hit point). Three looks to choose (2026-11-23):
  A wood: brown shaft, grey steel head, white fletching.
  B steel: pale steel shaft and head, a short white streak behind.
  C wind: green fletching with two wind lines trailing.
"""

from __future__ import annotations

import math

from spritekit import Canvas
from icefx import _p
from elementfx import _rim

X = "#1b1208"


def _along(c, cx, cy, ux, uy, d0, d1, col, w=1):
    """Line from d0 to d1 px behind the head (negative = ahead) along -u, width w (perpendicular)."""
    n = int(abs(d1 - d0)) + 1
    for k in range(n):
        d = d0 + (d1 - d0) * k / max(1, n - 1)
        x, y = cx - ux * d, cy - uy * d
        for s in range(-(w // 2), w - w // 2):
            _p(c, x - uy * s, y + ux * s, col)


def arrow(style: str, size: int, deg: float, frames: int = 4):
    out = []
    ux, uy = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    cx = cy = size / 2
    for f in range(frames):
        c = Canvas(size, size)
        if style == "b":                                  # streak first (under)
            _along(c, cx, cy, ux, uy, 18, 30 + (f % 2) * 3, "#ffffff", 1)
        if style == "c":
            for side in (-3, 3):
                _along(c, cx - uy * side, cy + ux * side, ux, uy, 16 + f, 24 + f * 2, "#bdf0c8", 1)
        shaft = {"a": "#a8743e", "b": "#d8e0ea", "c": "#a8743e"}[style]
        _along(c, cx, cy, ux, uy, 2, 20, shaft, 2)
        head = {"a": "#c0c8d0", "b": "#ffffff", "c": "#c0c8d0"}[style]
        for k in range(5):                                 # arrowhead: a small triangle
            wid = (0, 1, 1, 2, 2)[k]          # pointed tip, barbs behind
            for s in range(-wid, wid + 1):
                _p(c, cx - ux * k - uy * s * 0.9, cy - uy * k + ux * s * 0.9, head)
        fl = {"a": "#f0ece0", "b": "#a8b4c4", "c": "#4fb86a"}[style]
        for k in range(4):                                 # fletching at the tail, two vanes
            for s in (-2 - k // 2, 2 + k // 2):
                _p(c, cx - ux * (17 + k) - uy * s * 0.8, cy - uy * (17 + k) + ux * s * 0.8, fl)
        _rim(c, X)
        out.append(c)
    return out


# Tên nhanh's tiers (user 2026-12-03: "frame của tên nhanh và cấp bậc của nó hơi kì"): no aura round a tiny arrow;
# each tier is its own arrow, with more behind it as it climbs: II steel head + blue fletch + a short wind streak,
# III red-hot head + red fletch + two warm streaks, IV violet glowing head + long streak + sparks, V a golden arrow,
# a long bright trail and a glint at the tip.
TIERS = {
    1: {"shaft": "#a8743e", "head": "#c0c8d0", "fl": "#f0ece0", "trail": None, "len": 0, "lines": 0, "spark": None, "glow": None},
    2: {"shaft": "#9a6a3a", "head": "#eef4fa", "fl": "#5aa0e0", "trail": "#cfe6ff", "len": 10, "lines": 1, "spark": None, "glow": None},
    3: {"shaft": "#7a4a2a", "head": "#ff7a3a", "fl": "#d8303a", "trail": "#ffb070", "len": 14, "lines": 2, "spark": None, "glow": "#ffd0a0"},
    4: {"shaft": "#4a2a6a", "head": "#d8a8ff", "fl": "#8a4ad0", "trail": "#c8a0ff", "len": 18, "lines": 3, "spark": "#f0e0ff", "glow": "#f6eaff"},
    5: {"shaft": "#c89a30", "head": "#fff6c8", "fl": "#ffd860", "trail": "#ffe8a0", "len": 22, "lines": 3, "spark": "#ffffff", "glow": "#ffffff"},
}


def arrow_tier(tier: int, size: int, deg: float, frames: int = 4):
    """Tier 1..5 of Tên nhanh's arrow, drawn straight at [deg] (no rotation smear), head at the centre."""
    t = TIERS[tier]
    out = []
    ux, uy = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    cx = cy = size / 2
    for f in range(frames):
        c = Canvas(size, size)
        if t["trail"]:                                     # streaks behind it, longer and more by tier
            offs = [0] if t["lines"] == 1 else [-2, 2] if t["lines"] == 2 else [-3, 0, 3]
            for k, side in enumerate(offs):   # behind the fletching, broken into dashes: motion, not a fork
                start = 23 + abs(side) + (f + k) % 3
                end = start + t["len"] - abs(side) * 2
                d = start
                while d < end:
                    _along(c, cx - uy * side, cy + ux * side, ux, uy, d, min(end, d + 4), t["trail"], 1)
                    d += 6
        _along(c, cx, cy, ux, uy, 2, 20, t["shaft"], 2)
        for k in range(5):                                 # arrowhead: a small triangle
            wid = (0, 1, 1, 2, 2)[k]
            for s in range(-wid, wid + 1):
                _p(c, cx - ux * k - uy * s * 0.9, cy - uy * k + ux * s * 0.9, t["head"])
        if t["glow"]:                                      # the hot / glowing core of the head
            _p(c, cx - ux * 2, cy - uy * 2, t["glow"])
            _p(c, cx - ux * 3, cy - uy * 3, t["glow"])
        for k in range(4):                                 # fletching at the tail, two vanes
            for s in (-2 - k // 2, 2 + k // 2):
                _p(c, cx - ux * (17 + k) - uy * s * 0.8, cy - uy * (17 + k) + ux * s * 0.8, t["fl"])
        _rim(c, X)
        if t["spark"]:                                     # sparks shed along the trail / a glint at the tip
            for k in range(2 + (tier == 5)):
                d = 22 + ((f * 5 + k * 7) % (t["len"] + 2))
                side = (-3, 3, 0)[k]
                _p(c, cx - ux * d - uy * side, cy - uy * d + ux * side, t["spark"])
            if tier == 5 and f % 2 == 0:
                for dx, dy in ((0, -2), (0, 2), (-2, 0), (2, 0)):
                    _p(c, cx + ux * 2 + dx, cy + uy * 2 + dy, "#ffffff")
        out.append(c)
    return out
