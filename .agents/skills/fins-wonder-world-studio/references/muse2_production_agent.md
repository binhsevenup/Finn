---
name: fww-muse2-production-agent
description: Mandatory Meta Muse Image 2 (muse-image-2.0) & Muse Video 2 (muse-video-2.0) Working Mindset & Production Playbook for FIN'S WONDER WORLD (v7.9-FWW). Distilled from e:\muse-knowledge (Dec 2026 release) and adapted to FWW's 3D stylized family comedy pipeline, local muse2api gateway (127.0.0.1:8090), and Meta Model API / fal.ai / OpenRouter.
---
# SỔ TAY TƯ DUY & VẬN HÀNH `MUSE IMAGE 2` (`muse-image-2.0`) + `MUSE VIDEO 2` (`muse-video-2.0`) (`v7.9-FWW`)

> **Nguồn tri thức gốc:** `E:\muse-knowledge` (`thu_hoach_muse_ai_2026-12-17.md`, `muse-2.pdf`, `reports/bao_cao_muse_ai_2026-12-17_1300.md`, `reports/bao_cao_muse_ai_2026-12-18_0828.md`).
> **Bắt buộc đọc trước mọi phiên thiết kế tài sản, viết prompt hoặc render Ảnh / Video trên hệ sinh thái Meta Muse 2** (qua local gateway `muse2api` tại `http://127.0.0.1:8090` / MCP `useapi-muse`, ứng dụng `muse.ai`, hoặc Meta Model API / fal.ai / OpenRouter).

---

## 1. Thông Số Cốt Lõi, Bảng Giá & Hai Đường Chạy

| Hạng mục | **`muse-image-2.0` (Muse Image 2)** | **`muse-video-2.0` (Muse Video 2)** |
| :--- | :--- | :--- |
| **Vai trò trong pipeline FWW** | Tạo keyframe sạch (*Clean First Frame*), character/prop sheet, ảnh `[TEACH]`/`[QUIZ_BOARD]` có chữ chính xác, sửa ảnh hội thoại cục bộ | Sinh video `720p @ 24fps` kèm **Native Audio** (thoại lip-sync + SFX + ambience), nối cảnh dài (`previous_video`), sửa cục bộ (`reference_videos`) |
| **Độ phân giải & Tỷ lệ** | Chuẩn `1080p` (tối đa `~4.6 MP`); `16:9`, `9:16`, `21:9`, `4:3`, `3:4`, `1:1`, `3:2`, `2:3`... | Cố định **`720p @ 24 fps`** (MP4 H.264 + AAC); 6 tỷ lệ (`16:9` `1280×720`, `9:16`, `21:9`, `4:3`, `3:4`, `1:1`) — **phải khóa cùng tỷ lệ khi nối chuỗi** |
| **Thời lượng / lượt** | Ảnh đơn | **4–30 giây** (`duration`); **điểm ngọt phim dài tập FWW: `4–6s` test nháp, `8–10s` sản xuất chính** |
| **Đa tham chiếu (Omni-Ref)** | Tối đa **10 ảnh** (API chính thức; router bên thứ ba có thể giới hạn 1–4 ảnh; `muse2api` local: tới 9 ảnh `image_1..image_9`) | API chính thức: **20 ảnh** (`@Image1`..), **5 video** (`@Video1`..), **5 audio** (`@Audio1`..). Local `muse2api`: `image_1..image_9`, `video_1..video_3`, `audio_1..audio_3` |
| **Chính sách dữ liệu & Watermark** | Hỗ trợ ZDR (API đủ điều kiện); nhúng watermark ẩn **Content Seal** | **Không ZDR** (lưu tạm tối đa 30 ngày); gọi JSON `POST /v1/videos` + polling (không multipart); nhúng **Content Seal** |
| **Chi phí — Meta Model API** | **`$0.01 / ảnh`** (`$10 / 1.000 ảnh`) | **`$0.08 / giây`** — **LƯU Ý CỨNG: tính cho CẢ video đầu vào (`reference_videos`/`previous_video`) LẪN video đầu ra!** |
| **Chi phí — Local `muse2api` (`127.0.0.1:8090`)** | `~0–1%` hạn mức tuần/tài khoản Muse pool (`hatch_sess`) | `~2–3%` hạn mức tuần/video (~10s). Upload/download/poll = `0%`. **Chuyền `assetId` trực tiếp, cấm upload lại!** |

---

