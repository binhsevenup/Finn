# HƯỚNG DẪN VẬN HÀNH HỆ THỐNG ĐA TÁC TỬ (V6.3-AUTOPILOT) — APEX DRIVE: ANOMALY CHRONICLES (180–200 SCENES EDITION)
**Định vị dự án:** Series Phim ngắn Điện ảnh Người thật (*Photorealistic Western Live-Action Sci-Fi Road-Trip Drama*, **180–200 phân cảnh = ~15–16 phút**) xoay quanh cặp đôi **Desmond Cole (`@char_desmond`) & Lucy Vale (`@char_lucy`)** cùng chiếc coupe cơ bắp Mỹ 2006 (`@veh_01_mustang`). Vận hành **đa tập** với kế thừa tham chiếu giữa các tập.

---

## 1. CẤU TRÚC GÓI SKILL (V6.1-AUTOPILOT)

| Tên File | Vai trò trong hệ thống | Cách dùng |
| :--- | :--- | :--- |
| **`SKILL.md`** | Cổng vào skill: chọn chế độ agent, kỷ luật vận hành, lệnh mẫu, gate codes. | Antigravity tự nạp khi mở workspace. |
| **`ada_canon.json`** | **Canon máy đọc được** (chân thứ 2 của kiềng 3 chân): `skill_version`, `frozen_episodes`, khung series, `strict_code_tag_lock`, `default_registry`, `legacy_tag_aliases` (chỉ cho `heal`), `excluded_inheritance_from_ep01`, `banned_env_keywords`, `env_states` / `character_states` theo tập, `prior_episode_voice_replays`, từ điển Policy-Safe. | Chỉ phiên **bảo trì skill** được sửa. |
| **`references/autopilot_orchestrator.md`** & **`scripts/ada_autopilot.py`** | Điều phối Autopilot: `pipeline_state.json`, 3 Phase + 2 Trạm dừng, `init` (nâng cấp state cũ), **`inherit-refs`** (kế thừa ảnh `[REUSED]`/`[NEW]`), `slice-kb`, `heal` (alias → mã chuẩn + Luật A/B), `gate-check`. | Chạy trên Antigravity. |
| **`references/project_lock.md`** | **Single Source of Truth & Evolution Log** (chân thứ 1): định vị series, Cold Open & Hồi IV, Cast Lock, Compact Anchor, Đa Phe Phái & Quái vật, Trục Quang Học 3 Điểm, `RIG-01..08`, Ánh sáng 3 Tầng, Policy-Safe, **khóa tag 1:1**, **staging phương tiện 3 tầng**, **trạng thái theo tập**, **kế thừa đa tập**, bài học L01–L10. | Tải lên NotebookLM / đọc qua skill. |
| **`references/output_formats.md`** | Hợp đồng định dạng đầu ra: dòng outline, checklist `G1-01..`, thẻ `kb`, `ref_prompts`, `tag_registry` 5 cột, Image Prompt một dòng, Video JSON, Direct Video (kể cả gộp cảnh), `VOICE REPLAY`. | Mọi agent đọc khi xuất file. |
| **`references/producer_agent.md`** | Showrunner & Critic: Dispatch Brief, Gate 1/2/3 với mã lỗi v6.1, Multi-Part Code Block Export. | Gem **`ADA - Producer`**. |
| **`references/idea_agent.md`** | Viết `idea_XX.md` 180–200 cảnh, staging kép cho cảnh xe, bảng tài sản `[REUSED]`/`[NEW]`. | Gem **`ADA - 1. Idea Agent`**. |
| **`references/ref_image_prompts.md`** | Bước 2.5: prompt Reference (`char_`, `veh_` 2×2, `unit_`, `creature_`, `env_` 2×2, `props_epXX_grid`); EP_02+ chỉ tài sản `[NEW]`. | Gem **`ADA - 2.5 Ref Image Agent`**. |
| **`references/script_agent.md`** | Bước 3.0 Visual Truth + `kb_XX.md` 5 batch (Trục Quang Học, LHD, staging kép, thoại 2–6 từ). | Gem **`ADA - 2. Script (KB) Agent`**. |
| **`references/prompt_agent.md`** | Mode 4A: Image Prompt một dòng `< 2.400 ký tự` + Video JSON. | Gem **`ADA - 3A. Standard Prompt Agent`**. |
| **`references/direct_video_agent.md`** | Mode 4B: Direct Cinematic Video (10 cảnh/batch, gộp cảnh, Decoupled Cut, trục 180°). | Gem **`ADA - 3B. Direct Cinematic Video Agent`**. |
| **`scripts/audit_gate.py`** + **`scripts/ada_common.py`** | Cổng kiểm định tất định (chân thứ 3): `TAG FORMAT`, `REGISTRY TAG FORMAT`, `REGISTRY PLAIN NAME`, `UNREGISTERED TAG`, `REF REUSED`, Luật A/B, `VEHICLE AS ENV`, `ENV FORMAT`, `VEH MISSING`, `ENV STATE`, `CHAR VARIANT`, `RACCORD`, `KB LOCATION`, `KB TRACE`, `COVERAGE GAP`, `VOICE REPLAY`, `< 2.400 ký tự`, Trục Quang Học, Anti-Daisy-Chain, Policy/Brand IP. EP_01 tự chạy bộ luật cũ `--legacy-v53`. | `python3 scripts/audit_gate.py --mode <...> --file <path> [--kb ...] [--registry ...] [--ep-id XX]` |

