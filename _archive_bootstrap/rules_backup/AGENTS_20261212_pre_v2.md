# Quy Trình Cố Định Sản Xuất Series Hoạt Hình AI Nhiều Tập — `FIN'S WONDER WORLD` (`v7.8-FWW` Production-Still + Video System)

Quy tắc này tự động kích hoạt cho mọi phiên làm việc trong workspace `E:\Finn` và các thư mục tập phim `EP_XX`. Hệ thống kết hợp **100% kỷ luật kiến trúc & cổng kiểm định `v7.8`** (`.agents/skills/fins-wonder-world-studio/`, `cinema-critic-studio/05_short_and_animation_branch.md`, `ai_film_production_v7_8_kit/`) với **Chuẩn Đầu Ra Mặc Định Ảnh Sản Xuất Đơn Khung `16:9` + Video Sản Xuất `1920x1080`** phục vụ mô hình kinh doanh kênh **`Fin's Wonder World`** (`@FinsWonderWorld8888` — *3D Stylized Family Slapstick + Slow English A1–A2*).

---

## 0. LUẬT CỨNG KHỞI ĐẦU MỌI PHIÊN LÀM VIỆC — BẮT BUỘC ĐỌC HỆ THỐNG TRƯỚC KHI SẢN XUẤT (`ZERO-IMPROVISATION PROTOCOL`)

> **NGUYÊN TẮC BẤT DI BẤT DỊCH:** Mọi sản phẩm bàn giao (ý tưởng, kịch bản, thoại, bảng tag, prompt ảnh/video, kế hoạch dựng, QC render, gói YouTube/Shorts) **PHẢI sinh ra từ cấu trúc hệ thống, quy chuẩn và cổng kiểm duyệt** — **TUYỆT ĐỐI CẤM** làm qua loa, tự phát, đoán khuôn mẫu theo trí nhớ hay bỏ tắt bước đọc tài liệu chuẩn.

Ngay khi bắt đầu **mỗi phiên làm việc mới** (trước khi tạo/chỉnh sửa bất kỳ file sản phẩm nào), Agent **BẮT BUỘC** thực hiện đủ 3 tầng đọc nạp chuẩn sau:

1. **Tầng 1 — Quy tắc & Bản đồ Hệ thống Cốt lõi (Bắt buộc đọc ở mọi phiên sản xuất):**
   - `E:\Finn\AGENTS.md` *(tự động nạp — đối chiếu toàn bộ luật cứng)*
   - `.agents/skills/fins-wonder-world-studio/SKILL.md`
   - `.agents/skills/fins-wonder-world-studio/fww_canon.json`
   - `.agents/skills/fins-wonder-world-studio/references/project_lock.md`
   - `.agents/skills/fins-wonder-world-studio/references/output_formats.md`
   - `.agents/skills/fins-wonder-world-studio/references/system_operation_guide.md`

2. **Tầng 2 — Quy chuẩn Chuyên môn & Quy chiếu Kiểm duyệt theo Đúng Khâu Đang Thực Hiện (Bắt buộc đọc trước khi viết/duyệt khâu đó):**
   - *Bước 1–2.5 (Ý tưởng, Ref, Tài sản):* `references/idea_agent.md` · `references/ref_image_prompts.md` · `ai_film_production_v7_8_kit/05_script_driven_ref_architecture_v77.md`
   - *Bước 3 (Kịch bản, Thoại, Continuity, Edit Plan):* `references/script_agent.md` · `cinema-critic-studio/05_short_and_animation_branch.md` · `cinema-critic-studio/06_critic_evaluation_rubric.md` · `ai_film_production_v7_8_kit/06_bridge_gate_dual_track_and_4tier_qc_v78.md`
   - *Bước 4 (Prompt Ảnh & Video):* `references/prompt_agent.md` · `references/direct_video_agent.md` · `references/templates_v7/` *(đối chiếu cấu trúc mẫu chuẩn)*
   - *Bước 4.5 (Render Google Flow / Studio Director / Upscale):* `references/flow_studio_director_agent.md` · `E:\Finn\STUDIO_DIRECTOR_AGENT_GUIDE.md` · `E:\Finn\FFmpeg_Upscale_Handbook_VI.md`
   - *Bước 5 (Hậu kiểm QC 4 Tầng & Đóng gói):* `cinema-critic-studio/09_render_qc_ref_architecture_and_dual_track_v78.md` · `cinema-critic-studio/CRITIC_SYSTEM_PROMPT.md`
   - *Nhánh Shorts (`short_video_pj/`):* `short_video_pj/SHORTS_STYLE_BIBLE.md` · `short_video_pj/POST_PRODUCTION_PLAYBOOK.md`

