#!/usr/bin/env python3
"""Render sprite-lab/sprites/<name>/fx3d/scene.js (three.js) into fx/<name>.png + fx/fx.json.

Headless Chrome (WebGL on SwiftShader) draws every frame into one sheet canvas and screenshots it; this script then
hardens alpha and optionally quantizes colours, writing the same fx/ layout as `gamekit art fx import`, so the lab's
gen.py (templates/fx/gen.py) slices it unchanged.
usage: fx3d_render.py <sprite dir> <name> <three.module.js> [--chrome PATH]
"""
import argparse
import base64
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

PAGE = """<!doctype html><html><head><meta charset="utf-8">
<style>html,body{margin:0;background:transparent;overflow:hidden}canvas{display:block}</style></head><body>
<script type="module">
import * as THREE from './three.module.js';
import { config, setup } from './scene.js';
const { w, h, frames } = config;
const cols = Math.min(frames, 8), rows = Math.ceil(frames / cols);
const sheet = document.createElement('canvas'); sheet.width = cols * w; sheet.height = rows * h;
document.body.appendChild(sheet);
const ctx = sheet.getContext('2d');
const renderer = new THREE.WebGLRenderer({ antialias: false, alpha: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(w, h, false); renderer.setClearColor(0x000000, 0);
const scene = new THREE.Scene();
const camera = new THREE.OrthographicCamera(-w / 2, w / 2, h / 2, -h / 2, -1000, 1000); camera.position.z = 100;
const update = setup(THREE, scene, camera);
for (let i = 0; i < frames; i++) {
  update(config.loop ? i / frames : (frames > 1 ? i / (frames - 1) : 0), i);
  renderer.render(scene, camera);
  ctx.drawImage(renderer.domElement, (i % cols) * w, Math.floor(i / cols) * h);
}
const pre = document.createElement('pre'); pre.id = 'sheet'; pre.textContent = sheet.toDataURL('image/png');
document.body.appendChild(pre);
</script></body></html>
"""

CONFIG_RE = re.compile(r"export\s+const\s+config\s*=\s*(\{.*?\});", re.S)


def read_config(scene: Path) -> dict:
    m = CONFIG_RE.search(scene.read_text())
    if not m:
        sys.exit(f"{scene}: missing `export const config = {{...}};`")
    body = re.sub(r"//[^\n]*", "", m.group(1))
    body = re.sub(r"([{,]\s*)([A-Za-z_]\w*)\s*:", r'\1"\2":', body)
    body = re.sub(r",\s*([}\]])", r"\1", body)
    try:
        cfg = json.loads(body)
    except json.JSONDecodeError as e:
        sys.exit(f"{scene}: config must be plain literals (numbers, true/false, [x, y]): {e}")
    for k in ("w", "h", "frames", "fps", "pivot"):
        if k not in cfg:
            sys.exit(f"{scene}: config needs '{k}'")
    if not (1 <= cfg["frames"] <= 64 and 4 <= cfg["w"] <= 512 and 4 <= cfg["h"] <= 512):
        sys.exit(f"{scene}: frames 1-64, w/h 4-512")
    return cfg


def outline(img: Image.Image, fw: int, fh: int, color: str) -> Image.Image:
    """Paint each transparent pixel that touches an opaque one (4-neighbour, same frame) with [color]."""
    from PIL import ImageColor
    col = ImageColor.getrgb(color)[:3] + (255,)
    src = img.load()
    out = img.copy()
    dst = out.load()
    W, H = img.size
    for y in range(H):
        for x in range(W):
            if src[x, y][3]:
                continue
            fx, fy = x // fw * fw, y // fh * fh
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if fx <= nx < fx + fw and fy <= ny < fy + fh and src[nx, ny][3]:
                    dst[x, y] = col
                    break
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("name")
    ap.add_argument("three")
    ap.add_argument("--chrome", default=shutil.which("google-chrome") or shutil.which("chromium") or "")
    ap.add_argument("--run", default="", help="prefix command, e.g. limited")
    a = ap.parse_args()
    d = Path(a.dir)
    scene = d / "fx3d" / "scene.js"
    cfg = read_config(scene)
    if not a.chrome:
        sys.exit("no google-chrome / chromium found")
    cols = min(cfg["frames"], 8)
    rows = -(-cfg["frames"] // cols)
    W, H = cols * cfg["w"], rows * cfg["h"]

    with tempfile.TemporaryDirectory(prefix="gamekit-fx3d.") as tmp:
        t = Path(tmp)
        shutil.copy(a.three, t / "three.module.js")
        shutil.copy(scene, t / "scene.js")
        (t / "index.html").write_text(PAGE)
        cmd = ([a.run] if a.run else []) + [
            a.chrome, "--headless=new", "--no-sandbox", f"--user-data-dir={t / 'profile'}",
            "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files",
            "--virtual-time-budget=10000", "--dump-dom", (t / "index.html").as_uri()]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        m = re.search(r'id="sheet">data:image/png;base64,([A-Za-z0-9+/=]+)<', r.stdout)
        if not m:
            sys.exit("scene.js did not finish (JS error?). chrome stderr:\n" + r.stderr[-2000:])
        img = Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert("RGBA")
        if img.size != (W, H):
            sys.exit(f"sheet is {img.size}, expected {(W, H)}")

    if img.getextrema()[3][1] == 0:
        sys.exit("render is empty (fully transparent): check scene.js in Chrome devtools - "
                 f"open {scene} via a page, or look for a JS error")
    cut = int(cfg.get("alpha_cut", 96))
    a_ch = img.getchannel("A").point(lambda v: 255 if v >= cut else 0)
    colors = int(cfg.get("colors", 0))
    rgb = img.convert("RGB")
    if colors:
        rgb = rgb.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
    out = rgb.convert("RGBA")
    out.putalpha(a_ch)
    if cfg.get("outline"):   # 1 px dark outline round every shape, per frame (the lab's 2D sprites have one)
        out = outline(out, cfg["w"], cfg["h"], "#" + str(cfg["outline"]).lstrip("#"))

    fx = d / "fx"
    fx.mkdir(exist_ok=True)
    out.save(fx / f"{a.name}.png")
    meta = {a.name: {"n": cfg["frames"], "cols": cols, "w": cfg["w"], "h": cfg["h"],
                     "ms": round(1000 / cfg["fps"]), "loop": bool(cfg.get("loop", False)),
                     "px": cfg["pivot"][0], "py": cfg["pivot"][1],
                     "anim": str(cfg.get("anim", "play")), "hitbox": cfg.get("hitbox"),
                     "src": "fx3d/scene.js (three.js r170, MIT) rendered by gamekit art fx3d"}}
    (fx / "fx.json").write_text(json.dumps(meta, indent=1) + "\n")
    print(f"OK {a.name}: {cfg['frames']} frames {cfg['w']}x{cfg['h']} -> fx/{a.name}.png")


if __name__ == "__main__":
    main()