> [!IMPORTANT] Phiên sản xuất tập **không bao giờ** sửa các file trong bảng trên. Gặp lỗi gate/script → dừng lại, báo mã lỗi + dòng code + đề xuất, chuyển cho phiên bảo trì skill.

---

## 2. QUY TRÌNH VẬN HÀNH KHÉP KÍN (`IDEA ↔ REF (INHERIT) ↔ KB → PROMPT / DIRECT VIDEO`)

1. **Bước 1 — Khởi tạo & Giao việc:** Producer chốt chế độ (`DUO_MODE` / `SOLO_LUCY` / `SOLO_DESMOND`), số cảnh (`180`/`200`), danh sách tài sản tái sử dụng vs mới; Idea Agent viết `idea_XX.md`, duyệt **Gate 1** (`G1-01..`).
2. **Bước 2.5 — Reference:** EP_01 xuất đủ bộ prompt; **EP_02+ chạy `inherit-refs --prune-unused`** để kế thừa ảnh cũ và chỉ viết prompt cho tài sản `[NEW]`. Người dùng tạo ảnh mới trên Flow, đặt tên đúng `Tool tag` (= `@` + Code), xác nhận Plain name trong `tag_registry_XX.md`.
3. **Bước 3.0 & 3 — Visual Truth & `kb_XX.md`:** 5 batch 40 cảnh với Trục Quang Học 3 Điểm, LHD + Screen-Left/Right, staging kép `env_xx sub_N + veh_xx sub_M`, Decoupled Cut, rồi duyệt **Gate 2**.
4. **Bước 4 — Chọn chế độ xuất Prompt:** 4A (`image` một dòng + `video` JSON, batch 20) hoặc 4B (`direct_video`, batch 10, cho phép gộp cảnh). Cổng chung: khóa tag 1:1, đọc lại `kb` từng batch, giữ đúng địa điểm, Luật A/B.
5. **Bước 5 & 6 — Gate 3, Xuất file đa phần & Bài học:** chạy `gate-check --phase all` tới `0 errors`; bài học mới được phiên **bảo trì** ghi vào Mục 5 của `project_lock.md`.

---

## 3. CÀI ĐẶT & SỬ DỤNG TRÊN ANTIGRAVITY

### 3.1. Cài đặt 1 lần vào Workspace (`/home/hallo7/BINHDT/Phim`)
1. Gói skill nằm tại `/home/hallo7/BINHDT/Phim/.agents/skills/apex-drive-anomaly-studio/` (bản đồng bộ ở `/home/hallo7/BINHDT/Phim/apex-drive-anomaly-studio/`).
2. Trong **Antigravity**, chọn **Open Folder / Set Active Workspace** là `/home/hallo7/BINHDT/Phim`; Antigravity tự nạp skill `apex-drive-anomaly-studio` (v6.1) và cho phép chạy `ada_autopilot.py` + `audit_gate.py`.

### 3.2. Năm Câu Lệnh Mẫu Tiêu Chuẩn
* **Lệnh 1 — Khởi tạo tập mới có kế thừa tham chiếu từ các tập trước:**
  > *"Kích hoạt skill `apex-drive-anomaly-studio` (v6.1) ở chế độ `AUTOPILOT_MODE` cho tập `EP_03` tại `/home/hallo7/BINHDT/Phim/EP_03` (180 cảnh, DUO_MODE). Ý tưởng thô: [mô tả]. Chạy Phase 1: viết `idea_03.md`, `ref_prompts_03.md` chỉ cho tài sản mới, chạy `inherit-refs --prune-unused`, `heal --registry` và `gate-check --phase 1`, rồi dừng ở Trạm 1 và liệt kê tài sản [REUSED] / [NEW] cùng các Plain name cần tôi xác nhận."*
