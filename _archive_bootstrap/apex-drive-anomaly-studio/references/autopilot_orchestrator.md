---
name: ada-autopilot-orchestrator
description: End-to-end Human-in-the-Loop multi-episode Autopilot Orchestrator (v6.3-autopilot) for Apex Drive: Anomaly Chronicles (ADA) on Antigravity. Takes a raw anomaly idea and runs the 180-200 scene pipeline across 3 Human Approval Checkpoints, inherits rendered references from earlier episodes (inherit-refs, [REUSED] vs [NEW]), enforces the 1:1 @code_name lock, 3-tier vehicle staging, and v6.3 compact Direct Video JSON schema, spawns fresh-context Subagents per batch, and self-heals to 0 gate errors via scripts/ada_autopilot.py and scripts/audit_gate.py.
---
# AUTOPILOT ORCHESTRATOR (`AUTOPILOT_MODE` V6.3) — APEX DRIVE: ANOMALY CHRONICLES

Tài liệu này định nghĩa quy trình **Tự động hóa Toàn trình có Trạm dừng Kiểm duyệt (`Human-in-the-Loop State-Machine Autopilot`)** trên **Antigravity**, vận hành **đa tập**. Người dùng chỉ nạp ý tưởng thô và duyệt tại **2 Trạm dừng giữa kỳ**; việc viết 180–200 cảnh, kế thừa ảnh Reference từ tập trước, cắt lát kịch bản, gọi Subagents, tự sửa lỗi `@code_name` và chấm Gate 1/2/3 do hệ thống tự thực thi.

---

## 0. NGUYÊN TẮC BẤT BIẾN (`INVARIANTS`)

1. **Tách biệt phiên bảo trì và phiên sản xuất:** Phiên chạy sản xuất tập (`EP_XX`) **TUYỆT ĐỐI KHÔNG** sửa bất kỳ file nào trong thư mục skill (`references/`, `scripts/`, `ada_canon.json`). Khi gặp lỗi gate hoặc lỗi logic trong script: **DỪNG LẠI**, báo cáo mã lỗi, dòng code gặp sự cố và đề xuất giải pháp để phiên bảo trì chuyên trách xử lý. Nghiêm cấm sửa kịch bản kiểm tra để "lách cổng".
2. **Cấm script tạm khổng lồ:** Không viết script Python tạm nhồi toàn bộ kịch bản/prompt rồi sửa file liên tục trong một lượt. Ghi file lớn trực tiếp theo từng batch (`Append`) và kiểm định cuốn chiếu.
3. **Khóa 1:1 `@code_name`:** Mọi `@tag` = `"@" + Code` (viết thường, có tiền tố `char_ / env_ / veh_ / props_epXX_grid / unit_ / creature_ / group_`; tham chiếu cảnh/frame v7.0 `@NNN` / `@NNNa` — `using_NNN` chỉ còn trong file v6.x của EP_02–EP_05). Không hỏi người dùng đặt tên tag riêng; `heal` chuyển mọi alias cũ về mã chuẩn.
4. **Cấm Vehicle-as-ENV:** Xe/khoang kín có cảnh nội thất là `veh_XX_<name>` và luôn đi theo cặp `env_xx sub_N + veh_xx sub_M`; đạo cụ rời trong xe thuộc `@props_epXX_grid`; xe ở xa là props/chi tiết env. Không bao giờ dùng mã `env_` cho phương tiện.
5. **Kế thừa tham chiếu `inherit-refs`:** Từ `EP_02`, tài sản đã có ảnh ở tập trước được **kế thừa ảnh** (`[REUSED: EP_YY]`), `ref_prompts_XX.md` **chỉ chứa tài sản `[NEW]`**. Không kế thừa trạng thái riêng của EP_01 (`excluded_inheritance_from_ep01`).
6. **EP_01 đóng băng:** Không chạy `init/heal/inherit-refs` trên `EP_01` (script tự từ chối); EP_01 chỉ là nguồn ảnh.
7. **Lessons from EP_01 (v6.2):** chỉ cắt thẳng, không từ thiết bị quay, ≤3 shot / 15s (cảnh nhiều thực thể → Mode 4C Storyboard-to-Video), không thoại đếm ngược, sửa đúng phạm vi được yêu cầu, chỉ dẫn link file đã tồn tại, chạy gate trước khi giao (`project_lock.md` §0, §4.14–4.15).

---

