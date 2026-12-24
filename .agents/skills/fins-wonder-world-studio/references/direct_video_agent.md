---
name: fww-direct-video-agent
description: Synchronized Video JSON & 7-Block Seedance 2.0 / Flow Video Prompt Specification for FIN'S WONDER WORLD (v7.8-FWW). Animates single and merged clips from rendered 16:9 production stills + root refs.
---
# VIDEO PROMPT SPECIFICATION (`video_XX.md` & `video_prompts_seedance_XX.md` — `v7.8-FWW`)

Hệ thống xuất song song 2 định dạng prompt video sạch 100% lỗi cắt chữ để dùng linh hoạt trên mọi công cụ render (**Seedance 2.0**, **Google Flow / Veo**, **Meta Muse Video 2**, **Kling / Hailuo**):

> **Khi render bằng Meta Muse Video 2 (`muse-video-2.0`):** Bắt buộc đọc thêm **`references/muse2_production_agent.md`** — nạp ảnh trực tiếp từ `EP_XX/refs/` kèm khóa `single uninterrupted full-frame 16:9, zero grid borders`, 1 động tác camera/shot, chốt biên kết thúc bằng `STOP.`, ghi rõ `"No dialogue."` cho cảnh không thoại, khóa giọng bằng `@Audio1`, dùng *Delta Prompt* khi nối `previous_video` và sửa cục bộ `1–2` yếu tố qua `reference_videos`.

## 0. Chọn luồng sản xuất video trước khi viết prompt (`v7.9`)
- Mỗi clip thuộc **đúng 1** trong 2 luồng — đọc chi tiết tại `references/video_production_modes.md`:
  - **`start_frame`** (mặc định): Image 1 = `NNN.jpg` + `≤ 6` ref gốc; ưu tiên 1 shot. Clip `≥ 2` shot cắt cứng ⇒ cảnh báo `MULTI-CUT CLONE RISK` → tách clip hoặc chuyển luồng B.
  - **`start_end_frame`** (chọn lọc): `"video_mode": "start_end_frame"`, `"start_frame_image": "NNN.jpg"`, `"end_frame_image": "MMM.jpg" | "NNNe.jpg"`, **đúng 1 shot liên tục**, cùng `@env`/ánh sáng, `≤ 2` nhân vật; Flow `MODE: frames` không gắn ref/`@tag`.
- Khung cuối `NNNe.jpg` là **bản sửa** của `NNN.jpg` (khai báo `NNNe |` trong `image_XX.md`), không tạo mới.
- `export-flow` tách lô: `dt_flow_auto_videos_start_frame_XX.txt` và `dt_flow_auto_videos_start_end_XX.txt`; `render_manifest_XX.json` ghi `video_mode` từng clip.

## 1. `EP_XX/video_XX.md` — Chuẩn JSON v7 Đồng Bộ `edit_plan.json`
- Mỗi clip trong `edit_plan.json` là 1 khối `ID |` (`001 |` cho clip đơn, `002-003 |` cho clip gộp 2 cảnh, `030-032 |` cho clip gộp 3 cảnh) → tên file `.mp4` đầu ra luôn trùng khít header (`001.mp4`, `002-003.mp4`, `030-032.mp4`).
- Trường `"references"` gọi ảnh sản xuất đã render (`@001`, hoặc `@002 @003`) + các thẻ gốc (`<= 7` tổng thẻ đính kèm cho `video_XX.md`, `<= 6` thẻ gốc cho `video_prompts_seedance_XX.md`, **0% `@group_scale`/`@props_scale`**).
- Mảng `"shots"` phủ kín `0 → duration`, mỗi shot `>= 2.0s` (ưu tiên `<= 2` nhân vật đọc được để chống clone), giữa các shot dùng `"Straight cut."`, shot cuối dùng `"end of clip"`, khóa `"image_anchor": "002.jpg"` để trình tạo video bám đúng khung hình sản xuất.
- Mảng `"timed_beats"` chia nhịp `1.5s–3.5s` liền mạch không hở, mô tả động từ vật lý rõ ràng.

## 2. `EP_XX/video_prompts_seedance_XX.md` (+ `EP_XX/video_prompts/NNN.txt`) — Chuẩn 7 Khối Seedance 2.0
Kiểm tự động bằng `audit_gate.py --mode non_storyboard`:
```text
001 |
10-second 3D stylized 16:9 animated family sequence generated from locked design references (single full-screen cinema image at every frame, zero split-screen, zero comic/grid borders).
[Subject & Reference Locks] @env_01_family_kitchen anchors the bright ~5500K family kitchen with white upper cabinets, periwinkle-blue lower cabinets, and white marble island; @char_ruby anchors Ruby (115 cm, wavy chestnut hair with pastel pink bow on her anatomical left, pink daisy pinafore); @char_fin anchors Fin (85 cm toddler, fluffy golden-blonde curls, green frog romper on wooden step stool); @props_ep26_grid anchors prop #1 giant golden donut on round wooden board.
[Opening Frame] At 0s (35mm Wide Two-Shot, Eye Level, Social 1.5m): Ruby stands on Screen-Right holding the wooden board above the marble counter while Fin stands on the step stool on Screen-Left with hands on the counter edge.
[Action]
- 0–5s (Shot 1): Ruby gently sets the wooden board with the giant donut onto the center of the marble island as Fin bounces happily on his toes.
- 5–10s (Shot 2 — Straight hard cut): Closer two-shot as Fin leans toward the giant donut with sparkling wide eyes while Ruby beams proudly.
[Beat Timeline (4 beats)]
  * 0.0–2.5s: Ruby lowers the round wooden cutting board smoothly onto the center of the marble island.
  * 2.5–5.0s: Ruby releases the board and smiles warmly at Fin across the counter.
  * 5.0–7.5s: Straight cut to medium two-shot as Fin claps both small hands excitedly beside the donut.
  * 7.5–10.0s: Fin leans in admiring the glossy golden glaze while Ruby nods encouragingly.
[Camera] Shot 1 (0–5s): 35mm Wide Two-Shot, steady gentle push-in. Shot 2 (5–10s): 50mm Medium Two-Shot across the island. Straight hard cuts only.
[Style & Audio] Crisp ~5500K midday window daylight, zero yellow cast. Natural matte expressive cartoon eyes, zero glowing eyes, zero real-Earth maps. Diegetic soundscape: soft wooden board thud on marble, gentle toddler footstep bounce, bright room ambience. English dialogue: Ruby (0.8s–4.2s): "Look, Fin! Our giant donut is ready!" Voice direction (3-Force): Ruby: warm, proud, encouraging big-sister tone with cheerful rising cadence. Lip-sync: Ruby speaks clearly from 0.8s to 4.2s; Fin keeps lips in a silent joyful grin throughout.
[Constraints] End frame lock: At 10s Fin and Ruby smile beside the clean giant donut on the spotless marble island. High-end 3D stylized 16:9 animation. Negative Prompt: photorealistic live-action human, 2D anime, panel borders, captions, black gutters, storyboard grid, split screen, lineup, wipes, dissolves, tripod, camera rig, film crew, morphing, Vietnamese text, watermark.
```
