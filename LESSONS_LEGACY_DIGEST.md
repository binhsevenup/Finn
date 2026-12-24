# LESSONS LEGACY DIGEST (`EP_26 – EP_40` → Áp Dụng Cho `EP_41 – EP_45`)

> **Nguồn đọc (chỉ đọc):** `DONE/EP_26..EP_40` (`lessons_26.md`, `lessons_39.md`, `qc_notes_27..38.md`, `qc_notes_39..40.md`, `auto_qc_39..40.md`). Các tập `EP_26..EP_40` đã đóng (`closed_legacy_episodes`, xác nhận 2026-12-23) và chỉ dùng để rút luật phòng lỗi cho `EP_41+`.

---

## 1. Bảng Ánh Xạ Failure Modes Lặp Lại → Cổng Kiểm Soát (`EP_41–EP_45`)

| # | Failure Mode lặp lại (nguồn thực tế) | Hậu quả đã gặp | Cổng / Luật áp dụng cho `EP_41–EP_45` | Cơ chế kiểm |
| :---: | :--- | :--- | :--- | :---: |
| 1 | **Nhân bản nhân vật / đảo bất đối xứng** (`EP_31–34`: nơ hồng Ruby đảo bên phải ở `EP_32 023/024`, `EP_33 IMG-05`; clone nhân vật khi `> 2` người hoặc multi-cut) | Phải re-roll nhiều cảnh; hỏng tính nhất quán nhân vật | Khóa `<= 2` nhân vật đọc được/cảnh; dùng trực tiếp ảnh từ `EP_XX/refs/` kèm khóa `single uninterrupted full-frame 16:9, zero grid borders`; ghi rõ *"pink bow on anatomical left temple (viewer-right)"* | **Máy (`audit_gate.py` `READABLE LIMIT`, `CLONE RISK` + `Auto-QC` YOLO/CLIP)** + Checklist CP1 |
| 2 | **Thoại hụt đuôi / bịa câu cuối clip** (`EP_32 027-028` quá 2.5 w/s; `EP_33 035-036` bịa câu cuối; `EP_39 M08/M10` & `EP_40 M10/M14b` Muse tự bịa *"Thanks for watching..."* ở `t=21.98s`) | Mất từ cuối câu hoặc dính câu outro lạc mạch giữa tập | Giữ thoại `<= 2.5 từ/s`, lề đuôi `>= 1.2–1.5s`, chốt bằng `STOP.` + tư thế tĩnh; luôn chạy `Auto-QC` với `expected_dialogue` từ `thoai_XX.md` + `render_manifest.json` | **Máy (`audit_gate.py` `DIALOGUE RATE` / `TAIL MARGIN` + `Auto-QC` Whisper WER / `AUDIO_CUTOFF` / `AUDIO_EXTRA_SPEECH`)** |
| 3 | **Macro clip quá dài / nhiều beat dồn nén** (`EP_39 M13/M14` thực dài `22.9s` vs `26s`; `EP_39 M09/M10` lệch thoại chỉ còn 20–31% coverage) | Model bỏ sót thoại hoặc cắt cụt hành động ở cuối macro clip | Giới hạn mật độ thoại trong macro clip `20–26s`; tách nhỏ (như `M01a`/`M01b`, `M14a`/`M14b` ở `EP_40`) khi có biến đổi trạng thái lớn hoặc thoại dày | **Checklist Bước 3 (`edit_plan.json` / macro plan)** + **Máy (`Auto-QC` coverage & duration)** |
| 4 | **Background reset & trôi đạo cụ chính** (`EP_33 IMG-01/09` mất ếch bông; `EP_36 V4-01/04/08` bướm sót kệ, mũ rơi, rò giỏ picnic; `EP_40` sofa trống mất Bố Ben) | Đạo cụ biến mất hoặc bối cảnh tự dọn sạch giữa cảnh lộn xộn | Tạo **Environment-State Anchor & Hero Ref** ngay từ Phase 1 (`EP_41..45` đã làm); trong `image_XX.md` dòng `Props:` chỉ liệt kê đạo cụ thực có trong khung; ghi khóa âm (`ZERO ...`) | **Checklist CP1 + `continuity_ledger_XX.md` (`--mode ledger`)** + **Máy (`phase1_readiness` kiểm đủ `refs/`)** |
| 5 | **Vật lý & an toàn trẻ nhỏ + từ khóa bị Flow chặn** (`EP_26–28` từ cấm `barefoot`, `3yo`, `sleeveless`; `EP_33 IMG-02/06/08` Fin ngồi trên hàng rào / lơ lửng) | Ảnh bị filter chặn hoặc vi phạm an toàn trẻ nhỏ | Cấm cứng `flow_child_filter_avoid_words` ở mọi prompt; luôn khóa *"both feet flat on ground/step stool"*, chỉ dùng vật liệu vô hại | **Máy (`audit_gate.py` `FLOW CHILD FILTER` & Policy-Safe)** + Checklist Bước 3–4 |
| 6 | **Chữ rác / nhãn hiệu giả trên hình** (`EP_39 M02` OCR dính `Bakery/Toy Shop` méo; rủi ro cao ở siêu thị `EP_43`) | Chữ vô nghĩa làm giảm chất lượng hoạt hình | Tránh cận cảnh bao bì/bảng hiệu có chữ; ghi `unbranded, zero text overlays`; bật OCR trong `Auto-QC` | **Máy (`Auto-QC` EasyOCR `TEXT_ON_SCREEN`)** + Checklist Bước 3–4 (`EP_43`) |
| 7 | **Trạng thái lệch đĩa & bằng chứng QC thiếu/giả** (`EP_39/40` `sync-state` không nhận macro clip, tự bật `approved`; `EP_40 qc_notes` dẫn `auto_qc_fixed4.json` không tồn tại; `Auto-QC` cũ flag giả 15/15 `AUDIO_UNPLANNED_SPEECH`) | Báo cáo tiến độ sai, tưởng sạch 100% dù còn 4 clip lỗi thật | `sync-state` tách `disk_facts` vs `human_checkpoints` (cấm tự approve); `render_manifest.json` + `sha256`; `audit_gate.py --mode qc_notes` chặn thiếu file/lệch hash; `status-all` + `studio_queue.json` | **Máy (`fww_autopilot.py` + `audit_gate.py --mode qc_notes` + `Auto-QC` `sha256` & `expected_dialogue`)** |

