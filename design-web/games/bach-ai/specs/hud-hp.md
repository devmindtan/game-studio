# Trong trận: thanh máu và cấp (thiết kế lại)

Người dùng 2026-11-29: "thiết kế lại thanh máu và cấp trong trận". Màn game: `02-run-start`, `03-run-crowd`
(`src/run/run_hud.gd`, `_draw`).

## Bản cũ (tránh lặp lại)

- Góc trái: chữ "Tên · Cấp N" cỡ 22 viền đen thẳng trên trận; dưới là thanh máu phẳng đỏ 220×18 viền đen, số
  "máu / tối đa" giữa thanh, phần giáp ảo xám nối sau; icon nội tại bên phải thanh; buff bên dưới.
- Kinh nghiệm: một vạch xanh mảnh chạy hết mép trên màn, không có số, cấp nằm lẫn trong dòng tên.
- Màu: đỏ phẳng, xanh phẳng; không có hiệu ứng khi mất máu, sắp chết hay lên cấp.

## Tham khảo

Tìm trên mạng (Brotato HUD, HoloCure HUD) không ra ảnh hay mô tả bố cục; các ý dưới là từ hiểu biết về hai game,
chưa đối chiếu nguồn.
- **Vampire Survivors**: thanh kinh nghiệm xanh dày chạy hết mép trên, "LV n" ở đầu phải; máu là thanh nhỏ dưới chân
  nhân vật. Học: cấp và kinh nghiệm ở một chỗ, nhìn mép trên là biết. Tránh: máu chỉ dưới chân, khó đọc số.
  Quyết định: hướng A (cấp ở cuối thanh kinh nghiệm), giữ số máu.
- **Brotato**: góc trái trên, thanh máu đỏ dày có số, ngay dưới là thanh kinh nghiệm xanh lá có "LV.n". Học: một khối
  gọn, chữ trong thanh. Quyết định: hướng B (khối gọn, cấp là huy hiệu, kinh nghiệm là vòng quanh).
- **ARPG (Diablo / Halls of Torment kiểu cụm dưới)**: máu và tài nguyên quanh thanh chiêu ở giữa dưới. Học: mắt đã
  nhìn thanh chiêu. Quyết định: hướng C.

## Ba hướng (`hud-mock.js` dùng chung: đồng hồ, số hạ, vàng, thanh chiêu giữ như game)

- **A · Viền trên** `screen-hud-hp-top.html`
- **B · Huy hiệu cấp** `screen-hud-hp-badge.html`
- **C · Dưới thanh chiêu** `screen-hud-hp-bottom.html`

Chung: phím H mất máu, J hồi, L lên cấp (thanh đầy rồi cấp nảy), W bật/tắt giáp ảo; máu dưới 30% thì viền thanh nhấp
nháy đỏ; giáp ảo xám theo luật của game (cả thanh co lại khi máu + giáp vượt tối đa).
