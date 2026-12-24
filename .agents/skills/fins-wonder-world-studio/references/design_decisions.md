# Quyết Định Thiết Kế Hệ Thống (`FIN'S WONDER WORLD` & `KID-SONG STUDIO` — v7.8 Upgrade)

Tài liệu này chốt các quyết định thiết kế kỹ thuật & vận hành rút ra từ phản biện 200 câu trên dữ liệu thật `EP_26..EP_40` (Finn) và `EP_00..EP_02` (Kid-song).

---

## 1. Định Nghĩa Chất Lượng, Phân Cấp Lỗi & Trách Nhiệm
- **Định nghĩa "Đạt" có thể kiểm bằng máy + người:** Một sản phẩm chỉ đạt khi vượt qua:
  1. **Gate Cấu Trúc & Ngữ Nghĩa (`audit_gate.py` `0 errors`):** Đúng schema, `edit_plan` khớp 1:1 `video`/`seedance`/`thoai`/`song_sheet`, tốc độ thoại `<= 2.5 từ/s`, lề đuôi `>= 1.2s`, `0` từ khóa `flow_child_filter_avoid_words`, `<= 7` tổng thẻ ref.
  2. **Spec Kỹ Thuật (`verify-render` / `ffprobe`):** Đúng tên file `001.jpg` / `001.mp4` (`0 MISNAMED`), đúng tỷ lệ `16:9`, đồng nhất độ phân giải, có luồng audio, không bị `STALE_RENDER` (ảnh/video cũ hơn prompt).
  3. **QC Nội Dung (`Auto-QC` P1 + Người duyệt ca bị đánh cờ):** Không nhân bản nhân vật/đạo cụ, không cắt cụt âm cuối/nói lắp, đúng bất đối xứng nhận diện (nơ hồng bên trái giải phẫu của Ruby), không chữ rác trên hình, an toàn trẻ nhỏ 100%.
- **Phân tầng "Đủ tốt để đăng" vs "Hoàn hảo":**
  - **Lỗi chặn cứng (`UNUSABLE_100%` — bắt buộc sửa/render lại):** Nhân bản nhân vật/đạo cụ chính, sai nhân vật hoặc mất đạo cụ trung tâm, hụt âm cuối/nói lắp không cắt được, chữ `[TEACH]`/`[QUIZ_BOARD]` sai chính tả, vi phạm an toàn trẻ em, đảo ngược mặt/kẹp nơ sai trong cảnh cận mặt.
  - **Lỗi cứu 0 credit (`PARTIAL_RESCUE`):** Bịa hành động ở đuôi clip sau khi đã nói xong (trim tại out-point), viền đen/nhãn góc nhỏ (crop 3–5% hoặc `delogo`), lỗi 1–2 chi tiết nhỏ trên ảnh (`flow_scan_objects` + `flow_edit_image` 0 credit).
  - **Lỗi nhẹ chấp nhận được (`USABLE_CLEAN` khi người dùng/QC bỏ qua):** Chi tiết nền nhỏ ít ảnh hưởng trẻ 1–5 tuổi (nhãn nhỏ `"22 cm"` đã được duyệt ở EP_33 `037-038`, tiểu tiết hậu cảnh xa).
- **Ưu tiên Pareto Top-3 (giảm nhiều công người nhất):** (1) Chặn nhân bản nhân vật (clip đơn `8s`, `<= 2` người), (2) Chặn hụt/lắp âm (`<= 2.5 w/s`, lề `>= 1.2–1.5s`, Auto-QC Whisper), (3) Chấm dứt đổi tên thủ công & lệch spec (`job_name` tất định + `ingest-render` + `ffprobe`).
- **Ranh giới trách nhiệm:**
  - *Agent:* Điều phối công cụ, biên dịch nội dung theo hợp đồng, chạy gate/verify-render; không tự ý gắn mác `approved`.
  - *Gate & Verify (`audit_gate.py`, `verify-render`):* Chặn 100% lỗi cấu trúc, tốc độ thoại, lọc từ cấm, spec kỹ thuật, khớp timeline.
  - *Người dùng:* Chốt hướng sáng tạo (`decisions_XX.md`), duyệt ca bị Auto-QC gắn cờ nghi ngờ, xác nhận chi tiêu lô video/4K lớn và ký duyệt xuất bản cuối.