* **Lệnh 2 — Cập nhật Skill khi có quy tắc mới từ thực chiến (chỉ dùng trong phiên bảo trì skill):**
  > *"Phiên này là phiên bảo trì skill `apex-drive-anomaly-studio`, không sản xuất tập. Bổ sung quy tắc sau: [mô tả lỗi thực chiến + ví dụ]. Cập nhật đủ 3 chân: `references/project_lock.md` (kèm bài học L-mới), `ada_canon.json`, và mã lỗi trong `scripts/audit_gate.py` / `ada_autopilot.py`; chạy `py_compile`, test sandbox và hồi quy EP_01 (`--legacy-v53`) trước khi báo cáo."*
* **Lệnh 3 — Khởi chạy Phase 2 sau khi duyệt Trạm 1:**
  > *"Tôi đã duyệt `idea_03.md`, đã tạo ảnh cho các tài sản [NEW] và thả vào `EP_03/refs/`, đã điền Plain name trong `tag_registry_03.md`. Chạy lại `gate-check --phase 1` tới 0 lỗi, rồi chạy Phase 2 (Visual Truth + 5 batch `kb_03.md`) và dừng ở Trạm 2."*
* **Lệnh 4 — Khởi chạy Phase 3 xuất prompt:**
  > *"Duyệt `kb_03.md`! Chạy Phase 3 bằng Subagents theo từng batch (`slice-kb` trước mỗi batch), `heal --registry` và `gate-check` tới 0 lỗi, xuất đủ `image_03.md`, `video_03.md`, `thoai_03.md` và `direct_video_03.md`."*
* **Lệnh 5 — Rà soát và phục hồi tập đang làm dở:**
  > *"Kích hoạt skill `apex-drive-anomaly-studio` (v6.1). Chạy `ada_autopilot.py status` và `gate-check --phase all` cho `/home/hallo7/BINHDT/Phim/EP_02`, nếu state còn bản cũ thì chạy `init` để nâng cấp, chạy `inherit-refs --prune-unused` nếu chưa có, báo cáo danh sách lỗi theo mã gate và đề xuất phase cần làm tiếp. Nếu nghi lỗi nằm ở script/gate thì dừng và báo cáo, không sửa skill."*

---

## 4. ĐIỂM MỚI V6.1 SO VỚI V5.3 (BASE TRƯỚC NÂNG CẤP)

| Hạng mục | v5.3 | v6.1-autopilot |
| :--- | :--- | :--- |
| Tag | Người dùng tự đặt tên tag trên công cụ (`@Desmond`, `@Aegis_Mech`, `@props`) | Khóa 1:1 `Tool tag == "@" + Code`, viết thường, có tiền tố; alias cũ chỉ cho `heal` (`TAG FORMAT`, `REGISTRY TAG FORMAT`) |
| Registry | 3 cột | 5 cột: Code, Tool tag, Plain name, Source `[REUSED]`/`[NEW]`, `(TODO) [CONFIRM]` chặn Gate 1 |
| Phương tiện | Xe là `env_01_mustang`; khoang mech là `env_` | Staging 3 tầng, `veh_XX_*` 2×2, cặp `env_xx sub_N + veh_xx sub_M` (`VEHICLE AS ENV`, `ENV FORMAT`, `VEH MISSING`) |
| Đa tập | Viết lại toàn bộ prompt Reference mỗi tập | `inherit-refs --prune-unused` kế thừa ảnh, danh sách loại trừ EP_01, `ref_prompts` EP_02+ chỉ `[NEW]` (`REF REUSED`) |
| Trạng thái | Weathered/damaged của EP_01 là luật cứng Hồi II–IV | Trạng thái theo tập trong canon (`ENV STATE`, `CHAR VARIANT`, `RACCORD`) |
| Canon máy | Không có (hằng số nằm rải trong script) | `ada_canon.json` + thư viện chung `ada_common.py`, không hardcode tên/tập trong logic |
| Định dạng | Image Prompt nhiều dòng; Direct Video 1 cảnh/khối | Image Prompt một dòng + trace; Direct Video gộp cảnh `scene_054-056_video` (`COVERAGE GAP`); `VOICE REPLAY`; checklist `G1-01..` |
| EP_01 | Đối tượng kiểm định thường | Kho đóng băng chỉ-đọc, gate tự chạy `--legacy-v53` |
| Kỷ luật | — | Tách phiên bảo trì/sản xuất; cấm script tạm khổng lồ |

