# Quy Trình Cố Định Sản Xuất Series Hoạt Hình AI Nhiều Tập — `FIN'S WONDER WORLD` (`v7.8-FWW` Production-Still + Video System)

Kích hoạt tự động cho mọi phiên trong `E:\Finn` và `EP_XX`. Hệ thống kết hợp **kỷ luật kiến trúc & cổng kiểm định `v7.9-FWW`** (`.agents/skills/fins-wonder-world-studio/`, `cinema-critic-studio/05_short_and_animation_branch.md`) với **Đầu Ra Mặc Định Ảnh Đơn `16:9` + Video `1920x1080`** cho kênh **`Fin's Wonder World`** (`@FinsWonderWorld8888` — *3D Stylized Family Physical Comedy + Slow English A1–A2*).

---

## 0. LUẬT CỨNG KHỞI ĐẦU MỌI PHIÊN LÀM VIỆC — BẮT BUỘC ĐỌC HỆ THỐNG TRƯỚC KHI SẢN XUẤT (`ZERO-IMPROVISATION PROTOCOL`)

> **NGUYÊN TẮC CỨNG:** Mọi file sản xuất (ý tưởng, kịch bản, thoại, tag, prompt ảnh/video, edit plan, QC, YouTube/Shorts) **PHẢI sinh từ quy chuẩn & cổng kiểm duyệt** — **CẤM** tự phát, đoán khuôn mẫu hay bỏ bước đọc chuẩn.

### 0.1 Phạm vi kích hoạt (phân loại việc trước khi làm)

| Loại việc | Ví dụ | Nạp bắt buộc |
| :--- | :--- | :--- |
| **A — Hỏi đáp / tiện ích** | giải thích quy trình, đổi tên file, chạy upscale, contact sheet, xem trạng thái | Chỉ `AGENTS.md` (tự nạp) + file trực tiếp liên quan |
| **B — Tạo / sửa file sản xuất** | `idea`, `ref_prompts`, `kb`, `thoai`, `tag_registry`, `continuity_ledger`, `edit_plan`, `image`, `video`, `youtube_pack`, Shorts | **Đủ Tầng 1 + Tầng 2 (đúng khâu) + Tầng 3 (đúng tập)** |
| **C — QC render / duyệt sản phẩm** | xem ảnh/video, phân loại 4 tầng | Tầng 1 + Tầng 2 Bước 5 + Tầng 3 |

Nếu phiên loại A chuyển sang B/C giữa chừng → phải nạp bổ sung **trước** khi ghi file sản xuất đầu tiên.

### 0.2 Ba tầng nạp chuẩn (tinh gọn, đọc theo nhu cầu)

1. **Tầng 1 — Cốt lõi (đọc toàn văn với loại B/C):**
   - `E:\Finn\AGENTS.md` *(tự động nạp)*
   - `.agents/skills/fins-wonder-world-studio/SKILL.md`
   - `.agents/skills/fins-wonder-world-studio/references/project_lock.md`
   - **Đọc có chọn lọc (chỉ phần liên quan khâu đang làm):** `fww_canon.json` (khối nhân vật / chiều cao / delivery profile / từ cấm cần dùng) · `references/output_formats.md` (mục định dạng của đúng file sắp viết) · `references/system_operation_guide.md` (khi cần tra lệnh CLI).

2. **Tầng 2 — Quy chuẩn & quy chiếu kiểm duyệt (chỉ đọc khâu đang làm):**
   - *Bước 1–2.5 (Ý tưởng, Ref, Tài sản):* `references/idea_agent.md` · `references/ref_image_prompts.md`
   - *Bước 3 (Kịch bản, Thoại, Continuity, Edit Plan):* `references/script_agent.md` · `cinema-critic-studio/05_short_and_animation_branch.md` · `cinema-critic-studio/10_script_craft_and_hook_playbook_v2.md` *(tài liệu lý thuyết khác trong `cinema-critic-studio/` & `ai_film_production_v7_8_kit/` chỉ tra cứu khi cần)*
   - *Bước 4 (Prompt Ảnh & Video):* `references/prompt_agent.md` · `references/direct_video_agent.md` · `references/templates_v7/` *(đối chiếu cấu trúc mẫu chuẩn)*
   - *Bước 4.5 (Render Flow / Muse 2 / Upscale):* `references/flow_studio_director_agent.md` · `references/muse2_production_agent.md` · `E:\Finn\STUDIO_DIRECTOR_AGENT_GUIDE.md` · `E:\Finn\FFmpeg_Upscale_Handbook_VI.md`
   - *Bước 5 (Hậu kiểm QC 4 Tầng & Đóng gói):* `references/design_decisions.md` · `fww_autopilot.py verify-render` & `make_review_sheet.py`
   - *Nhánh Shorts (`short_video_pj/`):* `short_video_pj/SHORTS_STYLE_BIBLE.md` · `short_video_pj/POST_PRODUCTION_PLAYBOOK.md`