3. **Tầng 3 — Hồ sơ Trạng thái Tập Đang Làm (`EP_XX`):**
   - Khi làm việc trên một tập cụ thể `EP_XX`, bắt buộc đọc `EP_XX/pipeline_state.json`, `EP_XX/00_visual_truth_XX.md`, `EP_XX/tag_registry_XX.md`, `EP_XX/continuity_ledger_XX.md`, `EP_XX/decisions_XX.md` và `EP_XX/lessons_XX.md` (các file đã tồn tại) để khóa đúng ngữ cảnh và tránh lặp lỗi cũ.

**Cổng Xác Nhận & Kiểm Duyệt Đầu Ra Bắt Buộc:**
- **Báo cáo nạp chuẩn đầu phiên:** Trước khi xuất sản phẩm đầu tiên của phiên mới, ghi nhận ngắn gọn danh sách tài liệu quy tắc/quy chuẩn/quy chiếu kiểm duyệt đã đọc.
- **Không vượt cổng = Không bàn giao:** Mọi file sản xuất tạo mới/chỉnh sửa phải vượt qua bộ kiểm định tự động (`audit_gate.py` / `fww_autopilot.py gate-check`) đạt **`0 errors`** và đúng chuẩn `output_formats.md` trước khi báo hoàn thành.

---

## 1. Kiến Trúc Thư Mục & Tên File Bắt Buộc (`100% v7.8 File Loyalty`)

- **Vệ sinh đường dẫn (`Path Hygiene`):** Tuyệt đối đặt tên thư mục/file bằng **ASCII sạch + dấu gạch dưới `_` hoặc gạch nối `-`**, mã cảnh **3 chữ số (`001..NNN`)**, cấm dấu tiếng Việt, cấm khoảng trắng, cấm dấu `+` rời rạc (`002-003.mp4` thay cho `02+03.mp4`) và cấm sai chính tả (`image/`, `video/`, `refs/`, `refs_single/`).
- **Cấu trúc chuẩn mỗi tập `EP_XX/`** (bắt đầu sản xuất mới từ `EP_26/` trở đi; `EP_00_MASTER_REFS/` là kho Ref chuẩn gốc của gia đình Fin):
  - **Quản trị & Kiểm vết:** `pipeline_state.json` · `decisions_XX.md` · `lessons_XX.md` · `qc_notes_XX.md` · `overview_XX.html`
  - **Tài sản & Visual Truth:** `tag_registry_XX.md` (6 cột có `Grid`) · `ref_prompts_XX.md` (chỉ tài sản `[NEW]`) · `refs/` · `refs_single/` · `refs_manifest_XX.json` · `00_visual_truth_XX.md`
  - **Kịch bản & Kế hoạch dựng:** `idea_XX.md` · `kb_XX.md` · `thoai_XX.md` *(BẮT BUỘC định dạng raw tối giản: `001 | Nhân vật: Lời thoại tiếng Anh` cách nhau 1 dòng trống — CẤM kẻ bảng Markdown, CẤM chèn cột dịch/số từ/timestamp)* · `continuity_ledger_XX.md` · `edit_plan.json`
  - **Đầu ra Sản xuất Mặc định (Bước 4):**
    1. **`image_XX.md` → xuất file ảnh sản xuất vào `EP_XX/image/001.jpg`..`NNN.jpg` (hoặc `.png`):** Mỗi cảnh là **1 ảnh đơn toàn khung ngang `16:9` (`5504×3072` / 4K)** mang header `001 |` .. `NNN |`, độ dài `< 2,400` ký tự, neo trực tiếp vào Ref gốc (`@char_`, `@env_`, `@veh_`, `@props_epXX_grid`), độ sâu chuỗi raccord `<= 2` bước (**tuyệt đối cấm nối đuôi `@using_01 -> @using_54`**).
    2. **`video_XX.md` (+ bản xuất 7 khối `video_prompts_seedance_XX.md` / `video_prompts/001.txt..NNN.txt`) → xuất file video vào `EP_XX/video/001.mp4`..`NNN.mp4` (hoặc clip gộp `002-003.mp4` khớp 1:1 `edit_plan.json`):** Video hoạt hình 3D `1920×1080` `16:9` sinh từ ảnh sản xuất (`@001`, hoặc `@002 @003` cho clip gộp đa cú máy `10s/15s`) + các Ref gốc (`<= 7` thẻ), đầy đủ câu chữ 100% (cấm cắt cụt dòng), đồng bộ khẩu hình tiếng Anh A1–A2 (`lip_sync` có mốc `t=X.Xs`, lề đuôi thoại `>= 1.2s–1.5s`, chỉ đạo giọng `3-Force Voice Trigger`).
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
   - `edit_plan.json` quyết định minh bạch cảnh nào đi đơn (`6s / 8s / 10s`) và cụm cảnh nào gộp đa cú máy (`002-003` `10s`, `030-032` `15s`), đảm bảo `<= 6` root tags/clip và `0` thẻ `@group_scale` trong prompt video — vượt qua `--mode ledger` và `--mode edit_plan` với `0 lỗi`.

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

