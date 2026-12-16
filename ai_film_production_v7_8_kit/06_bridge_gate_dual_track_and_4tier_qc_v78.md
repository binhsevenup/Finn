# 06. CỔNG BÙ CẢNH CẦU NỐI, XUẤT KÉP SONG HÀNH & HẬU KIỂM HÌNH+ÂM 4 TẦNG (v7.6 – v7.8)

> **Mục tiêu:** Chặn đứng tình trạng phải chèn vá cảnh giữa chừng khi đang sản xuất, giải phóng tiến độ làm video khỏi sự phụ thuộc vào tốc độ vẽ Storyboard nhờ kiến trúc **Xuất Kép Song Hành**, và cứu tối đa >75% ngân sách render bằng quy trình hậu kiểm `Hình + Âm` 4 tầng.

---

## 1. Cổng Duyệt Raccord & Bù Cảnh Cầu Nối TRƯỚC Storyboard (`Pre-Storyboard Continuity & Bridge Gate`)

Tuyệt đối không bước sang viết Storyboard hay Video khi chưa rà soát từng điểm nối `001 → NNN` để xử lý dứt điểm **4 nhóm đứt mạch kinh điển**:

1. **Nhảy cóc không gian địa lý:** Cảnh trước ở địa điểm A, cảnh sau đã ở địa điểm B cách xa mà thiếu cảnh di chuyển / rượt đuổi / tiếp cận cầu nối (`10s`).
2. **Đứt mạch trạng thái cơ thể & đạo cụ:** Nhân vật từ cơ thể thật chuyển sang hộp lõi / kén cứu hộ (hoặc ngược lại) mà thiếu cảnh niêm phong / mở khóa / tái kết nối vật lý.
3. **Đứt quỹ đạo vật lý tách rời:** Hai vật thể rơi hoặc phóng ra khỏi phương tiện trên cao phải được khóa rõ từng quỹ đạo tách biệt khớp chính xác với cảnh đón bên dưới.
4. **Lệch trang phục / phụ kiện so với ảnh Ref thật:** Cấm bịa thêm áo khoác/vũ khí ngoài bảng mã hoặc mô tả thao tác đóng/mở kính mũ khi trên ảnh Ref nhân vật để đầu trần.

**Khóa Bộ Ba Hồ Sơ Nền Bước 3 (`Script + Continuity Ledger + Edit Plan`) sau khi bù cảnh:**
- Đồng bộ lại số thứ tự phân cảnh trên cả Kịch bản, Sổ liên tục, Kế hoạch dựng và Bảng theo dõi trực tuyến (chèn hàng bảo toàn định dạng).
- Mỗi clip giới hạn `<= 6` thẻ tài sản gốc; **tuyệt đối cấm đưa ảnh bảng đo tỷ lệ (`group_scale`) vào danh sách tham chiếu của prompt video**.

---

## 2. Xuất Kép Song Hành Ở Bước 4 (`Mandatory Dual-Track Delivery`)

Từ cùng một bộ ba hồ sơ nền đã khóa, luôn xuất đồng thời **2 đường sản xuất khớp nhau 1:1** về thời lượng (`10s`/`15s`), góc máy, ánh sáng Kelvin và raccord:

### Track A — Hệ Thống Prompt Storyboard 3–6 Khung Trong 1 Ảnh Ngang (`storyboard_sheet`)
- **Chuẩn hóa lưới `2×2` ngang `16:9` (`EXACTLY FOUR panels`) cho cả clip 10s lẫn 15s:** Giữ trọn tỷ lệ `16:9` tự nhiên cho từng ô con (loại bỏ bố cục `1×3` ngang dễ ép khung thành dọc `9:16`).
- Chú thích thời gian chữ trắng đặt **hoàn toàn trong phần viền đen dưới khung**, 0% hộp chữ đè vào vùng ảnh; độ dài `< 2.400` ký tự; chạy kiểm tra từng tấm `1-by-1` trước khi sang Pha II nếu đi theo nhánh dùng Storyboard.

