---
name: fww-output-formats
description: Single machine-checked output-format contract for FIN'S WONDER WORLD (v7.8-FWW). Defines exact formats for tag_registry_XX.md (6 columns with Grid), idea_XX.md, ref_prompts_XX.md ([NEW] only for EP_26+), kb_XX.md (3-digit scene cards with [REAL]/[TEACH]/[QUIZ_BOARD]/[SCEN_A]/[VOCAB_CARD]/[CTA]), continuity_ledger_XX.md, edit_plan.json (6s/8s/10s/12s/15s single & merged clips), default single-frame 16:9 image_XX.md (`001 |`), synchronized video_XX.md (`001 |` / `002-003 |` JSON), 7-block video_prompts_seedance_XX.md, and youtube_pack_XX.md.
---
# OUTPUT FORMATS CONTRACT — `FIN'S WONDER WORLD` (`v7.8-FWW`)

Đây là hợp đồng định dạng duy nhất cho mọi file trong tập `EP_XX`, được kiểm tự động bởi `scripts/audit_gate.py` và `scripts/fww_autopilot.py`.

---

## 0. Quy Tắc Chung Cho Mọi File

| Quy tắc | Định dạng chuẩn | Gate kiểm tra |
| :--- | :--- | :--- |
| Mã cảnh 3 chữ số | Luôn dùng 3 chữ số `001`..`060` (cụm gộp dùng gạch nối `002-003` hoặc `030-032`, cấm `02+03`) | `ID_HEADER_RE`, `EDIT PLAN` |
| Khóa Tag 1:1 | `@` + `Code` viết thường (`@char_fin`, `@env_01_family_kitchen`, `@veh_01_family_suv`, `@props_ep26_grid`); ảnh sản xuất cảnh trước `@001`, khung cuối `@001end` (cấm `@using_NNN`) | `TAG FORMAT`, `USING TAG`, `UNREGISTERED TAG` |
| Luật A (`Rule A`) | Mỗi `@tag` chỉ xuất hiện **đúng 1 lần** trong một đơn vị (dòng outline / thẻ KB / 1 prompt ảnh / 1 khối video); lần nhắc sau dùng `Plain name` (`Fin`, `Ruby`, `the family kitchen`, `prop #1`) | `DUPLICATE @TAG (Rule A)` |
| Luật B (`Rule B`) | Trước dấu `@` luôn là khoảng trắng hoặc đầu dòng | `@-SPACING VIOLATION (Rule B)` |
| Không cắt cụt dòng | Mọi trường JSON/prompt phải kết thúc trọn từ, trọn ý (cấm cụt giữa từ kiểu `"as Ru"`, `"golden-"`, `"or a"`) | `TRUNCATED STRING` |

---

## 1. `tag_registry_XX.md` — Bảng 6 Cột Chuẩn `v7.8`

```markdown
| Asset Description | Code | Tool tag | Plain name | Source | Grid |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Fin — Young Curly Blonde Toddler Boy (85 cm, 4-View 16:9) | `char_fin` | `@char_fin` | Fin | [REUSED: EP_00] | — |
| Ruby — Older Sister (115 cm, Pink Pinafore, 4-View 16:9) | `char_ruby` | `@char_ruby` | Ruby | [REUSED: EP_00] | — |
| Bright Family Kitchen & Marble Island (9-Angle Reciprocal) | `env_01_family_kitchen` | `@env_01_family_kitchen` | the family kitchen | [REUSED: EP_00] | 3x3 |
| Pastel Interactive A/B Quiz Board Layout | `env_ui_quiz_board` | `@env_ui_quiz_board` | the quiz board | [REUSED: EP_00] | single |
| Episode 26 Baking & Cleaning Props 5x2 Grid (#1–#10) | `props_ep26_grid` | `@props_ep26_grid` | prop #N | [NEW: EP_26] | — |
```

- Cột `Grid`: ghi `3x3` (dùng `cell 1..9`), `2x2` (dùng `sub_1..sub_4`), `single` (1 khung `16:9` nguyên vẹn), hoặc `—` (nhân vật/props).

---

## 2. `idea_XX.md` — Bảng Dàn Ý Cảnh & Checklist Gate 1

