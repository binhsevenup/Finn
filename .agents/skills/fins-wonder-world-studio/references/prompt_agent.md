---
name: fww-prompt-agent
description: Step 4 Default Production Image & Video Prompt Agent for FIN'S WONDER WORLD (v7.8-FWW). Outputs single-frame 16:9 production image prompts (image_XX.md -> EP_XX/image/001.jpg..NNN.jpg) and synchronized 1080p production video prompts (video_XX.md + video_prompts_seedance_XX.md -> EP_XX/video/001.mp4..NNN.mp4 or merged 002-003.mp4).
---
# DEFAULT PRODUCTION IMAGE & VIDEO PROMPT SKILL (`STEP 4 — FIN'S WONDER WORLD v7.8-FWW`)

Đầu vào: `kb_XX.md`, `continuity_ledger_XX.md`, `edit_plan.json`, `tag_registry_XX.md` và `00_visual_truth_XX.md` (đã qua Gate 2 với `0 errors`).
Đầu ra mặc định của hệ thống:
1. **`EP_XX/image_XX.md`** → Sinh bộ file ảnh sản xuất đơn khung `16:9` (`EP_XX/image/001.jpg`..`NNN.jpg`).
2. **`EP_XX/video_XX.md`** (+ bản 7 khối `EP_XX/video_prompts_seedance_XX.md` / `EP_XX/video_prompts/*.txt`) → Sinh bộ file video `1920×1080` (`EP_XX/video/001.mp4`..`NNN.mp4` hoặc clip gộp `002-003.mp4` khớp `edit_plan.json`).

---

## 1. COMPACT CHARACTER ANCHORS & VOICE LOCKS (DÙNG THỐNG NHẤT ĐỂ GIỮ `< 2,400` KÝ TỰ)

| Tag | Compact Appearance Anchor (chèn ở lần gọi đầu trong `Subject`) | Voice Direction (`3-Force Voice Trigger`) |
| :--- | :--- | :--- |
| `@char_fin` | `85 cm young cartoon boy, rosy round cheeks, huge dark-brown eyes, fluffy golden-blonde curls, green frog-print strap-shoulder romper` *(hoặc trang phục tập đã khóa trong Ref — cấm viết `3yo`, `chubby`, `sleeveless`, `barefoot`)* | `Bright high-register US toddler boy voice: curious, bouncy, earnest enthusiasm with expressive gasps and clear A1–A2 pacing` |
| `@char_ruby` | `115 cm 7yo girl, light freckles, wavy chestnut-brown hair with pastel pink bow on her left side, white puff-sleeve blouse under pastel pink daisy corduroy pinafore, white frilly socks, pink-white sneakers` | `Clear medium-high US young girl voice: warm, patient, encouraging big-sister tone with gentle cheerful inflection` |
| `@char_alex` | `130 cm 9yo boy, tousled warm brown hair, bright brown eyes, blue denim jacket over kelly-green dinosaur graphic tee, khaki shorts, blue-white sneakers` | `Lively medium-high US boy voice: playful, energetic, supportive older-brother cadence` |
| `@char_emma` | `167 cm mom, wavy honey-blonde shoulder-length hair, round glasses, lavender top under cream knit cardigan, pastel floral skirt, white sneakers` | `Warm medium-register US mom voice: affectionate, calm, reassuring melody with clear A1–A2 enunciation` |
| `@char_ben` | `180 cm dad, wavy chestnut-brown hair, trimmed beard, round black glasses, sage-green polo shirt, beige chinos, white sneakers` | `Warm resonant US dad baritone: gentle, good-humored, steady reassuring guidance with clear A1–A2 pacing` |

---

## 2. QUY TẮC VÀNG CHO `image_XX.md` (ẢNH SẢN XUẤT ĐƠN KHUNG `16:9`)

