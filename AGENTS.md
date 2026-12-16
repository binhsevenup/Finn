# Quy Trình Cố Định Sản Xuất Series Hoạt Hình AI Nhiều Tập — `FIN'S WONDER WORLD` (`v7.8-FWW` Production-Still + Video System)

Quy tắc này tự động kích hoạt cho mọi phiên làm việc trong workspace `E:\Finn` và các thư mục tập phim `EP_XX`. Hệ thống kết hợp **100% kỷ luật kiến trúc & cổng kiểm định `v7.8`** (`.agents/skills/fins-wonder-world-studio/`, `cinema-critic-studio/05_short_and_animation_branch.md`) với **Chuẩn Đầu Ra Mặc Định Ảnh Sản Xuất Đơn Khung `16:9` + Video Sản Xuất `1920x1080`** phục vụ kênh **`Fin's Wonder World`** (`@FinsWonderWorld8888` — *3D Stylized Family Physical Comedy + Slow English A1–A2*).

---

## 0. LUẬT CỨNG KHỞI ĐẦU MỌI PHIÊN LÀM VIỆC — BẮT BUỘC ĐỌC HỆ THỐNG TRƯỚC KHI SẢN XUẤT (`ZERO-IMPROVISATION PROTOCOL`)

> **NGUYÊN TẮC BẤT DI BẤT DỊCH:** Mọi sản phẩm bàn giao (ý tưởng, kịch bản, thoại, bảng tag, prompt ảnh/video, kế hoạch dựng, QC render, gói YouTube/Shorts) **PHẢI sinh ra từ cấu trúc hệ thống, quy chuẩn và cổng kiểm duyệt** — **TUYỆT ĐỐI CẤM** làm qua loa, tự phát, đoán khuôn mẫu theo trí nhớ hay bỏ tắt bước đọc tài liệu chuẩn.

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
   - *Bước 4.5 (Render Google Flow / Studio Director / Upscale):* `references/flow_studio_director_agent.md` · `E:\Finn\STUDIO_DIRECTOR_AGENT_GUIDE.md` · `E:\Finn\FFmpeg_Upscale_Handbook_VI.md`
   - *Bước 5 (Hậu kiểm QC 4 Tầng & Đóng gói):* `references/design_decisions.md` · `fww_autopilot.py verify-render` & `make_review_sheet.py`
   - *Nhánh Shorts (`short_video_pj/`):* `short_video_pj/SHORTS_STYLE_BIBLE.md` · `short_video_pj/POST_PRODUCTION_PLAYBOOK.md`

3. **Tầng 3 — Hồ sơ Trạng thái Tập Đang Làm (`EP_XX`):**
   - Khi làm việc trên một tập cụ thể `EP_XX`, bắt buộc đọc `EP_XX/pipeline_state.json`, `EP_XX/00_visual_truth_XX.md`, `EP_XX/tag_registry_XX.md`, `EP_XX/continuity_ledger_XX.md`, `EP_XX/decisions_XX.md` và `EP_XX/lessons_XX.md` (các file đã tồn tại) để khóa đúng ngữ cảnh và tránh lặp lỗi cũ. File chỉ còn template rỗng (bảng không có dòng dữ liệu) → ghi nhận "rỗng" và bỏ qua.
   - **Không nạp làm nguồn quy chuẩn:** `_archive_bootstrap/`, `hand_over_raw/`, `knowledge_sources/`, `EP_XX/archive/`, `EP_XX/alternates/` (chỉ tra cứu khi người dùng yêu cầu).

### 0.3 Bằng chứng nạp chuẩn có thể kiểm chứng (thay cho liệt kê tên file)

Với loại B/C, trước khi ghi file sản xuất đầu tiên, Agent phải:
1. Chạy `python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py status --ep-dir EP_XX` và `gate-check --ep-dir EP_XX --phase N` (pha hiện tại) để biết trạng thái và lỗi tồn đọng thực tế của tập.
2. Trình bày **3–7 ràng buộc cụ thể** áp dụng cho việc sắp làm, mỗi ràng buộc kèm **nguồn (`file` + mục)** — ví dụ: *"Fin 85 cm, cần ghế đẩu 25 cm ở đảo bếp 90 cm — `project_lock.md` §Height Ladder"*; *"bài học tồn đọng: … — `lessons_XX.md`"*. Không được chỉ liệt kê tên file đã đọc.
3. Với Bước 3–4 (khối lượng đọc lớn): được phép giao 1 subagent đọc Tầng 2 + Tầng 3 và trả về bản tóm tắt ràng buộc có trích nguồn, để giữ phiên chính trong **Smart Zone (~40% context)**.

