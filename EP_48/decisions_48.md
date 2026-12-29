# Decisions EP_48
- 2026-12-25 (người dùng): Sản xuất toàn bộ ref Finn 46–50 hoàn toàn độc lập; không được dùng ảnh đã hoàn thành làm ref cho ảnh sau để tránh lỗi deform.
- 2026-12-25 (Muse, theo khuôn EP_41–EP_45): Concept "Fin and the Giant Pop-Up Castle", 11 ref/tập (5 kế thừa EP_00 + 6 mới), env nối số, scale review-only, màu trung tính ~5500K.
- Checkpoint 1: chờ người dùng duyệt contact sheet trước khi khóa visual truth và sang Bước 3 (KB).

- 2026-12-25 (người dùng): Checkpoint 1: người dùng duyệt cả 5 tập EP_46–EP_50; làm tiếp KB EP_46.

- 2026-12-28 (người dùng + duyệt quy chuẩn series): Đại tu đồng bộ từ `kb_48.md` -> `continuity_ledger_48.md` -> `video_48.md` / `video_prompts_seedance_48.md` / `batches/muse2_*` (`v4.1 Cinema Pacing & Room-Presence Continuity`):
  1. Khóa trần cảnh cười ấm áp (`WARM_PAYOFF`) tối đa 4–8 lần/tập (mục tiêu 6 lần/tập), giữ 8 kiểu chuyển nhịp điện ảnh và khóa ngậm miệng nhân vật hậu cảnh.
  2. Chấm dứt lỗi nhân vật biến mất/xuất hiện đột ngột (`NO-TELEPORT`).

- 2026-12-28 (người dùng — Full Color & Metric Scale Overhaul): Làm lại toàn bộ `[NEW]`/`[VARIANT]` refs và toàn bộ `58` ảnh `EP_48/image/001..058.jpg` sau khi lưu trữ bản cũ tại `EP_48/archive/pre_color_scale_overhaul_20261228/`:
  1. Triệt tiêu ám vàng nặng: bỏ `honey-oak`, `warm wood`, `warm wall lamps`, khóa ánh sáng trắng trung tính `~5600K`, tường trắng ngọc trai `#F8FAFC`, gỗ bạch dương sáng, rèm/cửa sổ kính vườn và đèn trần daylight (`white(R-B)` refs giảm `+12.36 -> +2.76`; 58 ảnh giảm `+32.02 -> +8.77`).
  2. Khóa kích thước cố định & logic kịch bản: sàn sách mở `120x75 cm`, tường thành `65 cm` (< `85 cm Fin`), 2 chóp mái nón teal đúng **`130 cm`** (`== Alex 130 cm`, `> Ruby 115 cm`, `< Ben 180 cm`), sách gấp kín `60x75x10 cm` đặt đúng trên giá trưng bày nghiêng `85 cm` ở `048`, bỏ hoàn toàn lâu đài mini ảo trên bàn/sàn ở `005, 048–058`, giữ lâu đài mở nằm phẳng trên thảm tròn teal ở `001–046` và bỏ mái nón trước cảnh gắn mái `030–031` (`027, 029`).
  3. Trạng thái duyệt render thật giữ nguyên **`render review pending`** chờ người dùng nghiệm thu `refs_contact_sheet_48.jpg` và `image_contact_sheet_48.jpg`.

- 2026-12-28 (người dùng — Muse Video 2 Pilot -> EP_48–EP_50): Chốt chạy video trên Muse cho `EP_48`, `EP_49`, `EP_50` theo gói `15` macro clip `20–22s` (`muse2_macro` / `batches/muse2_full_20_30s_48.json` dùng trực tiếp `refs/`, đã vá `M14`/`M15`), nhưng **chạy Pilot 1–2 clip trước** để đo thời lượng thực tế của `127.0.0.1:8090` và kiểm tra lip-sync trước khi chạy toàn bộ.
