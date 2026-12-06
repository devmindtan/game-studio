---
name: ui-redesign
description: Quy trình thiết kế (lại) giao diện game trên web trước rồi mới vào Godot. Dùng khi người dùng nhờ thiết kế mới hoặc "thiết kế lại" một màn hình, HUD, menu, bảng chỉ số, hay cả bộ giao diện. "Thiết kế lại" nghĩa là một hướng KHÁC hẳn bản cũ, không chỉnh nhẹ bản cũ. English triggers: redesign UI, new UI direction, menu redesign, HUD redesign, web mockup first.
---

# Thiết kế (lại) giao diện: web trước, Godot sau

Người dùng 2026-11-26: "bổ sung quy trình thiết kế giao diện trên web trước, sau đó thiết kế lại giao diện cho game
(khi tôi bảo thiết kế lại là hãy thiết kế theo một cách khác, không làm giống thiết kế cũ)".

## Quy tắc

- **Thiết kế lại = hướng mới.** Không giữ bố cục, khung, bảng màu, kiểu panel của bản cũ rồi chỉnh vài chỗ. Trước khi
  vẽ, ghi ra "Bản cũ" (bố cục, màu, kiểu khung, font, cách điều hướng) để tránh lặp lại; bản mới khác ít nhất ở bố cục
  và ngôn ngữ hình ảnh (khung, màu chủ đạo).
- **Hướng mới không mặc định theo phong cách chung của game** (người dùng 2026-11-28, bach-ai lên cấp: ba hướng đều là
  giấy/gỗ, "cả 3 đều xấu... đừng bám vào cái giấy nữa"): ít nhất 2 trong 3 hướng dùng chất liệu khác phong cách đang
  có; chữ dùng đúng font của game (font của `assets/fonts/` hoặc theme), không dùng font trang trí của lab.