3. **Tầng 3 — Hồ sơ Trạng thái Tập Đang Làm (`EP_XX`):**
   - Khi làm việc trên `EP_XX`, đọc các file đã tồn tại: `pipeline_state.json`, `00_visual_truth_XX.md`, `tag_registry_XX.md`, `continuity_ledger_XX.md`, `decisions_XX.md`, `lessons_XX.md`. File chỉ còn template rỗng → ghi nhận "rỗng" và bỏ qua.
   - **Không nạp làm nguồn quy chuẩn:** `_archive_bootstrap/`, `hand_over_raw/`, `knowledge_sources/`, `EP_XX/archive/`, `EP_XX/alternates/` (chỉ tra khi được yêu cầu).

### 0.3 Bằng chứng nạp chuẩn có thể kiểm chứng (thay cho liệt kê tên file)

Với loại B/C, trước khi ghi file sản xuất đầu tiên, Agent phải:
1. Chạy `python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py pack-context --ep-dir EP_XX` (hoặc `status`) và `gate-check --ep-dir EP_XX --phase N` để lấy ngữ cảnh nén `L0` và lỗi tồn đọng thực tế.
2. Trình bày **3–7 ràng buộc cụ thể** áp dụng cho việc sắp làm kèm **nguồn (`file` + mục)** (VD: *"Fin 85 cm, cần ghế đẩu 25 cm ở đảo bếp 90 cm — `project_lock.md` §Height Ladder"*). Cấm chỉ liệt kê tên file.
3. Với Bước 3–4 (khối lượng đọc lớn): được phép giao 1 subagent đọc Tầng 2 + Tầng 3 và trả về bản tóm tắt ràng buộc có trích nguồn, để giữ phiên chính trong **Smart Zone (~40% context)**.

### 0.4 Thứ tự ưu tiên khi tài liệu mâu thuẫn

- **Cấp Quy chuẩn Series:** `audit_gate.py` / `fww_canon.json` (máy kiểm) **>** `references/project_lock.md` **>** `AGENTS.md` **>** `SKILL.md` **>** `references/*_agent.md` & `output_formats.md` **>** `templates_v7/` **>** tài liệu lý thuyết (`cinema-critic-studio/`, `ai_film_production_v7_8_kit/`).
- **Cấp Hồ sơ Tập (`EP_XX`):** `decisions_XX.md` (quyết định mới nhất của người dùng) **>** Canon Series **>** ảnh Ref đã duyệt (`refs/`, `00_visual_truth_XX.md`, `tag_registry_XX.md`) **>** `idea_XX.md` **>** `kb_XX.md` + `continuity_ledger_XX.md` + `thoai_XX.md` **>** `edit_plan.json` **>** prompts. Khi lệch: theo nguồn cao hơn, ghi `decisions_XX.md` và sửa nguồn thấp hơn.

### 0.5 Cổng bàn giao (lớp bảo đảm thực sự)

- **Không vượt cổng = Không bàn giao:** Mọi file sản xuất tạo mới/chỉnh sửa phải qua `audit_gate.py` / `fww_autopilot.py gate-check` đạt **`0 errors`** và đúng `output_formats.md` trước khi báo hoàn thành.
- **Kiểm duyệt 4 Tầng & 3 Hook (`qa/BLIND_CRITIC_RUBRIC_FWW.md`, `qa/DEFECT_LEDGER.json`):** (1) *Pre-Flight:* `verify-lock` + `premortem`; (2) *Auto-Audit:* `Auto-QC` + Blind Critic đọc mù (`FAIL` mặc định, `>=3` lỗi, cấm giả xanh); (3) *Harvest:* `harvest-defect`, sửa QA phải `lock-qa`.
- **Luật `3-Strike → L0` & `Zero-Trust Secret` (`references/design_decisions.md` §6):** Lỗi/thao tác cơ học lặp `>= 3` lần phải ghi `lessons_XX.md` và biên dịch xuống `L0` (`audit_gate.py`/`fww_autopilot.py`, ưu tiên máy kiểm hơn kéo dài tài liệu). Cấm dán raw API key/token/`hatch_sess` vào chat hay hồ sơ `EP_XX` (`audit_gate.py` chặn cứng `SECRET LEAK`).
- **Ngân sách kích thước:** `AGENTS.md` phải giữ **`< 20,000 bytes`** (trần nạp 24 KB). Chi tiết mới đưa vào `references/`, ở đây chỉ để tóm tắt + đường dẫn.