### 0.4 Thứ tự ưu tiên khi tài liệu mâu thuẫn

- **Cấp Quy chuẩn Series:** `audit_gate.py` / `fww_canon.json` (máy kiểm) **>** `references/project_lock.md` **>** `AGENTS.md` **>** `SKILL.md` **>** `references/*_agent.md` & `output_formats.md` **>** `templates_v7/` **>** tài liệu lý thuyết (`cinema-critic-studio/`, `ai_film_production_v7_8_kit/`).
- **Cấp Hồ sơ Tập (`EP_XX`):** `decisions_XX.md` (quyết định mới nhất của người dùng) **>** Canon Series **>** ảnh Ref đã duyệt (`refs/`, `00_visual_truth_XX.md`, `tag_registry_XX.md`) **>** `idea_XX.md` **>** `kb_XX.md` + `continuity_ledger_XX.md` + `thoai_XX.md` **>** `edit_plan.json` **>** prompts. Khi lệch: theo nguồn cao hơn, ghi `decisions_XX.md` và sửa nguồn thấp hơn.

### 0.5 Cổng bàn giao (lớp bảo đảm thực sự)

- **Không vượt cổng = Không bàn giao:** Mọi file sản xuất tạo mới/chỉnh sửa phải qua `audit_gate.py` / `fww_autopilot.py gate-check` đạt **`0 errors`** và đúng `output_formats.md` trước khi báo hoàn thành.
- Lỗi lặp lại mà gate chưa bắt được → ghi vào `lessons_XX.md` **và** đề xuất bổ sung luật kiểm tự động vào `audit_gate.py` (ưu tiên máy kiểm hơn kéo dài danh sách phải đọc).
- **Ngân sách kích thước:** `AGENTS.md` phải giữ **`< 20,000 bytes`** (trần nạp 24 KB). Chi tiết mới đưa vào `references/`, ở đây chỉ để tóm tắt + đường dẫn.

---

## 1. Kiến Trúc Thư Mục & Tên File Bắt Buộc (`100% v7.8 File Loyalty`)

- **Vệ sinh đường dẫn (`Path Hygiene`):** Tuyệt đối đặt tên thư mục/file bằng **ASCII sạch + dấu gạch dưới `_` hoặc gạch nối `-`**, mã cảnh **3 chữ số (`001..NNN`)**, cấm dấu tiếng Việt, cấm khoảng trắng, cấm dấu `+` rời rạc (`002-003.mp4` thay cho `02+03.mp4`) và cấm sai chính tả (`image/`, `video/`, `refs/`, `refs_single/`).
- **Cấu trúc chuẩn mỗi tập `EP_XX/`** (bắt đầu sản xuất mới từ `EP_26/` trở đi; `EP_00_MASTER_REFS/` là kho Ref chuẩn gốc của gia đình Fin):
  - **Quản trị & Kiểm vết:** `pipeline_state.json` · `decisions_XX.md` · `lessons_XX.md` · `qc_notes_XX.md` · `overview_XX.html`
  - **Tài sản & Visual Truth:** `tag_registry_XX.md` (6 cột có `Grid`) · `ref_prompts_XX.md` (chỉ tài sản `[NEW]`) · `refs/` · `refs_single/` · `refs_manifest_XX.json` · `00_visual_truth_XX.md`
  - **Kịch bản & Kế hoạch dựng:** `idea_XX.md` · `kb_XX.md` · `thoai_XX.md` *(BẮT BUỘC định dạng raw tối giản: `001 | Nhân vật: Lời thoại tiếng Anh` cách nhau 1 dòng trống — CẤM kẻ bảng Markdown, CẤM chèn cột dịch/số từ/timestamp)* · `continuity_ledger_XX.md` · `edit_plan.json`
  - **Đầu ra Sản xuất Mặc định (Bước 4):**
    1. **`image_XX.md` → xuất file ảnh sản xuất vào `EP_XX/image/001.jpg`..`NNN.jpg` (hoặc `.png`):** Mỗi cảnh là **1 ảnh đơn toàn khung ngang `16:9` (`5504×3072` / 4K)** mang header `001 |` .. `NNN |`, độ dài `< 2,400` ký tự, neo trực tiếp vào Ref gốc (`@char_`, `@env_`, `@veh_`, `@props_epXX_grid`), độ sâu chuỗi raccord `<= 2` bước (**tuyệt đối cấm nối đuôi `@using_01 -> @using_54`**).
    2. **`video_XX.md` (+ `video_prompts_seedance_XX.md`) → `EP_XX/video/001.mp4`..`NNN.mp4` (hoặc `002-003.mp4` khớp `edit_plan.json`):** Video `1920×1080` `16:9` (lưu ý Omni Flash 1.2 trả ~`8.04s` `720p` nên ưu tiên clip đơn `8s`, cắt đuôi ở hậu kỳ & upscale), sinh từ `@001` (`<= 7` tổng ref trong `video_XX.md`; `<= 6` thẻ gốc trong `non_storyboard`), thoại `<= 2.5 từ/s`, `lip_sync` có mốc `t=X.Xs` với lề đuôi tối thiểu `1.2s` (khuyến nghị `1.5s`), `3-Force Voice Trigger`.
  - **Đóng gói Kinh doanh Kênh & Giáo viên (Bước 5):** `youtube_pack_XX.md` (Tiêu đề công thức tò mò + Prompt Thumbnail cao trào + Bài đăng Community Poll A/B/C/D + Mô tả SEO ESL + Dàn ý Slide 2 Cấu trúc & 5 Từ vựng cho Giáo viên đứng bảng).

