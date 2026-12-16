---
name: fww-storyboard-video-agent
description: Optional Mode 4C Multi-Panel Storyboard Sheet Reference & 4-Tier Post-Render Audio+Visual QC Guide for FIN'S WONDER WORLD (v7.8-FWW).
---
# OPTIONAL STORYBOARD MODE & 4-TIER RENDER QC (`FIN'S WONDER WORLD v7.8-FWW`)

> **Lưu ý Kiến trúc `v7.8-FWW`:** Đầu ra mặc định của dự án là **Ảnh sản xuất đơn khung `16:9` (`image_XX.md` → `EP_XX/image/001.jpg..NNN.jpg`) + Video sản xuất (`video_XX.md` → `EP_XX/video/001.mp4..NNN.mp4`)**. Chế độ `Mode 4C Storyboard Sheet 2×2` (`storyboard_sheet_XX.md` → `001sb.png`) chỉ kích hoạt tùy chọn khi người dùng yêu cầu đặc biệt cho một phân cảnh có `>= 4` nhân vật tương tác vật lý phức tạp.

## Quy Trình Hậu Kiểm Hình + Âm 4 Tầng Bắt Buộc Cho `EP_XX/image/` & `EP_XX/video/`
1. **Duyệt Ảnh Sản Xuất (`EP_XX/image/`):**
   - Xuất bảng lưới `image_contact_sheet_*.jpg` kiểm tra kích thước đồng nhất `16:9`, đúng trang phục Ref, đúng thang chiều cao (`Fin 85 cm` vs người lớn), không lọt chữ thừa ở cảnh `[REAL]`, và đúng chính tả 100% chữ tiếng Anh ở cảnh `[TEACH]` / `[QUIZ_BOARD]` / `[VOCAB_CARD]`.
2. **Duyệt Video Sản Xuất (`EP_XX/video/`):**
   - Chạy `scripts/make_review_sheet.py EP_XX/video/<clip>.mp4` xuất bảng khung `0.5s` VÀ **nghe trực tiếp âm thanh `.mp4`**:
     - Kiểm phát âm tiếng Anh A1–A2 rõ chữ, không nói nhầm prompt, không cụt âm cuối (`>= 1.2s` lề đuôi), không nhép miệng nhầm người khi `Off-screen` / `VO`.
   - Phân loại từng clip vào `qc_notes_XX.md` theo 4 tầng:
     1. `MISNAMED`: Đặt nhầm tên cảnh → đổi lại đúng mã `edit_plan.json`.
     2. `UNUSABLE_100%`: Biến dạng mặt/tay nặng hoặc hỏng cả hình lẫn tiếng từ giây đầu → đưa vào `EP_XX/video/_rejected/` và render lại.
     3. `PARTIAL_RESCUE`: Đẹp phần lớn, chỉ lỗi nhẹ đầu/cuối hoặc rớt câu `VO` ngoài khung → cắt NLE, trích frame cứu giữa clip (`make_review_sheet.py --rescue-at <sec>`), hoặc bù thu âm `VO/ADR` tiếng Anh (tiết kiệm >75% credit).
     4. `USABLE_CLEAN`: Đạt chuẩn 100% sẵn sàng đưa vào bàn dựng.