---

## 1. Kiến Trúc Thư Mục & Tên File Bắt Buộc (`100% v7.8 File Loyalty`)

- **Vệ sinh đường dẫn (`Path Hygiene`):** Tuyệt đối đặt tên thư mục/file bằng **ASCII sạch + dấu gạch dưới `_` hoặc gạch nối `-`**, mã cảnh **3 chữ số (`001..NNN`)**, cấm dấu tiếng Việt, cấm khoảng trắng, cấm dấu `+` rời rạc (`002-003.mp4` thay cho `02+03.mp4`) và cấm sai chính tả (`image/`, `video/`, `refs/`).
- **Cấu trúc chuẩn mỗi tập `EP_XX/`** (bắt đầu sản xuất mới từ `EP_26/` trở đi; `EP_00_MASTER_REFS/` là kho Ref chuẩn gốc của gia đình Fin):
  - **Quản trị & Kiểm vết:** `pipeline_state.json` · `decisions_XX.md` · `lessons_XX.md` · `qc_notes_XX.md` · `overview_XX.html`
  - **Tài sản & Visual Truth:** `tag_registry_XX.md` (6 cột có `Grid`) · `ref_prompts_XX.md` (chỉ tài sản `[NEW]`) · `refs/` · `refs_manifest_XX.json` · `00_visual_truth_XX.md`
  - **Kịch bản & Kế hoạch dựng:** `idea_XX.md` · `kb_XX.md` · `thoai_XX.md` *(BẮT BUỘC định dạng raw tối giản: `001 | Nhân vật: Lời thoại tiếng Anh` cách nhau 1 dòng trống — CẤM kẻ bảng Markdown, CẤM chèn cột dịch/số từ/timestamp)* · `continuity_ledger_XX.md` · `edit_plan.json`
  - **Đầu ra Bước 4:**
    1. **`image_XX.md` → `EP_XX/image/001.jpg`..`NNN.jpg` (.png):** 1 ảnh đơn `16:9` (`5504×3072`/4K)/cảnh, header `001 |..NNN |`, `< 2,400` ký tự, neo trực tiếp Ref gốc (`@char_`, `@env_`, `@veh_`, `@props_epXX_grid`), độ sâu chuỗi `<= 2` (**cấm `@using_01 -> @using_54`**).
    2. **`video_XX.md` (+ `video_prompts_seedance_XX.md`) → `EP_XX/video/001.mp4`..`NNN.mp4` (hoặc `002-003.mp4` khớp `edit_plan.json`):** `1920×1080` `16:9` (ưu tiên clip đơn `8s` khớp Omni Flash 1.2 ~`8.04s` `720p`, cắt đuôi & upscale), sinh từ `@001` (`<= 7` tổng ref trong `video_XX.md`; `<= 6` ref gốc trong `non_storyboard`), thoại `<= 2.5 từ/s`, `lip_sync` `t=X.Xs` với lề đuôi `>= 1.2s` (khuyến nghị `1.5s`), `3-Force Voice Trigger`.
  - **Đóng gói (Bước 5):** `youtube_pack_XX.md` (Tiêu đề + Prompt Thumbnail + Community Poll A/B/C/D + Mô tả SEO ESL + Slide 2 Cấu trúc & 5 Từ vựng cho Giáo viên).

---

## 2. Bốn Thói Quen Cố Định Khi Triển Khai Mỗi Tập (`EP_XX`)

