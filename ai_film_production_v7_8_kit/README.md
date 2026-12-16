# AI FILM PRODUCTION PLAYBOOK KIT (v7.8 — NEUTRAL EDITION)

> **Tính chất tài liệu:** **100% trung lập, độc lập dự án** — không gắn với bất kỳ tên series, nhân vật, bối cảnh, bảng giá biến động theo thời điểm hay mẹo lách chính sách nào. Bạn có thể **sao chép nguyên thư mục `ai_film_production_v7_5_kit/`** sang bất kỳ dự án phim AI, MV hay TVC mới nào để áp dụng ngay làm bộ giáo trình sản xuất và chuẩn vận hành cho cả đội ngũ lẫn AI Agent. *(Đã cập nhật đầy đủ các bài học thực chiến từ `v7.5` lên `v7.8`.)*

---

## 1. Cấu Trúc Bộ Tài Liệu (6 Giáo Trình + 8 Template Sẵn Dùng)

| Tệp | Nội dung cốt lõi | Khi nào mở dùng |
|---|---|---|
| **[01_visual_control_and_character_sheets.md](01_visual_control_and_character_sheets.md)** | Hệ thống nhận diện thị giác 6 trụ cột (`Visual System`), 5 cấp độ thiết kế phim, Character Sheet khung ngang + luật bất đối xứng (`Left/Right Profile`), thủ thuật **Che Mặt Oval Xám (`Gray Oval Face Mask`)**, QC tỷ lệ đầu–thân, **Chống Xung đột Từ khóa Cỡ cảnh**, Test A/B (`seed: fixed`) & **Reverse-Prompting có Tiêu chí Nghiệm thu**. | Tiền kỳ: chốt tạo hình nhân vật, dựng asset, tạo & nghiệm thu Character Sheet, debug prompt ảnh. |
| **[02_audition_depth_storyboard_and_video_craft.md](02_audition_depth_storyboard_and_video_craft.md)** | **Bước 2.75 Thử vai Diễn xuất (`Character Screen-Test / Audition`)**, công thức **`3-Force Voice Trigger`**, **`Depth-Only Storyboard Mode` (`3×3`)**, phân luồng lai **`REF2V` vs `FL2V / Storyboard`**, công thức đạo diễn 5 phần (`One Primary Movement Per Shot`), 6 nhịp dàn dựng, chuyển cảnh bằng âm thanh, che lỗi đám đông và **`Mid-Clip Frame Rescue`**. | Tiền kỳ → Quay/Render video: thử vai nhân vật mới, chia shot, viết prompt video và cứu clip hỏng nửa sau. |
| **[03_open_source_comfyui_and_engine_adapters.md](03_open_source_comfyui_and_engine_adapters.md)** | Chiến lược lai **Mã nguồn mở vs Mã nguồn đóng**, chuẩn **2K + Latent Upscale**, lượng tử hóa (`INT8` vs `FP8`/`BF16`), kỷ luật **Core-Node Minimalism**, khóa `CFG` Turbo vs Base, gỡ nhánh `Prompt Enhancement` ẩn, **Adapter Prompt theo họ Engine Video** + đối chiếu song ngữ và kiểm giấy phép thương mại. | Dựng hạ tầng sản xuất ảnh/video local–cloud, tối ưu chi phí và chuyển ngữ prompt giữa các nền tảng. |
| **[04_context_engineering_and_multi_agent_ops.md](04_context_engineering_and_multi_agent_ops.md)** | **Vùng Thông minh (`Smart Zone ~40%`) vs Vùng Suy thoái (`Dumb Zone`)**, thứ tự lỗi ngữ cảnh (`Sai > Thiếu > Nhiễu`), **`Frequent Intentional Compaction` + `Sub-Agents`**, tách phiên 3 pha (`Research → Plan → Implement`), **9 kỹ năng Prompt/AI Engineering** và **Vệ sinh đường dẫn dự án (ASCII + `_`)**. | Tổ chức phiên làm việc với AI Agent cho dự án dài hơi để tránh quên luật, ảo giác và đuối cuối tập. |
| **[05_script_driven_ref_architecture_v77.md](05_script_driven_ref_architecture_v77.md)** | **Kiến trúc Kho Ref theo Kịch bản (`v7.7–v7.8`):** Rà kịch bản 100% đủ nhân vật phụ & nấc hư hại trung gian, chọn bố cục quang học (`Single 16:9` / `2×2` / `3×3 TRUE RECIPROCAL` đối xứng 180°), **Đồng bộ ngược Visual Truth** theo pixel ảnh Ref đẹp để tiết kiệm credit, cắt sẵn góc đơn sạch viền `refs_single/` và khóa bản đồ trục nhìn `00_visual_truth`. | Giữa Kịch bản và Storyboard: thiết kế, nghiệm thu, vá cục bộ và cắt tách bộ ảnh tham chiếu chuẩn điện ảnh. |
| **[06_bridge_gate_dual_track_and_4tier_qc_v78.md](06_bridge_gate_dual_track_and_4tier_qc_v78.md)** | **Bốn Thói Quen Sản Xuất Cố Định (`v7.6–v7.8`):** **Cổng Bù Cảnh Cầu Nối Trước Storyboard** (chặn 4 nhóm đứt mạch), Khóa bộ ba Bước 3 (`<= 6` thẻ gốc, cấm gắn `group_scale` vào video), **Xuất Kép Song Hành** (`Track A: Storyboard 2×2` + `Track B: Non-Storyboard Direct-from-Refs 7 Khối`), 5 khóa chặn lỗi render chí mạng & **Hậu kiểm `Hình + Âm` 4 tầng** (cứu >75% credit nhờ NLE/ADR). | Trước & Sau khi xuất Storyboard/Video: khóa raccord toàn tập, chạy song song không cần chờ vẽ Storyboard và hậu kiểm `.mp4`. |
| **`templates/` (8 mẫu)** | `character_sheet_6panel_photoreal.txt` · `character_sheet_ultimate_gray_oval.txt` · `convert_to_depth_map.txt` · `depth_only_storyboard_3x3.txt` · `seedance_audition_agent.txt` · `video_prompt_5part_bilingual.txt` · **`non_storyboard_seedance_7block.txt`** · **`veo_omni_flash_adapter.txt`**. | Copy-dán trực tiếp vào quy trình tạo ảnh, bản đồ độ sâu, thử vai, Non-Storyboard Seedance 2.0 và Veo Omni Flash 2.1. |