- **v7.9 — Khung cuối `NNNe |` (chỉ cho clip luồng `start_end_frame`):** viết như một **bản sửa** của `NNN.jpg` — câu mở bắt buộc *"Edit of NNN: same camera, same framing and lens, same lighting, same background."*, sau đó chỉ mô tả phần thay đổi (tư thế dừng, biểu cảm, vị trí đạo cụ, `<= 2` nhân vật như ảnh gốc). Không thêm nhân vật/đạo cụ mới, không đổi ô camera. `export-flow` tự gắn `REF: epXX_img_NNN`.
1. **Header `NNN |` + 1 dòng `< 2,400` ký tự:** Mỗi cảnh từ `001` đến `NNN` xuất đúng 1 khối `NNN |`, dòng dưới bắt đầu bằng `(KB re-read: kb_XX.md lines AAAA–BBBB | kb location: ...)`.
2. **Chấm dứt Daisy-Chain (`max_chain_depth <= 2`) & Khóa Tỷ Lệ Đạo Cụ Lớn & Vệ Sinh `Props:`:** Luôn gọi trực tiếp thẻ gốc (`@char_`, `@env_`, `@props_epXX_grid`, và `@props_scale_epXX` cho đạo cụ khổng lồ kèm số đo `cm` cố định). Dòng `**Props:**` chỉ liệt kê đạo cụ thực sự có mặt trong khung hình đó (cấm copy-paste toàn bộ đạo cụ cả hồi). Chỉ đính kèm tối đa 1 ảnh mốc cảnh trước (`@007`) khi cần giữ hình dạng đống bừa bộn phức tạp; tuyệt đối không nối `@001 -> @002 -> @003 -> @004`.
3. **Bộ Lọc Chống Chặn Nhầm Chính Sách Trẻ Em Trên Google Flow / Imagen / Veo (`EP_26 Lesson`):**
   - Trong mọi prompt ảnh & video có nhân vật trẻ nhỏ (`@char_fin`, `@char_ruby`, `@char_alex`), **tuyệt đối cấm viết**: `barefoot`, `bare toes`, `bare feet`, `sleeveless`, `chubby`, `3yo` (để ảnh Ref tự khóa ngoại hình!), và **cấm dùng động từ dễ nhầm bạo lực/cháy nổ**: `shoot`, `blast`, `slam`, `slap`, `slapstick`, `fireworks`, `volcanic`, `erupt` (đổi sang `pop upward`, `bounce`, `place quickly`, `gentle tap`, `playful comedy`, `confetti puffs`, `overflow`).
   - Kiểm tra đủ 4 điểm vi-raccord trước khi chốt prompt: (a) Chuyển vị trí Sàn ↔ Ghế đẩu, (b) Nguyên nhân rụng/rửa vết bẩn trên tóc & mặt, (c) Nhịp đặt đạo cụ cầm tay xuống, (d) Cô lập 100% `[SCEN_A]`.
3. **Xử lý 6 Nhãn Cảnh Chuẩn Xác:**
   - `[REAL]` & `[SCEN_A]`: Khung hình hoạt hình 3D sạch 100% không chữ (`Negative Prompt` cấm `text overlays, subtitles, captions`). Với `[SCEN_A]`, thêm ánh sáng viền mơ mộng nhẹ (`soft daydream vignette glow`) để khán giả nhận biết tình huống giả định.
   - `[TEACH]`: Nhân vật nhìn thẳng ống kính thân thiện, đặt câu mẫu hoặc khung công thức tiếng Anh (`"It looks like + [noun]"`) gọn ở vùng 1/3 dưới khung hình, viền đậm dễ đọc, `English text only, exact spelling, zero Vietnamese text`.
   - `[QUIZ_BOARD]` & `[VOCAB_CARD]`: Dùng `@env_ui_quiz_board` / `@env_ui_vocab_card` (`single`), không vẽ nhân vật người nếu thẻ KB ghi `Cast: —`, khóa chính xác chữ tiếng Anh trong ngoặc kép.
   - `[CTA]`: Nhân vật vẫy tay chào ấm áp kèm bộ icon 3D gọn ở góc dưới (`Like, Subscribe, Bell`).

