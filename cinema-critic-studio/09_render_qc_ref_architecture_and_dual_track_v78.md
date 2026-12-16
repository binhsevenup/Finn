# 09. KIẾN TRÚC REF THEO KỊCH BẢN, CỔNG CẦU NỐI, XUẤT KÉP SONG HÀNH & HẬU KIỂM HÌNH+ÂM 4 TẦNG (v7.6 – v7.8)

> **Vai trò trong Cinema Critic Studio:** Bổ sung tầng kỷ luật sản xuất thực chiến mới nhất (`v7.6 → v7.8`, **100% trung lập dự án**), giúp Nhà Phê Bình soi từ khâu thiết kế kho Ref theo kịch bản, rà đứt mạch trước Storyboard, kiểm định hệ thống Xuất Kép (`Storyboard 2×2` + `Non-Storyboard Direct-from-Refs`) đến phân loại hậu kiểm video cả Hình lẫn Âm.

---

## 1. Kiến Trúc Kho Ref Theo Kịch Bản & Đồng Bộ Ngược Visual Truth (`Chặng 1–2`, `v7.7–v7.8`)

| Tiêu chí kiểm định | Lỗi thường gặp (Cờ đỏ) | Chuẩn thực hành bắt buộc |
|---|---|---|
| **Phủ kín 100% tài sản kịch bản** | Bỏ sót nhân vật phụ có thoại trên hình, bỏ sót khí tài xuất hiện lẻ, hoặc gộp 2–3 bước hư hại không đảo ngược vào chung 1 mã. | Lập bảng 3-View riêng cho mọi nhân vật phụ có mặt rõ; tách riêng từng nấc hư hại kéo dài nhiều cảnh (khóa đảo chiều `viewer-left/right` giữa mặt trước và sau); có ref riêng cho mọi phương tiện. |
| **Chọn đúng bố cục theo vai trò quang học** | Ép mọi bối cảnh vào `2×2` hoặc nhồi 2–3 con tàu/công trình khác nhau vào chung 1 ảnh tổng hợp. | **`Single 16:9`** cho đại cảnh mỏ neo/tàu phụ 1 góc · **`2×2`** cho 1 con tàu độc lập (`3 góc nguyên + 1 ô hư hại`) hoặc phòng nhỏ 1 trục · **`3×3` (9 góc)** cho phòng nội thất chính và khoang xe/tàu có cắt trục 180°. |
| **Cặp đối xứng 180° `TRUE RECIPROCAL` & Khóa số ghế** | Bảng `3×3` lặp một hướng đứng, làm phình ô cửa kính hoặc tự vẽ thừa ghế thứ 3 / chi tiết phi lý. | Bắt buộc chỉ định rõ cặp ô nhìn xuyên vách ngăn từ 2 phía đối diện (**`TRUE RECIPROCAL`**) với 1 kích cỡ cửa/kính duy nhất; khóa số lượng bằng cả khẳng định lẫn phủ định (`"STRICTLY TWO seats — NEVER three"`). |
| **Đồng bộ ngược Visual Truth & Cắt `refs_single/`** | Cố tạo lại ảnh Ref đẹp chỉ vì đảo nhẹ tay cầm/bên vết sẹo so với bản nháp; hoặc nạp nguyên bảng nhiều ô còn chữ UI vào video. | Duyệt 100% `refs_contact_sheet`; nếu ảnh Ref đã đẹp nhưng đảo nhẹ chi tiết bất đối xứng → **sửa ngược kịch bản & bảng mã khớp 100% với pixel ảnh Ref thật** để tiết kiệm credit; cắt sẵn bộ góc đơn sạch viền `refs_single/` và khóa bản đồ trục nhìn 180° (`00_visual_truth`) trước khi sang Storyboard. Vá cục bộ 1–2 ô lỗi bằng ảnh lẻ thay vì hủy cả bảng `3×3`. |

---

## 2. Cổng Duyệt Raccord & Bù Cảnh Cầu Nối Trước Storyboard (`Chặng 2 → 3`, `v7.8`)

Tuyệt đối không cho phép chuyển thẳng từ kịch bản nháp sang vẽ Storyboard/Video khi chưa quét liền mạch toàn bộ cú cắt `001 → NNN` để chặn **4 nhóm đứt mạch**:
1. **Nhảy cóc không gian địa lý:** Đổi khu vực cách xa nhau mà thiếu cảnh di chuyển/truy kích cầu nối (`10s`).
2. **Đứt mạch trạng thái cơ thể & đạo cụ:** Nhân vật chuyển từ cơ thể thật sang hộp lõi/kén cứu hộ (hoặc ngược lại) mà thiếu cảnh niêm phong/tái kết nối vật lý.
3. **Thiếu quỹ đạo vật lý tách rời:** Vật thể rơi/phóng khỏi phương tiện phải khóa rõ từng quỹ đạo bay khớp với cảnh tiếp đất bên dưới.
4. **Lệch trang phục / phụ kiện so với Ref đã duyệt:** Cấm bịa thêm trang phục hoặc mô tả đóng/mở kính mũ khi ảnh Ref nhân vật không đội mũ.

Đồng thời kiểm tra bộ ba hồ sơ nền (`Kịch bản + Sổ liên tục + Kế hoạch dựng`): giới hạn `<= 6` thẻ gốc mỗi clip và **tuyệt đối cấm gắn bảng đo tỷ lệ (`group_scale`) vào prompt video**.

