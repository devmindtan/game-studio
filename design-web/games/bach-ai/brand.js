// Icon + logo mockups (plan 2026-12-03 V1-V2). Each page calls brand(direction): it paints the icon on a 64x64
// pixel canvas (shown at 256, 64 and 32 px, nearest) and fills the logo block. Sprites are the game's own.
const A = "assets/brand/";
const load = (f) => new Promise((ok) => { const i = new Image(); i.onload = () => ok(i); i.src = A + f; });

function px(g, x, y, w, h, c) { g.fillStyle = c; g.fillRect(x, y, w, h); }

// a 64x64 canvas, nearest-neighbour everywhere
function canvas64() {
  const c = document.createElement("canvas"); c.width = 64; c.height = 64;
  const g = c.getContext("2d"); g.imageSmoothingEnabled = false; return [c, g];
}

function ring(g, cx, cy, r, w, col) {   // a pixel ring (no anti-alias)
  for (let y = 0; y < 64; y++) for (let x = 0; x < 64; x++) {
    const d = Math.hypot(x + .5 - cx, y + .5 - cy);
    if (d <= r && d > r - w) px(g, x, y, 1, 1, col);
  }
}
function disc(g, cx, cy, r, col) { ring(g, cx, cy, r, r, col); }

// a sprite tinted one flat colour (seal stamp), keeping its silhouette
function silhouette(img, sx, sy, sw, sh, col) {
  const c = document.createElement("canvas"); c.width = sw; c.height = sh;
  const g = c.getContext("2d"); g.imageSmoothingEnabled = false;
  g.drawImage(img, sx, sy, sw, sh, 0, 0, sw, sh);
  g.globalCompositeOperation = "source-in"; g.fillStyle = col; g.fillRect(0, 0, sw, sh);
  return c;
}