## 2. Thứ Tự Ưu Tiên, Canon & Vòng Đời Luật (Sunset)
- **Hai tầng ưu tiên thống nhất:**
  - *Tầng Quy chuẩn Series:* `audit_gate.py` + `*_canon.json` **>** `project_lock.md` **>** `AGENTS.md` **>** `SKILL.md` **>** `references/*_agent.md` & `output_formats.md` **>** `templates_v7/` **>** tài liệu lý thuyết (`cinema-critic-studio/`, `ai_film_production_v7_8_kit/`).
  - *Tầng Hồ sơ Tập:* `decisions_XX.md` **>** Canon Series **>** Master Audio (`song_sheet`/`beat_map`, riêng Kid-song) **>** Ref đã duyệt (`refs/`, `00_visual_truth`, `tag_registry`) **>** `idea` **>** `kb` + `ledger` + `thoai` **>** `edit_plan` **>** prompts.
- **Quy tắc chuẩn hóa thuật ngữ & tránh xung đột:**
  - `flow_child_filter_avoid_words` (`barefoot`, `sleeveless`, `3yo`, `chubby`, `slapstick`...) bị cấm hoàn toàn ở prompt ảnh/video/ref; thay bằng `"young toddler boy"`, `"strap-shoulder romper"`, `"Physical Comedy"`.
  - Giới hạn ref thống nhất: tối đa `<= 7` tổng thẻ tham chiếu đính kèm trong `video_XX.md` (bao gồm `@001` + thẻ gốc), `<= 6` thẻ gốc trong `video_prompts_seedance_XX.md` (`non_storyboard`), `<= 3` cho `Veo 3.1 Lite`, `0` thẻ `@group_scale_*`/`@props_scale_*`.
  - Lề đuôi thoại thống nhất: tối thiểu `1.2s` (gate kiểm theo mốc kết thúc thực & ước lượng từ số từ), khuyến nghị `1.5s`.
  - Định dạng `image_anchor` thống nhất là `"NNN.jpg"` (hoặc `.png`) trong `shots[]`.
  - Hồ sơ `HYBRID_54` chính thức công nhận biến thể `REAL_CONTINUOUS_54` (100% `[REAL]` lồng ghép ngữ pháp/từ vựng tự nhiên như `EP_32–EP_40`).
- **Quy tắc dọn Context & Sunset:**
  - Chỉ nạp tài liệu khâu đang làm; bộ lý thuyết cũ (`ai_film_production_v7_8_kit/`, `cinema-critic-studio/06, 09` có ví dụ `AEGIS`/sci-fi) tách khỏi danh sách nạp bắt buộc hàng ngày.
  - Chỉ nâng bài học lên canon series khi lỗi lặp lại `>= 2` tập hoặc được người dùng duyệt; mọi luật mới trong `audit_gate.py` bắt buộc kèm ca test dương/âm `pytest`.

## 3. Thiết Kế Theo Hành Vi Thật Của Model & Vận Hành Flow
- **Thích nghi đầu ra thực tế `Omni Flash 1.2` (`1280×720 · ~8.04s`):**
  - Ưu tiên **clip đơn `8s`, tối đa `<= 2` nhân vật đọc được** (tránh clip gộp 2 cú máy nhiều nhân vật vốn sinh phần lớn lỗi clone ở `EP_31–34`).
  - Lên sẵn `out-point` cắt đuôi trong `edit_plan.json` để triệt tiêu hành động thừa ở `1.5–2s` cuối; nếu thiết kế `10s`, giữ thoại kết thúc gọn và sẵn sàng trim hoặc dùng `Extend`/`Refine`.
  - Chuẩn đầu ra dựng cuối `1080p` / `4K` chuẩn hóa bằng **upscale cục bộ RTX 5060** (`fww_upscale.py` / `Real-ESRGAN` + FFmpeg) thay vì tải `4K` trên Flow để né lỗi `"Upscaling failed!"` và `reCAPTCHA`.
