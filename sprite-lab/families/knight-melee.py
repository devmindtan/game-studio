#!/usr/bin/env python3
"""Family generator for the Kiếm sĩ melee arcs that start at the hero and turn to the monster (user 2026-12-02:
the knight is melee; Thương đâm and Liên trảm replaced, Tiếng hét a cone). Eight directions each (fly_000 ..
fly_315, picked by run.gd _fly_anim), drawn per direction (no rotsprite smear) with an "arc" hitbox from the
anchor = the hero. Tiers I-V by tierkit2 (<name>, <name>-ii .. -v).

sweep-slash  Chém quét (Thường): a fat tapered crescent swept across the front over 4 frames (redrawn 2026-12-02),
             then it thins, glints flung off. Ref: Vampire Survivors Whip / Halls of Torment sweeping weapons: wide, low damage, readable.
great-sword  Trọng kiếm (Sử thi): a heavy overhead cleave, a long narrow blade path ahead with a ground crack and
             white flash at the end. Ref: greatsword "slam line" attacks (long telegraph-free line, high damage).
roar-cone    Tiếng hét (Hiếm): a cone of sound: three widening arcs rolling out with a swirl inside (a sonic
             vortex), then fading. Ref: shout/cone breath attacks (Diablo-like war cry cones).
Chạy: gamekit art run <tên>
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

NAME = HERE.name
OUT = "#14111c"
STEEL = ("#4a5468", "#9aa6bc", "#e8eef8")
DUST = ("#6a5a48", "#9a8a70")
ROAR = ("#7a3a10", "#d08a2a", "#ffd27a", "#fff2c8")
DIRS = [0, 45, 90, 135, 180, 225, 270, 315]


def _pt(cx, cy, ang, r):
    return cx + math.cos(ang) * r, cy + math.sin(ang) * r


def _band(c, cx, cy, a0, a1, r0, r1, col):
    """Fill the ring sector between angles a0..a1 (rad) and radii r0..r1 as one solid polygon (no pixel gaps)."""
    if a1 < a0:
        a0, a1 = a1, a0
    steps = max(4, int((a1 - a0) * r1 / 4))
    outer = [_pt(cx, cy, a0 + (a1 - a0) * i / steps, r1) for i in range(steps + 1)]
    inner = [_pt(cx, cy, a1 - (a1 - a0) * i / steps, r0) for i in range(steps + 1)]
    c.polygon([(int(round(x)), int(round(y))) for x, y in outer + inner], col)


def _hb(C, deg, r, half, a0, a1):
    return {"hitbox": {"shape": "arc", "center": [float(C), float(C)], "radius": float(r), "inner": 0.0,
                       "dir_deg": float(deg), "half_angle_deg": float(half), "active": [a0, a1]}}


def _taper(c, cx, cy, a0, a1, r, wmax, col, head=0.5):
    """A crescent along the arc a0..a1 at radius r: thickness 0 at both tips, wmax at fraction `head` of the way
    (a slash trail is fattest just behind its leading edge)."""
    steps = max(8, int(abs(a1 - a0) * r / 3))
    outer, inner = [], []
    for i in range(steps + 1):
        u = i / steps
        a = a0 + (a1 - a0) * u
        w = wmax * (math.sin(math.pi * min(1.0, u / (2 * head))) if u < head else math.sin(math.pi * (0.5 + 0.5 * (u - head) / max(0.01, 1 - head))))
        outer.append(_pt(cx, cy, a, r))
        inner.append(_pt(cx, cy, a, r - max(0.0, w)))
    c.polygon([(int(round(x)), int(round(y))) for x, y in outer + inner[::-1]], col)


def sweep(deg):
    """Chém quét (redrawn 2026-12-02, user: "hơi xấu"): a fat crescent slash swept across the front, tapered at
    both tips, white leading edge over steel, wind streaks trailing it, then a fading crescent and glints."""
    R, S = 72, 160
    C = S // 2
    d = math.radians(deg)
    half = math.radians(85)
    out = []
    for f in range(10):
        c = Canvas(S, S)
        if f <= 4:                                       # the swing: the crescent grows behind the blade tip
            head = -half + 2 * half * min(1.0, (f + 1) / 4.0)
            tail = max(-half, head - math.radians(150))
            a0, a1 = d + tail, d + head
            _taper(c, C, C, a0, a1, R + 2, 24, STEEL[0], head=0.75)
            _taper(c, C, C, a0, a1, R, 19, STEEL[1], head=0.78)
            _taper(c, C, C, a0 + (a1 - a0) * 0.35, a1, R - 1, 9, STEEL[2], head=0.85)
            for k in range(4):                           # wind streaks inside the arc, behind the blade
                a = a1 - math.radians(22 + k * 24)
                if a > a0:
                    x0, y0 = _pt(C, C, a, R - 26 - k * 3)
                    x1, y1 = _pt(C, C, a - math.radians(14), R - 26 - k * 3)
                    c.line(int(x0), int(y0), int(x1), int(y1), STEEL[1], 1)
        elif f <= 7:                                     # the crescent thins and fades
            w = 16 - (f - 5) * 5
            _taper(c, C, C, d - half, d + half, R, w + 3, STEEL[0], head=0.6)
            _taper(c, C, C, d - half, d + half, R - 1, w, STEEL[1] if f < 7 else STEEL[0], head=0.6)
        for k in range(5):                               # glints flung off the edge
            if 4 <= f <= 9 and (k + f) % 2 == 0:
                a = d - half * 0.8 + 1.6 * half * k / 4
                x, y = _pt(C, C, a, R + 4 + (f - 4) * 3)
                c.pixel(int(x), int(y), STEEL[2])
                c.pixel(int(x) + 1, int(y), STEEL[1])
        c.outline(OUT)
        out.append(c)
    return out, _hb(C, deg, R, 85, 1, 4)


def great(deg):
    L, S = 92, 192
    C = S // 2
    d = math.radians(deg)
    ux, uy = math.cos(d), math.sin(d)
    px, py = -uy, ux
    out = []
    for f in range(10):   # 8 directions x 10 frames: under the 16384 px strip limit
        c = Canvas(S, S)
        if f <= 1:                                       # the blade comes down: a thin white line grows
            n = (f + 1) / 2.0
            c.line(C, C, int(C + ux * L * n), int(C + uy * L * n), STEEL[2], 2)
        elif f <= 6:                                     # the cleave: a wide blade path, thick then thinner
            w = 16 - (f - 2) * 3
            def side(t, k):
                ww = w * math.sin(math.pi * min(1.0, t / L)) ** 0.6 * k
                return (int(C + ux * t + px * ww), int(C + uy * t + py * ww))
            ts = list(range(8, L + 1, 6)) + [L]
            c.polygon([side(t, 1.25) for t in ts] + [side(t, -1.25) for t in reversed(ts)], STEEL[0])
            c.polygon([side(t, 1) for t in ts] + [side(t, -1) for t in reversed(ts)], STEEL[1])
            c.polygon([side(t, 0.35) for t in ts] + [side(t, -0.1) for t in reversed(ts)], STEEL[2])
            if f <= 3:                                   # a flash where it bites the ground
                ex, ey = C + ux * L, C + uy * L
                c.ellipse(int(ex) - 12, int(ey) - 12, int(ex) + 12, int(ey) + 12, STEEL[2])
        if f >= 3:                                       # the ground crack along the line, jagged
            g = min(1.0, (f - 2) / 4.0)
            prev = (C + ux * 14, C + uy * 14)
            for k in range(1, 12):
                t = 14 + (L - 14) * k / 11 * g
                j = (5 if k % 2 else -5)
                pt = (C + ux * t + px * j, C + uy * t + py * j)
                if f < 9 or k % 2:
                    c.line(int(prev[0]), int(prev[1]), int(pt[0]), int(pt[1]), DUST[0], 3)
                prev = pt
        c.outline(OUT)
        out.append(c)
    return out, _hb(C, deg, L, 9, 2, 5)


def roar(deg):
    R, S = 88, 192
    C = S // 2
    d = math.radians(deg)
    half = math.radians(32)
    out = []
    for f in range(10):   # 8 directions x 10 frames: under the 16384 px strip limit
        c = Canvas(S, S)
        for j, col in ((0, ROAR[1]), (4, ROAR[2]), (8, ROAR[3])):   # three sound arcs rolling out
            r = 18 + (f - j / 4.0) * 14
            if 14 < r <= R and f <= 8:
                _band(c, C, C, d - half * (r / R + 0.3) / 1.3, d + half * (r / R + 0.3) / 1.3, r - 3, r, col)
        if 1 <= f <= 7:                                  # the vortex: rings spinning along the cone, wider further out
            for k in range(4):
                t = (k + 1) / 5.0 * min(1.0, f / 5.0)
                r = 16 + t * (R - 20)
                rr = 4 + r * math.tan(half) * 0.55
                x, y = _pt(C, C, d, r)
                for m in range(10):                      # a broken ring: the gap turns frame by frame
                    if (m + f + k) % 5 == 0:
                        continue
                    a1 = m * math.tau / 10 + f * 0.9
                    a2 = a1 + math.tau / 12
                    q1 = (x + math.cos(a1) * rr * 0.45, y + math.sin(a1) * rr)
                    q2 = (x + math.cos(a2) * rr * 0.45, y + math.sin(a2) * rr)
                    # the ring stands across the cone: squash along the cone's axis, then turn to it
                    def turn(q):
                        dx, dy = q[0] - x, q[1] - y
                        return (int(x + dx * math.cos(d) - dy * math.sin(d)), int(y + dx * math.sin(d) + dy * math.cos(d)))
                    c.line(*turn(q1), *turn(q2), ROAR[2] if m % 2 else ROAR[3], 2)
        c.outline(OUT)
        out.append(c)
    return out, _hb(C, deg, R, 32, 2, 7)


MAKERS = {"sweep-slash": (sweep, 16.0), "great-sword": (great, 14.0), "roar-cone": (roar, 14.0)}
BASE, TIER = tierkit2.split(NAME)
MAKE, FPS = MAKERS[BASE]
ANIM = []
for deg in DIRS:
    frames, hb = MAKE(deg)
    ANIM.append(("fly_%03d" % deg, frames, FPS, False, hb))
ANIM = tierkit2.tierize(ANIM, TIER)
S0 = {"sweep-slash": 160, "great-sword": 192, "roar-cone": 192}[BASE]

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=(S0 / 2.0, S0 / 2.0), preview_scale=1, gif_scale=1)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
