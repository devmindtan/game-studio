# Bảng tổng kết cuối trận

Người dùng 2026-11-30: "Thiết kế lại bảng tổng kết cho nó tốt hơn". Màn trong game: `06-lose`, `07-win`
(`src/run/run_panels.gd` show_end).

## Bản cũ (tránh lặp lại)

- Bố cục: một bảng tối nằm giữa màn, che trận; tiêu đề vàng ("Vượt ải 1!" / "Thất bại · Ải 1"), một hàng 4 số có icon
  (thời gian, cấp, quái hạ, vàng), một dòng chữ vàng liệt kê phần thưởng, 3 tab (Gây ra / Nhận vào / Hồi máu), bảng
  chiêu 6 cột (thanh, sát thương, %, trúng, hạ, DPS), dòng đồ nhận được, dòng tổng, 3 nút ngang.
- Màu / khung: kính tím đen, viền vàng mảnh, chữ kem. Mọi thứ cùng cỡ, phần thưởng chỉ là một dòng chữ.
- Điều hướng: Tab đổi bảng, ← → giữa 3 nút, R chơi lại.

## Tham khảo

- **Hades** (màn kết thúc trận): thời gian, kỷ lục, toàn bộ boon đã nhặt, chọn vài boon để khoe build
  ([Steam](https://steamcommunity.com/app/1145360/discussions/0/2965021152089383481), [TrueAchievements](https://www.trueachievements.com/game/Hades/walkthrough/2)).
  Học: build là nhân vật chính của màn, kỷ lục đặt cạnh kết quả. Tránh: chữ dày.
  Quyết định: hiện "Bộ chiêu" bằng icon lớn và kỷ lục của ải.
- **Vampire Survivors** (bảng chỉ số): người chơi báo bảng bị cắt khi quá 6 vũ khí
  ([Steam](https://steamcommunity.com/app/1794680/discussions/0/3768984079240981667)). Tránh: bố cục không đủ chỗ.
  Quyết định: chứa đủ 8 chiêu.
- **Brotato** (màn kết thúc, theo hiểu biết, chưa đối chiếu nguồn): vũ khí kèm sát thương gây ra, vật phẩm thành lưới
  icon. Học: phần thưởng là icon, không là dòng chữ.

## Hướng

- A · Bia đá: tấm bia đá khắc, kết quả lớn bên trái, bục vinh danh 3 chiêu mạnh nhất, phần thưởng là ngọc khảm.
- B · Ba cột kính sáng: dải kết quả ngang trên cùng, ba cột Tổng quan / Chiêu / Phần thưởng trên nền ngọc lục bảo.
- C · Chiêu MVP: chiêu gây nhiều sát thương nhất phóng to giữa màn, các chiêu khác thành lưới thẻ, phần thưởng là
  hàng thẻ dưới; nền xanh đêm, nhấn cam.

## Vòng 2: giữ bảng cũ (người dùng 2026-11-30)

"Không vẫn là bảng thiết kế cũ nhưng bố cục này kia cần xem lại." Ba hướng A/B/C bỏ. Bản "sắp xếp lại"
(`screen-runend-tidy.html`): cùng kính tối, viền vàng, chữ kem, ba nút; tiêu đề + dòng phụ (lớp, cấp, thời gian, kỷ lục);
cột trái "Trận này" (6 số có icon) và "Nhận được" (ô icon cho vàng / đá / tinh hoa / mảnh thẻ, trang bị viền theo độ
hiếm); cột phải bảng chiêu như cũ (tab, thanh, 5 cột số), chiêu đứng đầu tô vàng.