## 2. Sáu Tư Duy Cứng Khi Làm Việc Với Muse 2 Trong Pipeline `FIN'S WONDER WORLD`

### Tư duy 1 — Luôn đi đường "Upstream Clean First Frame" (`muse-image-2` → `muse-video-2`)
- **Tuyệt đối không Text-to-Video lạnh** cho nhân vật định kỳ (`Fin`, `Ruby`, `Alex`, `Emma`, `Ben`).
- Khóa khung hình mở đầu (`001.jpg..NNN.jpg`) bằng `muse-image-2` (hoặc `Nano Banana 2.1`) trước, kiểm sạch lỗi mặt/tỷ lệ/bối cảnh rồi mới đẩy vào `muse-video-2`.
- Tận dụng thế mạnh hiển thị chữ và infographic của `muse-image-2` cho các cảnh `[TEACH]`, `[QUIZ_BOARD]`, `[VOCAB_CARD]`.

### Tư duy 2 — Nguồn Ref Thống Nhất (`EP_XX/refs/`) & Khóa Chống Lọt Viền Lưới
- **Luật thống nhất cho FWW trên Muse 2 (bỏ hoàn toàn `refs_single/`):**
  - Luôn nạp ảnh trực tiếp từ **`EP_XX/refs/`** (kết hợp khung hình mở đầu `001.jpg..NNN.jpg`), kèm khóa prompt bắt buộc: *"extract single full-frame 3D character, set, and prop identities only — strictly single uninterrupted full-frame 16:9 cinema view with zero reference-sheet borders or grid panels"*.
  - Khai thác trần tham chiếu lớn của Muse 2 (tối đa 20 ảnh trên API / 9 ảnh trên `muse2api`): `@Image1` = `NNN.jpg` khung mở đầu, `@Image2` = `refs/char_fin.png`, `@Image3` = `refs/char_ruby.png`...
  - Khi một nhân vật ra khỏi khung hình rồi quay lại ở cảnh nối sau, **bắt buộc đính kèm lại ảnh từ `EP_XX/refs/` của nhân vật đó** và lặp lại nguyên văn **Textual DNA** (kiểu tóc, màu áo, nơ tóc Ruby bên trái).

### Tư duy 3 — Công Thức Prompt Chuẩn Sound-On & Luật Đạo Diễn Camera
Viết mô-đun ngắn gọn bằng tiếng Anh chuẩn DP, **cấm rải từ khóa rỗng** (*"8k, masterpiece, ultra realistic"*):
> **`[Framing & Camera Rig]` + `[Subject & Exact Textual DNA]` + `[Action + Hard End-Stop "STOP."]` + `[Setting & Physical Lighting]` + `[Native Audio: Dialogue / Voice Mechanics / Action SFX / Ambience]` + `[Tech Specs: 16:9, 24fps]`**

1. **Single-Move Camera Rule & Chống *Drifting Zoom*:**
   - **Không bao giờ bỏ trống chỉ dẫn máy quay** (Muse sẽ tự zoom trôi vô định) và **không ghép nhiều động tác máy trong 1 shot** (cấm `dolly in + pan right + orbit` dễ gây tan chảy/méo tay).
   - Chọn đúng 1 động tác: `Static tripod at eye level` *(ưu tiên số 1 cho thoại & hài gia đình FWW)*, `Slow push-in`, `Slow dolly in`, `Smooth horizontal pan left`, hoặc mô tả **rig vật lý** (`camera rigged to...`) nếu cần góc động đặc biệt.
2. **Ánh sáng vật lý trung thực (No Fake Fill Light):**
   - Muse Video 2 không tự bịa đèn phụ làm sáng mặt như một số model khác. Vì FWW có khóa sáng **`~5500K` tươi sáng**, luôn chỉ rõ nguồn sáng thực trong cảnh (`bright ~5500K midday window daylight from frame-left with soft white-wall ambient bounce`) để cảnh không bị tối/ám âm u.
3. **Khóa điểm dừng `STOP.` chống bịa hành động đuôi:**
   - Luôn chốt câu hành động bằng tư thế kết thúc cụ thể kèm từ khóa in hoa **`STOP.`** (ví dụ: *"Fin sets the wooden spoon on the marble island and grins wide with both hands on his hips. STOP."*). Cách này giải quyết triệt để lỗi AI tự chế động tác thừa ở 1.5–2 giây cuối.