---

## 2. Bốn Thói Quen Cố Định Khi Triển Khai Mỗi Tập (`EP_XX`)

1. **Trạm Kiểm Định Ref 100% & Đồng Bộ Ngược Visual Truth (`Step 2.5 → 3.0 Reverse Visual Truth Sync`):**
   - Mọi nhân vật định kỳ (`@char_fin` `85 cm`, `@char_ruby` `115 cm`, `@char_alex` `130 cm`, `@char_emma` `167 cm`, `@char_ben` `180 cm`) bắt buộc dùng **bảng tham chiếu ngang `16:9` đa góc nhìn** (`Front / 3/4 / Side Profile / Back` + `group_scale` khóa tỷ lệ chiều cao — **cấm dùng ảnh dọc `9:16` hoặc ảnh đơn 1 góc dễ trôi mặt/tỷ lệ**).
   - Ngay khi `EP_XX/refs/` đủ ảnh theo `refs_manifest_XX.json`, xuất `refs_contact_sheet_*.jpg` để soi 100% chi tiết (trang phục thật trên Ref, mang giày/tất hay chân trần, nơ tóc Ruby bên trái/phải, hướng bếp/cửa/vòi nước).
   - **Tiết kiệm credit:** Nếu ảnh Ref đã đẹp nhưng lệch nhẹ chi tiết bất đối xứng hoặc trang phục so với nháp → **sửa ngược kịch bản `kb_XX.md`, `tag_registry_XX.md` và `continuity_ledger_XX.md` khớp 100% pixel ảnh Ref thật** (chấm dứt lỗi bàn giao cũ viết tạp dề vàng/đồ ngủ trong KB nhưng ảnh Ref mặc romper ếch xanh!). Cắt sẵn góc đơn sạch vào `EP_XX/refs_single/` và khóa `00_visual_truth_XX.md`.

2. **Cổng Kiểm Duyệt Raccord, Vật Lý Hoạt Hình & Bù Cảnh Cầu Nối TRƯỚC Khi Viết Prompt (`Pre-Prompt Continuity & Bridge Gate`):**
   - Rà toàn bộ cú cắt `001 → NNN` trước khi viết `image_XX.md` và `video_XX.md` để chặn 4 nhóm đứt mạch:
     1. **Nhảy cóc vị trí / dụng cụ** (nhân vật đổi góc phòng hoặc lấy đạo cụ mới mà thiếu nhịp nhìn thấy / di chuyển hợp lý).
     2. **Đứt mạch trạng thái lấm bẩn (`Clean → Dusty → Wet/Sticky → Smeared → Cleaned`)** (vết bẩn trên mặt/áo Fin và mặt bàn phải tích lũy đúng nhân–quả qua `continuity_ledger_XX.md`, không tự biến mất trước cảnh lau dọn và không mang đạo cụ giả định từ `SCEN_A` về thực tại!).
     3. **An toàn Trẻ nhỏ (`Kids & Family Policy-Safe`):** Chỉ dùng vật liệu sinh hoạt vô hại gây hài (*bột đường, socola, bọt tắm, bùn vườn, giấy lau, bọt biển, chổi mềm*); **tuyệt đối cấm** dao sắc, lửa, ổ điện hở, hóa chất tẩy rửa độc hại hay la mắng bạo lực.
     4. **Lệch tỷ lệ chiều cao & trang phục so với Ref** (`Fin 85 cm` luôn cần ghế đẩu khi đứng cạnh đảo bếp cao `90 cm`, thấp hơn tay nắm cửa SUV `95 cm`).