## 4. Tư Duy Cứng Vận Hành Google Flow & `Studio Director v5.15` (`EP_28` Live Lessons + `STUDIO_DIRECTOR_AGENT_GUIDE.md`)

Mọi Agent sản xuất tập phim khi bước sang khâu xuất/render trên **Google Flow (`https://flow.google.com`)** hoặc công cụ **`Studio Director v5.15`** bắt buộc tuân thủ 6 nguyên tắc cứng sau (chi tiết đầy đủ tại `.agents/skills/fins-wonder-world-studio/references/flow_studio_director_agent.md` và `E:\Finn\STUDIO_DIRECTOR_AGENT_GUIDE.md`):

1. **Tạo Ảnh Tốn `0 Credit` — Cấm Ngập Ngừng Vì Cảnh Báo Credit Thấp:**
   - Tạo ảnh trên Google Flow dùng mặc định **`🍌 Nano Banana 2.1`** (tự fallback `Nano Banana Pro` → `Nano Banana 2 Lite`) và **tốn `0 Credits`**. Tuyệt đối không dừng luồng tạo ảnh khi thấy banner `low credits` của video!
   - Luôn khóa cứng cấu hình trên Flow UI: **`Image` (`🍌 Nano Banana 2.1`) · Khung ngang `16:9` · Số lượng `x1`** (`1 ảnh/lệnh`, cấm để `x2/x4` làm hao quota ảnh ngày gấp 4 lần).

2. **Khóa Model Video Đang Hoạt Động & Tiết Kiệm Credit Bằng `Draft 360p` / `Refine`:**
   - **CẤM GỌI 4 MODEL ĐÃ KHAI TỬ:** `Veo 3.1 Fast`, `Veo 3.1 Quality`, `Omni 1.1 Flash`, `Veo Extend`.
   - **Model Video Chủ Lực — `Omni Flash 1.2`:** Hỗ trợ `3–15s` (lưu ý giây `11–15` đắt gấp đôi credit; ưu tiên chia clip `6s / 8s / 10s`), tối đa **`7` ảnh tham chiếu**, khóa khung đầu `@001:start` (và `@001:end` khi cần). Quy trình chuẩn tiết kiệm gấp 3 lần credit: chạy **`Draft 360p` (`1 cr/s`)** kiểm chuyển động & khẩu hình → đạt mới bấm **`Approve & Render 720p` (`3 cr/s`)** → **`Upscale 1080p/4K`**. Nếu video chỉ lỗi 1 chi tiết nhỏ hoặc hơi cụt đuôi, ưu tiên dùng **`Refine` (V2V Edit)** hoặc **`Extend` (`3–10s`, `<= 3` refs)** thay vì xóa render lại từ đầu.
   - **Model Video Tiết Kiệm — `Veo 3.1 Lite`:** Chỉ `4 / 6 / 8s` (`720p`, `10 cr/clip`), tối đa `3` ảnh tham chiếu và **chỉ nhận Ingredients khi chọn đúng `8s`** (không có `Draft 360p`, `Refine`, `Extend`).

3. **Bắt Buộc Xuất Gói `export-flow` Trước Khi Render (Cấm Gửi Prompt Dài Qua Tin Nhắn Subagent):**
   - Ngay khi `audit_gate.py` đạt `0 errors` ở Bước 4, chạy lệnh:
     `python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py export-flow --ep-dir EP_XX`
   - Lệnh này tự động sinh 3 file sạch 100% không cắt cụt:
     1. `EP_XX/batches/flow_studio_director_images_XX.txt` (chuẩn `001 | <prompt>` cách nhau 1 dòng trống cho tab Batch Image của `Studio Director v5.15`, tự chạy pool **10 ảnh song song**).
     2. `EP_XX/batches/flow_studio_director_videos_XX.json` (chuẩn mảng JSON `[...]` có `@001:start`, `duration`, `dialogue` `~2.5 từ/giây`, `multi_shot_sequence` cho tab Batch Video của `Studio Director v5.15`, pool **5 video song song**).
     3. `EP_XX/batches/flow_browser_manifest_XX.json` (bản JSON sạch đã gỡ `(KB re-read: ...)` và chia sẵn từng `wave` 5 cảnh đồng bộ Ingredients để copy vào `<ArtifactDir>/browser_sandbox/references/` cho Browser Subagent đọc trực tiếp bằng `read_file` — chấm dứt 100% lỗi `MISSING_PROMPT_TEXT` do cắt tin nhắn).

