# EP_39 — Checklist Đóng Tập (QC · Upscale · NLE · Master · Xuất Bản)

- **Chế độ giao hàng (`delivery_mode`):** `muse2_macro` (`14` macro clip `M01..M14` phủ đủ `001–058`, tổng `320.10s` ≈ `5p20s`)
- **Manifest thực tế:** [render_manifest.json](file:///e:/Finn/EP_39/render_manifest.json)
- **Trạng thái hiện tại:** Đủ `14/14` macro clip `1280×720 @ 24fps` có Native Audio; **chưa chạy Auto-QC & chưa có duyệt QC người dùng**.

## 1. Kiểm kê & Tồn đọng cần xử lý trước Master
- [ ] **Chạy Auto-QC cục bộ (`E:\studio_core\auto_qc`):** sinh `qc_reports/auto_qc_39.json` + `auto_qc_39.md` gắn `sha256` của cả 14 macro clip *(0 credit, chạy ở Phase 2)*.
- [ ] **Người dùng duyệt QC (`human_checkpoints.qc_approved`):** rà ca `FLAGGED` + mẫu `AUTO_PASS` (đặc biệt lưu ý `M13_049-053_26s.mp4` thực dài `22.96s` và `M14_054-058_26s.mp4` thực dài `22.89s` so với kế hoạch `26s`, kiểm tra xem có hụt thoại cuối không).
- [ ] **Quyết định người dùng về file dư trong `EP_39/video/`:** hiện có `001.mp4` (`1920×1080`, `24.0s`) và `002.mp4` (`1920×1080`, `22.04s`) cùng `thoai_39.md` nằm chung thư mục; xác nhận có giữ làm bản upscale hay chuyển sang `archive/`.
- [ ] **Quyết định chuẩn hóa thư mục Ref:** `EP_39` đang dùng `refs_39/` trong khi `pipeline_state.json` trỏ `refs/`.

## 2. Upscale `720p → 1080p/4K` (sau khi duyệt QC)
- [ ] Chốt chuẩn đích (`1080p` hay `4K`) theo `E:\Finn\FFmpeg_Upscale_Handbook_VI.md`.
- [ ] Upscale `14` clip từ `EP_39/video/M01..M14` sang thư mục đầu ra sạch (giữ nguyên media gốc).
- [ ] Chuẩn hóa âm lượng (`loudnorm -16 LUFS`, kiểm tra không méo tiếng ở điểm nối).

## 3. Dựng NLE & Xuất Master
- [ ] Ghép tuần tự `M01 → M14` theo `render_manifest.json`, kiểm tra điểm nối hình/tiếng & cắt đuôi thừa nếu có.
- [ ] Chèn phần Live Teacher Slide / Outro theo [youtube_pack_39.md](file:///e:/Finn/EP_39/youtube_pack_39.md) (nếu áp dụng).
- [ ] Xuất file master `EP_39_master_1080p.mp4` (hoặc `4K`), cập nhật `master.ready` & `master.path` trong `pipeline_state.json`.

## 4. Xuất bản (chỉ sau khi người dùng duyệt Master)
- [ ] Kiểm tra tiêu đề, mô tả SEO, thumbnail, poll trong [youtube_pack_39.md](file:///e:/Finn/EP_39/youtube_pack_39.md).
- [ ] Đăng tải (do người dùng thực hiện), cập nhật `publish.published` & `publish.url` trong `pipeline_state.json`.
