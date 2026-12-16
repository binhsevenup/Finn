# EP_39 — Lessons log

Vòng lặp: làm → kiểm → tìm nguyên nhân → sửa → rút quy tắc → lưu → kiểm ở lần sau.
Chỉ đề xuất nâng lên canon series khi bài học lặp lại hoặc được người dùng duyệt (phiên bảo trì skill).

| Date | Problem (where) | Root cause | Fix (source files) | Rule / detection added | Scope |
| --- | --- | --- | --- | --- | --- |
| 2026-12-14 | `audit_gate.py` `--mode non_storyboard` chỉ đếm 14/34 khối trên `video_prompts_seedance_39.md` (bỏ qua 20 khối gộp `001-002 \|`) | Regex dòng 1962, 1964, 1980 của `audit_gate.py` chỉ bắt `\d{3}\s*\|` thiếu `(?:-\d{3})?` | Chạy kiểm tra độc lập toàn bộ 34/34 khối trong phiên sản xuất (`0 errors, 0 warnings`) | Đề xuất phiên bảo trì skill sửa `audit_non_storyboard_seedance` sang `\d{3}(?:-\d{3})?\s*\|` | series |
| 2026-12-14 | `Image 034` lệch `cell 2` vs `cell 8`; `Image 025` vướng `cranes`; `Video` `lip_sync` dùng `silently` thiếu `closed lips` | Soạn `034` theo `idea_39.md` thay vì `kb_39.md`; `crane\w*` bắt động từ `cranes`; regex `lip_sync` yêu cầu `clos\|lock\|seal\|still` | Sửa `034` sang `cell 8`, đổi `cranes` -> `tilts`, đổi `silently` -> `with closed lips` trong `image_39.md` & `video_39.md` | Luôn đối chiếu `kb_39.md` trước `idea_39.md`, tránh gốc từ `crane`, luôn ghi `closed lips` trong `lip_sync` | episode |