### Track B — Hệ Thống `Non-Storyboard Video Prompt` (`Direct-from-Refs Reference2Video` 7 Khối)
- **Định nghĩa chuẩn:** Là bộ prompt tự thân hoàn chỉnh cho mô hình đa tham chiếu (như **Seedance 2.0**) sinh thẳng chuỗi đa cú máy (`multi-shot`) **trực tiếp từ các ảnh Ref thiết kế gốc (`@env_`, `@veh_`, `@char_`, `@unit_`, `@creature_`, `@props_`)**:
  - **TUYỆT ĐỐI KHÔNG gắn thẻ `@NNNsb`**, **KHÔNG nhắc `"panel 01..04"`, `"gutter"`, `"2x2"` trong phần mô tả dương tính**, và **KHÔNG phụ thuộc tiến độ vẽ Storyboard**.
  - Đảm bảo mọi giây đầu ra là **1 khung điện ảnh `16:9` toàn màn hình duy nhất (`single full-screen cinema image at every frame, zero split-screen, zero comic/grid borders`)**.
- **7 Khối bắt buộc (xem mẫu copy-dán tại `templates/non_storyboard_seedance_7block.txt`):**
  1. **`[Subject & Reference Locks]`:** Gọi mỗi `@tag` gốc (`<= 6` thẻ) đúng **1 lần** kèm neo nhận diện/bất đối xứng; nếu có thoại ngoài khung (`RADIO` / `V.O.`), bắt buộc ghi **`Off-screen audio channel only (do not render speaker body in frame): [SPEAKER]`** để AI không tự vẽ người nói đứng chèn vào cảnh!
  2. **`[Opening Frame]`:** Khóa ở `0s` gồm tiêu cự ống kính, cỡ cảnh, khoảng cách *Proxemics*, `Open/Closed & Loose/Tight` và tư thế/tọa độ màn hình khởi đầu.
  3. **`[Action]`:** Chia rõ từng shot (`0–5s Shot 1`, `5–10s Shot 2 — Straight hard cut` hoặc `0–10s Continuous single-take`), mỗi shot đúng 1 trục chuyển động chính ở thì hiện tại, va chạm cơ khí xảy ra trước tia lửa/hiệu ứng.
  4. **`[Beat Timeline]`:** Chia nhịp đều (`2.0–3.0s/beat`) phủ kín từ `0.0s` đến hết thời lượng clip, không có beat chờ tĩnh.
  5. **`[Camera]`:** Tiêu cự (`24mm–85mm`), chuyển động máy có chủ đích, chỉ cắt thẳng (`Straight hard cuts only`), 0% danh từ thiết bị quay.
  6. **`[Style & Audio]`:** Nhiệt độ màu Kelvin + **đồng tử người mờ tự nhiên (`natural matte human irises, zero glowing eyes`)** + **0% bản đồ Trái Đất thật** + **`Diegetic soundscape`** (tiếng động hiện trường vật lý, không nhạc nền lấn át) + **Thoại tiếng Anh chừa lề cuối `>= 1.5s`** + **`Voice direction (3-Force)`** + **`Lip-sync`** (tách rõ ai mấp máy miệng trực tiếp trên hình vs toàn bộ nhân vật trên hình ngậm miệng tự nhiên khi nghe kênh `RADIO/V.O.`).
  7. **`[Constraints]`:** Khóa `End frame lock` ở giây cuối + phong cách vật liệu thực tế + kết thúc bằng `Negative Prompt:` phủ kín lỗi viền khung, lưới storyboard, thiết bị quay, mắt phát sáng và bản đồ Trái Đất thật.

*(Ngoài ra, khi cần chạy song song trên dòng mô hình giới hạn `<= 6` ảnh theo chỉ mục số và cấm ký tự `@code_name` như **Veo Omni Flash 2.1**, dùng mẫu chuyển đổi tại `templates/veo_omni_flash_adapter.txt`.)*

