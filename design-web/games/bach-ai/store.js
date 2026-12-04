// V9 store art (plan 2026-12-04): Steam capsules from the title's dusk gate, the user's hand-drawn logo and the heroes.
// Every piece is existing art: scene() and pixelName() of title2.js, the 48 px hero sprites (built from the user's
// drawings) and the monster strips. compose(ctx, w, h, look) lays them out; the page shows header 920x430, small
// 462x174 and library 600x900 (at half size) of one look: "gate", "horde" or "hero".
const IMG = {};
const NAMES = ["knight", "mage", "archer", "assassin", "slime", "bat", "goblin"];

function load() {
  return Promise.all(NAMES.map((n) => new Promise((ok) => {
    const im = new Image(); im.onload = () => { IMG[n] = im; ok(); }; im.src = "assets/store/" + n + ".png";
  })));
}

// the scene with no logo at a fixed moment (torches lit, embers up), and the logo alone trimmed to its pixels
function sources() {
  for (let i = 0; i < 400; i++) scene(4000 + i * 16);   // let embers rise
  const bg = document.createElement("canvas"); bg.width = W; bg.height = H;
  bg.getContext("2d").drawImage(cv, 0, 0);
  c.clearRect(0, 0, W, H);
  pixelName(20, 20, 6);
  const d = c.getImageData(0, 0, W, H).data;
  let x0 = W, y0 = H, x1 = 0, y1 = 0;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (d[(y * W + x) * 4 + 3]) {
    x0 = Math.min(x0, x); y0 = Math.min(y0, y); x1 = Math.max(x1, x); y1 = Math.max(y1, y);
  }
  const lg = document.createElement("canvas"); lg.width = x1 - x0 + 1; lg.height = y1 - y0 + 1;
  lg.getContext("2d").drawImage(cv, x0, y0, lg.width, lg.height, 0, 0, lg.width, lg.height);
  return { bg, logo: lg };
}

// cover-fit the scene, keeping the point (fx, fy) of it (0..1) as close to the same spot of the frame as it can
function cover(x, src, w, h, fx, fy) {
  const s = Math.max(w / src.width, h / src.height);
  const sw = w / s, sh = h / s;
  const sx = Math.min(Math.max(src.width * fx - sw * fx, 0), src.width - sw);
  const sy = Math.min(Math.max(src.height * fy - sh * fy, 0), src.height - sh);
  x.drawImage(src, sx, sy, sw, sh, 0, 0, w, h);
}

function sprite(x, n, cx, feet, s, flip) {   // a sprite by its feet (bottom centre), whole-number scale
  const im = IMG[n];
  x.save(); x.translate(Math.round(cx), Math.round(feet));
  if (flip) x.scale(-1, 1);
  x.drawImage(im, -im.width * s / 2, -im.height * s, im.width * s, im.height * s);
  x.restore();
}

function logoAt(x, logo, cx, top, width) {   // the logo at a whole-number fraction so its pixel blocks stay square
  const k = Math.max(1, Math.round(width / logo.width * 6)) / 6;
  const w = logo.width * k, h = logo.height * k;
  x.drawImage(logo, Math.round(cx - w / 2), Math.round(top), Math.round(w), Math.round(h));
  return h;
}

function shade(x, w, h, from, to) {   // a dark wash so the logo and heroes read on the bright sky
  const g = x.createLinearGradient(0, 0, 0, h);
  g.addColorStop(0, from); g.addColorStop(1, to);
  x.fillStyle = g; x.fillRect(0, 0, w, h);
}

const HEROES = ["knight", "mage", "archer", "assassin"];

function compose(x, w, h, look, src) {
  x.imageSmoothingEnabled = false;
  const tall = h > w, small = h < 200;
  // hero scale: a tall capsule has four heroes side by side, a quarter of its width each (no overlap)
  const s = Math.max(1, tall ? Math.floor(w / 4 / 34) : Math.round(h / (small ? 70 : 110)));
  if (look === "gate") {   // the dusk gate behind, the four heroes in a row before it, the name above
    cover(x, src.bg, w, h, tall ? 0.78 : 0.7, 0.55);
    shade(x, w, h, "rgba(20,10,30,0.15)", "rgba(20,8,20,0.55)");
    logoAt(x, src.logo, tall ? w / 2 : w * 0.36, h * (tall ? 0.08 : 0.12), w * (tall ? 0.86 : 0.6));
    if (!small) HEROES.forEach((n, i) => sprite(x, n, tall ? w * (i + 0.5) / 4 : w * 0.12 + i * 40 * s, h * 0.97, s, false));
  } else if (look === "horde") {   // the heroes stand left, the stage's monsters pour in from the right
    cover(x, src.bg, w, h, 0.5, 0.75);
    shade(x, w, h, "rgba(10,5,20,0.45)", "rgba(10,5,20,0.75)");
    logoAt(x, src.logo, w / 2, h * 0.07, w * (tall ? 0.86 : small ? 0.8 : 0.56));
    if (!small) {   // the name keeps the top band; heroes and monsters stand in the lower half, nothing overlaps
      const k = tall ? s : Math.max(1, Math.round(h / 140));
      const feet = h * 0.95;
      const left = tall ? w * 0.04 : w * 0.04;
      HEROES.forEach((n, i) => sprite(x, n, left + (i + 0.5) * 34 * k, feet - (tall ? 0 : 0), k, false));
      if (tall) {   // the library capsule: monsters in two rows above the heroes
        const foes = [["slime", 2], ["goblin", 1], ["slime", 2], ["bat", 2], ["goblin", 1], ["bat", 2]];
        foes.forEach(([n, m], i) => sprite(x, n, w * ((i % 3) + 0.5) / 3, h * (i < 3 ? 0.72 : 0.55), k, true));
      } else {
        const x0 = left + 4 * 34 * k + 30, span = w - x0 - 20;
        const front = [["slime", 2], ["goblin", 1], ["slime", 2], ["goblin", 1], ["slime", 2]];
        front.forEach(([n, m], i) => sprite(x, n, x0 + span * (i + 0.5) / front.length, feet, k, true));
        ["bat", "bat", "bat"].forEach((n, i) => sprite(x, n, x0 + span * (i + 0.7) / 3, h * 0.62, k, true));
      }
    }
  } else {   // "hero": one knight large in the gate's fire, the name beside him
    cover(x, src.bg, w, h, 0.82, 0.6);
    shade(x, w, h, "rgba(15,5,20,0.25)", "rgba(15,5,20,0.6)");
    if (tall) {
      logoAt(x, src.logo, w / 2, h * 0.07, w * 0.86);
      sprite(x, "knight", w * 0.5, h * 0.96, Math.round(h / 75), false);
    } else {
      logoAt(x, src.logo, w * 0.33, h * (small ? 0.22 : 0.3), w * (small ? 0.58 : 0.54));
      sprite(x, "knight", w * 0.78, h * 1.02, Math.round(h / (small ? 48 : 52)), false);
    }
  }
}

function page(look) {
  load().then(() => {
    const src = sources();
    for (const [id, w, h] of [["header", 920, 430], ["small", 462, 174], ["library", 600, 900]]) {
      const el = document.getElementById(id);
      el.width = w; el.height = h;
      compose(el.getContext("2d"), w, h, look, src);
    }
    document.body.dataset.ready = "1";
  });
}
