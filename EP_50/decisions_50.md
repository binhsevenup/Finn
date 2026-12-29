# Decisions EP_50
- 2026-12-25 (người dùng): Sản xuất toàn bộ ref Finn 46–50 hoàn toàn độc lập; không được dùng ảnh đã hoàn thành làm ref cho ảnh sau để tránh lỗi deform.
- 2026-12-25 (Muse, theo khuôn EP_41–EP_45): Concept "Fin's Cardboard Rocket to the Moon", 11 ref/tập (5 kế thừa EP_00 + 6 mới), env nối số, scale review-only, màu trung tính ~5500K.
- Checkpoint 1: chờ người dùng duyệt contact sheet trước khi khóa visual truth và sang Bước 3 (KB).

- 2026-12-25 (người dùng): Checkpoint 1: người dùng duyệt cả 5 tập EP_46–EP_50; làm tiếp KB EP_46.

- 2026-12-28 (người dùng + duyệt quy chuẩn series): Đại tu đồng bộ từ `kb_50.md` -> `continuity_ledger_50.md` -> `video_50.md` / `video_prompts_seedance_50.md` / `batches/muse2_*` (`v4.1 Cinema Pacing & Room-Presence Continuity`):
  1. Khóa trần cảnh cười ấm áp (`WARM_PAYOFF`) tối đa 4–8 lần/tập (mục tiêu 6 lần/tập), giữ 8 kiểu chuyển nhịp điện ảnh và khóa ngậm miệng nhân vật hậu cảnh.
  2. Chấm dứt lỗi nhân vật biến mất/xuất hiện đột ngột (`NO-TELEPORT`).

- 2026-12-28 (người dùng — Full Color & Metric Scale Overhaul): Làm lại toàn bộ `[NEW]`/`[VARIANT]` refs và toàn bộ `58` ảnh `EP_50/image/001..058.jpg` sau khi lưu trữ bản cũ tại `EP_50/archive/pre_color_scale_overhaul_20261228/`:
  1. Triệt tiêu ám vàng & tối cảnh: khóa nắng trưa `~5600K` trời xanh `#8ED2FF`, mây trắng `#FFFFFF`, cỏ xanh tự nhiên, bìa tên lửa trắng ngà trung tính `#F3F5F8` thay thế golden-hour vàng xỉn (`white(R-B)` refs giảm `+7.03 -> +4.04`; 58 ảnh giảm `+22.13 -> +15.90` và sáng rõ `+12` điểm `116.5 -> 128.5`).
  2. Xóa bỏ hoàn toàn tên lửa mini `30 cm` ở `props_ep50_grid #1` (thay bằng hộp đồ thủ công teal), xuất sạch `env_46_cardboard_moon_landing_set` ngay lần đầu không có tên lửa mini/số góc `1..9` (gỡ bỏ bản vá trùng `_clean_ep50`), và khóa mốc cơ thể theo tên lửa **`190 cm`** (`vây 0–75 cm < Fin 85 cm < cửa vòm 0–105 cm < Ruby 115 cm < cửa sổ tròn 125 cm ≈ Alex 130 cm < khớp chóp đỏ 155 cm < Emma 167 cm < phông mặt trăng 175 cm < Ben 180 cm < đỉnh mũi đỏ 190 cm`).
  3. Loại bỏ trường khóa tên lửa tại các cảnh patio/cổng/lau sơn/bàn đồ/nút áo (`005, 011, 013, 019, 045, 049, 052, 055–056`) và rà dựng lại `011` (xóa lỗi ghép lưới 3x3), `017`, `028` (sạch bãi cỏ/sân khấu không mọc tên lửa ảo).
  4. Trạng thái duyệt render thật giữ nguyên **`render review pending`** chờ người dùng nghiệm thu `refs_contact_sheet_50.jpg` và `image_contact_sheet_50.jpg`.

- 2026-12-28 (người dùng — Muse Video 2 Pilot -> EP_48–EP_50): Chốt chạy video trên Muse cho `EP_48`, `EP_49`, `EP_50` theo gói `15` macro clip `20–22s` (`muse2_macro` / `batches/muse2_full_20_30s_50.json` dùng trực tiếp `refs/`), chạy Pilot 1–2 clip trước để đo thời lượng thực tế của `127.0.0.1:8090` và kiểm lip-sync trước khi chạy loạt.
