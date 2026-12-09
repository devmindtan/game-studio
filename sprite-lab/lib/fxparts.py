"""Thick PVFX Foundry (CC0 1.0) pieces layered onto a skill's own art, one new piece per tier (user 2026-12-09:
"Lôi tiễn… khá ổn, nâng cấp các chiêu còn lại"). A piece is imported once with `gamekit art fx import <id> <name>`
into sprites/<name>/fx/; families load it here and composite its frames over their canvases.

  part = fxparts.load("fxp-holy-smite", scale=2)      # x2 for families drawn at double density (px_scale 0.5)
  fxparts.put(canvas, part, frame_index, x, y)        # the piece's pivot lands on (x, y); out-of-range i = nothing
  fxparts.put(canvas, part, i, x, y, tint=GOLD)       # recolour the white-blue core to a palette (4 colours)

Draw pieces AFTER the hit mask is cut, so the damage area stays the family's (looks only, no balance change).
"""
import json
from pathlib import Path

from PIL import Image

SPRITES = Path(__file__).resolve().parents[1] / "sprites"
_cache = {}


# pieces that read as a sideways streak on a centred skill (user 2026-12-09, Bom nổ "vệt nổ ngang" twice)
ONE_SIDED = {"fxp-cluster-bomb"}


def placeable(meta):
    """False for a seamless horizontal strip (loop and at least twice as wide as tall, e.g. dark-mist 128x52):
    centred on a skill it sticks out to one side."""
    return not (meta.get("loop") and meta["w"] >= 2 * meta["h"])


def load(name, scale=1):
    key = (name, scale)
    if key not in _cache:
        d = SPRITES / name / "fx"
        m = json.loads((d / "fx.json").read_text())[name]
        if name in ONE_SIDED:
            raise SystemExit(f"fxparts: {name} nổ lan sang một bên thành vệt ngang (ONE_SIDED): chọn mảnh tròn quanh tâm")
        if not placeable(m):
            raise SystemExit(f"fxparts: {name} là dải lặp ngang ({m['w']}x{m['h']}, loop): làm nền/lát ngang, "
                             "không đặt làm mảnh quanh tâm chiêu (bài học 2026-12-09, Quạ bóng IV)")
        sh = Image.open(d / f"{name}.png").convert("RGBA")
        fr = []
        for i in range(m["n"]):
            x, y = (i % m["cols"]) * m["w"], (i // m["cols"]) * m["h"]
            im = sh.crop((x, y, x + m["w"], y + m["h"]))
            if scale != 1:
                im = im.resize((m["w"] * scale, m["h"] * scale), Image.NEAREST)
            fr.append(im)
        _cache[key] = (fr, (m["px"] * scale, m["py"] * scale))
    return _cache[key]


def frames(part):
    return len(part[0])


def _tint(im, pal):
    """Recolour by brightness into pal (dark..light, 4 colours), keeping alpha."""
    im = im.copy()
    px = im.load()
    cols = [tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in pal]
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a:
                lum = (r * 3 + g * 6 + b) // 10
                px[x, y] = cols[min(3, lum * 4 // 256)] + (a,)
    return im


def _white_flash(im):
    """True for a frame that is mostly near-white (the thin cross / lens flash PVFX opens a blast with)."""
    px = [p for p in im.getdata() if p[3] > 100]
    return bool(px) and sum(1 for p in px if p[0] + p[1] + p[2] > 690) >= 0.6 * len(px)


def put(c, part, i, x, y, tint=None, alpha=1.0):
    fr, (px, py) = part
    if not 0 <= i < len(fr):
        return
    im = fr[i]
    if _white_flash(im):   # user 2026-12-09 ("vệt nổ ngang"): PVFX's white cross-flash frame reads as a stray streak
        return
    if tint:
        im = _tint(im, tint)
    if alpha < 1.0:
        im = im.copy()
        im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
    c.img.alpha_composite(im, (int(x - px), int(y - py)))


def upgrade(anims, anchor, tier, spec):
    """A family's animations on a bigger canvas with this tier's pieces over its main animation.

    spec = {"anim": "burst", "size": (W, H), "at": (x, y),   # the new canvas and where the old anchor goes
            "pieces": [(name, start_frame, from_tier, "under"|"over", alpha, tint_or_None), ...],
            "scale": 2,        # optional: piece pixel size (2 for a double-density sprite, px_scale 0.5)
            "stretch": True}   # optional: a looping animation plays each whole piece once per loop
    Every animation is padded (one frame size per sheet); hit masks are padded, never redrawn, so the damage
    area is unchanged. Returns (anims, new_anchor)."""
    from spritekit import Canvas
    import fxkit
    W, H = spec["size"]
    ax, ay = spec["at"]
    ox, oy = int(ax - anchor[0]), int(ay - anchor[1])
    out = []
    for a in anims:
        name, frames = a[0], a[1]
        masks = getattr(frames, "hit_masks", None)
        if masks is None and name == spec["anim"]:
            masks = list(frames)   # no mask yet: the art before the pieces is the damage area (pieces never add reach)
        nf, nm = [], []
        sc, n = spec.get("scale", 1), len(frames)

        def lay(big, k, side):
            for pn, start, ft, where, al, tn in spec["pieces"]:
                if tier >= ft and where == side:
                    part = load(pn, sc)
                    i = (((k + start) % n) * len(part[0])) // n if spec.get("stretch") else k - start   # stretch: start shifts the phase
                    put(big, part, i, ax, ay, tint=tn, alpha=al)

        for k, c in enumerate(frames):
            big = Canvas(W, H)
            mine = name == spec["anim"]
            if mine:
                lay(big, k, "under")
                if spec.get("draw"):   # a family's own extra drawing per tier (same strokes as its art)
                    spec["draw"](big, k, n, tier, ax, ay)
            big.img.alpha_composite(c.img, (ox, oy))
            if mine:
                lay(big, k, "over")
            nf.append(big)
            if masks is not None:
                m = Canvas(W, H)
                m.img.alpha_composite(masks[k].img, (ox, oy))
                nm.append(m)
        frames2 = fxkit.FxFrames(nf, nm) if masks is not None else nf
        extra = dict(a[4]) if len(a) > 4 else {}
        hb = extra.get("hitbox")
        if hb and "center" in hb:
            extra["hitbox"] = dict(hb, center=[hb["center"][0] + ox, hb["center"][1] + oy])
        out.append((name, frames2, a[2], a[3], extra) + tuple(a[5:]))
    return out, (float(ax), float(ay))