3. **Khóa Bộ Ba Hồ Sơ Nền Bước 3 (`kb_XX.md` + `continuity_ledger_XX.md` + `edit_plan.json`):**
   - Tách bạch rõ nhãn loại cảnh trong `kb_XX.md`:
     - `[REAL]` (mạch truyện chính) · `[TEACH]` (Fin/nhân vật nhìn ống kính dạy 2 cụm cấu trúc câu có chữ tiếng Anh chuẩn) · `[QUIZ_BOARD]` (bảng hỏi tương tác A/B) · `[SCEN_A]` (tình huống giả định sai ngắn 2–3 cảnh) · `[VOCAB_CARD]` & `[CTA]` *(tùy chọn theo chế độ `HYBRID_54` hay `FULL_AI_60`)*.
   - `edit_plan.json` quyết định minh bạch cảnh nào đi đơn (khuyến nghị `8s` 1 cú máy khớp thực tế Omni) hoặc gộp đa cú máy (`002-003` `10s`, chỉ dùng khi `<= 2` nhân vật), đảm bảo `<= 7` tổng thẻ (`<= 6` thẻ gốc non-storyboard) và `0` thẻ `@group_scale`, vượt `--mode ledger` và `--mode edit_plan` với `0 lỗi`.
   - Trong `image_XX.md`, dòng `Props:` chỉ liệt kê đạo cụ thực sự có trong khung hình (cấm copy danh sách cả hồi).

4. **Xuất Mặc Định Ảnh Sản Xuất Đơn Khung + Video Sản Xuất Ở Bước 4 & Hậu Kiểm 4 Tầng:**
   - Xuất đồng bộ `image_XX.md` (`001 |` .. `NNN |`) và `video_XX.md` (+ `video_prompts_seedance_XX.md`), chạy `audit_gate.py` đạt **`0 errors`** (chặn cứng lỗi cắt cụt chuỗi JSON, rò placeholder, lặp `@tag`, nối đuôi `@using_`, chữ tiếng Việt lọt vào khung hình).
   - Khi nhận file render trong `EP_XX/image/` và `EP_XX/video/`: chạy `make_review_sheet.py` xuất bảng duyệt `0.5s`, **xem + nghe trực tiếp `.mp4`** (kiểm khẩu hình tiếng Anh A1–A2, phát âm rõ chữ, không hụt âm cuối, đúng chính tả chữ trên bảng `[TEACH]`/`[QUIZ_BOARD]`) và phân loại 4 tầng (`MISNAMED / UNUSABLE_100% / PARTIAL_RESCUE / USABLE_CLEAN`).

---

## 3. Kỷ Luật Vận Hành Chung & Nâng Cấp Thực Chiến (`v7.8.1-FWW` từ `EP_26`)
- **Nhịp kịch bản giữ chân người xem (`EP_27+`):** Đẩy sự cố hài đầu tiên vào cảnh `004–005` (`~15–20s`); chèn 1 nhịp **suýt bị phát hiện (`near-miss cameo`)** ở giữa Hồi II (`~015–018`) để tránh Fin độc diễn quá 15 cảnh liên tục; rút gọn Hồi IV còn `6–7` cảnh và kết bằng **1 cú gag callback nhỏ dễ thương (`Button Gag`)**.
- **Khóa tỷ lệ đạo cụ khổng lồ (`@props_scale_epXX`):** Với mọi đạo cụ cỡ lớn xuất hiện `>= 8` cảnh, bắt buộc tạo 1 ảnh Ref `16:9` độ phân giải gốc đặt Fin (`85 cm`) đứng cạnh đạo cụ đúng tỷ lệ `cm` + ghi số đo `cm` cố định theo từng giai đoạn trong prompt.
- **Vệ sinh từ khóa chống chặn nhầm trên Flow / Imagen / Veo:** Tuyệt đối cấm viết `barefoot`, `bare toes`, `bare feet`, `sleeveless`, `chubby`, `3yo`, `shoot`, `blast`, `slam`, `slap`, `slapstick`, `fireworks`, `volcanic`, `erupt` trong prompt có trẻ nhỏ.
- Giữ phiên điều phối gọn sạch trong **Smart Zone (~40% context)**: tách rõ 3 pha (`Research/Audit → Planning → Batch Implementation`), luôn tạo `contact_sheet` khi duyệt/đổi tên nhiều ảnh hoặc video thay vì đoán tên file.
- Lưu bản cũ vào `EP_XX/archive/` hoặc `alternates/` trước khi ghi đè; giữ trạng thái `render review pending` trong `pipeline_state.json` cho tới khi người dùng duyệt sản phẩm render thực tế.

---

