// Mobile UI mockups (specs/mobile.md, 2026-12-05): the game's real data and art, one 1560x720 frame (19.5:9 phone).
// Each direction page calls show() and fills #game for ?s=lobby | stage | hud.
const M = {
  hero: { name: "Nhân vật 1", cls: "Kiếm sĩ", sprite: "assets/store/knight.png", stage: "đã qua Ải 0" },
  stats: [["heart", "Máu", "108"], ["sword", "Sát thương", "20"], ["shield", "Giáp", "1"], ["boot", "Tốc độ", "158"],
          ["star", "Chí mạng", "5%"], ["haste", "Hồi chiêu", "0%"]],
  purse: [["coin", "0"], ["gem", "0"], ["essence", "0"], ["shard", "0"], ["pill", "0"]],
  menu: [["equip", "Trang bị", true], ["tree", "Kỹ năng", false], ["deck", "Bộ thẻ", false], ["gacha", "Quay đồ", false],
         ["missions", "Nhiệm vụ", true], ["stages", "Album", true]],
  passive: ["Bất khuất", "Máu dưới 30%: +25% sát thương, nhận ít hơn 30% sát thương."],
  region: { name: "Đồng cỏ", range: "Ải 1–10 · trùm ở Ải 10" },
  stages: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((n) => ({ n, open: n === 1, boss: n === 10 })),
  detail: { title: "Ải 1", first: "Lần đầu: thưởng đá nhiều hơn", modes: ["Thường", "Vô tận", "Thử thách"],
            rows: [["Thời gian", "05:00"], ["Vàng khi thắng", "25"], ["Đá", "10"]],
            foes: ["slime", "bat", "goblin", "slime", "bat"], events: ["Mưa sao băng", "Đàn dơi", "Rương vàng"] },
  regions: ["Đồng cỏ", "Rừng Âm U", "Đầm Lầy Độc"],
};
// icons are the game's vector set (user 2026-12-05: "tôi nói là dùng vector"): menu = assets/icons/lobby/nav_*.svg,
// stats = the stat cards' svgs, skills = assets/icons/skill. Currencies have no vector in the game yet: pixel for now.
const VEC = { equip: "nav_equipment", tree: "nav_tree", deck: "nav_deck", gacha: "nav_gacha", missions: "nav_missions",
  stages: "nav_album", flag: "nav_stages", settings: "nav_settings", lock: "nav_lock", back: "nav_back",
  heart: "ankh", sword: "broadsword", shield: "abdominal-armor", boot: "wingfoot", star: "bullseye", haste: "stopwatch",
  blade: "saber-slash", extra_strike: "crossed-swords" };
const icon = (n, px = 48) => VEC[n]
  ? `<img class="ic" src="assets/mobile/${VEC[n]}.svg" style="width:${px}px;height:${px}px;image-rendering:auto">`
  : `<img class="ic" src="assets/lobby/${n}.png" style="width:${px}px;height:${px}px">`;
// a monster in a box: trimmed to its pixels, fitted (the goblin's 48 px file is mostly empty: it drew at half size)
const foe = (n, px = 72) => `<span class="ic" style="width:${px}px;height:${px}px;display:flex;align-items:center;justify-content:center"><img src="assets/mobile/foe-${n}.png" style="width:${Math.floor(px * .8)}px;height:${Math.floor(px * .8)}px;object-fit:contain"></span>`;
// on the field every sprite keeps one world scale (3x its file), so a goblin is as big as the game draws it
const SPRITE_PX = { slime: 24, bat: 24, goblin: 48 };
const mob = (x, y, n) => `<img class="f" src="assets/store/${n}.png" style="left:${x}px;top:${y}px;width:${SPRITE_PX[n] * 3}px;height:${SPRITE_PX[n] * 3}px">`;
// HUD icons: the same pixel ui-icons the PC HUD draws (skull, coin, heart: sprite-lab ui-icons, 16 px), at whole scale
const hud = (n, px = 48) => `<img src="assets/mobile/hud-${n}.png" style="width:${px}px;height:${px}px;display:inline-block;vertical-align:middle">`;
function show() {
  const s = new URLSearchParams(location.search).get("s") || "lobby";
  document.querySelectorAll("[data-s]").forEach((el) => { el.hidden = el.dataset.s !== s; });
  document.body.dataset.ready = "1";
}