---

## 5. ĐIỂM MỚI V6.2 — LESSONS FROM EP_01 (2026-11-09)

| Hạng mục | v6.1 | v6.2 |
| :--- | :--- | :--- |
| Chuyển cảnh trong khối gộp | Không quy định | Chỉ straight cut; từ chuyển cảnh chỉ trong `negative_prompt` (`FAKE TRANSITION`) |
| Ngôn ngữ máy quay | Bắt buộc ghi thiết bị (crane, dolly, hostess tray) | Cấm danh từ thiết bị quay, mô tả vị trí + chuyển động máy (`CAMERA GEAR`) |
| Mật độ | Không giới hạn | ≤3 shot / 15s; cảnh ≥3 thực thể tương tác → Mode 4C Storyboard-to-Video (`CUT DENSITY`, `STORYBOARD SUGGESTED`) |
| Thoại | 2–6 từ | Cấm đếm ngược, ưu tiên 2–4 từ, `lip_sync` có `t=` + khóa miệng (`COUNTDOWN`, `LIP SYNC`, `DIALOGUE LENGTH`) |
| Từ cấm | Khớp nguyên từ | Bắt cả biến thể (`violently`, `screams`, `bloodshot`, `rifles`…), allowlist `gunmetal` |
| Tag trong cut | Rule A | + `REF SYNC` (thực thể trong cut phải có trong `references`; `offscreen_entities` cho POV) |
| Kiểm trước giao | Không parse JSON | `JSON PARSE`, `DURATION SUM` (tổng cut = `duration`) |
| Định dạng khối gộp | dict `cut_1` | list `{cut, source_scene, time, shot, action, transition_to_next}`, `scenes_excluded`, mã filler `NNNA`, `source_scene "123-A"` |
| Kể chuyện | — | Liên tục trạng thái, POV thật, ảnh tham chiếu > KB về bố cục, filler từ frame đầu/cuối, đánh úp có nhân → quả (`project_lock.md` §4.15) |
| Kỷ luật | — | Chỉ sửa đúng phạm vi; kiểm chứng file trước khi dẫn link; chạy gate trước khi giao |
| EP_01 | Legacy v5.3 | Vẫn legacy (baseline giữ nguyên); thêm `--craft` khi làm lại Direct Video của EP_01 |

Lệnh kiểm EP_01: `python3 scripts/audit_gate.py --mode direct_video --craft --file EP_01/direct_video_01_<...>.md --kb EP_01/kb_01.md`.

---

## 6. ĐIỂM MỚI V6.3 — COMPACT DIRECT VIDEO JSON SCHEMA (2026-11-10)

| Hạng mục | v6.2 (~32 trường lồng nhau) | v6.3 (11 trường phẳng gọn, −45–50% dung lượng) |
| :--- | :--- | :--- |
| Thông tin theo cut | Lặp lại `"Cut 1... Cut 2..."` ở 8 trường cấp khối (gây ảo giác lặp hành động & lệch khẩu hình) | Cấm chia cut ở cấp khối (`PER-CUT SPLIT`); mọi chi tiết cut nằm trọn trong `multi_shot_sequence[]` (`shot`, `action`, `expression`, `sound`) |
| Cấu trúc `multi_shot_sequence` | Chuỗi văn bản cho cảnh 1 shot, list cho cảnh nhiều shot | Luôn là `list` cho cả cảnh 1 shot lẫn cảnh gộp (`MULTI_SHOT FORMAT`) |
| Trường thừa / metadata nội bộ | `scene_id`, `editorial_cut_contrast`, `rig_preset`, `transition_to_next`, `primary_narrative_action`, `pacing`, `performance_arc`, `music`, `tone`, `style_continuity` + 8 object lồng nhau | Loại bỏ hoàn toàn (`DEPRECATED FIELD`); bắt buộc đủ 11 trường gọn (`MISSING V63 FIELD`) |
| Boilerplate giữa các cảnh | 9 trường chép nguyên văn giống hệt nhau ở 180/180 cảnh EP_02 | Cấm boilerplate; `subjects` dùng Compact Anchor (~40–70 từ), `space_and_screen_direction`, `environment_lock`, `lighting_lock`, `end_frame` viết riêng theo từng cảnh |

