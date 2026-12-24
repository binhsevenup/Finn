# EP_36 — QC Notes & Render Triage

## KB_v4 (`image/` Round 1 & Round 2 — 2026-12-18)

> **Trạng thái Ảnh Sản Xuất (`EP_36/image/`, `KB_v4`):** **`53 / 54` đạt `VERIFIED_CLEAN` — chỉ còn duy nhất `027.jpg` chờ Redo Round 3 (`render review pending`)**
> - **Round 1:** `46/54` đạt sạch ngay lần đầu (`012–016` chọn `v2` từ [downloaded_images_kbv4.zip](file:///e:/Finn/EP_36/archive/downloaded_images_kbv4.zip)); `8/54` bị loại (`003, 025, 027, 028, 031, 033, 048` bắt buộc + `042` tùy chọn).
> - **Round 2:** Đã soi trực tiếp độ phân giải gốc `9` ảnh tạo bù:
>   - **PASS (`7/8`):** `003.jpg`, `025.jpg`, `028.jpg`, `031.jpg`, `033.jpg`, `042.jpg`, `048.jpg` — đã chuẩn hóa sạch vào `EP_36/image/` (`53/54`).
>   - **FAIL (`1/8` — `027`):** Cả 2 bản (`027_4982e236.jpg`: bịt mắt vải đỏ dưới kính; `027_91eba00b.jpg`: gương gỗ `#1` phóng to khổng lồ ~110 cm cao hơn Fin) đã chuyển vào `EP_36/archive/rejected_kbv4_r2/`.
> - **Prompt Redo duy nhất cảnh `027` (`0 credit`):** `EP_36/batches/redo_027_kbv4_round2.txt` (đã loại bỏ hoàn toàn từ kích hoạt bịt mắt và khóa kích thước gương `20 cm`).

| QC # | Scene | Tier | Area | Problem | Expected result | Root cause | Redo Batch | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| V4-01 | `003` | `UNUSABLE_100%` | Continuity | R1 còn 4 bướm trên kệ `#6` | Nhà kính & kệ `#6` trống 100% (0 bướm) | Thiếu khóa `ZERO butterflies` | `003.jpg` (R2) | VERIFIED_CLEAN |
| V4-02 | `025` | `UNUSABLE_100%` | Staging / Climax | R1 Bố Ben bế Fin, mất gương `#1` | Fin đứng 2 chân trên sàn chiếu `#1` lên mũ `#5` | Thiếu khóa `NEVER carried` | `025.jpg` (R2) | VERIFIED_CLEAN |
| V4-03 | `027` | `UNUSABLE_100%` | Hallucination / Scale | R1 băng vải xanh; R2 v1 băng vải đỏ, v2 gương gỗ `#1` khổng lồ ~110 cm | Bố Ben đeo kính đen bình thường dưới vành mũ `#5`, Fin cầm gương nhỏ `20 cm` chỉ đường | Token `"blindfolded"`/`"eye cover"` & thiếu kích thước `20 cm` | `redo_027_kbv4_round2.txt` | PENDING_REDO |
| V4-04 | `028` | `UNUSABLE_100%` | Continuity | R1 mũ `#5` rơi dưới sàn | Bố Ben đội mũ `#5` có bướm trên đầu | Thiếu khóa mũ trên đầu | `028.jpg` (R2) | VERIFIED_CLEAN |
| V4-05 | `031` | `UNUSABLE_100%` | Hallucination | R1 băng bịt mắt vải xanh | Bố Ben đội mũ `#5`, không băng bịt mắt | Token `"blindfolded"` | `031.jpg` (R2) | VERIFIED_CLEAN |
| V4-06 | `033` | `UNUSABLE_100%` | Continuity / Outfit | R1 Fin đội nhầm mũ `#5` | Bố Ben đội mũ `#5`, Fin đầu trần | Thiếu khóa `Fin bareheaded` | `033.jpg` (R2) | VERIFIED_CLEAN |
| V4-07 | `048` | `UNUSABLE_100%` | Physics / Prop | R1 gương `#1` lơ lửng dính váy Ruby | Ruby 2 tay buộc `#2`, Fin cầm `#1` | Động tác `tucks under arm` | `048.jpg` (R2) | VERIFIED_CLEAN |
| V4-08 | `042` | `PARTIAL_RESCUE` | Minor Prop Leak | R1 lọt giỏ picnic `#9` dưới sàn | Sàn đá cửa nhà kính sạch trống | Rò đạo cụ từ grid | `042.jpg` (R2) | VERIFIED_CLEAN |

---

## Archive: KB_v1 (`image/` Round 1 & Round 2 — Đã thay thế bởi KB_v4)

> **Trạng thái Ảnh Sản Xuất (`EP_36/image/` cũ):** **`54 / 54` đạt `VERIFIED_CLEAN` (`001.jpg`..`054.jpg`, `1344×756` `16:9`)** — đã lưu bản cũ trước khi nâng cấp sang `KB_v4`.
> - **Round 1:** `51/54` đạt sạch ngay lần đầu; `3/54` (`011`, `016`, `051`) được lưu dự phòng tại `E:\Finn\EP_36\archive\rejected_images_round1\`.
> - **Round 2:** Đã soi trực tiếp độ phân giải gốc cả `3/3` ảnh tạo bù (`011`, `016`, `051`) — **PASS 100%**, đã đổi tên sạch chuẩn `001.jpg`..`054.jpg` trong `E:\Finn\EP_36\image\`.

| QC # | Clip ID | Time | Frame file | Area | Problem | Expected result | Root cause | Fixed in | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| IMG-01 | `011` | Image R1 | `archive/rejected_images_round1/011_20261214-1130_v1.jpg` | Prop Merge | Gương gỗ `#1` trong tay Fin bị hòa dính vào đầu vòi sen đồng của bình tưới `#4` | Gương `#1` tách biệt rõ bên tay trái Fin; tay phải chạm quai bình `#4`, đầu vòi đồng nguyên vẹn, 3 bướm đậu trên bình | Gương và vòi bình đặt quá sát nhau | `image/011.jpg` (Round 2) | VERIFIED_CLEAN |
| IMG-02 | `016` | Image R1 | `archive/rejected_images_round1/016_20261214-1131_v1.jpg` | Kids Safety / Physics | Fin (`85 cm`) đứng trèo hẳn lên trên gờ thành bồn hoa đá cao ~50 cm cạnh Mẹ Emma | Hai chân Fin đứng phẳng an toàn trên mặt sân lát đá cạnh bồn hoa (0% trèo tường đá), hướng gương xuống thấp | AI đặt Fin lên thành bồn hoa | `image/016.jpg` (Round 2) | VERIFIED_CLEAN |
| IMG-03 | `051` | Image R1 | `archive/rejected_images_round1/051_20261214-1134_v1.jpg` | Architecture Glitch | Xuất hiện đoạn hàng rào gỗ trắng cụt lơ lửng giữa mặt sân lát đá trước mặt Ruby | Mặt sân lát đá phẳng trống sạch 100%; Ruby (nơ hồng bên trái `viewer-right`) & Emma đứng sát lan can pergola trắng liền mạch phía sau cầm lăng kính `#2` | AI tự dựng đoạn lan can tiền cảnh | `image/051.jpg` (Round 2) | VERIFIED_CLEAN |