---

## 3. Xuất Kép Song Hành Ở Bước 4 (`Mandatory Dual-Track Delivery`, `v7.8`)

Mỗi dự án ở chặng tạo prompt xuất song hành 2 đường khớp 1:1 về thời lượng, góc máy, ánh sáng và raccord:
- **Track A — Storyboard Sheet (`2×2` ngang 16:9 cho cả 10s lẫn 15s):** Ưu tiên lưới `2×2` (`EXACTLY FOUR panels`) giữ nguyên tỷ lệ `16:9` từng khung (tránh `1×3` ngang dễ bóp khung dọc `9:16`); chú thích trắng đặt hoàn toàn trong viền đen dưới khung; `< 2.400` ký tự.
- **Track B — Non-Storyboard `Reference2Video` (7 Khối tự thân hoàn chỉnh từ Ref gốc):**
  - Sinh thẳng chuỗi `multi-shot` từ `<= 6` ảnh Ref gốc (`@env_`, `@veh_`, `@char_`...), **0% gắn thẻ `@NNNsb`, 0% từ vựng `panel / gutter / 2x2` trong mô tả dương tính**, không phụ thuộc tiến độ vẽ Storyboard, mọi frame là 1 khung điện ảnh `16:9` toàn màn hình duy nhất.
  - Đủ 7 khối: `[Subject & Reference Locks]` (mỗi `@tag` đúng 1 lần + khóa `Off-screen audio channel only` cho giọng `RADIO/V.O.` để AI không vẽ nhầm người nói vào khung), `[Opening Frame]`, `[Action]`, `[Beat Timeline]`, `[Camera]`, `[Style & Audio]` (âm thanh hiện trường không nhạc nền + thoại chừa lề cuối `>= 1.5s` + `Voice direction 3-Force` + `Lip-sync` tách rõ nói trực tiếp vs ngậm miệng nghe radio), `[Constraints]` kết thúc bằng `Negative Prompt:`.

---

## 4. Năm Bẫy Render Hỏng 100% & Hậu Kiểm `Hình + Âm` 4 Tầng (`Chặng 4`, `v7.6`)

### A. 5 Khóa Chặn Lỗi Render Nặng Ngay Trong Prompt
1. **Chữ UI trừu tượng & Bản đồ giả tưởng (`REAL-EARTH MAP RISK`):** Không ép AI vẽ chữ dài đè lên diễn viên (ghép chữ quan trọng ở hậu kỳ); mọi bản đồ chiến lược phải ghi rõ *"abstract fictional geometric sector grid — strictly NO real-world Earth continents"*.
2. **Đồng tử người tự nhiên (`GLOWING EYE RISK`):** Cấm mô tả mắt phát sáng đỏ/cam dưới đèn màn hình; khóa `"natural matte human irises, no glowing red eyes"`.
3. **Phòng trống khóa 2 chiều & Neo khối nhân vật tiền cảnh:** Phòng sơ tán phải tả cả ghế trống đổ ngã + số người tuyệt đối lẫn phủ định nhân viên ngồi bàn máy; nhân vật nằm mờ tiền cảnh phải neo rõ vùng khung (`lower-right third`) và màu trang phục để không bị AI xóa mất.
4. **Trạng thái TẮT trước mốc bật & Trục đi ra/vào theo ống kính:** Cảnh khởi động phải khóa tối đen hoàn toàn từ `t=0s` tới trước giây kích hoạt; cảnh đi qua cửa/hầm phải ghi rõ hướng lưng–mặt theo ống kính kèm mốc xuất phát → đích đến.
5. **Bẫy bất đối xứng có chữ in trên thân (`Asymmetry + Text`):** Vết thương/hư hại lệch bên trên giáp/thân có chữ in **không thể lật gương ngang trong bàn dựng** → bắt buộc khóa kép cả bên giải phẫu lẫn bên màn hình.

### B. Quy Trình Duyệt Đôi `Hình + Âm` & Phân Tầng 4 Mức
- **Bắt buộc nghe trực tiếp file `.mp4`** cùng bảng khung `0,5s` để bắt 4 lỗi tiếng: *AI đọc to lời mô tả prompt ra miệng · nói sai đảo nghĩa cận mặt · đổi giọng người nói · cắt cụt chữ cuối do sát mép kết thúc (`< 1.2s`)*.
- **Phân loại 4 tầng hậu kiểm (tiết kiệm >75% credit):**
  1. `MISNAMED`: Kiểm tráo tên file trước khi đánh giá.
  2. `UNUSABLE_100%`: Lỗi chí mạng không thể cứu bằng dựng/VFX/ADR → bắt buộc render lại (dọn bản lỗi sang `_rejected/`).
  3. `PARTIAL_RESCUE`: Cắt đầu/đuôi, crop nhẹ `1.15–1.35×`, `Mid-Clip Frame Rescue`, hoặc **thu ADR bù cho các clip rớt thoại `RADIO/V.O.` ngoài khung** (tuyệt đối không đốt credit render lại khi hình đã đẹp!).
  4. `USABLE_CLEAN`: Khóa đồng nhất 1 độ phân giải toàn tập và đưa vào bàn dựng.
