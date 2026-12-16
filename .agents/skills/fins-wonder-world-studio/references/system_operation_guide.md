# HƯỚNG DẪN VẬN HÀNH HỆ THỐNG `FIN'S WONDER WORLD STUDIO` (`v7.8-FWW`)

## 1. Sơ Đồ Thư Mục Toàn Dự Án (`E:\Finn`)
- `AGENTS.md` — Quy tắc tự động kích hoạt cho mọi phiên làm việc.
- `.agents/skills/fins-wonder-world-studio/` — Bộ máy sản xuất chính thức của dự án (`SKILL.md`, `fww_canon.json`, `references/`, `scripts/`).
- `cinema-critic-studio/` — Bộ não Phê bình Điện ảnh & Hoạt hình (`05_short_and_animation_branch.md` kích hoạt chính thức cho `FWW`).
- `ai_film_production_v7_8_kit/` — Giáo trình & 8 mẫu prompt kỹ thuật `v7.8`.
- `EP_00_MASTER_REFS/` — Kho Ref gốc chuẩn hóa của đại gia đình Fin (`Fin`, `Ben`, `Emma`, `Ruby`, `Alex`, `veh_01_family_suv`, `env_01_family_kitchen`, `env_ui_quiz_board`) + Báo cáo kiểm toán bộ bàn giao.
- `EP_26/`, `EP_27/`, ... — Các tập sản xuất mới theo chuẩn `v7.8-FWW`:
  - Đầu ra ảnh sản xuất mặc định: `EP_XX/image_XX.md` → `EP_XX/image/001.jpg`..`NNN.jpg`
  - Đầu ra video sản xuất mặc định: `EP_XX/video_XX.md` (+ `video_prompts_seedance_XX.md`) → `EP_XX/video/001.mp4`..`NNN.mp4` (hoặc `002-003.mp4`)
  - Đóng gói kênh & slide giáo viên: `EP_XX/youtube_pack_XX.md`
- `hand_over_raw/` — Kho lưu trữ nguyên trạng các tập bàn giao thô (`Tập 22–25 ENG fin` và `Tập 21 ENW Tuan Anh` tách biệt) để tra cứu đối chiếu khi cần.

## 2. Lệnh CLI Thường Dùng
```powershell
# Khởi tạo tập mới (ví dụ EP_26)
python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py init --ep-dir EP_26 --ep-id 26 --scenes 54 --cast-mode FIN_RUBY --concept "..."

# Kiểm định toàn bộ hồ sơ của tập (Phase 1, 2, 3 hoặc all)
python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py gate-check --ep-dir EP_26 --phase all

# Hậu kiểm video 0.5s & trích khung cứu clip
python .agents/skills/fins-wonder-world-studio/scripts/make_review_sheet.py EP_26/video/001.mp4
```