- **Vệ sinh Prompt & Tài sản:**
  - Dòng `**Props:**` chỉ liệt kê đạo cụ thực sự xuất hiện trong khung hình cảnh đó; dùng trực tiếp `refs/` + ảnh sản xuất đầu cảnh (`@001`) cho I2V.
  - Khóa từ vựng camera bằng mô tả góc/chuyển động quang học (`push-in`, `orbital tracking`, `low eye-level`) và 4 preset `Cinema v2` (Kid-song), cấm danh từ thiết bị (`dolly`, `crane`, `tripod`, `gimbal`).
  - Dùng `flow_edit_image` (`0 credit`) cho lỗi cục bộ nhỏ thay vì render lại cả ảnh từ đầu; dùng `N-best` (2–3 biến thể khi `0 credit` cho cảnh phức tạp ở P1).
- **Quản trị trạng thái & chứng cứ QC:**
  - `verify-render` đối khớp `pipeline_state.json` với đĩa thật; không xóa raw media khi chưa trích xuất metadata/nhãn QC (`qc_labels.json` ở P1) để bảo toàn lịch sử hiệu chỉnh.

## 4. Kiến Trúc Riêng Kid-Song & Lộ Trình P1–P3
- **Kid-song Music-First (`EP_01+`):**
  - `song_sheet_XX.md` (+ `beat_map_XX.json` ở P2) là nguồn sự thật thời gian; `edit_plan.json` bắt buộc cộng khớp tổng thời lượng bài hát và không vắt qua ranh giới section.
  - Chuẩn nhịp cắt `ASL` mục tiêu `3.5–6.0s/cảnh` cho nhạc `16:9` (cảnh báo khi đẩy nhanh kiểu `2.5s` như `EP_02` trừ khi chủ đích Shorts/Zack D.); không dùng `MODE: frames` ép cắt 3 cú máy trong `6s`.
  - Nhân vật cố định `@char_ben` (`85 cm` tóc xoăn cam) & `@char_jack` (`76 cm` romper đỏ), chế độ mặc định `LEAD_DUO`; mọi tập mới phải đóng băng thiết kế nhân vật (`Checkpoint 1`) trước Bước 3.
- **Lộ trình kế tiếp (chờ người dùng duyệt sau P0):**
  - **P1 (Đo được):** Xây bộ Auto-QC cục bộ RTX 5060 (Whisper WER/hụt âm, đếm người, DINOv2 so mặt `refs/`, OCR chữ rác, optical flow đuôi clip, VLM checklist) + hiệu chỉnh ngưỡng trên `EP_35`.
  - **P2 (Một nguồn sự thật):** Tách lõi `studio_core` dùng chung Finn + Kid-song; chuyển sang `scene_graph.json` + Prompt Compiler (bỏ viết tay 5–6 lần); `beat_map` bằng `librosa` + tái sử dụng điệp khúc/Blender layout cho Kid-song.
  - **P3 (Tối ưu):** Thử nghiệm tách audio (TTS + ASR + Rhubarb lip-sync hậu kỳ) và A/B test prompt template trên golden set.
  - **P3-Telemetry (Hoãn có điều kiện — Vòng lặp Hậu Phát Hành Cloud OAuth `L-06`):** Sidecar tách rời (`n8n` hoặc Python OAuth job) đọc `YouTube Analytics API` (`CTR`, `AVD`, `First-30s Retention` kiểm chứng thực nghiệm nhịp hài cảnh `004–005` & cameo `015–018`) → con trỏ Google Sheets → node lọc ngưỡng `0 token` bắn cảnh báo Telegram chỉ khi tập mới tụt `> 15%` so với trung vị 5 tập gần nhất ở mốc `T+48h` / `T+7d`. **Ranh giới cứng:** cấm đưa `n8n` vào lõi sản xuất local GPU `EP_XX`; chỉ kích hoạt khi (1) xong `P2` hoặc có `>= 10` tập `v7.8/v7.9` đã phát sóng, (2) cấp khóa OAuth `yt-analytics.readonly` ngoài Git/chat, và (3) tắt `n8n` Instance-level MCP trong các phiên biên kịch/prompt sáng tạo.