## 1. KIẾN TRÚC 3 PHASE & 2 TRẠM DỪNG KIỂM DUYỆT (`STATE-MACHINE PIPELINE`)

Mọi tập `EP_XX` được quản lý bằng `EP_XX/pipeline_state.json` thông qua `scripts/ada_autopilot.py`:

### ⚙️ PHASE 1: Ý TƯỞNG, PROMPT THAM CHIẾU MỚI & KẾ THỪA REFERENCE (`Raw Idea → idea_XX.md + ref_prompts_XX.md [NEW] + refs/ [REUSED] + tag_registry_XX.md`)
* **Kích hoạt:** Khi người dùng đưa ý tưởng thô của tập mới (hoặc yêu cầu khởi tạo `EP_XX`).
* **Chuỗi hành động tự động của Orchestrator:**
  1. Khởi tạo (hoặc nâng cấp state cũ lên v6.1):
     ```bash
     python3 scripts/ada_autopilot.py init --ep-dir <path_to_EP_XX> --ep-id <XX> --scenes <180|200> --cast-mode <DUO_MODE|SOLO_LUCY|SOLO_DESMOND> --concept "<ý tưởng thô>"
     ```
  2. Đọc `references/producer_agent.md` và `references/idea_agent.md`: lập **Dispatch Brief** và viết trọn `idea_XX.md` (đủ 10 mục, `Cold Open 001–008`, 6 Quy luật Dị thường, 3 vòng Hiệu ứng cánh bướm, 4 Master 6s, 3-Beat, Hồi IV đúng 10 cảnh cuối, cột bối cảnh staging kép cho cảnh trong xe, bảng bàn giao tài sản đánh dấu `[REUSED]` / `[NEW]`, checklist `G1-01..`).
  3. Đọc `references/ref_image_prompts.md`: viết `ref_prompts_XX.md` — **EP_01: đủ bộ; EP_02+: chỉ tài sản `[NEW]`** (Line 1 = code, Line 2 = đoạn văn Policy-Safe khóa Key Light & Kelvin).
  4. **Kế thừa Reference (EP_02+)** — chạy **trước** heal và gate:
     ```bash
     python3 scripts/ada_autopilot.py inherit-refs --ep-dir <path_to_EP_XX> --prune-unused
     ```
     Lệnh copy ảnh tài sản tái sử dụng từ các tập trước vào `EP_XX/refs/`, loại trừ danh sách cấm của EP_01 và mã `env_` vi phạm, rồi viết lại `tag_registry_XX.md` (5 cột, `[REUSED: EP_YY]` / `[NEW: EP_XX]`, giữ nguyên `(TODO)` + `[CONFIRM]` cho tên thường chưa xác nhận).
  5. Tự chữa lành & kiểm toán Phase 1 (`heal` **luôn** kèm `--registry`):
     ```bash
     python3 scripts/ada_autopilot.py heal --file <EP_XX/idea_XX.md> --registry <EP_XX/tag_registry_XX.md> --in-place
     python3 scripts/ada_autopilot.py heal --file <EP_XX/ref_prompts_XX.md> --registry <EP_XX/tag_registry_XX.md> --in-place
     python3 scripts/ada_autopilot.py gate-check --ep-dir <path_to_EP_XX> --phase 1
     ```
     `gate-check --phase 1` kiểm `tag_registry` (`REGISTRY TAG FORMAT`, `REGISTRY PLAIN NAME`), `idea` và `ref_prompts` (`TAG FORMAT`, `VEHICLE AS ENV`, `ENV FORMAT`, `CHAR VARIANT`, `ENV STATE`, `REF REUSED`, Luật A/B, Policy-Safe). Lỗi `REGISTRY PLAIN NAME` chỉ được gỡ khi người dùng xác nhận tên thường tại Trạm 1.
