# EP_26 — ĐÁNH GIÁ CHẤT LƯỢNG & BÀI HỌC KINH NGHIỆM (`POST-MORTEM`)

## 1. Đánh Giá Chất Lượng Ý Tưởng & Câu Chuyện (`EP_26`: *Giant Popcorn Snowstorm*) — **Tổng điểm: 8.6 / 10**

### A. Điểm Mạnh Đột Phá (Bắt buộc GIỮ cho `EP_27+`)
1. **Ý tưởng hình ảnh & Thumbnail cực mạnh (`9.5/10`):** Quả cầu bỏng ngô mật ong `100 cm` đặt trong căn bếp xanh bạc hà tạo tương phản thị giác rõ nét, 100% an toàn trẻ em, dễ hiểu ngay cả khi tắt tiếng.
2. **Chuỗi vật lý hoạt hình leo thang 3 tầng (`9.0/10`):** Thoát hoàn toàn lối mòn đứng yên lặp 6 tai nạn vụn vặt — có chuyển hóa vật chất rõ ràng (`Khô bay mưa → Mật ong hóa keo dính → Lăn sàn cuốn hạt thành quả cầu 100 cm`) và di chuyển xuyên 360° trục bếp (`cell 1 → 9`).
3. **Sư phạm A1–A2 bật ra tự nhiên (`9.0/10`):** `There is too much / too many` và `I forgot to + [verb]` gắn thẳng vào hành động hài, kết hợp tái sử dụng tự nhiên ngay trong lời xin lỗi ở `038`.
4. **Cú twist Hồi IV thông minh (`8.5/10`):** Biến "thảm họa" dính mật ong thành món *Honey Popcorn* ngon tuyệt + trò chơi gắp bỏng ngô tập thể, giữ trọn tinh thần ấm áp không la mắng.

### B. Điểm Yếu Cần Cải Thiện Rõ Rệt Cho `EP_27+`
1. **Nhịp độc diễn của Fin hơi dài (`004–029`, 26 cảnh liên tục không có người thân):** Gia đình rời đi từ `003` tới tận `036` mới quay lại. Nếu chèn **1 nhịp suýt bị phát hiện (near-miss cameo)** ở giữa Hồi II (ví dụ cảnh `~016–018`, Ruby hoặc Alex thò đầu hỏi *"Is it ready?"* làm Fin vội che giấu), kịch tính hài và tương tác gia đình sẽ tăng vọt!
2. **Độ trễ Hook 30 giây đầu (`001–006`):** Phải tới cảnh `007` (~30s) hạt bỏng ngô đầu tiên mới nổ. Tập sau nên đẩy **sự cố hài đầu tiên vào cảnh `004–005` (~15–20s)** để giữ chân người xem YouTube tốt hơn.
3. **Hồi IV hơi dàn trải (`045–054`, 10 cảnh) và thiếu 1 cú gag kết nhẹ (Button Gag):** Sau cao trào dọn dẹp (`043–044`), đoạn chia cốc & đi xem phim kéo hơi dài và kết thuần túy bằng vẫy tay ấm áp. Tập sau nên rút gọn Hồi IV còn **6–7 cảnh cô đọng** và cài thêm **1 cú gag callback nhỏ dễ thương ở cảnh `052–053`** (ví dụ 1 hạt bỏng ngô cuối bất ngờ nổ nhẹ đậu lên kính Bố Ben làm cả nhà bật cười!).

---

## 2. Bài Học Kỹ Thuật Sản Xuất Đã Nạp Vào Hệ Thống (`v7.8.1-FWW`)
1. **Vệ sinh từ khóa chính sách Google Flow / Imagen cho nhân vật trẻ em:** Tuyệt đối cấm viết `barefoot`, `bare toes`, `bare feet`, `sleeveless`, `chubby`, `3yo`, `shoot`, `blast`, `slam`, `slap`, `slapstick`, `fireworks`, `volcanic`, `erupt` trong prompt ảnh/video có trẻ nhỏ (để ảnh Ref `@char_fin` tự khóa ngoại hình).
2. **Ref khóa tỷ lệ độc lập (`@props_scale_epXX`) cho đạo cụ khổng lồ xuất hiện `>= 8` cảnh:** Tạo riêng 1 ảnh `16:9` độ phân giải gốc đặt Fin (`85 cm`) đứng cạnh đạo cụ đúng tỷ lệ `cm` trên nền trắng `#FFFFFF` (tuyệt đối không cắt phóng to từ ô nhỏ lưới 5×2) + khóa số đo `cm` theo từng giai đoạn trong prompt.
3. **Rà soát 4 điểm Vi-Raccord trước khi xuất render:** (a) Chuyển vị trí Sàn ↔ Ghế đẩu, (b) Nguyên nhân vật lý rụng/rửa sạch vết bẩn trên tóc & mặt, (c) Nhịp đặt đạo cụ cầm tay xuống trước khi tay trống, (d) Cô lập 100% `[SCEN_A]` khi về thực tại.
4. **Soi Contact Sheet trước khi đổi tên bàn giao:** Bắt sớm file đặt nhầm thứ tự (`026 ↔ 027`), file trùng (`012_dup`) và cảnh thiếu (`030.jpg`, `011.mp4`) trước khi chuyển sang bộ phận hậu kỳ.