4. **Quản Trị Ingredients Trên Flow — Cấm Auto-Upload FileChooser & Cấm Đính Kèm Bảng Thước Đo Vào Cảnh:**
   - Trên `flow.google.com`, Playwright `filechooser` bị chặn bởi `AUTH_REQUIRED`: **cấm thử upload tự động lặp lại gây tốn bước**. Luôn kiểm tra kho ảnh sẵn có trong `All projects` / dự án trước (tái sử dụng 6 Ref gốc gia đình Fin đã có sẵn) và chỉ nhờ người dùng kéo-thả 1 lần duy nhất 2–3 file `[NEW]` của tập (`env_XX_*.png`, `props_epXX_grid.png`).
   - Trong `Studio Director v5.15`, các tiền tố `char_`, `env_`, `props_`, `group_`, `unit_`, `creature_` tự nhận nhóm **`fixed`**; riêng `veh_` (`veh_01_family_suv`) phải kiểm tra gán nhãn `fixed` thủ công. **Tuyệt đối không đính kèm `group_scale_*` hoặc `props_scale_*` làm Ingredient trực tiếp khi sinh ảnh/video cảnh phim** (để tránh lọt vạch thước đo `cm` vào bối cảnh 3D; chỉ ghi kích thước `cm` bằng chữ trong prompt).

5. **Đa Luồng `5 Cảnh / Đợt` (`5-Concurrent Wave Dispatch`) Khi Chạy Trực Tiếp Trên `flow.google.com`:**
   - **Pilot 4 cảnh đầu (`001–004`)** để xác nhận đúng tỷ lệ chiều cao, trang phục và ánh sáng `~5500K`; ngay khi đạt, bắn cuốn chiếu từ `005 → NNN` theo **từng đợt `5 cảnh song song` (`Wave of 5`)** trong 1 lượt thao tác.
   - Gom các cảnh dùng chung bộ Ingredients (`char_fin + env_XX + props_epXX_grid`) vào cùng đợt để giữ nguyên thẻ đính kèm trên ô nhập, dán & bấm gửi liên tiếp 5 lệnh cho Flow tự render đa luồng ở hậu cảnh.
   - **Mẹo giao diện bắt buộc (`EP_28`):** Ngay sau khi bấm gửi lệnh cuối của đợt, **xóa trắng ô nhập prompt** để thanh soạn thảo thu gọn lại, không che khuất nút bấm của các thẻ ảnh bên dưới. Lưu ý lưới kết quả của Flow xếp **mới nhất lên đầu (`014 → 010`)**, bắt buộc đối chiếu nội dung/mã cảnh trước khi đặt tên file `NNN.jpg`.

6. **Tải `4K Upscaled` (`5504×3072`) Không Chặn Luồng (`Non-Blocking 4K Policy`) & Chuẩn Upscale Local GPU (`fww_upscale.py`):**
   - Thao tác tải `Download media → 4K Upscaled` trên Flow bắt buộc đi **tuần tự từng ảnh một** (chờ tải xong + nghỉ `3–4s` tự nhiên; cấm bấm chồng nhiều lệnh upscale cùng lúc).
   - Nếu Google Flow báo toast **`"Upscaling failed!"`** (`PUBLIC_ERROR_UNUSUAL_ACTIVITY` / giới hạn tốc độ reCAPTCHA) — hoặc để chạy batch 4K toàn tập không phụ thuộc web: **tải ngay bản `1K Original` (`1344×756`)** rồi chạy script cố định **`fww_upscale.py`** trên GPU local (`RTX 5060`, `Real-ESRGAN x4plus` → FFmpeg `flags=area,setsar=1` chuẩn `3840×2160` + hậu kiểm `ffprobe` + manifest CSV):
     `python .agents/skills/fins-wonder-world-studio/scripts/fww_upscale.py --input EP_XX/image --output EP_XX/image_4k_ai --preset 3D_KEYFRAME_ESRGAN`
   - **Quy tắc chọn preset bắt buộc (từ `FFmpeg_Upscale_Handbook_VI.md`):**
     - `EP_XX/image/` (cảnh sản xuất 3D): dùng `3D_KEYFRAME_ESRGAN` (đạt ~95% độ nét Flow AI 4K, `~6.4s`/ảnh, 0 credit, không reCAPTCHA) hoặc `3D_KEYFRAME_FFMPEG` (`Lanczos + unsharp 0.3`) khi cần chữa cháy CPU tức thì.
     - `EP_XX/refs/` & `refs_single/`: chỉ dùng `REFERENCE_SAFE` (`Lanczos` thuần PNG `rgb24`, **cấm AI SR / cấm `unsharp`** để không biến dạng mặt nhân vật). Luôn giữ thư mục ảnh gốc bất biến và ghi file tạm atomic trước khi đổi tên.