async function paint(dir) {
  const [c, g] = canvas64();
  const knight = await load("knight.png");
  if (dir === "close") {
    // A · Cận mặt: the hero's head and shoulders fill the tile, sword across, a red sun behind
    px(g, 0, 0, 64, 64, "#1b1030");
    disc(g, 32, 30, 27, "#5a1830"); disc(g, 32, 30, 21, "#a8322e"); disc(g, 32, 30, 15, "#f0a040");
    for (let y = 46; y < 64; y++) px(g, 0, y, 64, 1, y % 4 < 2 ? "#120a20" : "#160c26");
    g.drawImage(knight, 6, 2, 36, 36, -8, -4, 72, 72);   // 2x: upper body of the 48x48 minifig
    px(g, 0, 0, 64, 2, "#0c0614"); px(g, 0, 62, 64, 2, "#0c0614"); px(g, 0, 0, 2, 64, "#0c0614"); px(g, 62, 0, 2, 64, "#0c0614");
  } else if (dir === "seal") {
    // B · Ấn triện: a red seal stamp, the hero as a cream silhouette, a hand-cut border
    px(g, 0, 0, 64, 64, "#efe2c4");
    px(g, 4, 4, 56, 56, "#b3261e");
    px(g, 8, 8, 48, 2, "#efe2c4"); px(g, 8, 54, 48, 2, "#efe2c4"); px(g, 8, 8, 2, 48, "#efe2c4"); px(g, 54, 8, 2, 48, "#efe2c4");
    [[13, 4], [40, 59], [4, 30], [59, 22], [27, 59]].forEach(([x, y]) => px(g, x, y, 3, 1, "#efe2c4"));   // worn stamp edge
    g.drawImage(silhouette(knight, 0, 0, 48, 48, "#efe2c4"), 0, 0, 48, 48, 8, 9, 48, 48);
  } else if (dir === "gate") {
    // D · Cổng ải: a stone dungeon gate, its dark mouth lit from inside (user 2026-12-03: no hero)
    // background kept simple at icon size (user 2026-12-03): dusk sky bands, two flat mountain cliffs
    [["#2a1838", 0], ["#4a2040", 14], ["#7a3040", 24], ["#b8503a", 32]].forEach(([c, y]) => px(g, 0, y, 64, 64 - y, c));
    for (let x = 0; x < 64; x++) {
      const h = x < 32 ? 30 - Math.round(x * 0.5) + (x % 7 === 3 ? 1 : 0) : 14 + Math.round((x - 32) * 0.55) - (x % 5 === 1 ? 1 : 0);
      px(g, x, 64 - (64 - h), 1, 64 - h, "#1c1222");   // cliffs rise to both edges, the gate sits in the saddle
    }
    const [gc, gg] = canvas64();   // the gate on its own canvas, drawn smaller so the pass shows around it
    {
      const g = gg;
      px(g, 6, 8, 52, 56, "#5c5464");                         // gate stones
      for (let y = 8; y < 64; y += 7) px(g, 6, y, 52, 1, "#3a3440");
      px(g, 4, 6, 56, 5, "#7a7084"); px(g, 4, 6, 56, 1, "#a49ab0");   // lintel
      px(g, 28, 3, 8, 8, "#b3261e"); px(g, 30, 5, 4, 4, "#f2c84a");  // keystone seal
      disc(g, 32, 34, 15, "#0a0610"); px(g, 17, 34, 30, 30, "#0a0610");   // arched mouth
      disc(g, 32, 52, 12, "#3a1a10"); disc(g, 32, 56, 8, "#8a3a18"); disc(g, 32, 59, 4, "#f0a040");   // glow below
      px(g, 17, 34, 30, 30, "rgba(0,0,0,0)");
      for (const x of [19, 25, 31, 37, 43]) px(g, x, 21, 2, 15, "#2a2430");   // raised portcullis teeth
      px(g, 17, 20, 30, 2, "#2a2430");
      [[10, 22], [52, 22]].forEach(([x, y]) => { px(g, x, y, 3, 6, "#f0a040"); px(g, x + 1, y - 2, 1, 2, "#fff1a0"); });   // torches
    }
    g.drawImage(gc, 0, 0, 64, 64, 10, 18, 44, 44);
    px(g, 0, 62, 64, 2, "#1c1222");
  } else {
    // C · Vòng vây: night field, the hero in the middle, a ring of monsters closing in, a gold sweep
    px(g, 0, 0, 64, 64, "#0e1a24");
    disc(g, 32, 34, 30, "#132634"); disc(g, 32, 34, 20, "#1a3242");
    ring(g, 32, 34, 15, 2, "#f2c84a");
    const slime = await load("slime_strip.png"), bat = await load("bat_strip.png"), gob = await load("goblin_strip.png");
    const foes = [[slime, 24, 24, 4, 30], [bat, 24, 24, 20, 2], [gob, 48, 48, 42, 26], [slime, 24, 24, 46, 44],
      [bat, 24, 24, 0, 2], [slime, 24, 24, 20, 46], [bat, 24, 24, 42, -2], [slime, 24, 24, -4, 46]];
    for (const [im, w, h, x, y] of foes) { const s = w === 48 ? 24 : 18; g.drawImage(im, 0, 0, w, h, x, y, s, s * h / w); }
    g.drawImage(knight, 0, 0, 48, 48, 8, 8, 48, 48);
  }
  return c;
}

function show(c, el, size) {
  const v = document.createElement("canvas"); v.width = size; v.height = size;
  const g = v.getContext("2d"); g.imageSmoothingEnabled = false;
  g.drawImage(c, 0, 0, size, size); el.appendChild(v);
}

async function brand(dir) {
  const c = await paint(dir);
  show(c, document.getElementById("big"), 256);
  show(c, document.getElementById("mid"), 64);
  show(c, document.getElementById("small"), 32);
  document.querySelectorAll(".shelf .me").forEach((el) => show(c, el, 48));
}