## 4. Google Flow & `Studio Director v5.15` — Tóm Tắt Luật Cứng (toàn văn: `references/flow_studio_director_agent.md` Phụ lục A + `STUDIO_DIRECTOR_AGENT_GUIDE.md`)

**Bắt buộc đọc toàn văn Phụ lục A trước mọi thao tác render/tải/upscale.** Tóm tắt không thay thế toàn văn:
1. **Ảnh = `0 credit`:** `🍌 Nano Banana 2.1` · `Image · 16:9 · x1`; không dừng vì banner `low credits` của video.
2. **Video:** cấm `Veo 3.1 Fast`, `Veo 3.1 Quality`, `Omni 1.1 Flash`, `Veo Extend`. Chủ lực `Omni Flash 1.2` (`Draft 360p` → `720p` → `Upscale`; lỗi nhỏ dùng `Refine`/`Extend`); tiết kiệm `Veo 3.1 Lite` (Ingredients chỉ khi `8s`).
3. **Luôn chạy `fww_autopilot.py export-flow --ep-dir EP_XX`** sau khi gate `0 errors` (tự báo lỗi nếu vượt `7` ref); nhập/kiểm file render bằng `verify-render` / `ingest-render` (`ffprobe` + `dHash`). Cấm gửi prompt dài qua tin nhắn subagent.
4. **Ingredients:** cấm auto-upload filechooser trên `flow.google.com`; `veh_` gán `fixed` thủ công; cấm đính kèm `group_scale_*` / `props_scale_*` vào cảnh.
5. **Wave 5 cảnh song song** sau pilot `001–004`; xóa trắng ô prompt sau mỗi đợt; lưới Flow xếp mới nhất lên đầu — đối chiếu nội dung trước khi đặt tên `NNN.jpg`.
6. **Tải `4K` tuần tự**; gặp `"Upscaling failed!"` → tải `1K` + `fww_upscale.py` (`3D_KEYFRAME_ESRGAN` cho `image/`; `REFERENCE_SAFE` cho `refs/`/`refs_single/`, cấm AI SR).

---

## 5. DT Flow Auto MCP (`v4.44`) — Quy Tắc Điều Khiển Qua Cổng Cục Bộ

- **Endpoint:** `http://127.0.0.1:8770/mcp` (hoặc REST `/api/call` khi chạy `python -B E:\DT_Flow_Auto\flow-auto\mcp\flow_mcp.py --http`, dải cổng `8770–8773`).
- **Luôn gọi `flow_status` trước:** Xác nhận `extension_connected`, đúng `project`, kiểm tra `credits`, `dialog`, `ui_changes`, chỉ dùng model không có `retire` (`Nano Banana 3` / `2.1` cho ảnh `0 credit`, tránh `Nano Banana Pro` ngừng 22/12; `Omni 1.2 Flash` / `Veo 3.1 - Lite` cho video).
- **Cú pháp & Chế độ:** Đọc `flow_prompt_guide` trước lần chạy đầu; tách prompt bằng dòng trống, mở đầu `TÊN |`, tránh tên trùng/lồng nhau. `MODE: frames` bắt buộc `START:` và cấm `REF:`/`@tên`; `MODE: extend` bắt buộc `FROM:`; dùng `@tên` khi có `>= 2` nhân vật. Dùng `on_duplicate="rename_old"` khi chạy lại để không treo hộp thoại.
- **Sửa cục bộ 0 credit (`v4.44`):** Với ảnh lỗi nhỏ, gọi `flow_scan_objects` trước để lấy đúng tên vật thể + tọa độ → gọi `flow_edit_image` (hoặc khối `EDIT:` + `TARGET:`); sau mỗi lần sửa phải scan lại trước lần sửa kế tiếp.
- **Chạy lô & quản lý:** Dùng `flow_run(..., wait=false)` theo dõi bằng `flow_job` (`parallel` 3–5). Quản lý thư viện bằng `flow_rename`, `flow_favorite` (tự thả ♡ sau Auto-QC), `flow_trash` (hỏi trước). Dùng `flow_control(dismiss_dialog | reload_tab | stop_now | cancel_download)` và `refresh=true` khi lưới chưa cập nhật *(cấm `reload_tab` lúc đang tạo ảnh)*.
- **Chi phí & chờ người dùng:** Hỏi xác nhận trước lô video lớn hoặc tải video `4K` (`50 cr/video`). Lô ảnh lớn tải `1K` → ♡ → `flow_download(all_favorites=true, image_quality="2K"|"4K")`. Dừng báo người dùng thao tác trên Chrome khi `waiting_for_favorite_choice` có dữ liệu hoặc gặp hộp bản quyền video.