4. **Cú pháp Multi-Shot theo Timecode (chỉ dùng chọn lọc):**
   - Muse hiểu mốc `0-4s:` / `4-8s:` trong 1 clip, nhưng với phim nhiều tập cần độ ổn định nhân vật cao (đặc biệt khi có `>= 2` nhân vật), ưu tiên **1 shot `8–10s`/clip** rồi dựng cắt nhịp ở NLE.

### Tư duy 4 — Điều Khiển Âm Thanh Gốc (`Native Audio`), Khóa Giọng (`@Audio1`) & Chống "Bịa Thoại"
1. **Thoại ngắn `1–2` câu/clip (`4–10s`, `<= 2.5 từ/giây`):** Nhồi nhiều lời thoại trong 1 clip dài dễ gây trôi khẩu hình (*lip-sync drift*) hoặc đọc gấp. Đặt thoại trong dấu ngoặc kép `"..."`.
2. **Mô tả cơ chế phát âm (hợp nhất `3-Force Voice Trigger` của FWW):** Thay vì viết khô cứng `"Fin says..."`, tả rõ hơi thở, sắc thái và nhịp tự nhiên (*"warm conversational rhythm, light breath through the phrase, gentle smile, natural A1–A2 pacing, no polished presenter cadence"*).
3. **Khóa chất giọng định kỳ xuyên tập bằng `@Audio1` (`reference_audios`):** Lưu sẵn file mẫu giọng sạch `3–5s` cho từng thành viên nhà Fin (`voice_fin.wav`, `voice_ruby.wav`, `voice_emma.wav`, `voice_ben.wav`, `voice_alex.wav`) và gắn `@Audio1` / `audio_1` kèm lệnh `"match the vocal timbre and cadence of @Audio1"` để không bị đổi giọng qua 54 cảnh.
4. **Cảnh im lặng / hành động thuần:** **Bắt buộc ghi rõ `"No dialogue."`** (hoặc `"Room tone and physical foley only, no dialogue."`) để chặn lỗi Muse tự bịa tiếng nói lầm bầm. Tách rõ **SFX gắn hành động** (*crisp wooden spoon clink*, *soft bubble pop*) và **Ambience nền** (*quiet bright kitchen room tone*).

### Tư duy 5 — Nối Cảnh (`previous_video`), Sửa Cục Bộ (`reference_videos`) & Previs 3D
1. **Continue (`previous_video`) — Bắt buộc dùng *Delta Prompt*:**
   - Khi nối liên tục từ khung hình cuối clip trước trong cùng phòng/ánh sáng: **CHỈ mô tả hành động tiếp theo (delta)**, **không mô tả lại toàn bộ bối cảnh hay trang phục từ đầu** (mô tả lại dễ gây nhảy ánh sáng/đổi tông màu). Giữ nguyên `aspect_ratio`.
2. **Multi-Turn Scoped Editing (`reference_videos` / `@Video1`):**
   - Nếu clip đã đẹp diễn xuất nhưng lệch nhẹ ánh sáng, vết bẩn trên bàn hoặc 1 đạo cụ nhỏ: đưa clip đó vào `@Video1` (tối thiểu `4s`, `24fps`), khóa `"Keep the exact camera motion, character blocking, timing, and facial expressions from @Video1 unchanged"` và **chỉ sửa `1–2` yếu tố mỗi lượt** để chống trôi cấu trúc (*drift*).
3. **3D Rough / Blockout Guidance:**
   - Với cảnh tương tác chiều cao khó (Fin `85 cm` trèo ghế đẩu `25 cm` bên đảo bếp `90 cm`, hoặc nhiều nhân vật di chuyển phức tạp), có thể dựng clip blockout 3D thô làm `@Video1` + ảnh nhân vật/bối cảnh sạch để Muse "bọc da" 3D chuẩn FWW mà giữ nguyên hình học không gian.
4. **Kiểm soát ngân sách & Lỗi gọi API:**
   - Khi chạy API trả phí (`$0.08/s`): khóa ảnh bằng `muse-image-2` (`$0.01`) → test bố cục/vật lý ở `4–6s` (`$0.32–$0.48`) → chốt bản chính `8–10s` (tránh bắn thẳng `30s` ngay lần đầu).
   - Khi chạy local `muse2api` (`http://127.0.0.1:8090`): luôn gọi `muse_pool_status` kiểm tra tài khoản trước; **tuyệt đối không retry mù** khi timeout mơ hồ — phải poll bằng `muse_get_job` trước để không đốt quota 2 lần; mọi tên đầu vào (`image_1`, `video_1`, `audio_1`) viết trong prompt phải khớp 1:1 với file đã truyền (nhắc tên không truyền sẽ trả `400`).

