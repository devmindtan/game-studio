// V6 (plan 2026-12-03): one pixel font with Vietnamese marks for every screen. Each page calls fontSample(head, body)
// and gets the same 1280x720 board: title, HUD numbers, a level-up card, a journal ledger, the hardest marks.
function fontSample(head, body, sizes) {
  const s = Object.assign({ h1: 72, h2: 36, body: 26, small: 22, num: 30 }, sizes || {});
  document.body.innerHTML = `
<style>
@font-face { font-family: "VT323"; src: url("../../fonts/VT323-Regular.ttf"); }
@font-face { font-family: "Handjet"; src: url("../../fonts/Handjet.ttf"); }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: 1280px; height: 720px; overflow: hidden; background: #1c1222; color: #efe2c4;
  font-family: "${body}"; -webkit-font-smoothing: none; font-smooth: never; }
.h { font-family: "${head}"; }
.title { position: absolute; left: 48px; top: 28px; font-size: ${s.h1}px; color: #fff0d0; text-shadow: 4px 4px 0 #6a1a14; letter-spacing: 2px; }
.sub { position: absolute; left: 52px; top: ${40 + s.h1}px; font-size: ${s.body}px; color: #c8a878; }
.hud { position: absolute; left: 48px; top: 190px; width: 560px; height: 52px; background: #2a1830; border: 4px solid #140a14;
  display: flex; align-items: center; gap: 26px; padding: 0 16px; font-size: ${s.num}px; }
.hud b { color: #f2c84a; font-weight: normal; }
.bar { width: 150px; height: 16px; background: #140a14; border: 2px solid #5a2030; }
.bar i { display: block; width: 70%; height: 100%; background: #c83a32; }
.card { position: absolute; left: 48px; top: 268px; width: 360px; height: 400px; background: #efe2c4; color: #2a1a1a;
  border: 4px solid #140a14; box-shadow: 0 0 0 4px #b3261e; padding: 18px; }
.card .n { font-size: ${s.h2}px; color: #7a1a14; }
.card .tag { font-size: ${s.small}px; color: #6a5a48; margin: 6px 0 12px; }
.card p { font-size: ${s.body}px; line-height: 1.15; }
.card .lv { position: absolute; bottom: 14px; left: 18px; font-size: ${s.small}px; color: #6a5a48; }
.ledger { position: absolute; left: 460px; top: 268px; width: 380px; font-size: ${s.body}px; color: #2a1a1a; background: #e6d6b0;
  border: 4px solid #140a14; padding: 14px 18px; }
.ledger .n { font-size: ${s.h2}px; color: #7a1a14; margin-bottom: 8px; }
.ledger div.r { display: flex; justify-content: space-between; border-bottom: 2px solid #c8b088; padding: 3px 0; }
.marks { position: absolute; left: 880px; top: 40px; width: 360px; font-size: ${s.body}px; line-height: 1.25; }
.marks .n { font-size: ${s.h2}px; color: #f2c84a; margin-bottom: 8px; }
.menu { position: absolute; left: 880px; top: 420px; width: 360px; font-size: ${s.h2}px; }
.menu div { padding: 4px 12px; } .menu .on { background: #b3261e; color: #fff0d0; }
.menu div:not(.on)::before { content: "  "; }
</style>
<div class="title h">Mục lục</div>
<div class="sub">Tiêu đề màn (logo BÁCH ẢI vẽ tay giữ nguyên, không dùng font)</div>
<div class="hud"><span>Ải <b>12</b>/30</span><span>Cấp <b>17</b></span><span class="bar"><i></i></span><span><b>1.284</b> hạ</span></div>
<div class="card"><div class="n h">Sóng kiếm</div><div class="tag">Chiêu · Hiếm</div>
<p>Vung kiếm tạo sóng chém xuyên kẻ địch, gây 24 sát thương và làm chậm 30% trong 2 giây.</p>
<p style="margin-top:10px">Cộng hưởng: Thiêu đốt → nổ lửa.</p><div class="lv">Cấp 3 → 4</div></div>
<div class="ledger"><div class="n h">Đỉa Mẹ</div>
<div class="r"><span>Máu (ải 1)</span><span>42</span></div><div class="r"><span>Sát thương</span><span>6</span></div>
<div class="r"><span>Tốc độ chạy</span><span>38</span></div><div class="r"><span>Giáp</span><span>0</span></div>
<div class="r"><span>Kinh nghiệm</span><span>5</span></div><div class="r"><span>Cách đánh</span><span>Bò tới cắn</span></div></div>
<div class="marks"><div class="n h">Dấu khó</div>Ằ Ẳ Ẵ Ặ Ầ Ẩ Ẫ Ậ<br>Ề Ể Ễ Ệ Ồ Ổ Ỗ Ộ<br>Ờ Ở Ỡ Ợ Ừ Ử Ữ Ự<br>Chuồn Chuồn Đầm · Lính khiên tròn<br>Nhẫn nại · Gạch tên · Cân nhắc<br>0123456789 +−×% →</div>
<div class="menu h"><div class="on">Vào ải</div><div>Hành trang</div><div>Cài đặt</div></div>`;
}
