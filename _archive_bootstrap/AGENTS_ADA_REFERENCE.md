# Quy Trình Cố Định Sản Xuất Phim Nhiều Tập (`E:\Phim` · Chuẩn `v7.8` Dual-Track & Pre-Storyboard Bridge Habit)

Quy tắc này tự động kích hoạt cho mọi phiên làm việc trong `E:\Phim` và các thư mục tập phim `EP_XX`, biến quy trình kiểm duyệt từ `EP_11–EP_12` thành **thói quen cố định bắt buộc** của hệ thống (kết hợp cùng skill `apex-drive-anomaly-studio` v7.8).

## 1. Bốn Thói Quen Cố Định Khi Triển Khai Mỗi Tập (`EP_XX`)

1. **Trạm Kiểm Định Ref 100% & Đồng Bộ Ngược Visual Truth (`Step 2.5 → 3.0 Reverse Visual Truth Sync`):**
   - Ngay khi thư mục `EP_XX/refs/` đủ ảnh theo `refs_manifest_XX.json`, kiểm tra kích thước `16:9` và xuất bảng tổng duyệt `refs_contact_sheet_*.jpg` để soi trực quan 100% khung hình (kiểm tra tay cầm đạo cụ trái/phải, bên vết sẹo/đường ghép, cánh phương tiện trái/phải, có/không có mũ hay visor, mang giày hay chân trần, vị trí đèn/cửa).
   - **Ưu tiên tiết kiệm credit:** Nếu ảnh Ref đã đẹp nhưng đảo chiều nhẹ một chi tiết bất đối xứng so với kịch bản nháp, **sửa ngược kịch bản, `tag_registry_XX.md`, `decisions_XX.md` và Google Sheet khớp 100% với pixel ảnh Ref thật** thay vì tạo lại ảnh Ref.
   - Tách bộ ảnh góc đơn sạch không viền chia lưới vào `EP_XX/refs_single/` (từ các bảng `3×3` và `2×2`) và khóa cứng `00_visual_truth_XX.md`.

2. **Cổng Kiểm Duyệt Raccord & Bù Cảnh Cầu Nối TRƯỚC Storyboard/Video (`Pre-Storyboard Continuity & Bridge Gate` — Chống vá giữa phim như `EP_11`):**
   - Tuyệt đối không chuyển thẳng từ dàn ý nháp sang viết Storyboard/Video khi chưa rà từng cú cắt `001 → NNN`.
   - Bắt buộc phát hiện và xử lý ngay từ gốc 4 nhóm đứt mạch:
     1. **Nhảy cóc không gian địa lý** (đổi khu vực cách xa nhau mà thiếu cảnh di chuyển/truy kích cầu nối `10s`).
     2. **Đứt mạch nhân vật & đạo cụ** (nhân vật từ cơ thể thật sang hộp lõi/kén cứu hộ hoặc ngược lại mà thiếu cảnh niêm phong/tái kết nối).
     3. **Logic vật lý tách rời** (vật thể rơi/phóng khỏi tàu phải khóa rõ từng quỹ đạo tách biệt khớp cảnh đón bên dưới).
     4. **Lệch trang phục / phụ kiện so với Ref** (cấm bịa thêm trang phục ngoài `tag_registry_XX.md` hoặc mô tả mở kính mũ khi nhân vật không đội mũ).
   - Sau khi chèn cảnh cầu nối (`DEC-XX`), chạy `audit_gate.py` đạt `0 lỗi` và **đồng bộ ngay lên Google Sheet của tập** (dùng `gsheets mutate insert-rows` + `batch` để bảo toàn 100% định dạng hàng).

3. **Khóa Bộ Ba Hồ Sơ Nền Bước 3 (`Script + Continuity Ledger + Edit Plan`):**
   - Xuất đồng bộ `epXX_script_NN_scenes.md`, `thoai_XX.md`, `continuity_ledger_XX.md` và `edit_plan.json` (`<= 6` root tags/clip, tuyệt đối không đưa `@group_scale_epXX` vào clip) — vượt qua `--mode ledger` và `--mode edit_plan` với `0 lỗi`.

