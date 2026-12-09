"""tierkit2: the I..V look of a family-drawn skill sprite (2026-11-29, skills-expansion). Tier I is the drawing as
is; II..V mix the light pixels toward ice, fire, violet, then gold, and from III a glow rim (stronger each tier) rings the art
(the game's rule: every skill changes its look by level, tests/integration/data/skill_tiers_test.gd)."""
from PIL import Image, ImageFilter

SUFFIX = ["", "-ii", "-iii", "-iv", "-v"]
TINT = [None, (158, 224, 255), (255, 154, 42), (195, 141, 245), (242, 193, 78)]


def split(name):
    """('shield-orbit-iii') -> ('shield-orbit', 2). Remembers the base for tierize's NO_RIM check."""
    global _BASE
    for t in range(4, 0, -1):
        if name.endswith(SUFFIX[t]):
            _BASE = name[: -len(SUFFIX[t])]
            return _BASE, t
    _BASE = name
    return name, 0


_BASE = None


def own_colour(canvas, outline=(20, 17, 28)):
    """The art's own accent colour: the mean of its bright saturated pixels (None when it is all grey)."""
    im = canvas.img
    px = im.load()
    n = sr = sg = sb = 0
    for y in range(0, im.size[1], 2):
        for x in range(0, im.size[0], 2):
            r, g, b, a = px[x, y]
            if a == 0 or (r, g, b) == outline:
                continue
            mx, mn = max(r, g, b), min(r, g, b)
            if mx > 120 and (mx - mn) / max(1, mx) > 0.35:
                n += 1
                sr += r
                sg += g
                sb += b
    if n < 6:
        return None
    r, g, b = sr / n, sg / n, sb / n
    k = 255 / max(r, g, b)                               # as bright as it goes, same hue
    return int(r * k), int(g * k), int(b * k)


def _grow(alpha, n):
    """The silhouette (alpha > 0) grown by n px, as a 0/255 mask (pixel exact, no blur)."""
    m = alpha.point(lambda v: 255 if v else 0)
    return m.filter(ImageFilter.MaxFilter(2 * n + 1)) if n > 0 else m


def apply(canvas, tier, outline=(20, 17, 28), index=0, rim=True):
    """Tint and dress one frame (a spritekit Canvas) in place for tier 0..4. User 2026-12-03: a thin rim was not an
    upgrade ("thêm mỗi cái đường line màu vàng làm gì"); each tier now adds something you see at a glance:
    II  a clear ice tint and a solid 2 px light rim
    III + a banded glow aura round the art (fire)
    IV  + a wider aura and sparkles flying round the edge (violet)
    V   + a three-band gold aura, dense sparkles and a white-hot core (the brightest pixels).
    rim=False (user 2026-12-05, assassin skills: "cái viền ... làm gì vậy"): no rim or aura bands; the tint, the
    sparkles still tell the tiers apart (no white-hot core either: user 2026-12-09 "bỏ cái màu trắng")."""
    if tier <= 0:
        return canvas
    im = canvas.img
    px = im.load()
    w, h = im.size
    # user 2026-12-03: "không phải chiêu nào cũng có đường viền màu vàng": the aura takes the skill's own colour
    # (the mean of its bright, saturated pixels: fire orange, ice blue, poison green), not one colour per tier
    tr, tg, tb = own_colour(canvas, outline) or (205, 225, 255)   # grey steel: a cold white glow
    mix = 0.25 + 0.05 * tier
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0 or (r, g, b) == outline:
                continue
            lum = (r * 3 + g * 6 + b) / 10
            sat = (max(r, g, b) - min(r, g, b)) / max(1, max(r, g, b))
            if lum > 80 and sat < 0.55:
                px[x, y] = (int(r + (tr - r) * mix), int(g + (tg - g) * mix), int(b + (tb - b) * mix), a)
            if tier >= 4 and lum > 200 and rim:            # V: the hottest parts burn white (not for NO_RIM: user 2026-12-09 "bỏ cái màu trắng")
                px[x, y] = (255, 250, 230, a)
    alpha = im.getchannel("A")
    art = im.copy()
    back = Image.new("RGBA", (w, h))
    bands = [] if not rim else [(2, 230)] + ([(4, 120)] if rim and tier >= 2 else []) + ([(6, 70)] if rim and tier >= 3 else []) + ([(9, 45)] if rim and tier >= 4 else [])
    for n, a in reversed(bands):                           # outer (faint) first, the rim last
        layer = Image.new("RGBA", (w, h), (tr, tg, tb, a))
        back.paste(layer, (0, 0), _grow(alpha, n))
    if tier >= 3:                                          # sparkles round the edge, moving frame by frame
        edge = _grow(alpha, 7).load()
        bp = back.load()
        seed = 1234 + index * 977
        n_sp = 10 if tier == 3 else 22
        tries = 0
        while n_sp > 0 and tries < 4000:
            tries += 1
            seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
            x, y = seed % w, (seed >> 12) % h
            if not edge[x, y] or alpha.getpixel((x, y)):
                continue
            n_sp -= 1
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                if 0 <= x + dx < w and 0 <= y + dy < h:
                    bp[x + dx, y + dy] = (255, 255, 255, 255) if (dx, dy) == (0, 0) else (tr, tg, tb, 255)
    back.alpha_composite(art)
    canvas.img = back
    return canvas


def tierize(anims, tier, rim=True):
    """Every frame of every animation; FxFrames keep their hit masks."""
    if tier <= 0:
        return anims
    if _BASE in NO_RIM:   # bug 2026-12-09: shuriken-rain was listed but its family never passed rim=False
        rim = False
    seen = {}
    for a in anims:
        for k, f in enumerate(a[1]):
            if id(f) not in seen:
                seen[id(f)] = True
                apply(f, tier, index=k, rim=rim)
    return anims


# Sprites whose tiers carry no rim/aura (user 2026-12-05: assassin skills, e.g. Bom nổ, Phi đao).
NO_RIM = {"throw-star", "knife-venom", "bomb-blast", "steel-wire", "knife-a", "crow-dive", "shuriken-rain",
          "curse-sigil", "flurry-cuts", "shuriken-storm", "shadow-crow",
          "shield-slam",   # user 2026-12-09: Khiên chấn "trắng trắng": the glow filled the gaps of the ring
          "sweep-slash",   # user 2026-12-09: "bỏ cái màu trắng của chiêu này"
          "roar-cone"}     # user 2026-12-09: Tiếng hét chiến trận, same white glow
