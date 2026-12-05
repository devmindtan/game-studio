#!/usr/bin/env python3
"""Compare a game's production/ui/<name>.png with the committed version (git HEAD).

The committed set is the golden image: after `ui-shots`, every screen that changed is
listed with how many pixels moved and where, and a diff image (changed pixels red over a
dimmed copy) is written to builds/ui-diff/<name>.png so the agent zooms on exactly that
region instead of re-reading the whole screen (lessons 2026-11-17..12-05: clipped text,
offset icons found late by eye).

usage: ui_diff.py <game_dir> [name ...]     exit 0 always (a change can be intended)
"""
import io
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops


def committed(game: Path, rel: str):
    r = subprocess.run(["git", "-C", str(game), "show", f"HEAD:{rel}"], capture_output=True)
    return Image.open(io.BytesIO(r.stdout)).convert("RGB") if r.returncode == 0 else None


def main() -> int:
    game = Path(sys.argv[1]).resolve()
    want = sys.argv[2:]
    ui = game / "production" / "ui"
    out = game / "builds" / "ui-diff"
    out.mkdir(parents=True, exist_ok=True)
    changed = 0
    for png in sorted(ui.glob("*.png")):
        name = png.stem
        if want and not any(name.startswith(w) for w in want):
            continue
        old = committed(game, f"production/ui/{png.name}")
        new = Image.open(png).convert("RGB")
        if old is None:
            print(f"   new   {name} (no committed image)")
            continue
        if old.size != new.size:
            print(f"   size  {name}: {old.size} -> {new.size}")
            changed += 1
            continue
        mask = ImageChops.difference(old, new).convert("L").point(lambda v: 255 if v > 8 else 0)
        box = mask.getbbox()
        if box is None:
            continue
        n = sum(1 for v in mask.getdata() if v)
        pct = 100.0 * n / (new.width * new.height)
        view = Image.blend(new, Image.new("RGB", new.size, (0, 0, 0)), 0.6)
        view.paste((255, 40, 40), mask=mask)
        view.save(out / f"{name}.png")
        print(f"   diff  {name}: {n} px ({pct:.2f}%) in box x{box[0]}-{box[2]} y{box[1]}-{box[3]}"
              f" -> builds/ui-diff/{name}.png")
        changed += 1
    print(f"   ui-diff: {changed} screen(s) differ from HEAD")
    return 0


if __name__ == "__main__":
    sys.exit(main())
