# HƯỚNG DẪN KHỞI TẠO DỰ ÁN PHIM MỚI TỪ BỘ HỆ THỐNG GỐC (`v7.8 MASTER SYSTEM`)

Chúc mừng bạn đã hoàn thành dự án cũ và đóng gói trọn vẹn bộ máy sản xuất phim AI nhiều tập chuẩn **`v7.8`**. File nén này chứa **100% bộ não hệ thống, quy tắc tự động, cổng kiểm lỗi code (`audit_gate.py`), công cụ hậu kiểm video (`make_review_sheet.py`), Nhà Phê Bình Điện Ảnh độc lập (`cinema-critic-studio/`) và Bộ Giáo Trình & Template Trung Lập (`ai_film_production_v7_8_kit/`)** — hoàn toàn sạch bóng video/ảnh nặng của dự án cũ.

---

## 1. Cấu Trúc Toàn Bộ Gói Hệ Thống

| Đường dẫn trong gói | Vai trò | Mức độ trung lập |
|---|---|---|
| **`AGENTS.md`** | Quy tắc tự động kích hoạt cho mọi phiên làm việc trong thư mục dự án mới: cưỡng chế **4 Thói quen cố định `v7.8`** (*Đồng bộ ngược Visual Truth + `refs_single/` · Cổng bù cảnh cầu nối trước Storyboard · Khóa bộ ba Bước 3 · Xuất kép Track A Storyboard `2×2` + Track B Non-Storyboard Seedance 2.0 7 khối*) và kỷ luật `Smart Zone ~40% Context`. | **100% Trung lập** (dùng ngay không cần sửa). |
| **`cinema-critic-studio/`** | Bộ Não Phê Bình Điện Ảnh & Cố Vấn Kịch Bản độc lập (`CRITIC_SYSTEM_PROMPT.md` + 9 chuyên đề `01..09` từ cấu trúc kịch bản, tâm lý, xây dựng thế giới, *Mise-en-Scène* định lượng, nhánh phim ngắn/hoạt hình đến kiến trúc Ref `3×3` & hậu kiểm Hình+Âm 4 tầng). | **100% Trung lập** (dùng ngay cho mọi thể loại phim). |
| **`ai_film_production_v7_8_kit/`** | Bộ 6 giáo trình thực hành sản xuất (`01..06`) + **8 file prompt mẫu (`templates/*.txt`)** copy-dán trực tiếp: Character Sheet 6 cột, `Gray Oval Face Mask`, `Convert 2 Depth Map`, `Depth-Only Storyboard 3×3`, `Seedance Audition Agent`, Prompt 5 phần song ngữ, **Non-Storyboard Seedance 2.0 7 khối**, và **Veo Omni Flash 2.1 Adapter**. | **100% Trung lập** (dùng ngay). |
| **`.agents/skills/apex-drive-anomaly-studio/`** | Bộ máy sản xuất tự động 3 chân đế (`SKILL.md` + `ada_canon.json` + 12 file `references/` + 8 mẫu `templates_v7/` + 4 script Python `audit_gate.py`, `ada_autopilot.py`, `ada_common.py`, `make_review_sheet.py`). | **Khuôn mẫu kỹ thuật mẫu mực** — chỉ cần giao Agent chạy lệnh đổi cấu hình ở Mục 3 bên dưới là biến thành skill riêng của series mới trong 5 phút! |
| **`knowledge_sources/`** | 3 tài liệu gốc đúc kết kinh nghiệm thực chiến (*Remake Film*, *Storyboard Lessons*, *Phân tích Krea 2 + Miro + Seedance 2.0*). | Tài liệu tra cứu nền. |
| **`requirements.txt`** | Khai báo `pillow` và `imageio-ffmpeg` để chạy script cắt bảng khung `0.5s`, trích khung cuối thật (`--last-frame`) và cứu clip hỏng giữa chừng (`--rescue-at`). | Hạ tầng Python nhẹ. |

---

## 2. Ba Bước Cài Đặt Vào Thư Mục Dự Án Mới (2 Phút)

1. **Tạo thư mục gốc chuẩn sạch (`Path Hygiene`):**
   - Đặt tên thư mục dự án mới bằng **chữ ASCII không dấu, không khoảng trắng, nối bằng gạch dưới `_`** (ví dụ: `E:\Phim_Moi` hoặc `D:\cyber_noir_series`).
2. **Giải nén trực tiếp** toàn bộ nội dung file `AI_FILM_STUDIO_SYSTEM_v7_8_MASTER.zip` vào thư mục gốc vừa tạo.
3. **Cài thư viện hỗ trợ xử lý ảnh/video (nếu sang máy tính mới):**
   ```powershell
   pip install -r requirements.txt
   ```

---

## 3. Lệnh Giao Cho AI Agent Để Chuyển Đổi Skill Sang Series Mới (Copy-Paste 1 Lần)

