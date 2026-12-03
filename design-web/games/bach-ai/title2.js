// Title V3-V4 (plan 2026-12-03): the chosen dusk title, its great gate now the Cổng ải stone gate of the icon
// (red seal keystone, torches, a fire-lit mouth), and a living scene: drifting clouds, birds, flickering torches,
// embers rising from the gate. logo(kind) draws the name: "font" (the game's sans, carved like logo D) or
// "pixel" (hand-drawn bitmap letters, every stroke a whole pixel block).
const W = 1280, H = 720;
const cv = document.getElementById("sky"), c = cv.getContext("2d");
c.imageSmoothingEnabled = false;
const P = 4;   // one art pixel = 4 screen px (the game's pixel scale)
const px = (x, y, w, h, col) => { c.fillStyle = col; c.fillRect(x * P, y * P, w * P, h * P); };

const bands = ["#1a1030", "#2e1640", "#4a1c48", "#7a2a44", "#b0443a", "#e0703a", "#f2a04a"];
const ridge = (row, x) => 330 + row * 46 + Math.sin(x / (140 - row * 20) + row) * (14 + row * 6);
const clouds = [[80, 70, 46], [420, 120, 30], [760, 56, 38], [1100, 150, 26]];
const birds = [[200, 160], [232, 176], [260, 150]];
let embers = [];

function scene(t) {
  bands.forEach((col, i) => { c.fillStyle = col; c.fillRect(0, i * 52, W, 52); });
  c.fillStyle = "#ffd890"; c.beginPath(); c.arc(1040, 300, 74, 0, Math.PI * 2); c.fill();
  c.fillStyle = "#fff0c0"; c.beginPath(); c.arc(1040, 300, 56, 0, Math.PI * 2); c.fill();
  for (const [x0, y, w] of clouds) {   // flat pixel clouds drifting right, wrapping round
    const x = Math.round(((x0 + t * 0.012 * (60 - w)) % (W + 300)) - 150) / P | 0;
    px(x, y / P, w, 3, "#c8607080"); px(x + 4, y / P - 2, w - 10, 2, "#e0807880");
  }
  for (let row = 0; row < 4; row++) {   // far ridges with small pass gates, as the chosen title
    const col = ["#8a3a48", "#62283e", "#421c32", "#2a1224"][row];
    c.fillStyle = col;
    for (let k = 0; k < 9 - row; k++) {
      const gx = 120 + k * (150 + row * 40) + row * 37, gh = 16 + row * 10, gw = 10 + row * 5;
      if (gx > 820 && gx < 1240) continue;   // the great gate stands there
      const gy = Math.min(ridge(row, gx), ridge(row, gx + gw * 3));
      c.fillRect(gx, gy - gh, gw, gh + 40); c.fillRect(gx + gw * 2, gy - gh, gw, gh + 40);
      c.fillRect(gx - 2, gy - gh - 5, gw * 3 + 4, 6);
    }
    c.beginPath(); c.moveTo(0, H);
    for (let x = 0; x <= W; x += 8) c.lineTo(x, ridge(row, x));
    c.lineTo(W, H); c.fill();
  }
  for (const [bx, by] of birds) {   // a few birds gliding across, wings flapping
    const x = ((bx + t * 0.05) % (W + 100)) / P | 0, y = (by + Math.sin(t / 700 + bx) * 6) / P | 0;
    const up = Math.floor(t / 250 + bx) % 2;
    px(x, y + up, 1, 1, "#1a1020"); px(x + 1, y + 1, 1, 1, "#1a1020"); px(x + 2, y + up, 1, 1, "#1a1020");
  }
  gate(t);
  c.fillStyle = "#140a14"; c.beginPath(); c.moveTo(560, H);   // the near hill
  c.quadraticCurveTo(940, 596, W, 616); c.lineTo(W, H); c.fill();
  c.save(); c.translate(300, 430); c.scale(1.6, 1);   // the dark wash behind name and menu (chosen title)
  const wash = c.createRadialGradient(0, 0, 0, 0, 0, 300);
  wash.addColorStop(0, "#140a14d9"); wash.addColorStop(0.6, "#140a1499"); wash.addColorStop(1, "#140a1400");
  c.fillStyle = wash; c.fillRect(-300, -300, 600, 600); c.restore();
}