* **🛑 TRẠM DỪNG 1 (`CHECKPOINT 1 — USER APPROVAL & STEP 2.5 REF CREATION`):**
  - Agent **DỪNG LẠI** và trình bày:
    1. Link `idea_XX.md` để duyệt cốt truyện.
    2. **Danh sách tài sản `[REUSED: EP_YY]` đã kế thừa** (ảnh đã nằm trong `EP_XX/refs/`) — không cần tạo lại.
    3. Link `ref_prompts_XX.md` **chỉ chứa tài sản `[NEW]`** để người dùng đem lên Flow tạo ảnh (đặt tên ảnh đúng `Tool tag` = `@` + Code).
    4. Link `tag_registry_XX.md` + danh sách dòng `(TODO) [CONFIRM]` cần người dùng đặt tên tiếng Anh tự nhiên.
    5. Kết quả `gate-check --phase 1` (lỗi còn lại chỉ được phép là `REGISTRY PLAIN NAME` đang chờ xác nhận).
  - Chờ người dùng phản hồi ***"Duyệt, chạy tiếp"*** (hoặc yêu cầu chỉnh sửa), cập nhật tên thường vào registry, chạy lại `gate-check --phase 1` tới `0 errors`.

---

### ⚙️ PHASE 2: ĐỌC ẢNH REF & VIẾT KỊCH BẢN CHI TIẾT 5 BATCH (`Visual Truth + kb_XX.md`)
* **Kích hoạt:** Khi người dùng duyệt Trạm 1 và báo đã có ảnh Ref `[NEW]` trong `EP_XX/refs/`.
* **Chuỗi hành động:**
  1. **Bước 3.0 Visual Truth Audit:** đọc các ảnh trong `EP_XX/refs/` (gồm ảnh `[REUSED]` đã kế thừa và ảnh `[NEW]`) để lập bảng **Visual Truth Lock** (`00_visual_truth_XX.md`).
  2. **5 Batch viết `kb_XX.md`** (`001–040`, `041–080`, `081–120`, `121–160`, `161–180/200`): Orchestrator viết (hoặc gọi `invoke_subagent` kiểu `self`) từng batch từ `idea_XX.md` + `00_visual_truth_XX.md` + `references/script_agent.md` và nối (`Append: true`) vào `EP_XX/kb_XX.md`.
     - Mỗi cảnh ghi rõ `* **Bối cảnh & Raccord Môi trường:** @env_xx (sub_N) | **Raccord Ref:** @NNN` (file v6.x: `@using_NNN`); cảnh trong/nhìn vào xe ghi `@env_xx (sub_N) + @veh_xx (sub_M)`.
  3. **Tự sửa lỗi & Gate 2:**
     ```bash
     python3 scripts/ada_autopilot.py heal --file <EP_XX/kb_XX.md> --registry <EP_XX/tag_registry_XX.md> --in-place
     python3 scripts/ada_autopilot.py gate-check --ep-dir <path_to_EP_XX> --phase 2
     ```
* **🛑 TRẠM DỪNG 2 (`CHECKPOINT 2 — KB APPROVAL`):** khi `kb_XX.md` đủ 180/200 cảnh và đạt `0 errors`, dừng lại chờ ***"Duyệt KB, xuất toàn bộ Prompt"***.

---

### ⚙️ PHASE 3: XUẤT PROMPT ẢNH+VIDEO (`4A`) VÀ DIRECT VIDEO (`4B`) BẰNG SUBAGENTS ĐỘC LẬP
* **Kích hoạt:** Khi người dùng duyệt `kb_XX.md` tại Trạm 2.
* **Nguyên tắc chống mất ngữ cảnh (`Fresh-Context Subagent Isolation`):**
  1. **Cắt lát `kb_XX.md` trước mỗi batch:**
     ```bash
     python3 scripts/ada_autopilot.py slice-kb --ep-dir <path_to_EP_XX> --start <START> --end <END> --out <EP_XX/batches/kb_slice_START_END.md>
     ```
     File slice chứa nguyên văn `kb_XX.md` của cụm cảnh, **Bảng Khóa Địa Điểm** (`env_xx sub_N` + `veh_xx sub_M` + thực thể khai báo) và dòng `KB re-read: kb_XX.md lines AAAA–BBBB`.
  2. **Subagent bộ nhớ sạch cho từng batch** (`invoke_subagent`):
     - **Nhánh 3A — `image_XX.md`, `video_XX.md`, `thoai_XX.md`:** batch 20–30 cảnh; đọc slice + `tag_registry_XX.md` + `references/prompt_agent.md` + `references/output_formats.md`; Image Prompt **một dòng đơn / cảnh** `< 2.400 ký tự`. Xuất `EP_XX/batches/image_START_END.md`, `video_START_END.md`.
     - **Nhánh 3B — `direct_video_XX.md`:** batch 10–15 cảnh; đọc slice + `tag_registry_XX.md` + `ref_prompts_XX.md` + `references/direct_video_agent.md`; được phép gộp cảnh cắt nhanh (`scene_054-056_video`). Giữ đúng 100% `env_xx + sub_N` (+ `veh_xx + sub_M`) của `kb`.
  3. **Vòng lặp Tự Chữa Lành** trên từng batch và file tổng:
     ```bash
     python3 scripts/ada_autopilot.py heal --file <output_file> --registry <EP_XX/tag_registry_XX.md> --in-place
     python3 scripts/audit_gate.py --mode <image|video|direct_video> --file <output_file> --kb <EP_XX/kb_XX.md> --registry <EP_XX/tag_registry_XX.md>
     ```
     - Nếu gate báo lỗi (`TAG FORMAT`, `DUPLICATE @TAG`, `@-SPACING VIOLATION`, `VEHICLE AS ENV`, `VEH MISSING`, `KB LOCATION MISSING/MISMATCH`, `COVERAGE GAP`, `CHAR VARIANT`, `VOICE REPLAY`, `EXCEEDS COMPACT CAP`, và craft checks v6.2: `FAKE TRANSITION`, `CAMERA GEAR`, `CUT DENSITY`, `COUNTDOWN`, `LIP SYNC`, `DURATION SUM`, `JSON PARSE`, `REF SYNC`...), Agent sửa **nội dung output** của cảnh bị lỗi rồi chạy lại cho tới `✅ GATE AUDIT PASSED: 0 errors found`. Nếu nghi lỗi nằm ở gate/script → áp dụng Nguyên tắc 0.1 (dừng & báo cáo).
