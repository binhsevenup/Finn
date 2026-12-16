# Playbook Tư Duy Hậu Kỳ Video Dọc Học Tiếng Anh (`9:16` Live-Action + 3D AI)

> **Trạng thái dự án `HE-00 (A Duck in the Room?)`:** **ĐÃ ĐÓNG** (không sử dụng bản demo để xuất bản). Tài liệu này tổng hợp và lưu giữ toàn bộ **tư duy hậu kỳ, quy chuẩn Safe Zone, thiết kế âm thanh và bài học tiền kỳ** đúc rút trực tiếp qua 5 vòng dựng & kiểm duyệt (`v1 → v5`) để tái sử dụng cho các dự án short video tiếp theo.

---

## 1. Bài Học Tiền Kỳ (Điều Kiện Bắt Buộc Để Không Phải "Chữa Cháy" Ở Hậu Kỳ)

1. **Khóa đồng nhất cỡ cảnh (`Shot Size`) giữa góc người thật (A) và góc nhân vật AI (B):**
   - Quay góc A đủ xa sao cho đỉnh đầu Teacher nằm ở **`55–60%`** tính từ mép trên — chừa trọn nửa trên tường sạch cho đồ họa & thẻ A/B, đồng thời kích thước đầu Teacher và nhân vật AI cân xứng khi cắt qua lại (`A ↔ B`).
   - Tránh đặt TV đen, khung kính phản chiếu hoặc đèn trần nổi bật ngay sau đầu góc A vì sẽ làm chìm/nhiễu đồ họa nửa trên.
2. **Thu thoại tiếng Anh chuẩn âm cuối & lấy tiếng phòng:**
   - Với nội dung dạy tiếng Anh A1–A2, kiểm tra kỹ các âm cuối ngữ pháp ngay tại set (vd: *heard it* vs *hear it*, *so close* vs *so slow*) và luôn thu `15–20s` tiếng phòng sạch.
3. **Kiểm soát Prompt & QC 2 tầng cho clip AI (góc B):**
   - **Cấm dùng từ khóa gợi âm thanh** (như `"off-screen sound"`) trong prompt tạo video AI nếu muốn giữ audio sạch — nếu không AI sẽ tự bịa tiếng động (tiếng vịt quạc, chuông ding) hoặc vẽ vật thể lạ thò vào khung.
   - Luôn khóa cứng trong prompt: *"exact same wide camera distance as start frame, zero zoom-in, no subtitles, no floating text, no sound effects, no music"*.
   - **Luôn QC cả 2 tầng (Contact Sheet hình + Nghe trực tiếp `.wav`)** cho từng bản render để loại ngay clip bị zoom lệch, dính phụ đề AI hoặc lọt SFX.

---

## 2. Tư Duy Bố Cục & Safe Zone `9:16` (`1080×1920`, `30 fps`)

Khi dựng video dọc đăng đa nền tảng (**YouTube Shorts · TikTok · Instagram Reels**), đặt toàn bộ chữ, thẻ tương tác và icon trong vùng an toàn chuẩn:

| Thành phần | Tọa độ an toàn khuyến nghị (`1080×1920`) | Lý do |
| :--- | :--- | :--- |
| **Vùng ngang chung (`X`)** | `x = 75 → 905 px` (tâm `x = 490 px`) | Chừa trống `~175 px` mép phải cho cột nút Like / Comment / Share / Subscribe |
| **Đồ họa & Thẻ A/B nửa trên** | `y = 180 → 575 px` | Chừa trống `~240 px` mép trên cho thanh tìm kiếm/header, giữ cố định 1 tọa độ xuyên suốt cú cắt `A ↔ B` |
| **Phụ đề (`Captions`)** | `y = 1365 → 1460 px` | Cao hơn vùng tiêu đề & tên kênh phía dưới (`bottom ~350–450 px`) nhưng vẫn nằm dưới đôi tay nhân vật đặt trên bàn |

---

## 3. Tư Duy Dựng Nhịp & Giữ Chân Người Xem (`Retention Editing`)

1. **Zero Dead Air + Jump-Cut Punch-In:**
   - Cắt sạch các khoảng nghỉ thừa `> 0.5s` giữa các lượt thoại và giữa hai vế câu dài (vd: cắt bỏ khoảng trống `1.6s` giữa câu dẫn và câu hỏi *"What can you say?"*, kèm cú **zoom punch-in `5%`** để cú cắt mượt và có chủ đích).