1. **Trạm Kiểm Định Ref 100% & Reverse Visual Truth Sync (`Step 2.5 → 3.0`):**
   - Nhân vật định kỳ (`@char_fin` `85 cm`, `@char_ruby` `115 cm`, `@char_alex` `130 cm`, `@char_emma` `167 cm`, `@char_ben` `180 cm`) dùng **sheet ngang `16:9` đa góc** (`Front / 3/4 / Side / Back` + `group_scale`, cấm ảnh dọc `9:16` / 1 góc).
   - Khi `EP_XX/refs/` đủ ảnh theo `refs_manifest_XX.json`, xuất `refs_contact_sheet_*.jpg` soi 100% chi tiết (trang phục, giày/tất, nơ tóc Ruby bên trái/phải, hướng phòng).
   - **Tiết kiệm credit:** Ref đẹp nhưng lệch nhẹ chi tiết so với nháp → **sửa ngược `kb_XX.md`, `tag_registry_XX.md`, `continuity_ledger_XX.md` khớp 100% pixel Ref thật**, rồi khóa `00_visual_truth_XX.md`.

2. **Cổng Raccord, Vật Lý & Cầu Nối TRƯỚC Khi Viết Prompt (`Pre-Prompt Continuity & Bridge Gate`):**
   - Rà `001 → NNN` chặn 4 lỗi: (1) **Nhảy cóc vị trí/đạo cụ** thiếu nhịp di chuyển; (2) **Đứt mạch lấm bẩn (`Clean → Dusty → Wet/Sticky → Smeared → Cleaned`)** qua `continuity_ledger_XX.md`, không rò đạo cụ `SCEN_A` về thực tại; (3) **An toàn trẻ nhỏ (`Kids Policy-Safe`):** chỉ dùng vật liệu vô hại (*bột đường, socola, bọt tắm, bùn vườn, giấy lau, bọt biển, chổi mềm*), cấm dao/lửa/điện/hóa chất/bạo lực; (4) **Lệch chiều cao/trang phục** (`Fin 85 cm` cần ghế đẩu ở đảo bếp `90 cm`, thấp hơn tay nắm SUV `95 cm`).

3. **Khóa Bộ Ba Hồ Sơ Nền Bước 3 (`kb_XX.md` + `continuity_ledger_XX.md` + `edit_plan.json`):**
   - Tách bạch rõ nhãn loại cảnh trong `kb_XX.md`:
     - `[REAL]` (mạch truyện chính) · `[TEACH]` (Fin/nhân vật nhìn ống kính dạy 2 cụm cấu trúc câu có chữ tiếng Anh chuẩn) · `[QUIZ_BOARD]` (bảng hỏi tương tác A/B) · `[SCEN_A]` (tình huống giả định sai ngắn 2–3 cảnh) · `[VOCAB_CARD]` & `[CTA]` *(tùy chọn theo chế độ `HYBRID_54` hay `FULL_AI_60`)*.
   - `edit_plan.json` quyết định cảnh đi đơn (khuyến nghị `8s` 1 cú máy) hay gộp, và **luồng video** từng clip: `start_frame` (mặc định) hoặc `start_end_frame` (`START`+`END`, 1 shot liên tục, cùng `@env`, `<= 2` nhân vật — xem `references/video_production_modes.md`); `<= 7` tổng thẻ, `0` `@group_scale`, vượt `--mode ledger`/`edit_plan` `0 lỗi`.
   - Trong `image_XX.md`, dòng `Props:` chỉ liệt kê đạo cụ thực sự có trong khung hình (cấm copy danh sách cả hồi).

4. **Xuất Mặc Định Ảnh Sản Xuất Đơn Khung + Video Sản Xuất Ở Bước 4 & Hậu Kiểm 4 Tầng:**
   - Xuất đồng bộ `image_XX.md` (`001 |` .. `NNN |`) và `video_XX.md` (+ `video_prompts_seedance_XX.md`), chạy `audit_gate.py` đạt **`0 errors`** (chặn cứng lỗi cắt cụt chuỗi JSON, rò placeholder, lặp `@tag`, nối đuôi `@using_`, chữ tiếng Việt lọt vào khung hình).
   - Khi nhận file render: `ingest-render` → **Auto-QC cục bộ** (`E:\studio_core\auto_qc`: Whisper, đếm người, so mặt, OCR, viền, đuôi) → `verify-render --gatekeeper` (`0-Token Gatekeeper` ẩn `AUTO_PASS`, cấm dùng chat Agent poll tiến độ) → chỉ duyệt ca `FLAGGED`, phân loại 4 tầng (`MISNAMED / UNUSABLE_100% / PARTIAL_RESCUE / USABLE_CLEAN`).

---