Khi bạn đã có ý tưởng cho bộ phim/series mới, mở Antigravity tại thư mục dự án mới và dán câu lệnh mẫu dưới đây (điền thông tin dự án mới vào ngoặc vuông):

```text
Hãy đọc NEW_PROJECT_BOOTSTRAP_GUIDE.md, AGENTS.md, cinema-critic-studio/README.md và ai_film_production_v7_8_kit/README.md.
Tôi đang khởi tạo một dự án series/phim mới với thông tin gốc như sau:
- Tên dự án & Mã viết tắt: [Tên phim mới, ví dụ: CHRONO GUARD / mã CG]
- Thể loại & Phong cách hình ảnh: [Ví dụ: Live-action Cyberpunk Thriller / 3D Stylized / Cổ trang Á Đông...]
- Thị trường & Ngôn ngữ thoại: [Ví dụ: Quốc tế nói tiếng Anh / Việt Nam...]
- Thời lượng & Số phân cảnh mục tiêu mỗi tập: [Ví dụ: 70-90 cảnh ~ 12-15 phút, clip 10s/15s]
- Nhân vật chính & Phương tiện/Bối cảnh cố định xuyên tập: [Mô tả ngắn nhân vật chính]

Nhiệm vụ của bạn (Phiên Khởi Tạo Hệ Thống):
1. Nhân bản/đổi tên `.agents/skills/apex-drive-anomaly-studio/` thành skill riêng `.agents/skills/[ten-du-an-moi]-studio/` (xóa hoặc lưu trữ phần lore cũ của Apex Drive: Desmond, Lucy, Mustang).
2. Giữ nguyên 100% toàn bộ kiến trúc kỷ luật sản xuất v7.8 đã kiểm chứng (Kiềng 3 chân `canon.json` + `project_lock.md` + `audit_gate.py`, 4 thói quen cố định trong `AGENTS.md`, Nguồn sự thật 7 tầng, Sổ liên tục `continuity_ledger`, Credit-Guard 10s/15s, Phản biện chéo 4 khâu, Kiến trúc Ref `Single / 2x2 / 3x3 TRUE RECIPROCAL` + `refs_single/`, Cổng bù cảnh cầu nối trước Storyboard, Xuất kép Track A Storyboard `2x2` + Track B Non-Storyboard Seedance 2.0 `--mode non_storyboard`, và Hậu kiểm Hình+Âm 4 tầng `make_review_sheet.py`).
3. Cập nhật `canon.json`, `references/project_lock.md`, `references/ref_image_prompts.md` và `SKILL.md` theo đúng thế giới, nhân vật, nhiệt độ màu và quy chuẩn của dự án mới, sau đó chạy kiểm thử `audit_gate.py` để xác nhận hệ thống đạt 0 lỗi trước khi bắt đầu Tập 01 (`EP_01`).
```

---

## 4. Các Lệnh Kiểm Định Cốt Lõi Thường Dùng Trong Sản Xuất

```powershell
# 1. Kiểm định Danh mục Tag Registry
python .agents/skills/<ten-skill>/scripts/audit_gate.py --mode registry --file EP_01/tag_registry_01.md

# 2. Kiểm định Kế hoạch dựng (Edit Plan) & Sổ liên tục (Continuity Ledger)
python .agents/skills/<ten-skill>/scripts/audit_gate.py --mode edit_plan --file EP_01/edit_plan.json --kb EP_01/kb_01.md
python .agents/skills/<ten-skill>/scripts/audit_gate.py --mode ledger --file EP_01/continuity_ledger_01.md --kb EP_01/kb_01.md

# 3. Kiểm định Track A — Storyboard Sheet 2x2 (16:9)
python .agents/skills/<ten-skill>/scripts/audit_gate.py --mode image --file EP_01/storyboard_sheet_01.md --registry EP_01/tag_registry_01.md

# 4. Kiểm định Track B — Non-Storyboard Seedance 2.0 (7 khối Direct-from-Refs)
python .agents/skills/<ten-skill>/scripts/audit_gate.py --mode non_storyboard --file EP_01/video_prompts_seedance_no_storyboard_01.md --registry EP_01/tag_registry_01.md

# 5. Xuất bảng duyệt video mỗi 0,5s / Trích khung cuối thật / Cứu clip hỏng giữa chừng (giây 4.5)
python .agents/skills/<ten-skill>/scripts/make_review_sheet.py EP_01/video/001.mp4
python .agents/skills/<ten-skill>/scripts/make_review_sheet.py EP_01/video/001.mp4 --last-frame --no-sheet --out EP_01/refs_continuity --id 001
python .agents/skills/<ten-skill>/scripts/make_review_sheet.py EP_01/video/012.mp4 --rescue-at 4.5 --no-sheet --out EP_01/refs_rescue --id 012
```
