// HP + level redesign (user 2026-11-29: "thiết kế lại thanh máu và cấp trong trận"). The rest of the HUD as the game
// draws it now (clock, kills / gold, skill bar); each page sets HUD_VARIANT and only the HP / level part differs.
// Keys: H loses 20 hp, J heals, L levels up (XP fills then the level ticks), W toggles the grey ward.
const S = { name: "Kiếm sĩ", lv: 8, hp: 86, max: 128, ward: 20, wardOn: true, xp: 0.62, armor: 1 };
const A = "assets/lobby/", L = "assets/levelup/";
document.body.insertAdjacentHTML("afterbegin", `<style>
@font-face { font-family: "Game"; src: url("../../fonts/DejaVuSans.ttf"); }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: 1280px; height: 720px; overflow: hidden; background: #000; font-family: "Game", sans-serif; color: #fff; }
img { image-rendering: pixelated; }
#game { position: relative; width: 1280px; height: 720px; overflow: hidden; background: url(${L}field-clean.png); }
.ol { text-shadow: -2px 0 #000, 2px 0 #000, 0 -2px #000, 0 2px #000, -2px -2px #000, 2px 2px #000, -2px 2px #000, 2px -2px #000; }
.clock { position: absolute; top: 14px; width: 100%; text-align: center; font-size: 30px; }
.clock small { font-size: 18px; }
.right { position: absolute; top: 14px; right: 18px; display: flex; gap: 14px; align-items: center; font-size: 20px; }
.right img { width: 22px; height: 22px; vertical-align: middle; margin-right: 4px; }
.skills { position: absolute; bottom: 12px; left: 50%; transform: translateX(-50%); display: flex; gap: 4px; }
.skills div { width: 40px; height: 40px; background: #0c0a12d0; border: 2px solid #3a3446; display: grid; place-items: center; }
.skills img { width: 30px; }
.hint { position: absolute; bottom: 64px; right: 14px; font-size: 13px; color: #fffa; }
</style>`);
game.insertAdjacentHTML("beforeend", `
  <div class="clock ol">01:24<small> / 05:00 · Ải 1</small></div>
  <div class="right ol"><span>☠ 46</span><span><img src="${A}coin.png">12</span></div>
  <div class="skills"><div><img src="${L}blade_arc.png"></div><div><img src="${L}whirlwind.png"></div><div><img src="${L}dash.png"></div></div>
  <div class="hint ol">H mất máu · J hồi · L lên cấp · W giáp ảo</div><div id="hud"></div>`);
addEventListener("keydown", (e) => {
  const k = e.key.toLowerCase();
  if (k === "h") S.hp = Math.max(0, S.hp - 20); else if (k === "j") S.hp = Math.min(S.max, S.hp + 20);
  else if (k === "w") S.wardOn = !S.wardOn;
  else if (k === "l") { S.xp = 1; draw(); setTimeout(() => { S.lv++; S.xp = 0.05; draw(true); }, 260); return; }
  draw();
});
const pct = (v) => (v * 100).toFixed(1) + "%";
// hp + ward as shares of one bar: when hp + ward is over the max the bar scales to that total (the game's rule)
function bar() { const w = S.wardOn ? S.ward : 0, tot = Math.max(S.max, S.hp + w); return { hp: S.hp / tot, ward: w / tot, low: S.hp / S.max < 0.3 }; }
function draw(levelled) { hud.innerHTML = HUD(bar(), levelled); }
draw();