## 3. Kỷ Luật Vận Hành Chung & Nâng Cấp Thực Chiến (`v7.8.1-FWW` từ `EP_26`)
- **Nhịp kịch bản giữ chân người xem (`EP_27+`):** Đẩy sự cố hài đầu tiên vào cảnh `004–005` (`~15–20s`); chèn 1 nhịp **suýt bị phát hiện (`near-miss cameo`)** ở giữa Hồi II (`~015–018`) để tránh Fin độc diễn quá 15 cảnh liên tục; rút gọn Hồi IV còn `6–7` cảnh và kết bằng **1 cú gag callback nhỏ dễ thương (`Button Gag`)**.
- **Khóa tỷ lệ đạo cụ khổng lồ (`@props_scale_epXX`):** Với mọi đạo cụ cỡ lớn xuất hiện `>= 8` cảnh, bắt buộc tạo 1 ảnh Ref `16:9` độ phân giải gốc đặt Fin (`85 cm`) đứng cạnh đạo cụ đúng tỷ lệ `cm` + ghi số đo `cm` cố định theo từng giai đoạn trong prompt.
- **Vệ sinh từ khóa Flow / Imagen / Veo:** Cấm viết `barefoot`, `bare toes`, `bare feet`, `sleeveless`, `chubby`, `3yo`, `shoot`, `blast`, `slam`, `slap`, `slapstick`, `fireworks`, `volcanic`, `erupt` trong prompt có trẻ nhỏ.
- Giữ phiên điều phối trong **Smart Zone (~40% context)**: tách 3 pha (`Research/Audit → Planning → Batch Implementation`), cấm cắm thường trực MCP `> 10` tools (ưu tiên CLI), luôn tạo `contact_sheet` khi duyệt/đổi tên nhiều media.
- Lưu bản cũ vào `EP_XX/archive/` hoặc `alternates/` trước khi ghi đè; giữ `render review pending` trong `pipeline_state.json` tới khi người dùng duyệt render thật.

---

## 4. Google Flow & `Studio Director v5.15` — Tóm Tắt Luật Cứng (toàn văn: `references/flow_studio_director_agent.md` Phụ lục A + `STUDIO_DIRECTOR_AGENT_GUIDE.md`)

**Bắt buộc đọc toàn văn Phụ lục A trước mọi thao tác render/tải/upscale.** Tóm tắt không thay thế toàn văn:
1. **Ảnh = `0 credit`:** `🍌 Nano Banana 2.1` · `Image · 16:9 · x1`; không dừng vì banner `low credits` của video.
2. **Video:** cấm `Veo 3.1 Fast`, `Veo 3.1 Quality`, `Omni 1.1 Flash`, `Veo Extend`. Chủ lực `Omni Flash 1.2` (`Draft 360p` → `720p` → `Upscale`; lỗi nhỏ dùng `Refine`/`Extend`); tiết kiệm `Veo 3.1 Lite` (Ingredients chỉ khi `8s`).
3. **Luôn chạy `fww_autopilot.py export-flow --ep-dir EP_XX`** sau gate `0 errors`: tách lô `dt_flow_auto_videos_start_frame_XX.txt` / `..._start_end_XX.txt` (`MODE: frames`, `START:`/`END:`, không ref); nhập/kiểm bằng `verify-render` / `ingest-render`. Cấm gửi prompt dài qua tin nhắn subagent.
4. **Ingredients:** cấm auto-upload filechooser trên `flow.google.com`; `veh_` gán `fixed` thủ công; cấm đính kèm `group_scale_*` / `props_scale_*` vào cảnh.
5. **Wave 5 cảnh song song** sau pilot `001–004`; xóa trắng ô prompt sau mỗi đợt; lưới Flow xếp mới nhất lên đầu — đối chiếu nội dung trước khi đặt tên `NNN.jpg`.
6. **Tải `4K` tuần tự**; gặp `"Upscaling failed!"` → tải `1K` + `fww_upscale.py` (`3D_KEYFRAME_ESRGAN` cho `image/`; `REFERENCE_SAFE` cho `refs/`, cấm AI SR).

---

## 5. DT Flow Auto MCP (`v4.44`) — Quy Tắc Điều Khiển Qua Cổng Cục Bộ