### Tư duy 6 — Hậu Kỳ Nâng Độ Phân Giải Bắt Buộc (`720p → 1080p / 4K`)
- Vì `muse-video-2.0` xuất gốc **`720p @ 24fps`**, mọi clip duyệt đạt QC bắt buộc đi qua khâu nâng độ phân giải trước khi xuất master YouTube:
  - **Local GPU FWW (`fww_upscale.py` / Real-ESRGAN)** hoặc **Topaz Video** lên `1080p`/`4K`, sau đó cắt nhịp, cân bằng âm lượng và đồng bộ màu trong DaVinci Resolve / Premiere Pro.

---

## 3. Ma Trận Chọn Công Cụ Render Cho Từng Cảnh FWW (Google Flow vs Muse 2)

| Tiêu chí / Loại cảnh | **Google Flow** (`Nano Banana 2.1` + `Omni 1.2 Flash`) | **Meta Muse 2** (`muse-image-2.0` + `muse-video-2.0`) |
| :--- | :--- | :--- |
| **Sinh 54 ảnh sản xuất `001..054`** | **Ưu tiên mặc định (`0 credit`)**, chạy wave 5 ảnh song song qua `DT Flow Auto` / `Studio Director` | Dùng khi cần **chữ/infographic siêu nét** (`[TEACH]`, `[QUIZ_BOARD]`), sửa hội thoại cục bộ, hoặc chạy độc lập qua `muse2api` (`$0.01`/ảnh) |
| **Video khóa cả khung đầu & khung cuối (`start_end_frame`)** | **Ưu tiên** (`MODE: frames`, `START:` + `END:`) | Không có native `end_frame` — thay bằng `STOP.` + nối chuỗi `previous_video` |
| **Video cần khóa giọng định kỳ (`@Audio1`) hoặc nhiều ảnh đơn (`> 7` refs)** | Giới hạn `<= 7` ảnh ref, không nhận file `@Audio` khóa giọng | **Ưu tiên vượt trội** (tới 20 ảnh + 5 audio + 5 video; Elo 1,416 Multi-I2V) |
| **Nối cảnh dài liên tục trong 1 phòng (`Continue`) / Sửa cục bộ V2V** | Dùng `Extend` / `Refine` trên Flow | **Rất mạnh** với `previous_video` (Delta Prompt) & `reference_videos` (Scoped Edit 1–2 yếu tố) |
| **Quy chuẩn ảnh Ref đầu vào** | Nhận cả sheet multi-view (`char_*`) và `props_epXX_grid` (cấm `group_scale_*`/`props_scale_*`) | Nạp trực tiếp từ `EP_XX/refs/` kèm khóa `single uninterrupted full-frame 16:9, zero grid borders` (cấm `props_scale_*`) |
| **Vệ sinh từ khóa trẻ nhỏ** | Bắt buộc lọc `flow_child_filter_avoid_words` | Giữ nguyên bộ lọc an toàn trẻ nhỏ của FWW để tránh `403` refusal |

---

## 4. Mẫu Prompt Muse 2 Chuẩn `FIN'S WONDER WORLD` (Áp Dụng Trực Tiếp)

### A. Cảnh Thoại Gia Đình 3D (`16:9` — `8–10s`, có `@Audio1` + `STOP.`)
```text
In 16:9 aspect ratio, 8 seconds, 24fps, high-end 3D stylized family animation matching @Image1.
Medium two-shot on a locked static tripod at eye level, 35mm lens. Keep Fin from @Image2 (85 cm young cartoon boy, fluffy golden-blonde curls, kelly-green frog-print strap-shoulder romper standing on a wooden step stool) on frame-left and Ruby from @Image3 (115 cm girl, wavy chestnut hair with pastel pink bow on her anatomical left, pink daisy corduroy pinafore) on frame-right inside the bright ~5500K white-and-periwinkle family kitchen from @Image1.
Ruby gently sets a round wooden board holding a giant glazed donut onto the spotless white marble island; Fin claps both small hands excitedly and leans slightly forward with wide sparkling eyes. Fin ends with both palms resting flat on the counter edge, grinning up at Ruby. STOP.
Lighting: crisp ~5500K midday window daylight from frame-left with clean soft ambient bounce, zero dark shadows.
Native audio: match Ruby's voice timbre to @Audio1—warm, patient, encouraging big-sister tone, natural A1–A2 pacing, speaking clearly: "Look, Fin! Our giant donut is ready!" Soft wooden board thud on marble, gentle joyful giggle from Fin, quiet bright kitchen room tone, no background music.
```