4. **Xuất Kép Song Hành Ở Bước 4 (`Mandatory Dual-Track Delivery: Storyboard 3–6 Cut + Non-Storyboard Seedance 2.0`):**
   - Mặc định mỗi tập ở Bước 4 **luôn chuẩn bị đồng thời cả 2 đường sản xuất** khớp 1:1 về thời lượng, góc máy, ánh sáng và raccord:
     - **Track A — Hệ thống Prompt Storyboard 3–6 Cut Trong Ô Ảnh (`storyboard_sheet_XX.md` + `START_PROMPT_CHATGPT_EPXX_STORYBOARDS_1BY1.txt` + `AGENT_COMMUNICATION.md`):**
       - Mỗi clip (`001sb |` .. `NNNsb |`) là **1 tấm ảnh ngang `16:9` chứa 3–6 khung** (chuẩn hóa ưu tiên lưới `2×2` = `EXACTLY FOUR panels` để giữ trọn tỷ lệ `16:9` từng khung; chú thích thời gian chữ trắng đặt **hoàn toàn trong viền đen dưới khung**, 0% hộp chữ trong ảnh; `< 2,400` ký tự; chạy tuần tự `1-by-1` có soi hình từng tấm). Kiểm bằng `audit_gate.py --mode image` (`0 lỗi`).
     - **Track B — Hệ thống Non-Storyboard Video Prompt (`video_prompts_seedance_no_storyboard_XX.md` + các file rời `video_prompts/seedance_no_storyboard/001.txt..NNN.txt`):**
       - **Định nghĩa chuẩn `Non-Storyboard Video Prompt`:** Là prompt video `Reference2Video` tự thân hoàn chỉnh cho **Seedance 2.0** sinh thẳng chuỗi đa cú máy (`multi-shot`) **trực tiếp từ các ảnh Ref thiết kế gốc (`@env_`, `@veh_`, `@char_`, `@unit_`, `@creature_`, `@props_`) — TUYỆT ĐỐI KHÔNG gắn `@NNNsb`, KHÔNG nhắc `"panel 01..04"` hay từ vựng lưới/gutter trong phần mô tả dương tính, KHÔNG phụ thuộc tiến độ vẽ Storyboard**, đảm bảo mọi giây đều là **1 khung điện ảnh `16:9` toàn màn hình duy nhất (`single full-screen cinema image at every frame, zero split-screen, zero comic/grid borders`)**.
       - Bắt buộc đủ 7 khối chuẩn: `[Subject & Reference Locks]` (mỗi `@tag` gọi đúng 1 lần + khóa kênh âm thanh `Off-screen audio channel only` cho thoại `RADIO/V.O.` để AI không vẽ nhầm người nói vào khung), `[Opening Frame]`, `[Action]` (`Straight hard cut`), `[Beat Timeline]`, `[Camera]` (tiêu cự + `Proxemics` + 1 chuyển động chính/shot), `[Style & Audio]` (độ K + mắt người mờ tự nhiên + 0 bản đồ Trái Đất thật + `Diegetic soundscape` không nhạc nền + thoại tiếng Anh có lề cuối `>= 1.5s` + `Voice direction (3-Force)` phân giọng theo nhân vật + `Lip-sync` tách rõ khẩu hình trực tiếp vs đóng miệng khi nghe `RADIO`), và `[Constraints]` kết thúc bằng `Negative Prompt:`. Kiểm bằng `audit_gate.py --mode non_storyboard` (`0 lỗi`).

## 2. Kỷ Luật Vận Hành Chung
- Luôn giữ phiên điều phối gọn sạch trong **Smart Zone (~40% context)**: dùng bảng `contact_sheet` khi duyệt nhiều ảnh thay vì nạp rời hàng chục ảnh 4K vào ngữ cảnh; lưu bản cũ vào `EP_XX/archive/` trước khi ghi đè; không dùng từ vựng vi phạm Policy-Safe hay thiết bị quay phim bên ngoài `Negative Prompt:`; mọi sản phẩm giữ trạng thái `render review pending` cho tới khi người dùng duyệt bản render thực tế.