- **Endpoint:** `http://127.0.0.1:8770/mcp` (hoặc REST `/api/call` khi chạy `python -B E:\DT_Flow_Auto\flow-auto\mcp\flow_mcp.py --http`, dải cổng `8770–8773`).
- **Luôn gọi `flow_status` trước:** Xác nhận `extension_connected`, đúng `project`, kiểm tra `credits`, `dialog`, `ui_changes`, chỉ dùng model không có `retire` (`Nano Banana 3` / `2.1` cho ảnh `0 credit`, tránh `Nano Banana Pro` ngừng 22/12; `Omni 1.2 Flash` / `Veo 3.1 - Lite` cho video).
- **Cú pháp & Chế độ:** Đọc `flow_prompt_guide` trước lần chạy đầu; tách prompt bằng dòng trống, mở đầu `TÊN |`, tránh tên trùng/lồng nhau. `MODE: frames` bắt buộc `START:` và cấm `REF:`/`@tên`; `MODE: extend` bắt buộc `FROM:`; dùng `@tên` khi có `>= 2` nhân vật. Dùng `on_duplicate="rename_old"` khi chạy lại để không treo hộp thoại.
- **Sửa cục bộ 0 credit (`v4.44`):** Với ảnh lỗi nhỏ, gọi `flow_scan_objects` trước để lấy đúng tên vật thể + tọa độ → gọi `flow_edit_image` (hoặc khối `EDIT:` + `TARGET:`); sau mỗi lần sửa phải scan lại trước lần sửa kế tiếp.
- **Chạy lô & quản lý:** Dùng `flow_run(..., wait=false)` theo dõi bằng `flow_job` (`parallel` 3–5). Quản lý thư viện bằng `flow_rename`, `flow_favorite` (tự thả ♡ sau Auto-QC), `flow_trash` (hỏi trước). Dùng `flow_control(dismiss_dialog | reload_tab | stop_now | cancel_download)` và `refresh=true` khi lưới chưa cập nhật *(cấm `reload_tab` lúc đang tạo ảnh)*.
- **Chi phí & chờ người dùng:** Hỏi xác nhận trước lô video lớn hoặc tải video `4K` (`50 cr/video`). Lô ảnh lớn tải `1K` → ♡ → `flow_download(all_favorites=true, image_quality="2K"|"4K")`. Dừng báo người dùng thao tác trên Chrome khi `waiting_for_favorite_choice` có dữ liệu hoặc gặp hộp bản quyền video.

---

## 6. Meta Muse 2 (`muse-image-2.0` & `muse-video-2.0`) — Tư Duy Cứng (chi tiết: `references/muse2_production_agent.md`, nguồn: `E:\muse-knowledge`)

1. **Upstream Clean First Frame:** Khóa keyframe bằng `muse-image-2.0` (`1080p`, 10 ref API / 9 ref `muse2api`, mạnh chữ `[TEACH]`/`[QUIZ_BOARD]`) trước khi đưa sang `muse-video-2.0` (`720p @ 24fps`, `4–30s`, điểm ngọt `4–6s` test / `8–10s` chính).
2. **Nguồn Ref Thống Nhất (`EP_XX/refs/`):** Nạp ảnh trực tiếp từ `EP_XX/refs/` (trần 20 ảnh/5 video/5 audio API; 9/3/3 `muse2api`) kèm khóa nhắc *"single uninterrupted full-frame 16:9, zero grid borders"*. Không dùng thư mục `refs_single/`.
3. **Camera, Ánh sáng & `STOP.`:** Khóa **1 động tác camera/shot** (`Static tripod` cho thoại/hài, chống *drifting zoom* & *melting*); ghi rõ ánh sáng vật lý `~5500K`; chốt tư thế cuối + **`STOP.`** chặn bịa động tác đuôi.
4. **Native Audio & `@Audio1`:** Thoại `1–2` câu (`<= 2.5 từ/s`), tả hơi thở/nhịp tự nhiên; gắn `@Audio1` khóa giọng; cảnh im lặng **bắt buộc ghi `"No dialogue."`**.
5. **Nối cảnh, Sửa & Chi phí:** Nối `previous_video` dùng **Delta Prompt** (khóa `aspect_ratio`); sửa cục bộ qua `reference_videos` (`1–2` yếu tố/lượt). API tính **`$0.08/s` cả video vào lẫn ra** (`$0.01`/ảnh); local `muse2api` (`127.0.0.1:8090`) chuyền `assetId`, cấm retry mù khi timeout (poll `muse_get_job`). Luôn upscale `720p → 1080p/4K` ở hậu kỳ.