---

## 2. Kỷ Luật 3 Tầng Bài Học & 4 Thói Quen Cố Định Khi Triển Khai Mỗi Tập

### A. Phân tách 3 tầng tri thức
1. **Tầng riêng dự án (`Project Overrides`):** Nhân vật, bối cảnh, phong cách, quy tắc thế giới riêng.
2. **Tầng chung một series (`Series Canon`):** Quy chuẩn tái dùng xuyên suốt nhiều tập của cùng series.
3. **Tầng toàn cục (`Universal Production Rules` — bộ kit này):** Nguyên lý điện ảnh, kiến trúc Ref, xuất kép, hậu kiểm Hình+Âm và quản trị ngữ cảnh dùng được cho mọi dự án phim AI. *(Mọi bảng giá GPU/tên model mới biến động theo tháng phải tách riêng ra bảng Radar động.)*

### B. Bốn thói quen cố định bắt buộc mỗi tập (`v7.8 Habit`)
1. **Trạm Kiểm Định Ref 100% & Đồng Bộ Ngược Visual Truth:** Duyệt `refs_contact_sheet`; nếu ảnh Ref đã đẹp nhưng đảo nhẹ chi tiết bất đối xứng so với nháp → **sửa ngược kịch bản & bảng mã theo ảnh Ref thật** thay vì đốt credit tạo lại; cắt bộ ảnh đơn sạch viền `refs_single/` và khóa `00_visual_truth`.
2. **Cổng Rà Raccord & Bù Cảnh Cầu Nối TRƯỚC Storyboard/Video:** Quét toàn bộ cú cắt `001 → NNN`, bù ngay cảnh cầu nối `10s` cho mọi điểm nhảy địa lý / đứt trạng thái hộp–cơ thể / thiếu quỹ đạo rơi / lệch trang phục Ref trước khi viết prompt.
3. **Khóa Bộ Ba Hồ Sơ Nền Bước 3 (`Script + Continuity Ledger + Edit Plan`):** Tối đa `6` thẻ tài sản gốc mỗi clip, tuyệt đối không đưa bảng đo tỷ lệ `group_scale` vào prompt video.
4. **Xuất Kép Song Hành Ở Bước 4 + Hậu Kiểm Hình+Âm 4 Tầng:** Luôn xuất đồng thời **Track A (`Storyboard 2×2` ngang 16:9)** và **Track B (`Non-Storyboard Direct-from-Refs 7 Khối` không phụ thuộc tấm storyboard)**; khi duyệt `.mp4` bắt buộc nghe cả tiếng (lề cuối thoại `>= 1.5s`, rớt thoại `RADIO/V.O.` ngoài khung thì cứu bằng ADR thay vì render lại).

---

> **Câu nhớ nhanh `v7.8`:**
> **Giữ Agent trong Smart Zone (~40%) & đường dẫn sạch → Rà kịch bản 100% tạo đủ Ref (`Single` / `2×2` / `3×3 TRUE RECIPROCAL`) → Đồng bộ ngược kịch bản khớp pixel Ref thật, cắt `refs_single/` & khóa `00_visual_truth` → Bù cảnh cầu nối `10s` trước Storyboard → Xuất kép Track A (`Storyboard 2×2`) + Track B (`Non-Storyboard 7 Khối` gọi thẳng Ref gốc, khóa kênh `Off-screen RADIO`) → Chặn 5 bẫy render (HUD trừu tượng, 0 bản đồ Trái Đất thật, mắt mờ tự nhiên, phòng trống 2 chiều, lề thoại `>=1,5s`) → Duyệt cả Hình + Âm theo 4 tầng.**
