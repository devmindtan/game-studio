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
const icon = (n, px = 48) => `<img class="ic" src="assets/lobby/${n}.png" style="width:${px}px;height:${px}px">`;
const foe = (n, px = 72) => `<img class="ic" src="assets/store/${n}.png" style="width:${px}px;height:${px}px">`;
function show() {
  const s = new URLSearchParams(location.search).get("s") || "lobby";
  document.querySelectorAll("[data-s]").forEach((el) => { el.hidden = el.dataset.s !== s; });
  document.body.dataset.ready = "1";
}
