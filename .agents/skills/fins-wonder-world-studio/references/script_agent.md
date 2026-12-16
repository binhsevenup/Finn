---
name: fww-script-agent
description: Step 3.0 Reverse Visual Truth Sync & Step 3 Detailed Production Script (kb_XX.md + thoai_XX.md + continuity_ledger_XX.md + edit_plan.json) for FIN'S WONDER WORLD (v7.8-FWW).
---
# SCRIPT, CONTINUITY LEDGER & EDIT PLAN SKILL (`STEP 3 — FIN'S WONDER WORLD v7.8-FWW`)

## 1. Bước 3.0 — `Reverse Visual Truth Sync` (Bắt Buộc Trước Khi Khóa `kb_XX.md`)
- Xuất bảng `refs_contact_sheet` kiểm tra toàn bộ ảnh trong `EP_XX/refs/`.
- **Tuyệt đối khớp trang phục & bất đối xứng theo ảnh Ref thật:** Nếu `char_fin` trong `refs/` mặc romper ếch xanh đi chân trần, `kb_XX.md` bắt buộc tả đúng romper ếch xanh đi chân trần (cấm viết lệch thành đồ ngủ hay tạp dề vàng nếu chưa tạo Ref biến thể riêng!).
- Khóa chiều cao bất biến: `Fin 85 cm` (luôn đứng ghế đẩu `25 cm` khi thao tác trên bàn bếp `90 cm`), `Ruby 115 cm`, `Alex 130 cm`, `Emma 167 cm`, `Ben 180 cm`.
- Tách góc đơn sạch vào `EP_XX/refs_single/` và ghi `EP_XX/00_visual_truth_XX.md`.

## 2. Cổng Duyệt Raccord & Bù Cảnh Cầu Nối (`Pre-Prompt Continuity & Bridge Gate`)
Trước khi chuyển sang Bước 4, rà toàn bộ cú cắt `001 → NNN`:
1. Không nhảy vị trí/đạo cụ đột ngột mà thiếu cảnh nhìn thấy hoặc lấy đồ.
2. Vết bẩn tích lũy liên tục trên bàn/sàn/tay/má Fin qua từng cảnh cho tới đúng cảnh lau rửa ở Hồi IV.
3. Mọi đạo cụ của nhánh giả định `[SCEN_A]` (ví dụ cái tô úp ngược, xẻng xúc lá) **phải biến mất 100%** khi cắt từ `[QUIZ_BOARD]` xác nhận về thực tại Hồi IV!
4. Không có cảnh câm mỏng vô nghĩa đứng chờ; ưu tiên clip đơn `8s` `<= 2` nhân vật để khớp thực tế Omni Flash 1.2 (`~8.04s`) và tránh lỗi nhân bản khi cắt ghép 2 cú máy, hoặc khai báo rõ cụm gộp + mốc cắt đuôi trong `edit_plan.json`. Thoại tiếng Anh giữ `<= 2.5 từ/giây`.

## 2B. Cổng Phê Bình Sức Hút Kịch Bản (`cinema-critic-studio/10_script_craft_and_hook_playbook_v2.md`)
Trước khi chốt `kb_XX.md` sang Bước 4, bắt buộc tự kiểm thực chất (không máy móc) 6 trục nghệ thuật biên kịch:
1. **Hook Tuyến tính 18–45s (Cảnh `001–004/005`):** Không chào hỏi/dẫn nhập bình yên đầu ngày — vào thẳng 3 nhịp *Châm ngòi trực diện → Lực cản/Pha thót tim (có âm thanh đếm ngược) → Cú chốt Khóa đường lùi*.
2. **Cartoon Logic (`Fin 85 cm`):** Fin lanh lợi, láu cá, tự tin bày mưu; tránh thoại ngây ngô/thụ động kiểu *"Okay Daddy / Yes Mommy"*.
3. **Chuỗi leo thang 3 nhịp (`Tưởng đơn giản → Tưởng kiểm soát → Tưởng chắc thắng → Đảo chiều`):** Mỗi lần thử phải đổi chiến thuật, thế chủ động hoặc cái giá (cấm lặp cùng 1 động tác).
4. **2 Mini-Twists có manh mối gieo trước & Đấu trí Hồi III–IV:** Người lớn/anh chị phản đòn bằng mưu mẹo hài hước/trò chơi hóa thực chất thay vì đứng giảng đạo.
5. **Show, Don't Tell & Giọng riêng từng người:** Cấm nhân vật tả lại điều hình ảnh đang chiếu; giữ `GR-01/02` & `VC-01..05` lồng mượt qua biến tấu tình huống (không ép đọc kiểu bài học).
6. **Callback lật nghĩa mới ở kết tập:** Gọi lại đạo cụ/câu nói đầu phim theo tình thế đảo ngược mà không phủ nhận hành động khắc phục của Fin.

## 3. Bộ Bốn Hồ Sơ Xuất Đồng Bộ Ở Bước 3
1. `EP_XX/kb_XX.md` (chia 3 batch sạch: `001–020`, `021–039`, `040–054/060`).
2. `EP_XX/thoai_XX.md` (**BẮT BUỘC định dạng raw tối giản đọc trực tiếp**, chỉ gồm tiêu đề `# EP_XX — THOẠI TIẾNG ANH (001–NNN)` và các dòng `001 | Nhân vật: Lời thoại tiếng Anh` cách nhau 1 dòng trống — **tuyệt đối CẤM** kẻ bảng Markdown, cấm dấu ngoặc kép/backtick bọc thoại, cấm chèn cột số từ/mốc giờ/dịch tiếng Việt).
3. `EP_XX/continuity_ledger_XX.md` (7 cột chuẩn, kiểm `--mode ledger` đạt `0 errors`).
4. `EP_XX/edit_plan.json` (khóa thời lượng `6s / 8s / 10s / 12s / 15s` — ưu tiên `8s` đơn cú máy — và danh sách clip, kiểm `--mode edit_plan` đạt `0 errors`).