- Bảng dàn ý cảnh dùng cột 1 là mã 3 chữ số `001..054` (hoặc `060`), cột 4 là địa điểm:
```markdown
| ID | Hồi & Nhãn | Thời lượng | Mã ENV, Ô góc & Vector | Cast & Vị trí | Số Shot | Hành động nhân–quả & Sư phạm | Thoại (EN A1–A2) | State & Raccord |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 001 | I [REAL] | 6s | @env_01_family_kitchen (cell 1) — wide front island | @char_ruby [Screen-Right], @char_fin [Screen-Left on step stool] | 1 shot | Ruby sets the warm giant donut on the marble island; Fin bounces eagerly | Ruby: "Look, Fin! Our giant donut is ready!" | clean · MASTER ANCHOR |
| 009 | II [TEACH] | 8s | @env_01_family_kitchen (cell 2) — medium close-up | @char_fin [Center, direct teaching address] | 1 shot | Fin points at the white sugar mound; overlay shows "It looks like snow!" | Fin: "It looks like snow!" | sugar mound · @007 |
| 040 | III [QUIZ_BOARD] | 10s | @env_ui_quiz_board (single) — straight-on UI | VO only (zero characters on screen) | 1 shot | A/B choice board timer highlights Option A and zooms in | VO: "What should Fin do now? A: Hide it. B: Tell Ruby." | quiz UI |
```
- Mọi bảng phân tích phụ trong `idea_XX.md` (Hồ sơ nhân vật, 2 Cấu trúc ngữ pháp `GR-01..02`, 5 Từ vựng `VC-01..05`) dùng mã có chữ cái ở cột 1 (`GR-01`, `VC-01`), và bảng cuối cùng là Checklist `G1-01..G1-12`.

---

## 3. `ref_prompts_XX.md` — Khối Prompt Tham Chiếu (`[NEW]` Only cho `EP_26+`)

- Dòng 1: `code_name |` (ví dụ `props_ep26_grid |`, `char_fin_messy_ep26 |`, `env_02_family_bathroom |`).
- Dòng 2: **1 đoạn văn liền mạch duy nhất** (`CONTENT` + `Style:` + `Color calibration:`), khung ngang `16:9`, không dòng trống bên trong; cách khối tiếp theo đúng 1 dòng trống.

---

## 4. `kb_XX.md` — Thẻ Kịch Bản Chi Tiết

```markdown
#### Cảnh 001 — [REAL] Giant Donut Ready — 6s
- **Bối cảnh & Raccord Môi trường:** @env_01_family_kitchen (cell 1) | **Raccord Ref:** none (MASTER ANCHOR) | **State:** clean | **Lighting Lock:** crisp ~5500K midday window key light from upper-left, soft neutral shadows, zero yellow cast
- **Nhân vật & Tỉ lệ:** @char_ruby (115 cm, Screen-Right behind marble island) và @char_fin (85 cm, Screen-Left standing on 25 cm wooden step stool so chest clears the 90 cm counter).
- **Hành động & Vật lý:** Ruby holds the wooden cutting board with both hands and sets prop #1 (giant golden donut) at the center of the clean marble island; Fin rests both small hands on the counter edge and bounces on his toes with wide sparkling eyes.
- **Thoại (EN):** Ruby: "Look, Fin! Our giant donut is ready!" *(Nhìn này Fin! Chiếc bánh donut khổng lồ của chúng ta xong rồi!)*
- **SFX & Góc máy:** Wide Two-Shot, Eye Level; soft wooden thud on marble, cheerful kitchen ambience. Cut.
```

*(Lưu ý: Dòng đầu tiên chứa từ `Bối cảnh` luôn mang mã `@env_xx (cell N / sub_N / single)` để `audit_gate.py` kiểm `KB LOCATION FIDELITY` tự động.)*

---

## 5. `thoai_XX.md`, `continuity_ledger_XX.md` & `edit_plan.json` (Bộ Hồ Sơ Bước 3)

- **`thoai_XX.md` (Định dạng Raw Tối Giản Bắt Buộc):** Chỉ chứa tiêu đề `# EP_XX — THOẠI TIẾNG ANH (001–NNN)` và từng cảnh dạng `NNN | Nhân vật: Lời thoại tiếng Anh` cách nhau 1 dòng trống (**cấm** bảng Markdown, cấm dấu ngoặc kép/backtick bọc thoại, cấm cột số từ/audio window/dịch Việt):
```text
# EP_32 — THOẠI TIẾNG ANH (`001–054`)

001 | Emma: One shiny ribbon latch. Our strawberry birthday cake is ready!

002 | Emma: Keep the cake flat and dry while I set the picnic table, okay?

003 | Fin: Aye-aye, Mommy. Captain Fin is on duty.
```
- **`continuity_ledger_XX.md`:** Bảng 7 cột chuẩn (`ID | Cast, position & direction | Props + hand | Wardrobe state | Body marks + side | Count real/visible | Change + cause`), phủ đủ 100% cảnh `001..NNN` của `kb_XX.md`, theo dõi sát vết bẩn tích lũy và xác nhận xóa đạo cụ giả định sau `[SCEN_A]`.
- **`edit_plan.json`:** Ánh xạ minh bạch từ cảnh nguồn `kb_XX.md` sang các clip video (`6s / 8s / 10s / 12s / 15s`), ví dụ:
```json
{
  "episode": "EP_26",
  "source_script": "kb_26.md",
  "clips": [
    {"clip_id": "001", "source_scenes": ["001"], "act": "I", "duration_seconds": 6, "source_duration_seconds": 6, "delta_seconds": 0},
    {"clip_id": "002-003", "source_scenes": ["002", "003"], "act": "I", "duration_seconds": 10, "source_duration_seconds": 10, "delta_seconds": 0}
  ]
}
```

