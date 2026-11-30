// Run-end data (a real win: Kiếm sĩ, Ải 1, 05:00), shared by the three run-end directions (specs/run-end.md).
const RUN = { win: true, stage: 1, time: "05:00", level: 21, kills: 653, gold: 111, total: 17223, taken: 1564, healed: 0,
  best: "Kỷ lục ải: 05:00 · cấp 19", hero: "assets/lobby/knight.png", name: "Kiếm sĩ",
  rewards: [ { icon: "assets/lobby/coin.png", n: "+111", t: "Vàng" }, { icon: "assets/lobby/gem.png", n: "+0", t: "Đá" },
    { icon: "assets/lobby/essence.png", n: "+3", t: "Tinh hoa" }, { icon: "assets/lobby/shard.png", n: "+8", t: "Mảnh thẻ" } ],
  gear: [ { icon: "assets/runend/iron_sword.png", t: "Kiếm sắt", r: "#b8b2a0" }, { icon: "assets/runend/steel_chest.png", t: "Giáp ngực thép", r: "#5aa0ff" } ],
  skills: [ ["Sóng kiếm", "quick-slash", 5780, 34, 776, 173, 19.3], ["Lốc xoáy", "whirlwind", 3622, 21, 250, 163, 12.1],
    ["Chém kiếm", "saber-slash", 3350, 19, 230, 148, 11.2], ["Thương đâm", "spear-hook", 2790, 16, 236, 102, 9.3],
    ["Đất nứt", "earth-crack", 997, 6, 58, 39, 3.3], ["Khiên xoay", "shield-bounces", 433, 3, 59, 21, 1.4],
    ["Tiếng hét chiến", "sonic-shout", 250, 1, 22, 7, 0.8] ] };
const ico = (n) => `assets/runend/${n}.svg`;
