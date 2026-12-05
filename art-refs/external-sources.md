# External art sources (all free/CC0 or OGA-BY)

Danh sách nguồn tham khảo được phép dùng cho thiết kế art. Các nguồn này **không được tải hàng loạt
vào repo** — chỉ dùng để tra cứu ý tưởng, hoặc tải ít asset CC0 về dùng ngay cho effects/items/props
(tên/không gian/quy ước ghi credit). Tất cả phải là **miễn phí sử dụng thương mại không tuần tự**.

> **Quy tắc chung**: đọc tham khảo → tự tạo art mới bằng gen.py trong Sprite Lab → credit nếu dùng trực tiếp.
> Không chép nguyên sprite từ bất kỳ nguồn nào. LPC: luôn có credits (`gamekit sprites` kiểm tra).

## Kenney (CC0) — effects, items, GUI
- https://kenney.nl/assets — CC0; dùng cho **items (rương, chìa khoá, tiền)**, **project/effects** làm mẫu bố cục.
- Tìm “particles”, “explosion”, “ui”, “icons”; dowload từng gói nếu cần.
- Khi đã dùng trong game: ghi tên gói + tác giả; CC0 không bắt buộc credit nhưng nên ghi `credits.csv`.

## Lospec (CC0 / Creative Commons cho community) — bảng màu
- API: `https://lospec.com/palette-list/<slug>.json` — tải index này qua curl, không cần login.
- Bản quyền: các palette do cộng đồng đăng là public domain hoặc CC0; đọc kỹ mỗi trang palette trước khi redistribute.
- Bộ đã tải tại `art-refs/palettes/` (27 palettes), xem `ATTRIBUTIONS.md`.

## OpenGameArt (OGA-BY / CC-BY-SA / GPL)
- https://opengameart.org — lớn nhưng license hỗn hợp; chỉ dùng để nghiên cứu (bộ chân dung LPC đã nằm trong `tools/lpc-generator`).
- Không tự nó tải hàng loạt; OGA-BY yêu cầu ghi công tác giả nếu dùng trong sản phẩm.

## Universal LPC Spritesheet (đã có trong repo)
- `tools/lpc-generator/` — MIT; sprites bên trong: OGA-BY / CC-BY-SA / GPL.
- Dùng khi nhân vật; `gamekit sprites <g>` kiểm tra credits bắt buộc.

## CC0 texture/material websites
- https://freestocktextures.com / https://textures.com (CC0 subset) — không dùng trực tiếp; chỉ tham khảo chất liệu.

## pixelfx (MIT) — tham khảo hiệu ứng chiêu (người dùng 2026-12-05)
- `tools/pixelfx/` (clone https://github.com/patch-gg/pixelfx, chỉ đọc). Xem từng pha, nhịp, hình khối của hiệu ứng.
- Render: `cd tools/pixelfx && limited node tools/render.mjs <nhóm>/<id> --sheet` → `records/<nhóm>/<id>/contact.png` (bảng khung hình), sheet + JSON (fps, pivot). Xem xong xoá `records/`.
- **Không đưa thẳng vào game**: ảnh khử răng cưa (~27.000 màu), khung 192–288 px, >100 khung/hiệu ứng. Học nhịp/pha rồi tự vẽ trong Sprite Lab. Dùng trực tiếp thì phải ghi công theo `NOTICE` (Patch, Hugo Duprez, Hollow Crown); font trong `gallery/fonts` không phải MIT.

## pxl / claude-pxl (MIT) — tham khảo cách vẽ pixel bằng code
- `tools/pxl/` (clone https://github.com/crsolver/claude-pxl, chỉ đọc). DSL `.px.js`: palette 1 ký tự, lưới chữ, lật đối xứng, tự viền, đổi màu (`swap`), animation bằng patch, sheet + JSON.
- Thử: `node tools/pxl/bin/pxl.js build <file>.px.js --out <thư mục tạm>` (ra pixel phẳng thật, kiểm 2026-12-05).
- Pipeline của workspace vẫn là `gen.py` + `spritekit` trong Sprite Lab; đọc `tools/pxl/SKILL.md`, `reference.md` để học kỹ thuật (ramp, dither, swap), không đổi pipeline khi chưa hỏi.

## spritecast + PVFX Foundry (MIT / hiệu ứng CC0 1.0) — dùng thật (người dùng 2026-12-05: "lấy về sử dụng đi")
- `tools/spritecast/` (clone https://github.com/Sunghwan0112/spritecast, chỉ đọc). Dùng **bộ 253 hiệu ứng pixel** PVFX Foundry
  (`skills/spritecast/effects/pvfx/`): pixel thật (alpha 0/255, ít màu), 16–26 khung, 40–160 px. CC0 chỉ phủ sprite-sheet +
  manifest; tên/nhãn hiệu không. Ghi "PVFX Foundry (CC0 1.0)" khi dùng.
- Lệnh: `gamekit art fx list|preview|import` (venv riêng `tools/spritecast-venv`, numpy + pillow, tự tạo).
- **Không dùng** phần tạo nhân vật (`creature.py`, `charpipe.py`…): cần API OpenAI/Tripo trả phí và gửi hình lên mạng; nhân vật do người dùng vẽ.