## 5. Cập nhật v7.9 (2026-12-16) — sau khi người dùng duyệt P1
- **Hai luồng video tách bạch** (`references/video_production_modes.md`): `start_frame` mặc định; `start_end_frame` (Flow `MODE: frames`, `START`+`END`, 1 shot liên tục, cùng bối cảnh, `<= 2` nhân vật, không ref) chỉ dùng có chọn lọc. `suggest-video-modes` đề xuất theo luật; gate + `export-flow` + `verify-render` kiểm cả hai luồng.
- **Auto-QC cục bộ RTX 5060** tại `E:\studio_core\auto_qc` (Whisper verbatim, YOLO đếm người, CLIP so mặt với `refs/`, EasyOCR, viền/vignette, crossfade/ghost, chuyển động đuôi); ngưỡng hiệu chỉnh trên nhãn người thật `EP_32/EP_33` → `qc_thresholds.json`. Người chỉ duyệt ca `FLAGGED`.
- **Trạng thái tập do script ghi**: `sync-state` đồng bộ `pipeline_state.json` với đĩa (không bao giờ tự gắn `approved`).
- **Seedance được biên dịch** từ `video_XX.md` (`compile-seedance`) thay vì viết tay lần hai.
- **Git** cho cả hai workspace (media bị loại trừ bằng `.gitignore`).

## 6. Kinh Tế Học Token, Ngữ Cảnh Nén & Cách Ly Khóa Bí Mật (`v7.9` Governance — 2026-12-21)
- **Phân tầng 3 lớp `L0 / L1 / L2` & Luật `3-Strike Compile-Down` (`L-02`):** `L0` (`$0` token — Python CLI/Gate/GPU Auto-QC cục bộ) > `L1` (`1 turn`, `0 tool` LLM hẹp trên đầu vào đã được `L0` gọt sạch) > `L2` (Agent đa bước cho sáng tạo kịch bản/đạo diễn, xử lý sự cố bất định và xây dựng công cụ `L0`). Mọi thao tác cơ học phải giao `L2` lặp lại theo cùng một logic `>= 3` lần đều phải ghi `lessons_XX.md` và biên dịch xuống `L0` (như `compile-seedance`, `sync-state`, `pack-context`).
- **Tiền nén ngữ cảnh (`pack-context`) & `0-Token Gatekeeper` (`L-01`, `L-03`):** Dùng `fww_autopilot.py pack-context --ep-dir EP_XX` để nạp nhanh khóa Canon theo pha + hồ sơ Tầng 3 phi rỗng (tự ẩn template rỗng & quyết định `SUPERSEDED`); dùng `verify-render --gatekeeper` kết hợp `auto_qc_XX.json` để nuốt trọn các cảnh `AUTO_PASS` ở `L0`, cấm dùng hội thoại Agent poll tiến độ render hay rà từng cảnh sạch.
- **Ngân sách bề mặt MCP (`MCP Surface Budget`, `L-04`):** MCP bật thường trực trong workspace phải gọn `<= 10` tools chuyên biệt (như `muse2api` 7 tools); các MCP chuyên ngành (`DT Flow Auto`, `Tripo`) chỉ gọi theo đúng pha/nhu cầu; cấm cắm thường trực các instance-level MCP phơi hàng chục tools (50+ tools) gây "thuế ngữ cảnh" ăn mòn `Smart Zone (~40% context)`; ưu tiên bọc thao tác lặp thành subcommand CLI trong `fww_autopilot.py` (`0` schema token khi nhàn rỗi).
- **Cách ly khóa bí mật `Zero-Trust` (`L-05`):** Cấm dán trực tiếp API key, BotFather token, `hatch_sess` cookie hay private key vào khung chat AI hoặc file hồ sơ `EP_XX`; chỉ cấu hình qua `.env` (đã khóa trong `.gitignore`), cổng quản trị cục bộ (`127.0.0.1:8090/login.html`) hoặc `credential_id`. Được cưỡng chế tự động ở `L0` qua kiểm tra `SECRET LEAK` (có tự động che đuôi khóa `[REDACTED]`) trong `audit_gate.py`.
