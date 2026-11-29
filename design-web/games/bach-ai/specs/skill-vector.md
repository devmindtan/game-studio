# Icon chiêu bằng vector

Người dùng 2026-11-29: "đừng thiết kế icon skill bằng pixel nữa hãy làm bằng vector luôn đi".

## Tham khảo

- Bộ icon thẻ chỉ số của chính game đã dùng game-icons.net (CC BY 3.0, `assets/credits/icons-skill-tree.txt`,
  `assets/data/card_icons.json`): giữ cùng nguồn và cùng màu giấy `#f2e6c8` để thẻ chiêu và thẻ chỉ số chung một kiểu.
- Hades, Vampire Survivors dùng icon có hình khối rõ, một màu nổi trên nền tối; icon vector một màu đọc được ở 40 px.

## Quyết định

- 34 chiêu (4 lớp; Lướt dùng chung), mỗi chiêu một SVG game-icons.net; bảng `assets/skill-vec/map.json`.
- Trong game: thêm id chiêu vào `vector` của `card_icons.json` (cơ chế `UiIcons.card_texture` đã có), ghi credit.
