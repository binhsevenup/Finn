# EP_40 — Checklist Đóng Tập (QC · Upscale · NLE · Master · Xuất Bản)

- **Chế độ giao hàng (`delivery_mode`):** `muse2_macro` (`16` macro clip `M01a..M14b` phủ đủ `001–058`, tổng `325.11s` ≈ `5p25s`)
- **Manifest thực tế:** [render_manifest.json](file:///e:/Finn/EP_40/render_manifest.json)
- **Trạng thái hiện tại:** Đủ `16/16` macro clip `1280×720 @ 24fps` có Native Audio + `58/58` ảnh trong `image/`; chuỗi bằng chứng QC cũ bị lệch (thiếu `auto_qc_fixed4.json` và hash chưa khớp 4 clip thay thế), cần tái kiểm Auto-QC cục bộ và người dùng duyệt chốt.

## 1. Kiểm kê & Tồn đọng cần xử lý trước Master
- [ ] **Tái chạy Auto-QC cục bộ (`E:\studio_core\auto_qc`):** chạy trên đúng `16` file hiện tại với `expected_dialogue` từ `thoai_40.md` + `render_manifest.json`, gắn `sha256` vào `qc_reports/auto_qc_40.json` *(0 credit, chạy ở Phase 2)*.
- [ ] **Người dùng duyệt QC chốt (`human_checkpoints.qc_approved`):** xác nhận mọi ca `FLAGGED` (nếu còn) + mẫu `AUTO_PASS`, cập nhật `reviewed_ids` + `approved_by` + `approved_at`.
- [ ] **Quyết định người dùng về đặt tên file không chuẩn trong `EP_40/video/`:**
  - `EP40_023-026_wrapped_dad_present.mp4` (thay cho `M06`)
  - `M07_027-030_22s (2).mp4` (chứa hậu tố phiên bản ` (2)`)
  - `M08_031-034_26s_phuong_an_sai.mp4` (chứa hậu tố mô tả)
  - `thoai_40.md` nằm thừa trong `video/`
  *(Không tự đổi tên/xóa khi chưa được người dùng duyệt.)*

## 2. Upscale `720p → 1080p/4K` (sau khi duyệt QC)
- [ ] Chốt chuẩn đích (`1080p` hay `4K`) theo `E:\Finn\FFmpeg_Upscale_Handbook_VI.md`.
- [ ] Upscale `16` clip theo thứ tự trong `render_manifest.json` sang thư mục đầu ra sạch (giữ nguyên media gốc).
- [ ] Chuẩn hóa âm lượng (`loudnorm -16 LUFS`).

## 3. Dựng NLE & Xuất Master
- [ ] Ghép tuần tự `M01a → M01b → M02..M13 → M14a → M14b`, kiểm tra mượt nối hình/tiếng.
- [ ] Chèn phần Live Teacher Slide / Outro theo [youtube_pack_40.md](file:///e:/Finn/EP_40/youtube_pack_40.md) (nếu áp dụng).
- [ ] Xuất file master `EP_40_master_1080p.mp4` (hoặc `4K`), cập nhật `master.ready` & `master.path` trong `pipeline_state.json`.

## 4. Xuất bản (chỉ sau khi người dùng duyệt Master)
- [ ] Kiểm tra tiêu đề, mô tả SEO, thumbnail, poll trong [youtube_pack_40.md](file:///e:/Finn/EP_40/youtube_pack_40.md).
- [ ] Đăng tải (do người dùng thực hiện), cập nhật `publish.published` & `publish.url` trong `pipeline_state.json`.