* **🏁 BÀN GIAO CUỐI (`CHECKPOINT 3 — FINAL DELIVERY`):** bảng tổng kết trạng thái các file đầu ra kèm kết quả `✅ 0 errors` từ `ada_autopilot.py gate-check --ep-dir <path_to_EP_XX> --phase all`.

## v7.0 — AUTOPILOT VỚI MODE 4C (xem `storyboard_video_agent.md`, `project_lock.md` §4.17–4.22, `output_formats.md` §11)
1. Checkpoint 1 và 2 giữ nguyên (idea → ref prompts → registry có cột `Grid` → kb).
2. Sau Checkpoint 2: lập `edit_plan.json` → `gate-check --phase 2` (kiểm kb + edit plan).
3. **Pha I (v7.2):** ghi trọn bộ `storyboard_sheet_XX.md` — **một tấm storyboard 3–6 khung cho mỗi clip** (`001sb |`) — theo đợt append → `gate-check --phase 3c`. Clip nối thẳng clip trước: lấy `NNNend.png` bằng `make_review_sheet.py --last-frame` trước khi viết tấm.
4. **Checkpoint 3:** dừng chờ người dùng render và duyệt từng tấm storyboard (`001sb.png`…). Sau khi render video: chạy `make_review_sheet.py` cho từng clip trước khi người dùng duyệt.
5. **Pha II:** ghi trọn bộ `storyboard_video_XX.md` (`001 |`) bám ảnh thật → `gate-check --phase 3c`.
6. `pipeline_state.json → render_review.status` luôn là `render review pending`; chỉ người dùng đổi sau khi xem từng clip.

## v7.1 — HỒ SƠ TẬP & VÒNG LẶP SỬA LỖI (xem `project_lock.md` §4.23–4.27, `output_formats.md` §12)
1. `init` tạo `decisions_XX.md`, `lessons_XX.md`, `qc_notes_XX.md`, `continuity_ledger_XX.md` nếu chưa có.
2. Checkpoint 1 thêm ảnh tỷ lệ `group_scale_epXX` khi cần; Checkpoint 2 gồm `kb_XX.md` **và** `continuity_ledger_XX.md` (`gate-check --phase 2` kiểm cả hai cùng `edit_plan.json`).
3. Mỗi brief giao batch ghi rõ nhiệm vụ, ngữ cảnh, mục tiêu cuối; sau mỗi batch chạy một lượt giám sát tuân thủ riêng.
4. Tài liệu lệch nhau → dừng, áp thứ tự nguồn sự thật (`project_lock.md` Mục 0), hỏi người dùng, ghi `decisions_XX.md`, sửa từ trên xuống.
5. Phiên tiếp quản / QC → lập `overview_XX.html` trước khi sửa chi tiết.