---

## 3. QUY TẮC VÀNG CHO `video_XX.md` & `video_prompts_seedance_XX.md`
1. **Đồng bộ 1:1 với `edit_plan.json`:**
   - Nếu `clip_id` là `"001"` (`source_scenes: ["001"]`, `6s`): Header là `001 |`, trường `"references"` bắt đầu bằng `" @001 @char_... @env_..."` → file xuất `EP_XX/video/001.mp4`.
   - Nếu `clip_id` là `"002-003"` (`source_scenes: ["002", "003"]`, `10s`): Header là `002-003 |`, trường `"references"` bắt đầu bằng `" @002 @003 @char_... @env_..."`, chia 2 phần tử trong `shots[]` (`image_anchor: "002.jpg"` ở Shot 1, `image_anchor: "003.jpg"` ở Shot 2, cắt thẳng `"Straight cut."`) → file xuất `EP_XX/video/002-003.mp4`.
2. **Không bao giờ cắt cụt câu (`Zero Truncation`):** Viết trọn vẹn từng chuỗi JSON, không dùng `...` hay cắt cột bảng.
3. **Đồng bộ Khẩu hình & Lề Đuôi Thoại (tối thiểu `>= 1.2s`, khuyến nghị `1.5s`) & Tốc độ `<= 2.5 từ/giây`:** Ghi rõ khoảng giây nói (`t=0.5s–4.2s`) cho đúng người nói; nhân vật còn lại giữ miệng khép tự nhiên; nếu là `Off-screen` / `VO`, khóa `"Off-screen voice only — visible characters keep lips closed"` để AI không nhép miệng nhầm!
4. **Xuất Gói Chạy Đa Luồng Google Flow & `Studio Director v5.15` (`export-flow`):**
   - Sau khi `image_XX.md` và `video_XX.md` vượt qua `audit_gate.py` (`0 errors`), luôn chạy `python scripts/fww_autopilot.py export-flow --ep-dir EP_XX` (giới hạn cứng `<= 7` tổng thẻ ref trong `video_XX.md`, `<= 6` thẻ gốc trong `non_storyboard` — vượt sẽ báo lỗi) và đọc `references/flow_studio_director_agent.md`:
     - Không đính kèm `@group_scale_*` hoặc `@props_scale_*` làm Ingredient khi sinh ảnh/video cảnh trên Flow (chỉ ghi kích thước `cm` bằng chữ trong prompt để không bị lọt thước đo `cm` vào khung hình).
     - Với `Omni Flash 1.2` trên `Studio Director v5.15`: dùng cú pháp `@001:start` cho khung mở đầu, ưu tiên clip đơn **`8s`** (vì model trả thực tế `~8.04s` `720p`; tránh gộp đa cú máy nếu nhiều nhân vật dễ sinh clone; giây `11–15` tốn gấp đôi credit), tốc độ thoại `<= 2.5 từ/giây`, duyệt `Draft 360p (1 cr/s)` trước khi nâng `720p -> 1080p/4K`.
     - Với **Meta Muse 2 (`muse-image-2.0` / `muse-video-2.0`)**: đọc `references/muse2_production_agent.md` — luôn đi luồng *Clean First Frame* (`muse-image-2` → `muse-video-2`), nạp ảnh trực tiếp từ `EP_XX/refs/` kèm khóa `single uninterrupted full-frame 16:9, zero grid borders`, khóa 1 động tác máy/shot + ánh sáng vật lý `~5500K`, chốt hành động bằng `STOP.`, cảnh im lặng ghi `"No dialogue."`, khóa giọng qua `@Audio1`, và upscale `720p → 1080p/4K` ở hậu kỳ.
