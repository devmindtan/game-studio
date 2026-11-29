"""tierkit2: the I..V look of a family-drawn skill sprite (2026-11-29, skills-expansion). Tier I is the drawing as
is; II..V mix the light pixels toward ice, fire, violet, then gold, and from III a glow rim (stronger each tier) rings the art
(the game's rule: every skill changes its look by level, tests/integration/data/skill_tiers_test.gd)."""
from PIL import Image

SUFFIX = ["", "-ii", "-iii", "-iv", "-v"]
TINT = [None, (158, 224, 255), (255, 154, 42), (195, 141, 245), (242, 193, 78)]


def split(name):
    """('shield-orbit-iii') -> ('shield-orbit', 2)."""
    for t in range(4, 0, -1):
        if name.endswith(SUFFIX[t]):
            return name[: -len(SUFFIX[t])], t
    return name, 0


def apply(canvas, tier, outline=(20, 17, 28)):
    """Tint and rim one frame (a spritekit Canvas) in place for tier 0..4."""
    if tier <= 0:
        return canvas
    im = canvas.img
    px = im.load()
    w, h = im.size
    tr, tg, tb = TINT[tier]
    mix = 0.3 + 0.05 * tier
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0 or (r, g, b) == outline:
                continue
            lum = (r * 3 + g * 6 + b) / 10
            sat = (max(r, g, b) - min(r, g, b)) / max(1, max(r, g, b))
            if lum > 90 and sat < 0.4:                     # only grey / white / pale parts (steel, light) take it
                px[x, y] = (int(r + (tr - r) * mix), int(g + (tg - g) * mix), int(b + (tb - b) * mix), a)
    if tier >= 2:
        rim = Image.new("RGBA", (w, h))
        rp = rim.load()
        for y in range(h):
            for x in range(w):
                if px[x, y][3]:
                    continue
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < w and 0 <= ny < h and px[nx, ny][3] and px[nx, ny][:3] == outline:
                        rp[x, y] = (tr, tg, tb, 90 + 40 * tier)
                        break
        im.alpha_composite(rim)
    return canvas


def tierize(anims, tier):
    """Every frame of every animation; FxFrames keep their hit masks."""
    if tier <= 0:
        return anims
    seen = {}
    for a in anims:
        for f in a[1]:
            if id(f) not in seen:
                seen[id(f)] = True
                apply(f, tier)
    return anims