---

## 3. Năm Khóa Chặn Lỗi Render Hỏng 100% & Hậu Kiểm `Hình + Âm` 4 Tầng

### A. 5 Bẫy Render Thực Chiến Bắt Buộc Chặn Trước Trong Prompt
1. **Không ép AI vẽ chữ HUD dài đè lên diễn viên & Chống bản đồ Trái Đất thật:** Giữ đồ họa màn hình ở dạng biểu đồ/sóng trừu tượng (ghép chữ cốt truyện ở hậu kỳ); mọi bản đồ chiến lược phải ghi rõ *"abstract fictional geometric sector grid — strictly NO real-world Earth continents"*.
2. **Chống mắt phát sáng đỏ dưới màn hình tối:** Cấm tả mắt phát sáng đỏ/cam ở người thật; luôn khóa `"natural matte human irises, no glowing red eyes"`.
3. **Khóa phòng trống 2 chiều & Neo khối nhân vật nằm mờ tiền cảnh:** Phòng sơ tán phải tả cả ghế trống đổ ngã + số người chính xác lẫn phủ định nhân viên ngồi bàn máy (`no seated staff/operators`); nhân vật nằm mờ tiền cảnh phải neo rõ góc khung (`lower-right third`) và màu trang phục để không bị AI xóa biến mất.
4. **Khóa trạng thái TẮT ở `t=0s` & Vector đi ra/vào theo ống kính:** Cảnh bật nguồn/khởi động phải ghi rõ tối đen hoàn toàn từ `0s` đến trước mốc kích hoạt; cảnh đi qua cửa/hầm phải khóa hướng lưng–mặt theo ống kính kèm mốc xuất phát → đích đến.
5. **Bẫy bất đối xứng trên tài sản có chữ in (`Asymmetry + Text`):** Khi giáp/thân tàu có chữ in (`AEGIS`, `UNIT 04`...) đi kèm vết hỏng một bên, **không thể lật ngang video trong bàn dựng** vì sẽ ngược chữ → bắt buộc khóa kép cả bên giải phẫu lẫn bên màn hình ngay trong prompt.

### B. Quy Trình Hậu Kiểm `Hình + Âm` & Phân Tầng 4 Mức (Cứu >75% Ngân Sách)
1. **Nghe trực tiếp file `.mp4` cùng lúc soi bảng khung `0,5s`** để bắt 4 lỗi âm thanh mà bảng ảnh tĩnh không bao giờ thấy: *(a) nhân vật đọc to câu mô tả prompt ra miệng · (b) nói sai đảo nghĩa ở cận cảnh · (c) đổi giọng nhầm người nói · (d) bị cắt cụt chữ cuối do đặt thoại sát `< 1.2s` cuối clip*.
2. **Phân loại mọi file `.mp4` vào đúng 4 tầng xử lý:**
   - **`MISNAMED`:** Kiểm tra nội dung thật để trả về đúng mã cảnh trước khi chấm lỗi.
   - **`UNUSABLE_100%`:** Hỏng chí mạng cả hình/trục không thể cứu bằng dựng/VFX/ADR → chuyển bản lỗi vào `video/_rejected/` và chỉ render lại đúng nhóm nhỏ này (~10–12%).
   - **`PARTIAL_RESCUE`:** Cứu bằng cắt gọn đầu/đuôi trên bàn dựng, crop nhẹ `1.15–1.35×`, `Mid-Clip Frame Rescue`, hoặc **thu ADR bù cho các clip bị rớt thoại `RADIO / V.O.` ngoài khung** (tuyệt đối không đốt credit render lại khi hình ảnh đã đạt chuẩn!).
   - **`USABLE_CLEAN`:** Chuẩn hóa tên tệp `NNN.mp4` (xóa đuôi mã băm) và **khóa đồng nhất 1 độ phân giải duy nhất** cho toàn bộ tập trước khi lắp dựng hoàn chỉnh.
