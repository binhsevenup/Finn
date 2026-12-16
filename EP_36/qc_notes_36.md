# EP_36 — QC Notes & Render Triage (`image/` Round 1 & Round 2)

> **Trạng thái Ảnh Sản Xuất (`EP_36/image/`):** **`54 / 54` đạt `VERIFIED_CLEAN` (`001.jpg`..`054.jpg`, `1344×756` `16:9`)** — sẵn sàng bước sang sản xuất Video (`batches/flow_studio_director_videos_36.json`).
> - **Round 1:** `51/54` đạt sạch ngay lần đầu; `3/54` (`011`, `016`, `051`) được lưu dự phòng tại `E:\Finn\EP_36\archive\rejected_images_round1\`.
> - **Round 2:** Đã soi trực tiếp độ phân giải gốc cả `3/3` ảnh tạo bù (`011`, `016`, `051`) — **PASS 100%**, đã đổi tên sạch chuẩn `001.jpg`..`054.jpg` trong `E:\Finn\EP_36\image\`.

| QC # | Clip ID | Time | Frame file | Area | Problem | Expected result | Root cause | Fixed in | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| IMG-01 | `011` | Image R1 | `archive/rejected_images_round1/011_20261214-1130_v1.jpg` | Prop Merge | Gương gỗ `#1` trong tay Fin bị hòa dính vào đầu vòi sen đồng của bình tưới `#4` | Gương `#1` tách biệt rõ bên tay trái Fin; tay phải chạm quai bình `#4`, đầu vòi đồng nguyên vẹn, 3 bướm đậu trên bình | Gương và vòi bình đặt quá sát nhau | `image/011.jpg` (Round 2) | VERIFIED_CLEAN |
| IMG-02 | `016` | Image R1 | `archive/rejected_images_round1/016_20261214-1131_v1.jpg` | Kids Safety / Physics | Fin (`85 cm`) đứng trèo hẳn lên trên gờ thành bồn hoa đá cao ~50 cm cạnh Mẹ Emma | Hai chân Fin đứng phẳng an toàn trên mặt sân lát đá cạnh bồn hoa (0% trèo tường đá), hướng gương xuống thấp | AI đặt Fin lên thành bồn hoa | `image/016.jpg` (Round 2) | VERIFIED_CLEAN |
| IMG-03 | `051` | Image R1 | `archive/rejected_images_round1/051_20261214-1134_v1.jpg` | Architecture Glitch | Xuất hiện đoạn hàng rào gỗ trắng cụt lơ lửng giữa mặt sân lát đá trước mặt Ruby | Mặt sân lát đá phẳng trống sạch 100%; Ruby (nơ hồng bên trái `viewer-right`) & Emma đứng sát lan can pergola trắng liền mạch phía sau cầm lăng kính `#2` | AI tự dựng đoạn lan can tiền cảnh | `image/051.jpg` (Round 2) | VERIFIED_CLEAN |