---

## 2. Checklist Bắt Buộc Cho Các Điểm Chưa Có Gate Máy (áp dụng cho `EP_41–EP_45`)

- **Checkpoint 1 (Duyệt Ref — người dùng & agent):**
  - Xác nhận đủ ảnh trong `EP_XX/refs/` khớp `tag_registry_XX.md` và contact sheet mới nhất.
  - Khóa quy tắc chân Fin (`@char_fin`) trên toàn bộ 5 tập trước khi lập `00_visual_truth_XX.md`.
- **Bước 3 (Kịch bản KB & Continuity Ledger — trước khi viết prompt):**
  - Đẩy sự cố hài đầu tiên vào cảnh `001–004` (`0.0s` hook), chèn nhịp near-miss cameo giữa Hồi II, kết bằng Button Gag `055–058` (`EP_26` lesson).
  - Khóa kích thước `cm` theo từng giai đoạn cho đạo cụ lớn (`120 cm` bột pizza `EP_41`, `150 cm` tháp kem `EP_45`) và tiến trình chuyển trạng thái vật chất (chảy kem `EP_45`, dính bùn/rơm/lông `EP_44`).
- **Bước 4–5 (Render & QC):**
  - Không đổi tên hàng loạt hay dùng file `(2)` làm clip chuẩn khi chưa đối chiếu `render_manifest.json`.
  - Mọi tuyên bố `USABLE_CLEAN` / `APPROVED` phải khớp 100% `sha256` của `auto_qc_XX.json` và ghi rõ `reviewed_ids`, `qc_approved_by`, `qc_approved_at`.