- **Logo và hình người dùng đã chốt giữ nguyên trong mọi bản thử** (người dùng 2026-12-04: "sao đổi chữ bách ải của
  tôi"): bản thử font/màu/khung không vẽ lại logo bằng font đang thử; cần chỗ cho tiêu đề thì dùng tiêu đề màn khác.
- **Không đoán mò** (AGENTS.md): tham khảo ≥ 2 game cùng thể loại cho màn đó, ghi nguồn + điều học / điều tránh.
  Ảnh bìa / ảnh cửa hàng: tham khảo là **ảnh bìa thật** của ≥ 2 game cùng thể loại (xem ảnh), không phải trang thông số cỡ ảnh (bài học 2026-12-04: bản V9 chỉ dựa trên cỡ ảnh, người dùng chê xấu).
- **Web trước.** Không sửa `games/<g>/src` cho tới khi người dùng chọn hướng trên ảnh 1280×720.
- Màn hình game, không phải trang web: 1280×720 cố định, bàn phím/gamepad là chính, chữ ≥ 18 px (xem
  `design-web/README.md`).

- **Hỏi trước khi "cho tốt hơn"** (người dùng 2026-11-30, bảng tổng kết: "vẫn là bảng thiết kế cũ nhưng bố cục này kia
  cần xem lại"): "thiết kế lại … cho nó tốt hơn" về một màn đang dùng có thể chỉ là sắp xếp lại trong phong cách cũ.
  Hỏi một câu (giữ phong cách, sắp lại bố cục / hay hướng mới hoàn toàn) trước khi dựng 2–3 hướng.

## Các bước

1. **Phạm vi**: liệt kê màn trong `games/<g>/production/ui/screens.json` sẽ đổi; chụp bản hiện tại
   (`gamekit ui-shots <g> <màn>`) làm mốc "trước".
2. **Bản cũ**: ghi vào `design-web/games/<g>/specs/<màn>.md` mục "## Bản cũ" (bố cục, màu, khung, font, điều hướng).
3. **Tham khảo**: mục "## Tham khảo" trong cùng file: ≥ 2 game, mỗi game 3 dòng (học gì / tránh gì / quyết định).
   Không có Internet thì ghi rõ đã bỏ bước này.
4. **2–3 hướng** trên web: `design-web/games/<g>/screen-<màn>-<hướng>.html` (+ css/js), khai báo trong `design-web/games/<g>/screens.json` (mỗi hướng một "view"; game mới thì thêm vào `design-web/games.json`), mỗi hướng khác nhau thật sự (ví dụ
   sổ tay da / bàn đá rune / bản đồ giấy), cùng dữ liệu thật của game. `design-web/serve.sh` để xem.
5. **Chụp và soát** mỗi hướng 1280×720 vào `design-web/games/<g>/shots/`, soi từng vùng ×2 (căn chữ, tràn, khoảng cách).
6. **Người dùng xem trên web rồi chọn.** Hướng được chọn ghi `"chosen": true` trong `screens.json`. Chạy `design-web/serve.sh` (nền) và đưa **đường link** từng hướng
   của **Design Lab** (`http://localhost:8765/design-web/#<g>/<màn>/<số hướng>`, số hướng đếm từ 1 như nhãn "1 · …"; màn mobile khai `"size": [1560, 720]` (lab từ chối nếu thiếu, bài học 2026-12-05): cả các hướng nằm trong trang chính, không mở từng trang riêng, người dùng 2026-11-26) ngay trong tin nhắn, kèm ảnh. Không hỏi chọn chỉ
   bằng đường dẫn file (bài học 2026-11-26: người dùng không xem được nên chọn mò, agent port luôn rồi phải hoàn tác).
   Người dùng chưa nói đã xem và chọn thì không port.
7. **Port** hướng đã chọn sang Godot (`UiKit` / theme của game), `gamekit ui-shots <g> <màn>`, so với ảnh web, soi ×2.
   **Đưa thông tin game lên web: giữ cả icon** (người dùng 2026-11-27: "sao bạn dùng toàn chữ không vậy icon của nó
   đâu"): dòng nào trong game có icon (ngôi sao, vàng, đá, tim, kiếm, giày, nội tại…) thì bản web cũng có icon đó,
   lấy từ `design-web/games/<g>/assets/` hoặc sprite của game; trước khi chụp, so từng dòng với ảnh game.
      **Port = chép đúng bản web**, không tự chế (người dùng 2026-11-26: "trên web đã thiết kế hết rồi mà bạn chế cái gì
   vậy"): cùng bố cục trang, cùng tiêu đề/chữ, cùng loại điều khiển (dải đánh dấu là dải đánh dấu, không đổi thành tab;
   màn hai trang là hai trang, không đổi thành hộp nổi). Trước khi code một màn, mở file `screen-*.html` của nó, liệt kê
   từng khối (trang trái / phải / dải / con dấu / gợi ý phím) rồi làm đủ. Chỗ nào game cần mà web không có (nút của
   tính năng cũ, dữ liệu thật dài hơn) thì **thiết kế nó trên web trước** (thêm vào `screen-*.html` / một hướng mới
   trong `screens.json`), gửi link Design Lab, người dùng xem và duyệt rồi mới đưa vào game (người dùng 2026-11-26:
   "Cái nào chưa có trên web thì thiết kế trên web cho tôi xem rồi mới đưa vào game"); không tự thêm vào game. Báo xong phải đặt ảnh game cạnh ảnh
   web của cùng màn và nêu khác biệt còn lại.
8. **Commit**: repo gốc (`design-web/`), repo game (`src/`, `production/ui/`), kèm ảnh trước / sau.

- **Kiểm Lab, không chỉ trang riêng** (bài học 2026-12-05: 5 mục ghi `options` làm Lab đen từ V6 mà không ai thấy): mỗi màn trong
  `screens.json` có `views` (mảng, ≥ 1); sau khi sửa, chụp `http://localhost:8765/design-web/#<g>/<màn>/<hướng>` và xem có hình. Lab đen
  hay báo lỗi là lỗi thật, không đổ cho Chrome headless. Màn điện thoại khai báo `"size": [1560, 720]`.

- **Icon và sprite trên web giống game đang dùng** (bài học 2026-12-05): mỗi icon dùng **đúng loại mà chính màn đó trong game đang vẽ**
  (tra code vẽ màn đó): menu sảnh là `nav_*.svg`, chiêu là vector, nhưng danh sách chỉ số ở sổ nhân vật vẫn là pixel — game có svg
  ở chỗ khác (`assets/icons/tree/`) không có nghĩa là màn này dùng nó (bài học 2026-12-05); svg màu kem
  trên nền sáng thì nhuộm tối. Icon game vẽ bằng pixel (HUD: đầu lâu, vàng, tim của `ui-icons`) thì web cắt đúng khung đó
  từ strip của game; không thay icon bằng ký tự font (☠, ♥). Bản cho nền tảng khác (mobile) **giữ nguyên mọi icon/nút của bản
  đang chạy** (bánh răng HUD là bánh răng, không thành ⏸), chỉ đổi cỡ và chỗ đặt; muốn đổi icon thì hỏi trước. Quái/nhân vật trên sân giữ **một tỉ lệ thế giới** (file × cùng hệ số), trong ô icon thì cắt sát
  (bbox) rồi vừa ô — file 48 px của goblin vẽ bằng ô của slime 24 px ra nhỏ một nửa.

## Pixel sắc nét và không đè chữ (người dùng 2026-11-26)

- Không xoay/nghiêng khung, mẩu giấy, dấu mộc (kể cả `transform: rotate` trên web): pixel bị lấy mẫu lại nên mờ.
  Chỉ chữ dọc xoay đúng 90° với toạ độ nguyên.
- Toạ độ và kích thước khung là số nguyên (mẩu giấy có tâm thì bề rộng chẵn).
- Nội dung trong vùng cuộn chừa lề phải ~18 px cho thanh cuộn; soi ×2 cột phải của mọi bảng cuộn.
- Soát ảnh **nguyên trang** đến cả hai mép sổ (không cắt vùng trước khi nhìn toàn cảnh), và chụp **mọi trạng thái** của
  nút chính (ví dụ Mặc / Bỏ ra, có / không thanh cuộn) — 2026-11-26 con dấu tràn khỏi trang lọt qua vì ảnh bị cắt.