### B. Cảnh Hài Vật Lý Không Thoại (`No dialogue.` + `STOP.`)
```text
In 16:9 aspect ratio, 8 seconds, 24fps, high-end 3D stylized family animation matching @Image1.
Wide shot on a steady slow dolly-in, 35mm lens. Fin from @Image2 (85 cm, golden-blonde curls, green frog-print romper on the wooden step stool) reaches playfully toward a tall stack of colorful plastic bowls on the marble counter. The top blue bowl wobbles gently and pops upward into a neat playful bounce onto the counter, landing upright as Fin blinks in wide-eyed surprise and covers his mouth with both hands. STOP.
Lighting: bright ~5500K midday kitchen daylight from the window, crisp clean shadows.
Native audio: crisp light plastic wobble and hollow playful bounce clatter, soft startled toddler gasp, quiet room tone. No dialogue.
```

### C. Nối Cảnh Liên Tục (`previous_video` — Delta Prompt)
```text
Continues seamlessly from the final frame of previous_video in the same 16:9 aspect ratio without changing the characters' faces, outfits, or bright ~5500K kitchen lighting. Re-anchor Fin to @Image2. Fin lowers his hands, giggles warmly, and carefully stacks the blue bowl back on top of the pile, ending with a proud smile looking at Ruby. STOP. Light plastic tap, cheerful toddler giggle, quiet kitchen room tone. No dialogue.
```

### D. Sửa Cục Bộ (`reference_videos` — Multi-Turn Scoped Edit)
```text
@Video1 is the base clip. Keep the exact camera motion, character blocking, facial expressions, timing, and original dialogue from @Video1 completely unchanged.
Modification: Brighten the background kitchen window daylight to crisp ~5500K midday white and remove the stray flour smudge on the lower-left edge of the marble counter.
Native audio: preserve the exact original voices and foley from @Video1 unchanged.
```

---

## 5. Ma Trận Xử Lý Sự Cố Nhanh Trên Muse 2

| Sự cố gặp phải | Nguyên nhân | Cách xử lý ngay |
| :--- | :--- | :--- |
| **Xuất hiện vạch kẻ/viền ô lạ trong video** | Thiếu khóa chống viền lưới khi nạp sheet ref | Bổ sung khóa `single uninterrupted full-frame 16:9, zero reference-sheet borders or grid panels` vào đầu prompt và đặt `@001` khung hình đơn làm `image_1`. |
| **Camera tự zoom trôi (*Drifting Zoom*)** | Bỏ trống chỉ dẫn camera | Khóa rõ `Static tripod at eye level, 35mm lens` ngay đầu prompt. |
| **Méo tay / tan chảy (*melting*)** | Ghép nhiều động tác camera hoặc hành động quá nhanh/nhiều người | Giảm còn 1 động tác máy chậm hoặc `static tripod`, cắt hành động nhanh thành 2 clip `4–6s` nối bằng `previous_video`. |
| **AI bịa động tác lạ ở 2 giây cuối** | Không có biên kết thúc hành động | Ghi rõ tư thế kết thúc và chốt bằng **`STOP.`** cuối câu hành động. |
| **AI tự bịa tiếng nói ở cảnh không thoại** | Không khai báo tắt thoại | Thêm rõ **`No dialogue.`** / **`Room tone and foley only, no dialogue.`** ở mục `Native audio`. |
| **Trôi khẩu hình (*lip-sync drift*) / đổi giọng** | Câu thoại quá dài hoặc thiếu `@Audio1` | Rút còn `1–2` câu (`<= 2.5 từ/s`, clip `6–10s`), gắn `@Audio1` giọng chuẩn nhân vật. |
| **Lỗi `400` / `403` / `504` trên `muse2api`** | `400`: gọi tên `image_N` chưa truyền; `403`: từ nhạy cảm; `504`: timeout mơ hồ | Kiểm tra 1:1 danh sách input; lọc từ cấm trẻ nhỏ; với `504` **poll `muse_get_job` trước, cấm gửi lại ngay**. |