---

## 6. Đầu Ra Mặc Định Bước 4 — `image_XX.md` (`001 |` Ảnh Sản Xuất Đơn Khung `16:9`)

Mỗi cảnh trong `kb_XX.md` xuất **1 ảnh sản xuất đơn toàn khung `16:9`** (`001 |` .. `NNN |` → tên file ảnh `EP_XX/image/001.jpg` hoặc `001.png`), thân prompt nằm trọn trên **1 dòng `< 2,400` ký tự**:

```text
001 |
(KB re-read: kb_26.md lines 0015–0022 | kb location: env_01_family_kitchen cell 1) **Identity Anchor:** use attached references for @char_ruby and @char_fin; keep exact faces, hair, proportions, and outfits. **Subject:** [REAL] Ruby (115 cm, Screen-Right behind the white marble island, holding the round wooden board with both hands and lowering it gently onto the counter with a proud big-sister smile; wavy chestnut hair with pastel pink bow on her left side, white puff-sleeve blouse, pink daisy pinafore) and Fin (85 cm, Screen-Left standing on the low wooden step stool, resting both small hands on the counter edge and bouncing with wide dark-brown eyes; fluffy golden-blonde curls, green frog-print strap-shoulder romper). Ruby (115 cm) stands clearly taller than Fin (85 cm) even on the stool. **Environment:** @env_01_family_kitchen cell 1 (row 1, column 1, single full-frame view): crisp midday family kitchen with white upper cabinets, periwinkle-blue lower cabinets, bright window over the sink, and sunlit dining archway on the right. Single full frame from this cell, no 3x3 grid. **Props:** @props_ep26_grid — prop #1 giant golden-brown glazed donut centered on the round wooden board on the spotless marble island. **Lighting:** crisp ~5500K midday daylight from upper-left window, soft clean shadows, zero yellow cast. **Camera:** Wide Two-Shot, Eye Level — full 16:9 cinema frame keeping Ruby, Fin, and the giant donut in sharp focus. **Style Quality:** high-end 3D stylized animated feature look, soft tactile cartoon shading, vibrant family palette, expressive faces, single uninterrupted 16:9 frame. **Consistency Lock:** keep exact 115cm-to-85cm sibling height ratio, Ruby's left-side pink hair bow, and spotless counter state. **Negative Prompt:** photorealistic live-action human, 2D flat anime, panel borders, split screen, storyboard grid, yellow tint, extra fingers, duplicated props, text overlays, subtitles, captions, watermark.
```

---

## 7. Đầu Ra Mặc Định Bước 4 — `video_XX.md` (`001 |` / `002-003 |` Video JSON) & `video_prompts_seedance_XX.md`

### 7.1. `video_XX.md` (Chuẩn JSON v7 đồng bộ `edit_plan.json`, không bao giờ cắt cụt câu):