---

## v7.0 — STORYBOARD-TO-VIDEO (MODE 4C) (xem `storyboard_video_agent.md`, `project_lock.md` §4.17–4.22, `output_formats.md` §11)

| Bước | File | Lệnh kiểm |
| --- | --- | --- |
| Kế hoạch clip 10s/15s | `edit_plan.json` | `audit_gate.py --mode edit_plan --file edit_plan.json --kb kb_XX.md` |
| Pha I — tấm storyboard (v7.2) | `storyboard_sheet_XX.md` (`001sb \|`, một ảnh 3–6 khung mỗi clip) | `audit_gate.py --mode image ...` hoặc `ada_autopilot.py gate-check --phase 3c` |
| Render + người dùng duyệt tấm | `001sb.png` (bản sửa `001sb_v2.png`) | — |
| Pha II — video JSON | `storyboard_video_XX.md` (`001 \|`) | `audit_gate.py --mode direct_video ...` hoặc `gate-check --phase 3c` |
| Duyệt video | `pipeline_state.json → render_review` | Chỉ người dùng đổi `render review pending` |

- Từ EP_06 mọi file chạy luật v7.0; EP_02–EP_05 giữ v6.3 cho file cũ; EP_01 đóng băng.
- `ada_autopilot.py heal` chuyển `@using_NNN` → `@NNN` cho tập v7.0.

## v7.1 — HỒ SƠ TẬP (xem `project_lock.md` §4.23–4.27, `output_formats.md` §12)

| File | Lập khi | Kiểm |
| --- | --- | --- |
| `decisions_XX.md` | Mỗi quyết định của người dùng | — |
| `continuity_ledger_XX.md` | Bước 3, cùng kb | `audit_gate.py --mode ledger --kb kb_XX.md` |
| `qc_notes_XX.md` | Khi duyệt ảnh/video | — |
| `lessons_XX.md` | Sau mỗi lần sửa lỗi | — |
| `overview_XX.html` | Phiên tiếp quản / QC | — |
| Cặp `.md` / `.json` | Khi xuất hai bản | `audit_gate.py --mode sync --against ...` |

**Câu nhớ nhanh:** rõ mục tiêu → có bản chuẩn → duyệt khung hình → giữ liên tục → sửa từ gốc → lưu thành quy trình.
| Duyệt video (v7.2) | `001_review_1.jpg` (khung mỗi 0,5s), `001end.png` | `python scripts/make_review_sheet.py 001.mp4 [--last-frame]` |

---

## v7.3 — KIẾN TRÚC KỊCH TÍNH, THẾ GIỚI & DÀN DỰNG `MISE-EN-SCÈNE` (2026-11-17)

| Hạng mục | Nơi quy định | Tác dụng trong vận hành |
| :--- | :--- | :--- |
| Nhân vật, Mạng lưới 4 Góc, Luật Buddy & Chủ đề | `project_lock.md` §4.29 · `idea_agent.md` | Gắn *Self-Deception → Self-Revelation*, 8 luật *Outer Motivation*, chống nhân vật thụ động & đối thủ 1 chiều. |
| Thế giới sống, Parity & Mini 3-Act trong cảnh | `project_lock.md` §4.30 · `script_agent.md` | Bảo đảm dị thường Độc lập–Đa dạng–Vận động, gọt cảnh (*Vào muộn ra sớm*, *Ellipsis*, *Phản đòn cuối cảnh*). |
| Bảng `Mise-en-Scène` định lượng | `project_lock.md` §4.31 · `storyboard_video_agent.md` | Khóa *Proxemics*, vị trí trên/dưới/rìa/tâm, 5 hướng mặt & 4 điểm nhấn ngay trên thẻ `kb` và tấm `001sb \|` mà không phá §4.3 / §4.17 / §4.18. |
| **Nhà Phê Bình Độc Lập & Nhánh Phim ngắn tách biệt** | `e:\Phim\cinema-critic-studio\` (`README.md`, `01`–`07`) | Bộ khung phê bình trung lập 100%; tách riêng nhánh *Cartoon Physics* / nhân vật tĩnh sang `05_short_and_animation_branch.md`. |
