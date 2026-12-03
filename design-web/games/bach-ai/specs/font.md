# V6 · Một font pixel có dấu tiếng Việt cho mọi màn

Bản cũ: cả game dùng DejaVuSans (nét mịn) đặt cạnh art pixel, trông lệch phong cách.

Ứng viên miễn phí (OFL, Google Fonts) đã kiểm đủ 134 chữ có dấu tiếng Việt bằng `fc-query`: **VT323**, **Handjet**.
Bị loại vì thiếu dấu (thiếu 92–96 chữ): Pixelify Sans, Silkscreen, Jersey 10, Micro 5, Bytesized, DotGothic16, Sixtyfour.

## Tham khảo

- Vampire Survivors: logo là chữ pixel vẽ riêng, giao diện dùng chữ pixel lưới cố định để dễ đọc ở cỡ nhỏ; bài phân tích
  gợi ý VT323/Silkscreen làm font thay thế ([madegooddesigns](https://madegooddesigns.com/vampire-survivors-font/)).
- PC Gamer, "How game developers pick their fonts" ([pcgamer](https://pcgamer.com/how-game-developers-pick-their-fonts)):
  font phải đọc được ở cỡ nhỏ nhất của giao diện trước khi xét phong cách.
- Học: một font pixel cho cả giao diện, logo vẽ riêng (đã có BÁCH ẢI pixel). Tránh: font thiếu dấu rồi vá bằng
  font khác. Quyết định: chỉ chọn trong hai font đủ dấu; người dùng chọn hướng 1–3.

## Đã chọn (người dùng 2026-12-04)

VT323 cho mọi chữ của giao diện, unitsPerEm 1000 → 800 để cỡ chữ khớp font cũ. Logo BÁCH ẢI là chữ pixel vẽ tay
(`title.gd`), **không** đổi theo font và không được vẽ lại bằng font trong bản thử.
