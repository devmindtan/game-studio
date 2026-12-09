"""Tier pieces for any skill exported through sheet.export (user 2026-12-09: "hoàn thành các chiêu khác").

sprite-lab/tier_pieces.json maps a skill's base sprite name to a spec; every tier folder of it (<base>, <base>-i,
<base>-ii .. <base>-v) gets the pieces whose from_tier it has reached, on top of what its family draws. Lessons
built in (LESSONS.md 2026-12-09): one family of pieces per skill, tinted to the skill's own colours ("tạp nham"
otherwise), centred round the anchor (no one-sided strips: fxparts.placeable refuses them), hit masks untouched.

spec = {"anim": "burst",                       # the animation the pieces join (others are only padded)
        "tint": "auto" | [4 colours] | null,   # auto: 4 colours sampled from the skill's own art
        "pieces": [[name, start, from_tier, side, alpha, scale, dx, dy], ...]}
  start: a frame number, or "hit" / "hit+N" / "hit-N": the piece's brightest frame lands on the first hit frame (+N)
  from_tier: 1..5 (I..V); side: "under" | "over" (both kept behind the art, cut away where it is) | "top"
  (drawn above the art: only for a source the art comes out of, e.g. the storm cloud a bolt drops from); dx, dy: offset from the anchor in sprite px
The canvas grows to fit the pieces (centred on the anchor), capped by the gameplay "small" rule (192 x 256).
"""
import json
import re
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
SPEC_FILE = LAB / "tier_pieces.json"
TIERS = {None: 1, "i": 1, "ii": 2, "iii": 3, "iv": 4, "v": 5}
MAX_W, MAX_H = 192, 256


def split(name):
    m = re.match(r"^(.*?)(?:-(i|ii|iii|iv|v))?$", name)
    return m.group(1), TIERS[m.group(2)]


def _flash(part):
    best, bi = 0, 0
    for i, im in enumerate(part[0]):
        n = sum(1 for p in im.getdata() if p[3] and p[0] + p[1] + p[2] > 700)
        if n > best:
            best, bi = n, i
    return bi


def _auto_palette(frames):
    px = []
    for c in frames[len(frames) // 3: len(frames) // 3 + 3]:
        px += [p[:3] for p in c.img.getdata() if p[3] > 200]
    if not px:
        return None
    px.sort(key=lambda p: p[0] * 3 + p[1] * 6 + p[2])
    pick = [px[int(len(px) * q)] for q in (0.08, 0.4, 0.72, 0.97)]
    return tuple("#%02x%02x%02x" % p for p in pick)


def apply(name, animations, anchor):
    """(animations, anchor) with this tier's pieces, or unchanged when the skill has no spec."""
    if not SPEC_FILE.exists():
        return animations, anchor
    base, tier = split(name)
    spec = json.loads(SPEC_FILE.read_text()).get(base)
    if not spec:
        return animations, anchor
    import fxparts
    main = next(a for a in animations if a[0] == spec.get("anim", animations[0][0]))
    frames = main[1]
    hit0 = (main[4].get("hitbox", {}).get("active") or [0])[0] if len(main) > 4 else 0
    tint = spec.get("tint")
    if tint == "auto":
        tint = _auto_palette(frames)
    w, h = frames[0].width, frames[0].height
    ax, ay = anchor
    need_l, need_r, need_t, need_b = ax, w - ax, ay, h - ay
    pieces = []
    for name_, start, ft, side, al, sc, dx, dy in spec["pieces"]:
        part = fxparts.load(name_, sc)
        if isinstance(start, str):
            m = re.match(r"^hit([+-]\d+)?$", start)
            start = hit0 + int(m.group(1) or 0) - _flash(part)
        pw, ph = part[0][0].size
        px, py = part[1]
        need_l, need_r = max(need_l, px - dx), max(need_r, pw - px + dx)
        need_t, need_b = max(need_t, py - dy), max(need_b, ph - py + dy)
        pieces.append((name_, start, ft, side, al, sc, dx, dy))
    # grow each side only as far as the pieces need, never past the cap, and never crop the art (bug 2026-12-09:
    # centring on the anchor cut the cloud off Cột thánh quang)
    pl, pr = max(0, int(need_l - ax)), max(0, int(need_r - (w - ax)))
    pt, pb = max(0, int(need_t - ay)), max(0, int(need_b - (h - ay)))
    while w + pl + pr > MAX_W and (pl or pr):
        if pl >= pr: pl -= 1
        else: pr -= 1
    while h + pt + pb > MAX_H and (pt or pb):
        if pt >= pb: pt -= 1
        else: pb -= 1
    pr += (w + pl + pr) % 2
    pb += (h + pt + pb) % 2
    W, H = w + pl + pr, h + pt + pb
    cx, cy = int(ax + pl), int(ay + pt)
    up = {"anim": main[0], "size": (W, H), "at": (cx, cy), "pieces": []}

    out, new_anchor = fxparts.upgrade(animations, anchor, tier, up)
    # lay the pieces ourselves (fxparts.upgrade only pads here): under goes below the art, over above it
    from spritekit import Canvas
    import fxkit
    res = []
    for a in out:
        if a[0] != main[0]:
            res.append(a)
            continue
        nf = []
        for k, c in enumerate(a[1]):
            under, over, top = Canvas(W, H), Canvas(W, H), Canvas(W, H)
            for name_, start, ft, side, al, sc, dx, dy in pieces:
                if tier >= ft:
                    fxparts.put({"under": under, "over": over, "top": top}[side], fxparts.load(name_, sc), k - start,
                                cx + dx, cy + dy, tint=tint, alpha=al)
            # user 2026-12-09: "nâng cấp không phải là thay đổi": the skill's own art stays exactly as drawn;
            # pieces only ever sit behind it and are cut away wherever the old art is, so they frame it
            under.img.alpha_composite(over.img)
            # the art's filled silhouette (closing fills dither holes, or pieces show through a dotted disc)
            from PIL import ImageFilter
            art_a = (c.img.getchannel("A").point(lambda v: 255 if v > 0 else 0)
                     .filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(7)).point(lambda v: 255 - v))
            pa = under.img.getchannel("A")
            from PIL import ImageChops
            under.img.putalpha(ImageChops.multiply(pa, art_a))
            under.img.alpha_composite(c.img)
            under.img.alpha_composite(top.img)   # "top": the one piece the art grows out of (storm cloud)
            nf.append(under)
        masks = getattr(a[1], "hit_masks", None)
        res.append((a[0], fxkit.FxFrames(nf, masks) if masks is not None else nf) + tuple(a[2:]))
    return res, new_anchor
