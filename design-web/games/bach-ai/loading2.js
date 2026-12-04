// V8 (plan 2026-12-03): the loading screen with tips + hero / monster art. Same light base as the chosen
// screen-loading (flat dusk, region + stage, dashed track, one tip); loading2(kind) adds the art:
// "foes" a row of the stage's monsters, "entry" one monster as an album entry, "chase" monsters chasing the hero.
const SPR = "../../../games/bach-ai/assets/sprites/custom/";
const FOES = [["wolf", "Sói Xám", 48, 32, 8], ["goblin", "Yêu Tinh", 48, 48, 8], ["shield-goblin", "Lính khiên tròn", 48, 48, 8],
  ["marsh-bat", "Chuồn Chuồn Đầm", 24, 24, 6]];
const TIPS = ["Quái mang dấu Yếu nhận thêm sát thương hệ đó.", "Space để lướt: không bị trúng đòn khi đang lướt."];
const load = (n) => new Promise((ok) => { const i = new Image(); i.onload = () => ok(i); i.src = SPR + n + "/" + n + "_strip.png"; });

async function loading2(kind) {
  const cv = document.getElementById("cv"), c = cv.getContext("2d");
  c.imageSmoothingEnabled = false;
  const imgs = await Promise.all(FOES.map((f) => load(f[0])));
  const hero = await load("knight");
  const frame = (im, fw, fh, k, x, y, s, flip) => {
    c.save(); if (flip) { c.translate(x + fw * s, y); c.scale(-1, 1); x = 0; y = 0; }
    c.drawImage(im, k * fw, 0, fw, fh, x, y, fw * s, fh * s); c.restore();
  };
  const text = (t, x, y, size, col, align = "center") => {
    c.font = `${size}px VT323`; c.fillStyle = col; c.textAlign = align; c.fillText(t, x, y);
  };
  const loop = (ms) => {
    const g = c.createLinearGradient(0, 0, 0, 720); g.addColorStop(0, "#1a1030"); g.addColorStop(0.6, "#140a14");
    c.fillStyle = g; c.fillRect(0, 0, 1280, 720);
    ms += 1500;   // start mid-way so a still shot shows the scene
    const p = (ms / 2400) % 1, cx = kind === "entry" ? 880 : 640, tw = kind === "entry" ? 520 : 600;
    text("RỪNG ÂM U", cx, kind === "entry" ? 250 : 200, 30, "#ffb070");
    text("Ải 11", cx, kind === "entry" ? 330 : 280, 84, "#fff0d0");
    const ty = kind === "entry" ? 420 : (kind === "foes" ? 340 : 470), tx = cx - tw / 2;
    for (let x = 0; x < tw; x += 18) { c.fillStyle = x < tw * p ? "#ff7a3a" : "#8a6a4a"; c.fillRect(tx + x, ty, 10, 4); }
    const run = Math.floor(ms / 90) % 8;
    if (kind !== "chase") frame(hero, 48, 48, 4 + run, tx + tw * p - 48, ty - 92, 2);
    if (kind === "foes") {
      text("Quái ở vùng này", 640, 420, 26, "#c8a890");
      FOES.forEach(([n, name, fw, fh, fr], i) => {
        const s = fw === 24 ? 4 : 3, x = 640 + (i - 1.5) * 220, k = Math.floor(ms / 110) % fr;
        frame(imgs[i], fw, fh, k, x - fw * s / 2, 550 - fh * s, s, true);
        text(name, x, 576, 24, "#f3e6c8");
      });
      text("Mẹo: " + TIPS[0], 640, 650, 26, "#c8a890");
    } else if (kind === "entry") {
      c.fillStyle = "#e6d6b0"; c.fillRect(80, 130, 440, 460); c.strokeStyle = "#140a14"; c.lineWidth = 4; c.strokeRect(80, 130, 440, 460);
      c.fillStyle = "#d4c094"; c.fillRect(120, 170, 360, 240);
      frame(imgs[2], 48, 48, Math.floor(ms / 110) % 8, 300 - 120, 410 - 240, 5, true);
      text("Lính khiên tròn", 300, 460, 40, "#7a1a14");
      text("Mới ở vùng này", 300, 495, 24, "#6a5a48");
      text("Khiên chặn 75% sát thương phía trước:", 300, 535, 24, "#2a1a1a");
      text("vòng ra sau lưng hoặc dùng phép vùng.", 300, 562, 24, "#2a1a1a");
      text("Mẹo: " + TIPS[1], 880, 520, 26, "#c8a890");
    } else {
      const hx = tx + tw * p;
      frame(hero, 48, 48, 4 + run, hx - 48, ty - 92, 2);
      FOES.forEach(([n, , fw, fh, fr], i) => {
        const s = 2, x = hx - 150 - i * 90, k = Math.floor(ms / 100) % fr;
        if (x > tx - 120) frame(imgs[i], fw, fh, k, x - fw, ty - fh * s + (fw === 24 ? -20 : 4), s, true);
      });
      text("Mẹo: " + TIPS[1], 640, 560, 26, "#c8a890");
    }
    requestAnimationFrame(loop);
  };
  requestAnimationFrame(loop);
}