// the Cổng ải gate of the icon, at 4x: stones, lintel, red seal keystone, torches, the fire-lit arched mouth
function gate(t) {
  const X = 232, Y = 80;   // art-pixel origin (screen 928, 320)
  px(X, Y + 6, 56, 70, "#4a4250");
  for (let y = Y + 12; y < Y + 76; y += 7) px(X, y, 56, 1, "#2e2836");
  for (let y = Y + 12, k = 0; y < Y + 76; y += 7, k++) for (let x = X + (k % 2 ? 4 : 10); x < X + 56; x += 14) px(x, y, 1, Math.min(7, Y + 76 - y), "#2e2836");
  px(X - 4, Y, 64, 7, "#6a6074"); px(X - 4, Y, 64, 1, "#8e84a0");   // lintel
  px(X + 24, Y - 5, 8, 9, "#b3261e"); px(X + 27, Y - 2, 2, 3, "#f2c84a");   // seal keystone
  // arched mouth
  for (let y = 0; y < 50; y++) {
    const half = y < 10 ? Math.round(Math.sqrt(100 - (10 - y) ** 2) * 1.4) : 14;
    px(X + 28 - half, Y + 26 + y, half * 2, 1, "#0a0610");
  }
  const glow = 0.8 + 0.2 * Math.sin(t / 180);
  for (const [r, col] of [[16, "#3a1a10"], [11, "#8a3a18"], [6, "#f0a040"]]) {
    for (let y = -r; y <= 0; y++) {
      const half = Math.round(Math.sqrt(r * r - y * y) * glow);
      px(X + 28 - half, Y + 75 + y, half * 2, 1, col);
    }
  }
  for (const tx of [X + 8, X + 46]) {   // torches flicker
    const f = Math.floor(t / 120 + tx) % 3;
    px(tx, Y + 18, 2, 6, "#3a2418"); px(tx, Y + 14 - (f === 1 ? 1 : 0), 2, 4, "#f0a040"); px(tx, Y + 13 - f % 2, 1, 1, "#fff1a0");
  }
  if (Math.random() < 0.3) embers.push([X + 28 + (Math.random() * 16 - 8), Y + 70, 0]);   // embers out of the mouth
  embers = embers.filter((e) => e[2] < 90);
  for (const e of embers) { e[2]++; e[1] -= 0.4; e[0] += Math.sin(e[2] / 9) * 0.3; px(e[0] | 0, e[1] | 0, 1, 1, e[2] < 50 ? "#f0a040" : "#8a3a18"); }
}

// hand-drawn letters, 5x7 caps (I is 3 wide) with marks above; 1 = stroke
const GLYPH = {
  B: ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
  A: ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
  C: ["01111", "10000", "10000", "10000", "10000", "10000", "01111"],
  H: ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
  I: ["111", "010", "010", "010", "010", "010", "111"],
};
const MARK = { acute: ["00010", "00100"], hook: ["01100", "00010", "00100"] };

function pixelName(x0, y0, s) {   // "BÁCH ẢI" at s screen px per letter pixel: outline, shadow, light top row
  const word = [["B"], ["A", "acute"], ["C"], ["H"], null, ["A", "hook"], ["I"]];
  const cells = [];
  let x = 0;
  for (const g of word) {
    if (!g) { x += 3; continue; }
    const rows = GLYPH[g[0]];
    rows.forEach((r, y) => [...r].forEach((b, i) => { if (b === "1") cells.push([x + i, y + 4]); }));
    if (g[1]) MARK[g[1]].forEach((r, y) => [...r].forEach((b, i) => { if (b === "1") cells.push([x + i, y + (g[1] === "hook" ? 0 : 1)]); }));
    x += rows[0].length + 1;
  }
  // every letter pixel becomes a 2x2 block: strokes two cells thick read as solid letters, not stripes
  const thick = [];
  for (const [a, b] of cells) for (const [dx, dy] of [[0, 0], [1, 0], [0, 1], [1, 1]]) thick.push([a * 2 + dx, b * 2 + dy]);
  cells.length = 0; cells.push(...thick);
  const at = (cx, cy, col) => { c.fillStyle = col; c.fillRect(x0 + cx * s, y0 + cy * s, s, s); };
  const set = new Set(cells.map(([a, b]) => a + "," + b));
  for (const [a, b] of cells) for (const [dx, dy] of [[-1, 0], [1, 0], [0, -1], [0, 1], [1, 1], [-1, 1], [0, 2], [1, 2]]) {
    if (!set.has(a + dx + "," + (b + dy))) at(a + dx, b + dy, "#140a14");   // outline + 1 px drop below
  }
  for (const [a, b] of cells) if (!set.has(a + "," + (b + 1))) { at(a, b + 1, "#6a1a14"); }   // red drop under the strokes only
  for (const [a, b] of cells) at(a, b, set.has(a + "," + (b - 1)) ? "#fff0d0" : "#ffffff");   // top edges lit
}

function logo(kind) {
  const el = document.getElementById("name");
  if (kind === "pixel") { el.style.display = "none"; return () => pixelName(60, 250, 6); }
  return () => {};
}

function run(kind) {
  const overlay = logo(kind);
  const loop = (t) => { scene(t); overlay(); requestAnimationFrame(loop); };
  requestAnimationFrame(loop);
}
