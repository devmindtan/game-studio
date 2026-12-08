# Bộ giao diện mobile (Android, màn ngang)

Người dùng 2026-12-05: "cần thiết kế lại bộ giao diện phù hợp hơn với mobile, tôi thấy giống như game trên máy tính chỉ
là bị thu nhỏ hơn … không hướng dẫn phím … gameplay cũng cần gần hơn". Đã chốt: **màn ngang**, **bản PC giữ nguyên**
(hai bộ giao diện), soát mọi màn trước và sau. Biên bản soát: `games/bach-ai/production/qa/mobile-audit-2026-12-05.md`.

## Bản cũ (để tránh)

- Một khung 1280×720 (16:9) cho mọi máy; trên điện thoại 19,5:9 bị viền đen hai bên, thanh trạng thái Android vẫn hiện.
- Mọi màn ngoài trận là **cuốn sổ hai trang** giấy kem, viền gỗ đỏ, chữ VT323 15–20 px (≈ 1,2–1,6 mm trên máy 6").
- Điều hướng bằng phím, dòng gợi ý phím dưới đáy mọi màn; nút phụ là chữ gạch chân "(H)", "(C)", "(D)", "(Tab)".
- Vùng chạm 10–40 px (1–3,5 mm). Trong trận camera xa: nhân vật ≈ 3,5 mm.

## Tham khảo

- **Vampire Survivors (mobile)** — [TouchArcade](https://toucharcade.com/2022/12/09/vampire-survivors-mobile-review-controller-cloud-save-sync-dlc-unlock-iphone-ipad-pro/), [altema](https://altema.jp/vampiresurvivors/app):
  học: một cần ảo cho mọi thứ, chọn hướng ngang/dọc trong Cài đặt; tránh: menu PC chỉ phóng to (bị chê cảm ứng kém nhạy);
  quyết định: trận chỉ cần một ngón, mọi nút ngoài trận ≥ 9 mm.
- **Brotato (mobile)** — [TouchArcade review](https://toucharcade.com/2023/04/04/brotato-iphone-ipad-android-review/), [diễn đàn](https://devforums.toucharcade.com/threads/brotato-by-erabit-studios.430144/page-2):
  học: điều khiển một tay; tránh: giao diện "phóng to quá" trên iPad làm chữ nâng cấp bị cắt, menu không chạm tới;
  quyết định: tính cỡ theo mm của máy, chữ dài xuống dòng chứ không cắt, nút chính ở tầm ngón cái (hai góc dưới).
- **Chuẩn vùng chạm** — [Google Android a11y](https://support.google.com/accessibility/android/answer/7101858), [NN/g](https://www.nngroup.com/articles/touch-target-size/):
  48 dp ≈ 9 mm, cách nhau ≥ 8 dp; NN/g: tối thiểu ~1 cm.

## Thông số (khung 1560×720 = tỉ lệ 19,5:9, cao 720 như bản PC)

Máy 6" 2340×1080: 1 px khung ≈ 0,086 mm.

| | px khung | trên máy |
|---|---|---|
| chữ tối thiểu (phụ) | 26 | 2,2 mm |
| chữ thường | 30–34 | 2,6–2,9 mm |
| tiêu đề | 48+ | 4 mm+ |
| vùng chạm tối thiểu | 96×96 | 8,3 mm |
| nút chính (Vào trận) | ≥ 120 cao | 10 mm+ |
| lề an toàn (tai thỏ, bo góc) | 48 hai bên | |

Không gợi ý phím, không nút chỉ có chữ gạch chân; nút quay lại là nút ◂ lớn góc trên trái (Android: nút Back hệ thống
cũng quay lại). Nhân vật trong trận cao ≥ 8 mm (camera gần hơn ~2×, chỉ bản mobile).

## Ba hướng

1. **Thanh đáy** — sơn mài tối + viền vàng; thanh 6 tab icon to ở đáy như game mobile, nút "Lên đường" to góc phải dưới.
2. **Ray trái + thẻ lớn** — giấy sáng + gỗ; ray dọc icon có chữ bên trái, nội dung là thẻ to; chọn ải là dải thẻ ngang.
3. **Trận địa** — cả màn là cảnh (trại lửa / bản đồ), nút tròn to nổi trên cảnh; chi tiết ải là ngăn kéo từ đáy.

## Lên cấp trên điện thoại (A3, 2026-12-05)

### Bản cũ
Bảng lên cấp PC thu nhỏ theo `panel_scale`: ba thẻ cao, mô tả đầy đủ 11–16 px, dòng tỉ lệ hiếm 14 px, viền trắng dày
quanh thẻ đang chọn (focus bàn phím), hàng Đổi / Loại / Bỏ qua sát mép dưới (ảnh emulator `mobile-port/a9-08-levelup.png`).

### Tham khảo
- **Vampire Survivors (mobile)**: học: 3–4 dòng ngang, mỗi dòng icon + tên + một câu; tránh: chữ nhỏ khi phóng cả bảng;
  quyết định: hướng 3 (dải ngang).
- **Brotato (mobile)**: học: thẻ dọc lớn, chạm là mua/chọn, nút Đổi riêng ở dưới; tránh: chữ nâng cấp bị cắt trên máy nhỏ;
  quyết định: hướng 1 (ba thẻ lớn, mô tả rút một câu).
- **Chuẩn vùng chạm** (xem trên): nút ≥ 88 px khung (≈ 7,5 mm), chữ ≥ 28 px; nút chính ở tầm ngón cái: hướng 2.

### Ba hướng (`screen-mobile-levelup.html?d=1|2|3`)
1. Ba thẻ lớn: thẻ đang chọn viền theo màu độ hiếm (không còn viền trắng), dòng chỉ số chính to nhất.
2. Danh sách + chi tiết: chạm dòng để xem, nút **Chọn** đỏ mới nhận thẻ (tránh chạm nhầm).
3. Dải ngang: chạm dải là chọn; các nút phụ thành cột bên phải.

## Tổng kết trận trên phone (kế hoạch Android 2026-12-08)

Bản cũ: phone hiện nguyên bảng PC thu nhỏ (`06-lose-phone`, `07-win-phone`): bảng chiêu 6 cột chữ ~10 px, nút
cao ~56 px. Giữ phong cách phone đã chọn (sơn mài, viền vàng); ba hướng khác nhau ở bố cục.

### Tham khảo

- **Archero** (ghi chú phát hành trên [App Store](https://apps.apple.com/app/id1453651052)): vào ải tiếp ngay từ màn
  kết quả; chạm bất kỳ đâu để bỏ hoạt ảnh kết quả. Học: nút "Ải tiếp" là nút chính, to. Quyết định: nút đỏ góc phải dưới.
- **Vampire Survivors** bản mobile là bản PC chuyển 1:1 ([Pocket Gamer](https://www.pocketgamer.com/vampire-survivors/review));
  bảng chỉ số bị cắt khi nhiều vũ khí (specs/run-end.md). Tránh: thu nhỏ bảng PC.
- **Hades / Brotato** (specs/run-end.md): build là nhân vật chính, phần thưởng là icon. Học: chiêu mạnh nhất và ô thưởng có icon.
- Không tìm được ảnh chụp màn kết quả trên phone của Survivor.io / Vampire Survivors: phần bố cục là quyết định của mình.

### Hướng (`screen-mobile-runend.html?d=1|2|3`, 1560×720, chữ ≥ 26 px, nút cao 104 px)

1. **Hai trang**: tab Tổng kết / Chiêu / Nhận vào; trang Tổng kết là 6 số + ô phần thưởng; bảng chiêu ở trang riêng.
2. **Kết quả trái, bảng chiêu phải**: bảng còn 3 cột (thanh, sát thương, %); chạm một dòng mở Trúng/Hạ/DPS.
3. **Chiêu mạnh nhất**: 6 số | chiêu đứng đầu phóng to | phần thưởng; bảng đủ mở bằng nút "Bảng chiêu".

## Phần còn thiếu so với PC (kế hoạch Android, người dùng 2026-12-08: "Còn gì thì làm hết đi")

Không phải thiết kế lại: thêm phần bản PC có mà phone thiếu vào đúng phong cách phone đã chọn (hướng 1 Thanh đáy).
Một đề xuất cho mỗi màn trong `screen-mobile-gaps.html?s=…`; dữ liệu lấy từ ảnh PC của `production/ui/`.

| Màn (`s=`) | Thêm gì |
|---|---|
| stage | nút **Chi tiết ▸**, phần thưởng có icon, dòng **Độ khó** (máu / đòn / quái), hàng **chọn bộ thẻ** ‹ Bộ 1 › |
| detail | trang Chi tiết kiểu phone: chỉ số từng quái (trùm viền đỏ), diễn biến theo mốc thời gian, sự kiện |
| trials | mô tả luật từng thử thách, quái, độ khó, phần thưởng có icon, chọn bộ thẻ |
| lobby | ô **chiêu khởi đầu** và mô tả dưới nội tại; nút **Xem đủ chỉ số** |
| deck | nút **Đặt tên**, **thanh điểm hiếm**, mô tả thẻ đang chọn, nút **Tỉ lệ thẻ** |
| equip | tab **Chỉ số** ở cột trái: tổng chỉ số nhân vật khi mặc đồ |
| character | dòng nhỏ "gốc · thẻ · đồ" dưới từng chỉ số; dải chiêu có số liệu (sát thương, hồi chiêu, vùng, cấp ■■□) |
| levelup | dòng **tỉ lệ độ hiếm** dưới tiêu đề |
| milestone | ghi chú "Chỉ có tác dụng trong trận này." |
| shop | cửa hàng giữa trận: 4 thẻ hàng lớn (icon, tên, mô tả, giá); món không đủ vàng mờ đi; nút Rời đi |
| altar | tế đàn: một lời đề nghị chữ lớn, máu trước → sau; Bỏ qua / Hiến |

Tham khảo: các màn này đã có tham khảo ở bản PC (`design/ux/*.md` của game); phần mới chỉ là đưa cùng thông tin sang khổ phone.