2. **Gamification phần Đố (Quiz A/B):**
   - Giữ thẻ A/B ở trạng thái trung tính trọn **`3.0–3.3 giây`** để người xem tự đoán.
   - Gắn **thanh đếm ngược trực quan co dần** (`3s → 2s` vàng, giây `1s` đổi cam tạo áp lực nhẹ) kèm 3 nhịp `SFX_Tick` và `SFX_Whoosh` nhẹ khi bung thẻ.
   - Giữ nguyên tọa độ thẻ qua cú cắt `A → B`; chỉ tô **xanh lá + dấu `✓` + `SFX_CorrectDing`** đúng khoảnh khắc nhân vật nói xong từ khóa đáp án.
3. **Phụ đề nhấn từ khóa kiểu Edutainment:**
   - Không để chữ trắng trơn đồng đều: tô nổi **vàng (`#FDE047`)** hoặc **xanh lá (`#4ADE80`)** đúng cụm ngữ pháp mục tiêu (*`sounds like`*, *`heard it`*, *`didn't see it`*), thêm nhãn màu nhỏ phân biệt người nói (`TEACHER` / `FINN`) và bóng/viền tối để đọc rõ cả khi xem tắt tiếng.
   - Phụ đề âm thanh giữ nguyên cú lừa cốt truyện (ghi `[quack-like sound]` trước cú lật, không lộ `[phone alarm]` sớm).
4. **Chuyển động đồ họa & Cú chốt hài (`Comedic Timing`):**
   - Đồ họa 3D clay tách nền trong suốt (`PNG RGBA` sạch viền trắng) cần có chuyển động thật: sóng âm **nở nhịp `Scale pulse`**, điện thoại **bật nảy đàn hồi + lắc báo thức** và thêm **quầng sáng ấm (`soft glow`)** phía sau nếu đặt trên vùng nền tối.
   - Cú chốt thoại tỉnh bơ (`deadpan`): áp dụng **slow zoom-in `~8%`** vào mặt nhân vật đúng nhịp SFX chốt cuối.

---

## 4. Tư Duy Thiết Kế Âm Thanh & Khử Ồn Đồng Bộ (`Unified Audio Mix`)

1. **Khử tiếng ồn & đồng nhất phổ âm giữa người thật (A) và AI (B):**
   - Đưa cả 2 nguồn về cùng dải tần & độ ồn chuẩn (`-15 LUFS`) để khi cắt `A ↔ B` không bị cảm giác "giật phòng":
     - **Góc người thật (mic cài áo):** `highpass=f=100, lowpass=f=11500, afftdn=nf=-24:nr=14:nt=w:tn=1, acompressor=threshold=-20dB:ratio=2.2, loudnorm=I=-15:TP=-2`
     - **Góc AI:** `highpass=f=100, lowpass=f=11500, afftdn=nf=-32:nr=10:nt=w:tn=1, loudnorm=I=-15:TP=-2`
   - Lót thêm `room_tone` **đã khử nhiễu** ở mức cực nhẹ (`volume ~0.04`) xuyên suốt toàn bài.
2. **Phân lớp SFX & Nhạc nền (`Ducking` + `Music Drop`):**
   - **SFX manh mối (`SFX_Quack`):** Dùng đúng 1 file gọn sắc (`~0.8–0.9s`, lọc gió `highpass 280Hz`), giữ nguyên âm lượng/EQ ở cả 3 lần phát.
   - **Micro-SFX điều hướng sự chú ý:** `SFX_CardPop` / `SFX_Whoosh` (`-16dB` đến `-20dB`) khi bật thẻ/điện thoại, `SFX_Tick` cho 3 giây đếm ngược, `SFX_CorrectDing` khi chốt đáp án đúng.
   - **Nhạc nền vui nhộn (CC-BY / CC0):** Đặt nhẹ dưới thoại (`volume ~0.11`, khoảng `-20dB` so với giọng), tự động **ducking xuống `~0.035`** trong các mốc SFX manh mối.
   - **Cắt phụt nhạc nền (`Music Drop`):** Fade out nhanh `0.25s` về im lặng hoàn toàn ngay trước câu chốt hài cuối cùng — khoảng lặng bất ngờ làm tăng gấp đôi hiệu quả tiếng cười khi SFX chốt (`SFX_Moo`) vang lên.

---

## 5. Tài Nguyên Sạch Có Thể Tái Sử Dụng Sang Dự Án Mới
- Kho hiệu ứng đã xử lý sẵn trong [audio/](file:///E:/Finn/short_video_pj/audio/): `SFX_Quack.wav`, `SFX_Moo.wav`, `SFX_CardPop.wav`, `SFX_CorrectDing.wav`, `SFX_Tick.wav`, `SFX_Whoosh.wav`, `BGM_Fluffing_a_Duck.mp3` *(Kevin MacLeod — CC-BY 4.0)*.
- Hai đồ họa 3D clay tách nền trong suốt trong [graphics/](file:///E:/Finn/short_video_pj/graphics/): `gfx_sound_ripple.png`, `gfx_alarm_phone.png`.
