#!/usr/bin/env python3
"""Family generator for the run's map events (games/bach-ai design-web run-shrine, user 2026-11-30: "cả 2 đều là
sự kiện ngẫu nhiên xuất hiện trên bản đồ … Tế đàn thì cần phải làm chỉnh chu hơn"). Drawn at double density
(px_scale 0.5), anchored at the base's ground centre.

event-altar     Tế đàn: a three-step stone dais, two rune pillars, a stone bowl and a floating blood crystal that bobs
                and pulses, embers rising ("idle", 8 frames, loops); "spent": the crystal gone dark, runes out.
event-cart      Xe hàng rong: a covered trader's cart (striped awning, crates, a coin sack, a hanging lantern that
                flickers, a pennant in the wind) and its trader beside it, waving ("idle", 6 frames, loops). The
                trader is an NPC drawn by the agent on the user's go-ahead (2026-11-30); replace with the user's art.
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

NAME = HERE.name
OUT = "#14111c"
STONE = ("#2e2a3a", "#4a4458", "#6a6478", "#8e889c", "#b4aec0")   # deep shadow .. top light (light from top-left)
MOSS = ("#2f4a2a", "#4a6a3a")
BLOOD = ("#3a0a14", "#7a1424", "#c0283a", "#ff5a6a", "#ffc0c8")
RUNE = ("#5a1a24", "#ff4a5a")
WOOD = ("#3a2414", "#5a3a22", "#7a5a32", "#a07a46")
CLOTH = ("#7a1a1a", "#b03030", "#e8d8b0", "#c8b088")
GOLD = ("#7a4a10", "#c98a2a", "#f2c14e", "#fff4b0")


def _block(c, x0, y0, x1, y1, ramp):
    """A stone block lit from the top-left: top face light, left edge light, right / bottom shadow."""
    c.rect(x0, y0, x1, y1, ramp[2])
    c.rect(x0, y0, x1, y0 + 2, ramp[4])          # top face
    c.rect(x0, y0, x0 + 1, y1, ramp[3])          # left edge
    c.rect(x1 - 2, y0 + 2, x1, y1, ramp[1])      # right shadow
    c.rect(x0, y1 - 1, x1, y1, ramp[0])          # bottom line


def altar(f, spent=False):
    W, H = 112, 132
    C, G = W // 2, H - 10                        # centre x, ground y
    c = Canvas(W, H)
    u = Canvas(W, H)                                              # under the art, never outlined: shadow, glow
    u.ellipse(C - 50, G - 6, C + 50, G + 8, "#00000055")          # its shadow on the field
    # three steps
    _block(c, C - 46, G - 14, C + 46, G, STONE)
    _block(c, C - 38, G - 26, C + 38, G - 14, STONE)
    _block(c, C - 28, G - 36, C + 28, G - 26, STONE)
    for x in (C - 40, C - 12, C + 20):                            # moss in the cracks
        c.rect(x, G - 2, x + 5, G - 1, MOSS[1])
        c.pixel(x + 2, G - 3, MOSS[0])
    c.line(C - 30, G - 8, C - 22, G - 5, STONE[0], 1)              # a crack
    # a carved sigil on the middle step: a circle with a fang mark, lit with the runes
    sig = RUNE[0] if spent else (RUNE[1] if f % 4 != 3 else BLOOD[2])
    c.ellipse(C - 7, G - 25, C + 7, G - 15, sig, fill=False)
    c.line(C, G - 24, C, G - 16, sig, 1)
    c.line(C - 3, G - 21, C + 3, G - 21, sig, 1)
    # candles on the base's corners, their flames flickering (out when spent)
    for kx in (C - 42, C + 38):
        c.rect(kx, G - 22, kx + 3, G - 14, "#e8dcc0")
        c.rect(kx + 3, G - 22, kx + 3, G - 14, "#b8a888")
        c.pixel(kx + 1, G - 23, "#3a2a1a")
        if not spent:
            h = 3 + (f + (kx > C)) % 3
            c.polygon([(kx, G - 24), (kx + 1, G - 24 - h), (kx + 3, G - 24)], GOLD[2])
            c.pixel(kx + 1, G - 25, GOLD[3])
    # pillars
    for px in (C - 34, C + 22):
        _block(c, px, G - 92, px + 12, G - 26, STONE)
        _block(c, px - 3, G - 98, px + 15, G - 90, STONE)          # capital
        for k in range(3):                                         # runes glowing down the pillar
            ry = G - 82 + k * 16
            lit = (not spent) and ((f + k) % 4 != 0)
            col = RUNE[1] if lit else RUNE[0]
            c.line(px + 4, ry, px + 8, ry + 4, col, 1)
            c.line(px + 8, ry, px + 4, ry + 4, col, 1)
            c.pixel(px + 6, ry - 2, col)
    # the bowl on the top step
    c.ellipse(C - 18, G - 46, C + 18, G - 34, STONE[1])
    c.ellipse(C - 16, G - 46, C + 16, G - 38, STONE[3])
    c.ellipse(C - 12, G - 45, C + 12, G - 40, BLOOD[0] if not spent else STONE[0])
    c.rect(C - 6, G - 36, C + 6, G - 32, STONE[2])
    if not spent:
        for kx in (C - 42, C + 38):
            u.ellipse(kx - 8, G - 34, kx + 11, G - 16, "#ffd36b30")
        bob = round(math.sin(f * math.tau / 8) * 3)
        cy = G - 66 + bob
        glow = 22 + (2 if f % 4 < 2 else 0)
        u.ellipse(C - glow, cy - glow, C + glow, cy + glow, "#c0283a30")
        u.ellipse(C - glow + 8, cy - glow + 8, C + glow - 8, cy + glow - 8, "#ff4a6a40")
        # the crystal: a faceted diamond, lit left, dark right
        c.polygon([(C, cy - 15), (C + 9, cy - 2), (C, cy + 14), (C - 9, cy - 2)], BLOOD[2])
        c.polygon([(C, cy - 15), (C - 9, cy - 2), (C, cy + 2)], BLOOD[3])
        c.polygon([(C, cy - 15), (C + 9, cy - 2), (C + 2, cy)], BLOOD[1])
        c.polygon([(C, cy + 2), (C + 9, cy - 2), (C, cy + 14)], BLOOD[1])
        c.line(C - 4, cy - 8, C - 2, cy - 4, BLOOD[4], 1)
        c.pixel(C - 3, cy - 9, "#ffffff")
        # a thin stream from the crystal into the bowl
        for y in range(cy + 16, G - 44, 3):
            c.pixel(C + (1 if (y // 3 + f) % 2 else 0), y, BLOOD[2])
        # embers rising
        for k in range(6):
            t = (f + k * 1.4) % 8
            ex = C - 20 + k * 8 + round(math.sin((t + k) * 0.9) * 2)
            ey = G - 48 - round(t * 7)
            if ey > 4:
                c.pixel(ex, ey, BLOOD[3] if t < 4 else BLOOD[2])
                if t < 2:
                    c.pixel(ex, ey + 1, BLOOD[4])
    else:
        cy = G - 60
        c.polygon([(C, cy - 10), (C + 6, cy), (C, cy + 9), (C - 6, cy)], STONE[1])   # a dead grey shard in the bowl
    c.outline(OUT)
    u.img.alpha_composite(c.img)
    return u, (float(C), float(G))


SKIN = ("#b17d5f", "#d19b69", "#f1bf92")
COAT = ("#3a2414", "#5a3a22", "#8a5a32")
HAT = ("#4a2a14", "#6b4a2b", "#8a6a3a")


def merchant(c, x, g, f):
    """The trader by the cart (user 2026-11-30: "tất nhiên là có người bán"): a chibi, big head under a wide hat,
    grey beard, brown coat, a pack on the back; waves (frames 0-3), then rests. x = feet centre, g = ground."""
    bob = 1 if f % 2 else 0
    # pack behind
    c.rect(x + 6, g - 30 + bob, x + 16, g - 16 + bob, COAT[0])
    c.rect(x + 7, g - 29 + bob, x + 15, g - 18 + bob, CLOTH[3])
    c.rect(x + 7, g - 25 + bob, x + 15, g - 24 + bob, COAT[1])
    # legs and boots
    c.rect(x - 6, g - 8, x - 2, g, COAT[0]); c.rect(x + 2, g - 8, x + 6, g, COAT[0])
    c.rect(x - 7, g - 2, x - 1, g, "#2a1a10"); c.rect(x + 1, g - 2, x + 7, g, "#2a1a10")
    # coat body with a belt and a coin pouch
    c.rect(x - 9, g - 24 + bob, x + 9, g - 7, COAT[1])
    c.rect(x - 9, g - 24 + bob, x - 7, g - 7, COAT[2])
    c.rect(x + 7, g - 24 + bob, x + 9, g - 7, COAT[0])
    c.rect(x - 9, g - 15, x + 9, g - 13, "#2a1a10")
    c.ellipse(x + 2, g - 14, x + 7, g - 9, GOLD[1]); c.pixel(x + 4, g - 12, GOLD[3])
    # arms: the far one down, the near one waving
    c.rect(x + 8, g - 22 + bob, x + 11, g - 13 + bob, COAT[1])
    wave = (-40, -46, -40, -34, -24, -24)[f % 6]   # the hand up by the hat, waving, then lowered
    c.line(x - 9, g - 22 + bob, x - 16, g + wave + 4, COAT[1], 3)
    c.rect(x - 19, g + wave - 2, x - 14, g + wave + 3, SKIN[2])
    # head: face, beard, eyes, nose
    hy = g - 38 + bob
    c.ellipse(x - 10, hy - 8, x + 10, hy + 10, SKIN[2])
    c.ellipse(x + 2, hy - 6, x + 10, hy + 8, SKIN[1])
    c.ellipse(x - 9, hy + 2, x + 9, hy + 14, "#c8c2d0")
    c.ellipse(x - 6, hy + 5, x + 6, hy + 14, "#e8e2f0")
    c.rect(x - 5, hy, x - 3, hy + 2, "#14111c"); c.rect(x + 3, hy, x + 5, hy + 2, "#14111c")
    c.rect(x - 1, hy + 2, x + 1, hy + 4, SKIN[0])
    # wide hat with a band and a feather
    c.ellipse(x - 17, hy - 11, x + 17, hy - 3, HAT[1])
    c.ellipse(x - 17, hy - 11, x + 17, hy - 8, HAT[2])
    c.rect(x - 9, hy - 20, x + 9, hy - 7, HAT[1])
    c.rect(x - 9, hy - 20, x - 7, hy - 7, HAT[2])
    c.rect(x - 9, hy - 10, x + 9, hy - 8, CLOTH[1])
    c.line(x + 7, hy - 12, x + 14, hy - 24, GOLD[2], 1)
    c.pixel(x + 14, hy - 25, GOLD[3])


def cart(f):
    W, H = 168, 126
    C, G = 66, H - 10
    c = Canvas(W, H)
    u = Canvas(W, H)
    u.ellipse(C - 56, G - 6, C + 56, G + 8, "#00000055")
    # the bed and its planks
    c.rect(C - 48, G - 40, C + 40, G - 18, WOOD[2])
    for y in range(G - 38, G - 18, 6):
        c.line(C - 48, y, C + 40, y, WOOD[1], 1)
    c.rect(C - 48, G - 40, C + 40, G - 38, WOOD[3])
    c.rect(C + 38, G - 40, C + 40, G - 18, WOOD[0])
    # shafts out the left
    c.line(C - 48, G - 24, C - 62, G - 12, WOOD[1], 2)
    # wheels
    for wx in (C - 30, C + 22):
        c.ellipse(wx - 14, G - 28, wx + 14, G, WOOD[0])
        c.ellipse(wx - 11, G - 25, wx + 11, G - 3, WOOD[2])
        c.ellipse(wx - 3, G - 17, wx + 3, G - 11, WOOD[0])
        for k in range(4):
            a = k * math.pi / 4
            c.line(round(wx + math.cos(a) * 10), round(G - 14 + math.sin(a) * 10),
                   round(wx - math.cos(a) * 10), round(G - 14 - math.sin(a) * 10), WOOD[1], 1)
    # crates, a coin sack
    for bx, by, s in ((C - 42, G - 58, 16), (C - 24, G - 54, 12)):
        c.rect(bx, by, bx + s, by + s, WOOD[3])
        c.rect(bx, by, bx + s, by + 1, "#c8a46a")
        c.line(bx, by, bx + s, by + s, WOOD[1], 1)
        c.rect(bx + s - 1, by, bx + s, by + s, WOOD[0])
    c.ellipse(C + 4, G - 62, C + 26, G - 40, CLOTH[3])
    c.ellipse(C + 6, G - 60, C + 18, G - 46, CLOTH[2])
    c.rect(C + 12, G - 66, C + 18, G - 60, CLOTH[3])
    c.pixel(C + 14, G - 52, GOLD[2]); c.pixel(C + 20, G - 46, GOLD[2]); c.pixel(C + 9, G - 44, GOLD[3])
    # awning on two poles, red / cream stripes
    for px in (C - 46, C + 36):
        c.rect(px, G - 92, px + 2, G - 40, WOOD[1])
    for k in range(8):
        x0 = C - 52 + k * 12
        col = CLOTH[1] if k % 2 == 0 else CLOTH[2]
        c.polygon([(x0, G - 94), (x0 + 12, G - 94), (x0 + 12, G - 82), (x0 + 6, G - 78), (x0, G - 82)], col)
    c.line(C - 52, G - 95, C + 44, G - 95, CLOTH[0], 2)
    # pennant waving
    wave = (0, 1, 2, 1, 0, -1)[f % 6]
    c.rect(C + 42, G - 108, C + 43, G - 94, WOOD[0])
    c.polygon([(C + 44, G - 108), (C + 58, G - 104 + wave), (C + 44, G - 100)], GOLD[2])
    # hanging lantern, flickering
    lx, ly = C - 44, G - 76
    c.line(lx, G - 82, lx, ly - 4, WOOD[0], 1)
    flick = (f * 5) % 3
    u.ellipse(lx - 12 - flick, ly - 10 - flick, lx + 12 + flick, ly + 14 + flick, "#ffd36b38")
    c.rect(lx - 4, ly - 4, lx + 4, ly + 8, GOLD[0])
    c.rect(lx - 3, ly - 2, lx + 3, ly + 6, GOLD[3] if flick != 1 else GOLD[2])
    merchant(c, C + 74, G, f)
    u.ellipse(C + 56, G - 4, C + 92, G + 5, "#00000055")
    c.outline(OUT)
    u.img.alpha_composite(c.img)
    return u, (float(C + 14), float(G))


if NAME == "event-altar":
    frames = [altar(f)[0] for f in range(8)]
    ANCHOR = altar(0)[1]
    ANIM = [("idle", frames, 8.0, True, {}), ("spent", [altar(0, True)[0]], 1.0, True, {})]
else:
    frames = [cart(f)[0] for f in range(6)]
    ANCHOR = cart(0)[1]
    ANIM = [("idle", frames, 6.0, True, {})]

if __name__ == "__main__":
    export(HERE, NAME, ANIM, anchor=ANCHOR, preview_scale=2, gif_scale=2)
    meta = HERE / f"{NAME}.json"
    m = json.loads(meta.read_text())
    m["px_scale"] = 0.5
    meta.write_text(json.dumps(m, indent=2) + "\n")
    print("OK", NAME)
