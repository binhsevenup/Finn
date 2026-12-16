# 08. KIỂM SOÁT THỊ GIÁC, THỬ VAI, DEPTH-MAP STORYBOARD & QUẢN TRỊ NGỮ CẢNH (v7.5)

> **Vai trò trong Cinema Critic Studio:** Bổ sung tầng thẩm định kỹ thuật sản xuất AI thực chiến (`v7.5`) cho `07_ai_production_storyboard_lessons.md`, giúp Nhà Phê Bình phát hiện sớm các lỗi tinh vi trước khi tiêu credit ảnh/video — **100% trung lập dự án**. *(Bộ hướng dẫn triển khai đầy đủ kèm 6 template nằm tại `../ai_film_production_v7_5_kit/`.)*

---

## 1. Năm Cờ Đỏ Mới Cần Soi Ở Chặng Tạo Hình & Storyboard (`Chặng 3`)

| Cờ đỏ (`Red Flag`) | Dấu hiệu nhận diện | Phán quyết & Cách sửa bắt buộc |
|---|---|---|
| **Khung Vuông Cho Turnaround Sheet (`SQUARE SHEET RISK`)** | Multi-panel Character Sheet (`3–6` góc nhìn) dùng tỷ lệ `1:1` (`1024×1024`, `1536×1536`, `2048×2048`). | Bắt buộc chuyển sang **khung ngang (`16:9` / `21:9`)** để không bóp méo giải phẫu các góc đứng. |
| **Thiếu Góc Nghiêng Khi Bất Đối Xứng (`ASYMMETRY GAP`)** | Nhân vật có túi đeo chéo, đồng hồ 1 bên, giáp lệch vai hoặc vết thương một bên nhưng Sheet chỉ có `Front + Back`. | Bổ sung đủ **`Left Profile` và `Right Profile`** (hoặc thử nghiệm **`Gray Oval Face Mask`** trên panel toàn thân chính diện nếu khuôn mặt nhỏ trên ảnh toàn thân làm nhòe nhận diện mặt). |
| **Xung Đột Từ Khóa Cỡ Cảnh (`FRAMING CONFLICT`)** | Prompt `wide shot` / `establishing wide` nhồi kèm đặc tả cận beauty (`focus on eye`, `visible skin pores`, `individual eyelashes`, `peach fuzz`). | Tách tầng chi tiết: giữ đặc tả vi mô mắt/da cho Close-Up/Ref Sheet; ở Medium/Wide khóa cỡ cảnh chuẩn để chủ thể hòa nhập nền. |
| **Rò Biến Template / Từ Khóa Lỗi Thời (`TEMPLATE LEAK` / `LEGACY TOKEN`)** | Sót thẻ `[CHARACTER_DESCRIPTION]`, `[DETAIL_1_...]` chưa thay hoặc còn rác `--ar`, `8k photorealistic`, `masterpiece`. | **Chặn cứng (`ERROR`)** mọi thẻ placeholder chưa điền; xóa thẻ rác cũ trước khi render. |
| **Ảo Giác Tỷ Lệ Nhân Vật** | Đánh giá chiều cao nhân vật bằng mắt cảm tính dễ bị giáp phồng/giày thấp đánh lừa. | Bắt buộc đối chiếu **tỷ lệ đầu–thân (`head-to-body ratio`)** sát cạnh ảnh gốc. |

---

## 2. Năm Tiêu Chí Nâng Cao Ở Chặng Diễn Xuất, Dàn Dựng & Cứu Clip (`Chặng 3–4`)

1. **Thử Vai Nhân Vật Trước Khi Quay (`Step 2.75 Character Screen-Test`):** Với nhân vật chủ chốt mới, đề xuất chạy 1 clip thử vai 8–10s kiểu self-tape (kiểm định `Objective / Obstacle / Tactic / Subtext`, vi diễn xuất mắt/hàm và kết thúc mở) trước khi bấm render hàng loạt.
2. **Chấm Chỉ Đạo Giọng Nói (`3-Force Voice Trigger`):** Cấm chỉ dẫn cảm xúc phẳng đơn lẻ (`"angry"`, `"sad"`). Yêu cầu **2–3 lực cảm xúc pha trộn** (`authoritative, grief, controlled` · `exhausted, tender, restrained`) đi kèm ít nhất **1 vi biểu cảm giọng** (*vocal crack, breathy hesitation, clipped interruption*) và **vi diễn xuất hình thể** (*gaze shift, jaw tension*).
3. **Luật "1 Chuyển Động Chính / Shot" & Công Tắc Âm Thanh:** Mỗi shot viết ở thì hiện tại và chỉ gánh **1 trục chuyển động chính** + bắt buộc có `Constraints` chống biến dạng. Khuyến khích sử dụng **chuyển cảnh dẫn bởi âm thanh vật lý** (ngắt/nổi âm đột ngột theo thao tác, hoặc 1 nhịp im lặng trước cú hé lộ). Với đại cảnh đông người, ưu tiên **chuyển động máy mượt liên tục** (drone/tracking) thay vì đứng tĩnh lộ lỗi nền.
4. **Tùy Chọn `Depth-Only Storyboard` (`3×3`):** Khi một phân đoạn hành động/che chắn phức tạp liên tục hỏng bố cục trên Storyboard màu, đề xuất tách 3 luồng độc lập vào model video đa tham chiếu: **Styleframe (màu/sáng) + Depth-Map Storyboard (khóa máy quay & chiều sâu) + Character Sheet (nhận diện)**.
5. **Nhánh Cứu Clip Thứ 3 (`Mid-Clip Frame Rescue`):** Khi duyệt bảng khung `0,5s` thấy clip đẹp ở `0–4,5s` nhưng hỏng từ giây 5 trở đi → đề xuất **trích frame sạch cuối cùng ngay trước điểm lỗi → tăng nét ảnh tĩnh → nối tiếp nửa sau** (tiết kiệm 40–50% credit thay vì bỏ cả clip).

---

## 3. Kỷ Luật Quản Trị Ngữ Cảnh (`Context Engineering`) Khi Phê Bình Phim Dài

- Giữ phiên phê bình/sản xuất trong **Vùng Thông minh (`Smart Zone ~40% context`)**; tách phiên theo 3 pha **`Research/Audit → Planning → Batch Implementation`** và dùng **Sub-Agent** đọc các tập kịch bản dài rồi nén báo cáo sạch về cho phiên chính.
- Xếp hạng xử lý lỗi ngữ cảnh: **`Sai thông tin > Thiếu thông tin > Nhiễu`**.
- Mọi đề xuất công cụ/model cụ thể phải tách khỏi quy chuẩn phê bình cố định và luôn kèm bước kiểm tra **giấy phép thương mại (`Commercial License`)** trước khi phát hành.