## v7.4 — BƯỚC PHẢN BIỆN CHÉO BẮT BUỘC GIỮA CÁC PHASE (`Adversarial Handoff Critique` — `project_lock.md` §4.32–4.33)
Trước khi ghi đầu ra của Phase tiếp theo, Orchestrator **BẮT BUỘC** kích hoạt một lượt **Phản Biện Ngược Khâu Trước** (bằng subagent độc lập hoặc vai Critic tách biệt, không để người vừa viết tự chấm):
1. **Giữa Phase 1 → Phase 2 (`KB-Critiques-Idea`):** Trước khi viết `kb_XX.md`, rà `idea_XX.md` tìm cảnh vi mô (<2 biến cố), chuỗi cảnh mỏng liền kề và độ lệch mật độ Q4 vs Q1. Nếu có ứng viên gộp → đề xuất người dùng chốt tại Trạm 1/đầu Phase 2 trước khi tốn công viết KB.
2. **Giữa Phase 2 → Phase 3C Pha I (`Storyboard-Critiques-KB`):** Khi lập `edit_plan.json`, áp **Bài kiểm tra Xứng đáng 15s** cho từng cảnh: mặc định `10s` cho 1–2 biến cố, chỉ cấp `15s` khi ≥ 3 biến cố độc lập, gộp các cảnh vi mô. Chạy `audit_gate.py --mode edit_plan --kb kb_XX.md` để kiểm `DURATION MONOCULTURE` & `CREDIT WASTE MERGE` trước khi sinh bất kỳ prompt tấm storyboard nào.
3. **Giữa Pha I → Pha II (`Video-Critiques-Storyboard`):** Trước khi viết `storyboard_video_XX.md`, rà lại các tấm storyboard + prompt Pha I để phát hiện panel lặp, panel tĩnh hoặc `META LEAK`. Phát hiện cảnh rỗng → **VETO trả về Pha I / Edit Plan**, tuyệt đối cấm dùng `FAKE SPLIT BEAT` hay script băm dấu phẩy để lách gate.
4. **Chống đuối ngữ cảnh ở các Batch cuối (`Anti-Fatigue Batch Isolation`):** Luôn giao Batch 4–5 cho **subagent bộ nhớ sạch** kèm mục tiêu mật độ hành động bằng hoặc cao hơn Batch 1–2; sau khi nối đủ file toàn tập, kiểm chỉ số `LATE-ACT FATIGUE` (Q4/Q1 ≥ 0.70) trước khi trình Checkpoint.

## v7.5 — `SMART ZONE (~40% CONTEXT)`, COMPACTION, PATH HYGIENE & MID-CLIP RESCUE (`project_lock.md` §4.34–4.36)
1. **Bảo vệ Vùng Thông Minh (`Smart Zone ~40%`) & Tách Phiên 3 Pha:** Không nhồi toàn bộ chu trình 180–200 cảnh vào một hội thoại duy nhất dễ rơi vào `Dumb Zone`. Tách rạch ròi 3 pha (**`Research/Audit → Planning → Batch Implementation`**), đẩy việc đọc/soi tài liệu dài cho **Sub-Agent** trả báo cáo nén gọn (`Frequent Intentional Compaction`), và ưu tiên dọn lỗi ngữ cảnh theo thứ tự: **`Thông tin sai > Thiếu thông tin > Nhiễu`**.
2. **Bước 2.75 (tùy chọn cho nhân vật chủ chốt `[NEW]`):** Trước khi chạy hàng loạt Pha II video, có thể chèn 1 clip **Character Screen-Test / Audition (`8–10s`)** khóa chất giọng (`3-Force Voice Trigger`) và vi diễn xuất mắt/hàm.
3. **Vệ Sinh Đường Dẫn (`Path Hygiene`):** Mọi thư mục tập/tài sản tạo mới dùng **chữ thường ASCII + `_`**, không dấu tiếng Việt, không khoảng trắng (`ada_autopilot.py init` sẽ tự nhắc nếu đường dẫn chứa ký tự dễ gây lỗi).
4. **Nhánh Cứu Clip Thứ 3 sau Render:** Nếu bảng khung `0,5s` phát hiện clip đẹp nửa đầu và chỉ lỗi từ giây 4–5, chạy `make_review_sheet.py <clip.mp4> --rescue-at <sec> --no-sheet` để trích `<ID>r_tXXX.png`, tăng nét ảnh tĩnh và chạy nối tiếp nửa sau thay vì bỏ toàn bộ clip.