> **v7.9 — hai luồng video** (`references/video_production_modes.md`): trường tùy chọn `"video_mode": "start_frame" | "start_end_frame"` (mặc định `start_frame`). Luồng `start_end_frame` bắt buộc thêm `"start_frame_image": "NNN.jpg"`, `"end_frame_image": "MMM.jpg" | "NNNe.jpg"`, đúng **1** shot liên tục; khung cuối `NNNe` khai báo trong `image_XX.md` bằng tiêu đề `NNNe |` (bản sửa của `NNN.jpg`). `edit_plan.json` có thể lặp lại `"video_mode"` cho từng clip (gate kiểm `VIDEO MODE SYNC`).
```text
002-003 |
```
```json
{
  "scene_type": "REAL",
  "duration": "10 seconds",
  "references": " @002 @003 @char_ruby @char_fin @env_01_family_kitchen @props_ep26_grid",
  "kb_trace": "KB re-read: kb_26.md lines 0024–0039 | kb location: env_01_family_kitchen cell 2",
  "camera": {
    "framing": "Medium Two-Shot shifting cleanly to Medium-Wide Low-Angle at t=5.0s",
    "movement": "Gentle push-in across the marble island in Shot 1; steady counter-height hold in Shot 2",
    "lens": "35mm stylized cinema lens",
    "true_background": "White upper cabinets, bright sink window, periwinkle-blue lower cabinets, and sunlit dining archway on Screen-Right"
  },
  "subjects_and_staging": {
    "cast_positions": "Fin (85 cm) on wooden step stool at Screen-Left; Ruby (115 cm) at Screen-Right walking out through back-right archway in Shot 2",
    "opening_frame": "At 0s, matching production still 002: Ruby slides the blue-lidded sugar jar toward Fin and raises one index finger warmly."
  },
  "shots": [
    {
      "start": 0,
      "end": 5,
      "framing": "Medium Two-Shot across marble island, 35mm",
      "action": "Ruby slides the closed powdered-sugar jar slightly toward Fin with her right hand, raises her left index finger gently as she speaks, and turns cheerfully toward the archway.",
      "transition_out": "Straight cut.",
      "readable_characters": ["Ruby", "Fin"],
      "background_only": [],
      "image_anchor": "002.jpg",
      "environment_reference": "env_01_family_kitchen cell 2"
    },
    {
      "start": 5,
      "end": 10,
      "framing": "Medium-Wide slightly low angle from counter level, 28mm",
      "action": "Fin waves his right hand happily toward Ruby walking out through the dining archway in the background, then nods confidently and rubs both small palms together.",
      "transition_out": "end of clip",
      "readable_characters": ["Fin"],
      "background_only": ["Ruby"],
      "image_anchor": "003.jpg",
      "environment_reference": "env_01_family_kitchen cell 3"
    }
  ],
  "lighting_lock": "Crisp ~5500K midday window daylight from upper-left, soft clean shadows, zero yellow color shift across the cut.",
  "dialogue": {
    "speech": "Ruby (0.4s–3.8s): \"Put just a little sugar on top. I will get the fruit.\" | Fin (5.4s–8.0s): \"Okay, Ruby! I can do it!\"",
    "lip_sync": "Ruby speaks clearly from t=0.4s to t=3.8s while Fin smiles with closed lips; Fin speaks from t=5.4s to t=8.0s then closes his mouth in a confident grin (>=2.0s tail margin)."
  },
  "audio": {
    "on_set_sound": "Soft plastic jar slide on marble, Ruby's warm encouraging big-sister voice (affectionate, clear, gentle guidance with soft smile cadence), fading footsteps, Fin's bright eager toddler voice (curious, bouncy, proud enthusiasm with tiny giggle)."
  },
  "end_frame": "At 10s, Ruby has exited through the dining archway and Fin stands solo on the step stool rubbing both hands eagerly beside the closed sugar jar.",
  "timed_beats": [
    {"start": 0.0, "end": 2.5, "action": "Ruby slides the blue-lidded sugar jar closer to Fin across the marble counter and lifts one finger gently."},
    {"start": 2.5, "end": 5.0, "action": "Ruby finishes her instruction with a warm smile and pivots toward the sunlit dining room archway while Fin nods eagerly."},
    {"start": 5.0, "end": 7.5, "action": "Straight cut to low counter angle as Fin waves his right hand brightly at Ruby stepping through the back-right doorway."},
    {"start": 7.5, "end": 10.0, "action": "Fin lowers his hand, nods with big-boy confidence, and rubs both small palms together facing the giant donut."}
  ],
  "negative_prompt": "photorealistic live-action human, 2D anime, wipes, dissolves, morphing between shots, tripod, camera rig, film crew, panel borders, split screen, storyboard grid, lip movement when silent, cut-off final words, Vietnamese text, watermark"
}
```

### 7.2. `video_prompts_seedance_XX.md` (Bản 7 khối Seedance 2.0 / Flow `.txt` kiểm bằng `--mode non_storyboard`):
Đủ 7 mục `[Subject & Reference Locks]` (`<= 6` thẻ gốc, header `NNN |` hoặc `NNN-NNN |` khớp `edit_plan.json`), `[Opening Frame]`, `[Action]`, `[Beat Timeline]`, `[Camera]`, `[Style & Audio]` (thoại `<= 2.5 từ/giây`, kèm `Voice direction (3-Force):` và `Lip-sync:` có lề cuối tối thiểu `>= 1.2s`, khuyến nghị `>= 1.5s`), `[Constraints]` kết thúc bằng `Negative Prompt:`.
