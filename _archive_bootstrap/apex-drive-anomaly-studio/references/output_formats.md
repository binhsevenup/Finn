---
name: ada-output-formats
description: Single output-format contract for Apex Drive: Anomaly Chronicles v7.3 (building on v7.2-storyboard). v7.3 adds dramaturgy/network tables in idea_XX.md (non-outline IDs CW-*/4C-*/WB-* so IdeaRow parser never collides) and quantitative Mise-en-Scène descriptors in kb_XX.md. v7.2: Mode 4C Phase I is ONE multi-panel storyboard sheet per clip (`001sb |`), video JSON uses @001sb + storyboard_panels / storyboard_panel; independent keyframes retired. §12 adds continuity_ledger, decisions, lessons, qc_notes, overview report, viewer_purpose and the MD/JSON sync check. §11 adds the v7.0 `ID |` header format, Mode 4C Storyboard-to-Video (Phase I keyframe prompts, Phase II video JSON with shots[] and timed_beats), Direct 10s/15s JSON, edit_plan.json, @NNN/@NNNa refs and 3x3 grid cells. Defines the exact machine-checked shape of idea outline rows (dual staging env + veh), Gate 1 checklist IDs G1-01..G1-15, kb card location field, ref_prompts blocks (EP_02+ only [NEW]), tag_registry v6.1 columns, Mode 4A single-line image prompts and video JSON, Mode 4B v6.3 compact JSON/prose incl. merged scenes, VOICE REPLAY markers and KB trace lines. Parsed by scripts/ada_common.py + audit_gate.py.
---
# OUTPUT FORMATS CONTRACT — APEX DRIVE: ANOMALY CHRONICLES (V7.3)

Version 7.0 (`7.0-storyboard`; v6.2 bổ sung quy tắc cut / lip_sync / craft checks; v6.3 tinh gọn JSON Mode 4B chống trùng lặp ở §7 và §10; **v7.0 thêm §11**).

> [!IMPORTANT]
> **Phạm vi v7.0:** §0–§10 là hợp đồng v6.x, dùng cho các file đã sản xuất của EP_02–EP_05 (header `[Scene …]`, key `"scene_NNN_video"`, `@using_NNN`). **Từ EP_06** (canon `v7_from_episode`) và với **mọi file viết theo header `ID |`**, áp dụng §11; chỗ nào §11 khác §0–§10 thì §11 thắng.
 Đây là **hợp đồng định dạng duy nhất** cho mọi file đầu ra của tập `EP_XX` (EP_02+). Luật nội dung nằm ở `project_lock.md`; các agent spec (`idea_agent.md`, `ref_image_prompts.md`, `script_agent.md`, `prompt_agent.md`, `direct_video_agent.md`, `producer_agent.md`) phải xuất đúng hình dạng dưới đây vì `scripts/audit_gate.py` và `scripts/ada_autopilot.py` parse trực tiếp. EP_01 là archive đóng băng (gate tự chạy `--legacy-v53`), không áp dụng file này — **trừ** quy tắc cut / craft v6.2–v6.3 ở §7 khi làm lại Direct Video của EP_01 (kiểm bằng `--craft`).

---

## 0. Quy tắc chung cho mọi file

| Quy tắc | Định dạng | Gate |
| :--- | :--- | :--- |
| Tag 1:1 | `@` + Code, viết thường, regex `^(char\|env\|veh\|props\|unit\|creature\|group)_[a-z0-9_]+$`; tham chiếu cảnh v7.x `@\d{3}[A-Z]?(?:sb\|end)?` (`@006`, tấm storyboard `@001sb`, khung cuối `@012end`); `^using_\d{3}$` chỉ hợp lệ trong file v6.x của EP_02–EP_05 | `TAG FORMAT`, `USING TAG` |
| Tag ADA chuẩn | `@char_desmond`, `@char_lucy`, `@veh_01_mustang`, `@props_ep02_grid`, `@unit_aegis_mech`, `@env_02_salt_highway` | `UNREGISTERED TAG` |
| Rule A | Mỗi tag xuất hiện **một lần** trong một đơn vị (dòng outline / thẻ kb / prompt / khối gộp); lần sau dùng Plain name (`Desmond`, `Lucy`, `the coupe`, `prop #3`) | `DUPLICATE @TAG (Rule A)` |
| Rule B | `@` luôn có khoảng trắng (hoặc đầu dòng) phía trước — cấm `"@`, `(@`, `[@`, `` `@ ``, `**@`, `/@` | `@-SPACING VIOLATION (Rule B)` |
| Vehicle | Không bao giờ có `env_` cho xe/khoang kín; xe có cảnh nội thất = `veh_XX_<name>` | `VEHICLE AS ENV` |
| Staging kép | `env_xx sub_N + veh_xx sub_M` (env chủ = True Optical Background qua kính) | `ENV FORMAT`, `VEH MISSING` |
| Trạng thái | Chỉ biến thể khai báo cho tập hiện hành (`"episodes": ["XX"]`), ví dụ `@char_lucy_weathered_ep03` | `CHAR VARIANT`, `ENV STATE`, `RACCORD` |

> Ngoại lệ Rule A về cú pháp: trong cặp staging kép `@env_xx (sub_N) + @veh_xx (sub_M)` là hai tag khác nhau → hợp lệ.

---

## 1. `idea_XX.md` — Dòng outline cảnh (Mục 7)

Bảng markdown, cột 1 = mã cảnh 3 chữ số, **cột 4 = địa điểm** (parser `idea_row_location` đọc cột này):

```text
| ID | Hồi | Thời lượng | Mã ENV, Sub-shot & Vector | Cast + Tọa độ | Số Shot | Hành động nhân–quả | Thoại | State & Raccord |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 012 | I | 4s | @env_02_salt_highway (sub_1) + @veh_01_mustang (sub_2) — hood-mount windshield, TOWARD lens | @char_desmond [Vehicle-Left Driver / Screen-Right], @char_lucy [Vehicle-Right Passenger / Screen-Left] | 1 shot | Desmond taps the stalled tachometer | Lucy: "Watch the needle." | base · @using_009 |
| 013 | I | 6s | @env_02_salt_highway (sub_3) — low-angle wheel ECU, AWAY from lens | Desmond, Lucy (off-frame in cabin) | 1 shot | Rear tire skims a glowing seam | No spoken words | base · @using_009 |
```

- Cảnh ngoại cảnh thuần: `@env_xx (sub_N) — shot`. Cảnh trong/nhìn vào cabin: **bắt buộc** `@env_xx (sub_N) + @veh_xx (sub_M) — shot`.
- Lỗi: `@veh_01_mustang (sub_2)` đứng một mình (thiếu env chủ) hoặc `@env_02_salt_highway (sub_1) + @veh_01_mustang` (thiếu `sub_M`) → `ENV FORMAT`; `@env_01_coupe_cabin` → `VEHICLE AS ENV`.
- Mỗi cảnh một dòng, không gộp `015–020`. Dòng cảnh ở cột 1 không được in đậm kèm chữ khác ngoài mã.

---

## 2. `idea_XX.md` — Checklist Gate 1 (Mục 10)

Cột đầu **luôn** là `G1-NN` (không bao giờ `1..N` — tránh parser nhầm với dòng cảnh):

```text
| ID | Tiêu chí | Kết quả | Ghi chú |
| :--- | :--- | :--- | :--- |
| G1-01 | Đủ 10 mục & 180/200 dòng cảnh đơn lẻ | PASS | 180 dòng |
| G1-02 | Cold Open 001–008 & Hồi IV đúng 10 cảnh | PASS | 171–180 |
| G1-03 | Anti-Redundancy & 3-Beat Staging | PASS | 3-Beat tại 036–038, 121–123 |
| G1-04 | Nhân–quả & 3 vòng cánh bướm | PASS | |
| G1-05 | 6 luật Show-Don't-Tell | PASS | |
| G1-06 | 4 Master 6s (068/088/128/162) | PASS | |
| G1-07 | Multishot 12–15% | PASS | 24 cảnh |
| G1-08 | Tài sản phe phái/quái vật & ngân hàng môi trường (env không chứa xe) | PASS | |
| G1-09 | Cast Lock & trạng thái episode-scoped | PASS | char_lucy_weathered_ep02 từ 090 |
| G1-10 | Mood & Kelvin Lock | PASS | |
| G1-11 | Asset Handoff & Policy-Safe | PASS | |
| G1-12 | Thoại 2–6 từ / No spoken words | PASS | |
| G1-13 | Khóa tag 1:1, plain name không còn (TODO) | PASS | |
| G1-14 | Staging phương tiện 3 tầng (dual staging, no Vehicle-as-ENV) | PASS | 41 cảnh cabin |
| G1-15 | Kế thừa [REUSED]/[NEW] & loại trừ EP_01 | PASS | |
```

---

## 3. `kb_XX.md` — Thẻ cảnh & trường `Bối cảnh & Raccord Môi trường`

- Heading thẻ: `#### Cảnh NNN — <tên> — <4s/6s/8s/10s>` (parser: `^#{3,6}\s*Cảnh\s+NNN`).
- **Dòng đầu tiên chứa chữ `Bối cảnh`** trong thẻ là dòng địa điểm (parser lấy env/sub/veh/veh_sub từ đó). Định dạng:

```text
- **Bối cảnh & Raccord Môi trường (Env, Raccord & Lighting Lock):** @env_02_salt_highway (sub_1) + @veh_01_mustang (sub_2) | **Raccord Ref:** @using_009 | **State:** base | **Lighting Lock:** high 11-o'clock sun, shadows toward bottom-right, 5600K
```

- Ngoại cảnh thuần: `... :** @env_02_salt_highway (sub_3) | **Raccord Ref:** ...`.
- Không viết chữ `Bối cảnh` ở dòng nào khác phía trên dòng này trong cùng thẻ.
- Voice replay trong kb: `- **Thoại:** VOICE REPLAY: "Six seconds—now!" (dashboard recorder)` — xem §8.

---

## 4. `ref_prompts_XX.md` — Khối prompt tham chiếu

- **Line 1** = Code trần (không `@`, viết thường, đúng registry). **Line 2** = toàn bộ prompt trên **một đoạn văn**, không dòng trống bên trong. Giữa hai khối đúng **một dòng trống**.
- **EP_01**: đủ bộ. **EP_02+**: chỉ khối của dòng `[NEW: EP_XX]`; tài sản `[REUSED]` (ví dụ `char_lucy`, `char_desmond`, `veh_01_mustang`) không xuất prompt — ảnh lấy bằng `python3 scripts/ada_autopilot.py inherit-refs --ep-dir EP_XX --prune-unused`.
- Ví dụ `ref_prompts_02.md` (rút gọn):

```text
env_02_salt_highway
Salt-Flat Anomaly Highway — [layout] ... No characters, no people, no hands, no vehicles, no vehicle cabins or cockpit interiors. ... Grid version: A 2x2 grid collage ... Top-left (sub_1 - ...); Top-right (sub_2 - ...); Bottom-left (sub_3 - ...); Bottom-right (sub_4 - ...). ... Color calibration: locked 5600K ...

veh_02_survey_rover
Vehicle Sub-Environment (Tier 1 veh_) — [rover identity] ... No characters, no people, no hands, no brand logos or text emblems. ... Top-left (sub_1 - Exterior Front Three-Quarter with door ajar); Top-right (sub_2 - Main Cabin Axis); Bottom-left (sub_3 - Cockpit / Control / Instrument Detail); Bottom-right (sub_4 - Inside-Looking-Out) ...

props_ep02_grid
A 5x2 reference grid of 10 distinct episode props ... (#1) ...; (#10) ...
```

- Cấm: `env_02_rover_cabin` (→ `VEHICLE AS ENV`), đặt chiếc rover có cảnh nội thất vào một ô của `props_ep02_grid`, khối `char_lucy_weathered` / `veh_01_mustang_damaged` ở EP_02+ (thuộc danh sách loại trừ EP_01).

---

## 5. `tag_registry_XX.md` — Bảng registry v6.1

```text
| Asset Description | Code | Tool tag | Plain name | Source |
| :--- | :--- | :--- | :--- | :--- |
| Desmond base 3-view | char_desmond | @char_desmond | Desmond | [REUSED: EP_01] |
| Lucy base 3-view | char_lucy | @char_lucy | Lucy | [REUSED: EP_01] |
| Hero coupe vehicle sub-env 2x2 | veh_01_mustang | @veh_01_mustang | the coupe | [REUSED: EP_01] |
| Salt-flat highway 2x2 | env_02_salt_highway | @env_02_salt_highway | the salt highway | [NEW: EP_02] |
| Survey rover cabin 2x2 | veh_02_survey_rover | @veh_02_survey_rover | the survey rover | [NEW: EP_02] |
| Lucy weathered (EP_02 only) | char_lucy_weathered_ep02 | @char_lucy_weathered_ep02 | Lucy | [NEW: EP_02] |
| Episode props grid | props_ep02_grid | @props_ep02_grid | prop #N | [NEW: EP_02] |
| Aegis mech unit 3-view | unit_aegis_mech | PENDING | (TODO) | [NEW: EP_02] [CONFIRM] |
```

- `Tool tag` = `@` + Code, hoặc `PENDING` khi ảnh chưa render (`REGISTRY TAG FORMAT`). Không có cột/tag tự đặt tên.
- `Plain name` = tên tiếng Anh tự nhiên dùng cho lần nhắc sau; `(TODO)` phải đi kèm `[CONFIRM]` ở Source và chặn Gate 1 (`REGISTRY PLAIN NAME`) đến khi người dùng đặt tên.
- `Source` = `[REUSED: EP_YY]` hoặc `[NEW: EP_XX]`.

---

## 6. Mode 4A (Phục hồi Tri-Keyframe) — `image_XX.md` (`NNNa`/`NNNb`/`NNNc`) & `video_XX.md` (`NNN |` JSON)

**Image Prompt** — mỗi cảnh gồm **3 ảnh đơn tiếp nối mạch truyện nhau** (`NNNa`, `NNNb`, `NNNc`), dùng cú pháp header `ID |` đứng riêng trên một dòng rồi xuống dòng viết prompt (một dòng duy nhất `< 2.400` ký tự, mục tiêu `< 2.200`, gate `EXCEEDS COMPACT CAP`). Các khối cách nhau đúng một dòng trống; tham chiếu cảnh dùng trực tiếp `@NNN` / `@NNNa` / `@NNNb` thay cho `@using_NNN`:

- **`NNNa |`** — Khung mở đầu / thiết lập bối cảnh & trạng thái đầu cảnh (nếu tiếp nối cảnh trước thì tham chiếu trực tiếp `@(N-1)` hoặc `@(N-1)c`).
- **`NNNb |`** — Khung diễn biến / điểm chuyển động giữa cảnh (nối mạch trực tiếp từ `@NNNa`).
- **`NNNc |`** — Khung kết quả / chốt trạng thái cuối cảnh (nối mạch trực tiếp từ `@NNNb`).

```text
012a |
(KB re-read: kb_02.md lines 0412–0431 | kb location: env_02_salt_highway sub_1 + veh_01_mustang sub_2) **Identity Anchor:** use references for @char_desmond and @char_lucy; keep exact faces, bodies, wardrobe. **Subject:** [RIG-03: both facing TOWARD the lens through the windshield] Desmond (LHD left driver seat appearing on screen-right, gripping wheel; ...) and Lucy (right passenger seat appearing on screen-left; ...). Desmond (188 cm) is noticeably taller than Lucy (174 cm). **Environment:** @env_02_salt_highway — panel sub_1: white salt flats and open road behind the rear window; @veh_01_mustang — panel sub_2: hood-mount view into the charcoal-black LHD cabin. @009 is a continuity-only reference from scene 009: keep exact set layout, lighting direction and wardrobe. **Props:** @props_ep02_grid — prop #3 brass decoder on the dash. **Lighting:** ... **Camera:** RIG-03 medium two-shot ... **Style Quality:** ... **Consistency Lock:** ... **Negative Prompt:** ...

012b |
(KB re-read: kb_02.md lines 0412–0431 | kb location: env_02_salt_highway sub_1 + veh_01_mustang sub_2) **Identity Anchor:** @012a continuity-only reference from opening beat; keep exact faces, bodies, wardrobe. **Subject:** [RIG-03] Desmond taps the tachometer while Lucy leans forward pointing toward the brass decoder ... **Environment:** @env_02_salt_highway — panel sub_1; @veh_01_mustang — panel sub_2. **Lighting:** ... **Camera:** ... **Style Quality:** ... **Consistency Lock:** ... **Negative Prompt:** ...

012c |
(KB re-read: kb_02.md lines 0412–0431 | kb location: env_02_salt_highway sub_1 + veh_01_mustang sub_2) **Identity Anchor:** @012b continuity-only reference from mid beat; keep exact faces, bodies, wardrobe. **Subject:** [RIG-03] Desmond grips the wheel harder as Lucy steadies the glowing brass decoder ... **Environment:** @env_02_salt_highway — panel sub_1; @veh_01_mustang — panel sub_2. **Lighting:** ... **Camera:** ... **Style Quality:** ... **Consistency Lock:** ... **Negative Prompt:** ...
```

- Ngoại cảnh thuần: trace `kb location: env_xx sub_N`, Environment chỉ có `@env_xx — panel sub_N: ...`.
- Không có đạo cụ: bỏ trường `**Props:**`.

**Video JSON (Phase II)** — dùng header `NNN |` xuống dòng và 1 object JSON tham chiếu trực tiếp bộ 3 ảnh `@NNNa @NNNb @NNNc` cùng các root tags (tổng tags ≤ 7):

```text
012 |
```
```json
{
  "duration": "10s",
  "references": " @012a @012b @012c @char_desmond @char_lucy @env_02_salt_highway @veh_01_mustang",
  "kb_trace": "KB re-read: kb_02.md lines 0412–0431 | kb location: env_02_salt_highway sub_1 + veh_01_mustang sub_2",
  "camera_motion": "...",
  "action": { "primary_action": "Smooth continuous progression from @012a through @012b to @012c...", "timing": "10 seconds" },
  "dialogue": { "speech": "(Lucy): \"Watch the needle.\"", "tone": "...", "lip_sync": "t=1.2s-2.8s (char_lucy speaks)" },
  "lighting_lock": "...",
  "negative_prompt": "VIDEO_NEGATIVE_PROMPT verbatim"
}
```

---

## 7. Mode 4B — `direct_video_XX.md` (Schema Gọn v6.3 JSON hoặc Prose, có gộp cảnh)

**Đơn cảnh:** key `"scene_NNN_video"` (`multi_shot_sequence` là list 1 phần tử `cut_1`); Prose header `[Scene NNN - Direct Cinematic Video Prompt (6s | RIG-XX | Decoupled Cut)]` và dòng thứ hai bắt đầu bằng `References: @... | KB re-read: ... | kb location: ...`.

**Schema Gọn v6.3 (11 trường bắt buộc — áp dụng cho cả đơn cảnh và gộp cảnh 2–4 cảnh liền kề):**

```json
{
  "scene_054-056_video": {
    "duration": "12 seconds",
    "references": " @char_desmond @char_lucy @env_02_salt_highway @veh_01_mustang",
    "kb_trace": "KB re-read: kb_02.md lines 1880–1951 | kb location: 054 env_02_salt_highway sub_1 + veh_01_mustang sub_2; 055-056 env_02_salt_highway sub_3",
    "subjects": "Compact anchors: Desmond (22yo, 188 cm, deep-teal camp shirt over cream henley, in LHD left driver seat) and Lucy (21yo, 174 cm, knotted brick-red shirt, olive-grey shorts, in right passenger seat) inside the 2006 S197 metallic tungsten-silver coupe. Desmond (188 cm) is noticeably taller than Lucy (174 cm).",
    "space_and_screen_direction": "180-DEGREE LOCK: Coupe hurtles from Screen-Left to Screen-Right across the salt flats; inside the LHD cabin, Desmond is on Vehicle-Left and Lucy is on Vehicle-Right.",
    "environment_lock": "Strictly anchor spatial geometry and horizon line to panels sub_1 and sub_3 of the salt highway reference sheet and panel sub_2 of the coupe vehicle sub-environment sheet.",
    "lighting_lock": "Harsh ~5600K overhead sunlight reflecting off the white salt crust with crisp downward shadows; zero Kelvin shift across all cuts.",
    "multi_shot_sequence": [
      { "cut": "cut_1", "source_scene": "054", "time": "0.0s–4.0s", "shot": "Medium two-shot through front windshield, 35mm prime, subjects facing TOWARD lens; true background: sunlit salt flats behind rear glass", "action": "Lucy spots the reflection ahead and shouts: 'They're here!' while Desmond grips the wheel.", "expression": "Lucy's mouth opens in an urgent cry, eyes locked ahead", "sound": "High-revving V8 roar and salt-crust tire crunch" },
      { "cut": "cut_2", "source_scene": "055", "time": "4.0s–8.0s", "shot": "Low ground-level tracking alongside rear tire, 24mm wide, moving Screen-Left to Screen-Right", "action": "...", "expression": "...", "sound": "..." },
      { "cut": "cut_3", "source_scene": "056", "time": "8.0s–12.0s", "shot": "Rear over-the-shoulder through windshield, 50mm prime, looking AWAY from lens toward the horizon", "action": "...", "expression": "...", "sound": "..." }
    ],
    "dialogue": { "speech": "Lucy: \"They're here!\"", "lip_sync": "Lucy's mouth articulates 'They're here!' during Cut 1 (t=2.0s), then locks firmly closed for Cuts 2–3; zero lip movement from Desmond." },
    "end_frame": "At t=12.0s, the coupe's front bumper crosses the glowing seam on the salt crust — decoupled from Scene 057's tight macro pedal insert.",
    "negative_prompt": "... countdown dialogue, wipes, dissolves, morphing between shots, cameras, filming tripods, camera rigs, film crew, dolly tracks ..."
  }
}
```

**Quy tắc v6.2 + v6.3 cho khối Direct Video JSON:**

| Trường | Quy tắc | Gate |
| :--- | :--- | :--- |
| 11 trường bắt buộc v6.3 | `duration`, `references`, `kb_trace`, `subjects`, `space_and_screen_direction`, `environment_lock`, `lighting_lock`, `multi_shot_sequence`, `dialogue`, `end_frame`, `negative_prompt` (tùy chọn: `scenes_excluded`, `offscreen_entities`, `opening_frame_t0`) | `MISSING V63 FIELD` |
| Cấm trường thừa cũ (v6.3) | Cấm xuất `scene_id`, `editorial_cut_contrast`, `rig_preset`, `transition_to_next`, `primary_narrative_action`, `pacing`, `performance_arc`, `music`, `tone`, `style_continuity`, và các object lồng nhau cũ (`cinematography_and_rig`, `dialogue_and_audio`, `decoupled_end_frame`…) | `DEPRECATED FIELD` |
| Cấm chia cut ở cấp khối (v6.3) | Cấm viết `"Cut 1... Cut 2..."` ở bất kỳ trường nào ngoài `multi_shot_sequence[]` và `lip_sync` | `PER-CUT SPLIT` |
| `multi_shot_sequence` | **List** (kể cả cảnh 1 shot); mỗi cut có `cut`, `time` (`"0.0s–4.0s"`), `shot`, `action` (tùy chọn `source_scene`, `expression`, `sound`); liên tục từ 0.0s, cut cuối = `duration` | `MULTI_SHOT FORMAT`, `DURATION SUM` |
| Số cut | ≤15s: tối đa 3 (4 chỉ khi mọi shot đơn giản, >4 lỗi); dài hơn: 3 cut / 15s; ≥4 thực thể + ≥3 cut → cảnh báo, chuyển Mode 4C Storyboard (§11) | `CUT DENSITY`, `STORYBOARD SUGGESTED` |
| Chuyển cảnh | Mặc định cắt thẳng (không dùng trường `transition_to_next`); từ chuyển cảnh giả chỉ nằm trong `negative_prompt` | `FAKE TRANSITION` |
| Mọi trường hình ảnh | Không danh từ thiết bị quay (`tripod`, `dolly`, `crane`, `camera rig`, `crew`…) | `CAMERA GEAR` |
| `speech` | 2–4 từ cảm thán; cấm đếm ngược | `DIALOGUE LENGTH` (cảnh báo), `COUNTDOWN` |
| `lip_sync` | Có thời điểm `t=X.Xs` + khóa miệng ở các cut khác (hoặc `No human mouth visible` cho mũ kín) | `LIP SYNC` |
| `references` | Mọi thực thể xuất hiện trong cut phải có tag; nhân vật cố ý ngoài khung → `"offscreen_entities": ["char_desmond"]` | `REF SYNC` |
| Toàn khối | JSON phải parse được | `JSON PARSE` |
| `scenes_excluded` | Cảnh để hậu kỳ trong dải không liên tục, ví dụ `"scenes_excluded": ["120"]` | `COVERAGE GAP` bỏ qua |
| Mã cảnh | Filler/bổ sung `scene_104A_video`; cảnh mở rộng `scene_123_video` + `"source_scene": "123-A"` | — |
| Ảnh tham chiếu | Header `Visual Reference Lock: <file>`; `opening_frame_t0` bắt đầu bằng `matching the reference image:` | — |

Prose tương đương:

```text
[Scene 054-056 - Direct Cinematic Video Prompt (12s | RIG-04 | Merged)]
References: @char_desmond @char_lucy @env_02_salt_highway @veh_01_mustang | KB re-read: kb_02.md lines 1880–1951 | kb location: 054 env_02_salt_highway sub_1 + veh_01_mustang sub_2; 055-056 env_02_salt_highway sub_3 | [cut breakdown per source scene] ...
```

- Coverage tính theo toàn dải (`scenes_covered` = 054, 055, 056 → không `COVERAGE GAP`); gate miễn giới hạn thời lượng đơn cảnh và độ dài thoại cục bộ cho khối gộp; env/panel được chấp nhận nếu khớp bất kỳ cảnh nào trong dải.

---

## 8. Marker `VOICE REPLAY`

Dùng khi một thực thể ghi âm / loa / thiết bị phát lại câu thoại đã nói:

- Prose / kb: `VOICE REPLAY: "Six seconds—now!"`
- JSON: `"voice_replay": "Six seconds—now!"` (trong `dialogue` / `dialogue_and_audio`).
- Câu phải trùng nguyên văn một câu thoại **trước đó trong cùng file** hoặc một mục canon `prior_episode_voice_replays`; nếu không → `VOICE REPLAY`.

---

## 9. Dòng KB trace

| Vị trí | Định dạng |
| :--- | :--- |
| Image Prompt | Nội tuyến ngay sau tiêu đề trên dòng 1: `(KB re-read: kb_XX.md lines AAAA–BBBB \| kb location: env_xx sub_N [+ veh_xx sub_M])` |
| Video JSON / Direct JSON | Trường `"kb_trace": "KB re-read: kb_XX.md lines AAAA–BBBB \| kb location: ..."` |
| Direct Prose | Dòng 2 (`References: ... \| KB re-read: ... \| kb location: ...`) |
| Đầu batch (tùy chọn) | `KB re-read: kb_XX.md lines AAAA–BBBB (Cảnh NNN–MMM)` |

Số dòng 4 chữ số, dấu gạch `–`. Thiếu trace → `KB TRACE`; location không khớp thẻ kb → `KB LOCATION MISSING/MISMATCH`; thiếu sub → `KB SUB-SHOT MISSING`; kb có veh nhưng prompt thiếu → `VEH MISSING`.

---

## 10. Bảng mã gate (`audit_gate.py`)

`TAG FORMAT` · `REGISTRY TAG FORMAT` · `REGISTRY PLAIN NAME` · `UNREGISTERED TAG` · `DUPLICATE @TAG (Rule A)` · `@-SPACING VIOLATION (Rule B)` · `VEHICLE AS ENV` · `ENV FORMAT` · `VEH MISSING` · `ENV STATE` · `CHAR VARIANT` · `RACCORD` · `KB LOCATION MISSING/MISMATCH` · `KB SUB-SHOT MISSING` · `KB TRACE` · `COVERAGE GAP` · `VOICE REPLAY` · `EXCEEDS COMPACT CAP` · `3-POINT OPTICAL AXIS VIOLATION` · `ANTI-DAISY-CHAIN VIOLATION` · Policy / Brand IP.

**v6.2/v6.3 craft & schema checks:** `JSON PARSE` · `DURATION SUM` · `CUT DENSITY` · `STORYBOARD SUGGESTED` (cảnh báo) · `FAKE TRANSITION` · `CAMERA GEAR` · `COUNTDOWN` · `LIP SYNC` · `DIALOGUE LENGTH` (cảnh báo) · `REF SYNC` · `PER-CUT SPLIT` · `DEPRECATED FIELD` · `MISSING V63 FIELD` · `MULTI_SHOT FORMAT`. Bộ lọc Policy dùng gốc từ `\bword\w*` (bắt `violently`, `panicked`, `choked`, `screams`, `terrifying`, `bloodshot`), allowlist `gunmetal`. Luôn bật cho EP_02+; EP_01 đóng băng bật bằng `--craft` (các khối v6.2 cũ trong EP_01 chỉ báo warning cho `PER-CUT SPLIT` / `DEPRECATED FIELD`).

Lệnh kiểm: `python3 scripts/audit_gate.py --mode image|video|direct_video|registry|all --file <output> --kb kb_XX.md --registry tag_registry_XX.md --ep-id XX`. Phiên sản xuất gặp lỗi gate/script: DỪNG và báo mã lỗi — không sửa file trong thư mục skill.

**v7.2 storyboard sheet checks (§11):** `SHEET PANELS` · `SHEET CAPTIONS` · `SHEET FRESH` · `SHEET REFS ROLE` · `SHEET SHOTS` · `SHEET TEXT` / `SHEET LENGTH` (cảnh báo) · `SHEET REF` · `PANEL ANCHOR` · `INDEPENDENT FRAMES`. **v7.0 checks còn hiệu lực:** `USING TAG` · `RACCORD` (`@NNN` / `@NNNsb` / `@NNNend`) · `@REF LIMIT` · `REFERENCE USE` (cảnh báo) · `PIXEL LOCK` (cảnh báo) · `MISSING V7 FIELD` · `SHOT FORMAT` · `SHOT LENGTH` · `TRANSITION OUT` · `READABLE LIMIT` · `TIMED BEATS` · `BEAT LENGTH` / `BEAT FILLER` / `DUPLICATE BEAT` (cảnh báo) · `CLIP LENGTH` (cảnh báo) · `BOILERPLATE` (cảnh báo, mọi tập không đóng băng) · `LINEUP RISK` (cảnh báo) · `GRID LOCK` (cảnh báo) · `GRID CELL` · `GRID MISMATCH` · `EDIT PLAN`. `REF SYNC` từ v7.0 chấp nhận bất kỳ thành viên nào của một họ biến thể dùng chung tên thường. Gate PASS chỉ xác nhận cấu trúc văn bản — trạng thái sản xuất giữ `render review pending`.

---

## 11. Hợp đồng v7.0 — Header `ID |`, Mode 4C Storyboard-to-Video, Direct 10s/15s, `edit_plan.json`

Mẫu đầy đủ đạt gate 0 lỗi / 0 cảnh báo nằm trong `references/templates_v7/`. Luật nội dung: `project_lock.md` §4.17–4.22; quy trình: `storyboard_video_agent.md`.

### 11.1. Header `ID |`

| Chế độ | Header | Thân | Tên file render |
| :--- | :--- | :--- | :--- |
| Ref sheet (Bước 2.5) | `char_name_variant \|`, `env_06_ridge \|` | 1 đoạn văn xuôi | `char_name_variant.png` |
| Mode 4A image (3 ảnh đơn tiếp nối) | `001a \|`, `001b \|`, `001c \|` | Mỗi khối 1 dòng < 2.400 ký tự | `001a.png`, `001b.png`, `001c.png` |
| Mode 4C Pha I — tấm storyboard (v7.2) | `001sb \|` | 1 đoạn prompt tạo **một** ảnh 3–6 khung | `001sb.png` (sửa: `001sb_v2.png`) |
| Mode 4C Pha II / Direct 10s–15s / Mode 4A video | `001 \|` (gộp: `054-056 \|`, filler: `104A \|`) | 1 object JSON | `001.mp4` |

- Header đứng riêng một dòng; thân ở dòng kế tiếp; các khối cách nhau đúng 1 dòng trống. Có thể bọc cả cụm trong ` ```text ` để copy; gate đọc header ở mọi vị trí.
- Không dùng `[Scene …]`, key `"scene_NNN_video"` hay trường `"scene_id"` trong file v7.0.

### 11.2. Tham chiếu và lưới

| Mục | Định dạng | Gate |
| :--- | :--- | :--- |
| Tham chiếu cảnh | `@006`, `@046` (thay `@using_NNN`); trỏ về cảnh trước | `USING TAG`, `RACCORD` |
| Tấm storyboard / khung cuối (v7.2) | `@001sb` chỉ trong clip 001; `@012end` = khung cuối thật của clip 012, chỉ dùng ở clip sau | `SHEET REF`, `RACCORD` |
| Registry | Thêm cột 6 `Grid`: `\| Asset Description \| Code \| Tool tag \| Plain name \| Source \| Grid \|` với `2x2` / `3x3` / `—` | `GRID MISMATCH` |
| Lưới 3×3 | `@env_xx cell 4 (row 2, column 1, single full-frame view)` + `Single full frame from this cell, no 3x3 grid.` | `GRID LOCK`, `GRID CELL` |
| Lưới 2×2 | `@env_xx — panel sub_2` (như v6.x) | `KB SUB-SHOT MISSING` |
| kb location | `@env_06_ridge (cell 4)` hoặc `@env_xx (sub_N) + @veh_xx (sub_M)`; `kb_trace`: `kb location: env_06_ridge cell 4` | `KB LOCATION MISSING/MISMATCH` |

### 11.3. Pha I — Tấm storyboard (`001sb |`, v7.2)

```text
002sb |
(KB re-read: kb_06.md lines 0007–0009 | kb location: env_06_ridge cell 7) Create a BRAND NEW image from scratch: ONE photorealistic cinematic storyboard sheet with EXACTLY FIVE sequential panels for EP 06 CLIP 002, 10 seconds. Do not use, reproduce, edit or trace any earlier storyboard. Input images are design references only: image1 = 001end.png, the true final frame of clip 001, opening continuity for panel 01; image2 = Mara identity; image3 = Teo identity; image4 = env_06_ridge cell 7. Layout: two large landscape panels in the top row, three in the bottom row, narrow cream gutters, small header "EP 06 · CLIP 002 · 10s". Caption strips only outside each frame: "01 · 00–02s", "02 · 02–04s", "03 · 04–06s", "04 · 06–08s", "05 · 08–10s". Exactly five pictures, no sixth cell, no text inside the picture area. Panel 01 00–02s: … Panel 05 08–10s: … These are five key moments within three shots, not a five-shot editing instruction. Negative Prompt: lineup, frontal ensemble portrait, extra people, duplicated characters, text inside frames, watermark.
```

| Luật | Gate |
| :--- | :--- |
| `EXACTLY N panels`, N = 3–6 | `SHEET PANELS` |
| Chú thích `NN · start–end s` ngoài khung, đủ N, nối liền 0 → duration | `SHEET CAPTIONS`, `CLIP LENGTH` |
| Câu tạo mới (brand new / from scratch / do not edit or trace) | `SHEET FRESH` |
| Vai trò ảnh đầu vào (`image1 = …`; nối clip: `image1 = NNNend.png`) | `SHEET REFS ROLE` |
| `N key moments within K shots`, K ≤ 3 | `SHEET SHOTS` |
| Không chữ trong vùng ảnh; prompt gọn (< 6.000 ký tự) | `SHEET TEXT`, `SHEET LENGTH` (cảnh báo) |
| Ảnh khung độc lập `001a \|` ở tập ≥ EP_06 | `INDEPENDENT FRAMES` |

### 11.4. Pha II — Video JSON (`001 |`) và Direct 10s/15s

| Trường | Bắt buộc | Định dạng |
| :--- | :--- | :--- |
| `duration` | ✔ | `"10 seconds"` hoặc `"15 seconds"`, khớp `duration_seconds` của clip trong `edit_plan.json`; không có mặc định (`CLIP LENGTH`) |
| `references` | ✔ | Mode 4C: `" @001sb @char_x @env_xx …"` — đúng một tấm của chính clip + tag gốc (+ `@NNNend` khi nối); Direct: tag gốc. Tổng ≤ 7 (`@REF LIMIT`, `SHEET REF`) |
| `kb_trace` | ✔ | `KB re-read: kb_XX.md lines AAAA–BBBB \| kb location: env_xx cell N` |
| `storyboard_panels` | ✔ khi có tấm | Số khung của tấm (3–6) (`PANEL ANCHOR`) |
| `reference_use` | ✔ khi có tấm | Gọi tên `001sb.png`; tấm chỉ dẫn bố cục và nhịp — không vẽ viền khung, chú thích, lưới (`REFERENCE USE`, `SHEET REF`) |
| `camera` | ✔ | `{"framing", "movement", "lens", "true_background"}` — không danh từ thiết bị quay |
| `subjects_and_staging` | ✔ | `{"cast_positions", "opening_frame": "At 0s, matching panel 01 of the sheet …"}` (hoặc `matching 001end.png and panel 01`) (`PIXEL LOCK`) |
| `shots[]` | ✔ | 1–3 phần tử, liền nhau 0 → `duration`, mỗi shot ≥ 2,0s; khóa: `start`, `end`, `framing`, `action`, `transition_out`, `readable_characters` (≤ 2), `background_only`, và `storyboard_panel` (Mode 4C: số hoặc danh sách) **hoặc** `environment_reference` (Direct); tùy chọn `set_zone_note`, `viewer_purpose` |
| `transition_out` | ✔ | `"Straight cut."` giữa các shot; `"end of clip"` ở shot cuối (`TRANSITION OUT`) |
| `lighting_lock` | ✔ | 1 câu khóa ánh sáng ngắn |
| `dialogue` | ✔ | `{"speech", "lip_sync"}` — 2–4 từ, `lip_sync` có `t=` (`LIP SYNC`) |
| `audio` | ✔ | `{"on_set_sound"}` |
| `end_frame` | ✔ | `"At 10s, matching panel 05 of the sheet …"` (`PIXEL LOCK`) |
| `negative_prompt` | ✔ | Nơi duy nhất cho từ phủ định; Mode 4C thêm `panel borders, captions, storyboard grid, split screen` |
| `timed_beats[]` | ✔ | Phủ kín 0 → `duration`, không hở/chồng; ≥ 5 nhịp, mỗi nhịp 1,5–3,0s; Mode 4C: mỗi beat có `storyboard_panel` nguyên, không lùi (`TIMED BEATS`, `PANEL ANCHOR`) |
| Tùy chọn | — | `offscreen_entities`, `render_lock`, `ten_second_action_lock`, `action_coverage_lock`, `character_performance`, `style_continuity`, `opening_frame` |

- Trường thiếu → `MISSING V7 FIELD`; shot sai cấu trúc → `SHOT FORMAT`; tham chiếu `@NNNa` → `INDEPENDENT FRAMES`. Object có `multi_shot_sequence` vẫn kiểm theo v6.3 (§7).
- Mẫu đầy đủ: `templates_v7/storyboard_sheet_06.md`, `templates_v7/storyboard_video_06.md`, `templates_v7/direct10_06.md`.

### 11.5. `edit_plan.json`

```json
{
  "episode": "EP_06",
  "source_script": "kb_06.md",
  "clips": [
    {"clip_id": "001", "source_scenes": ["001"], "act": "I", "duration_seconds": 10, "source_duration_seconds": 6, "delta_seconds": 4}
  ]
}
```

- Không có thời lượng mặc định: mỗi clip tự chọn `duration_seconds` = 10 hoặc 15 theo hành động; một tập được trộn cả hai (không có trường `clip_seconds` chung).
- Mọi cảnh trong `kb_XX.md` phải có mặt trong ít nhất một clip; ID nguồn giữ nguyên; `delta_seconds = duration_seconds − source_duration_seconds` (`EDIT PLAN`). Kiểm: `audit_gate.py --mode edit_plan --file edit_plan.json --kb kb_XX.md`.

### 11.6. Lệnh kiểm v7.0

```bash
python scripts/audit_gate.py --mode edit_plan    --file EP_XX/edit_plan.json --kb EP_XX/kb_XX.md
python scripts/audit_gate.py --mode image        --file EP_XX/storyboard_sheet_XX.md --kb EP_XX/kb_XX.md --registry EP_XX/tag_registry_XX.md
python scripts/audit_gate.py --mode direct_video --file EP_XX/storyboard_video_XX.md --kb EP_XX/kb_XX.md --registry EP_XX/tag_registry_XX.md
python scripts/ada_autopilot.py gate-check --ep-dir EP_XX --phase 3c
```

---

## 12. Hồ sơ tập v7.1 — Ledger, quyết định, bài học, QC, báo cáo tổng quan, sync

`ada_autopilot.py init` tạo sẵn bốn file mẫu (decisions, lessons, qc_notes, continuity_ledger) nếu chưa có. Mẫu đã điền: `templates_v7/continuity_ledger_06.md`.

### 12.1. `continuity_ledger_XX.md` (bắt buộc từ EP_06 — `project_lock.md` §4.25)

```markdown
| ID | Cast, position & direction | Props + hand | Wardrobe state | Body marks + side | Count real/visible | Change + cause |
| --- | --- | --- | --- | --- | --- | --- |
| 001 | Mara high on the crack, Screen-Left; Teo 3 m lower, Screen-Right | Mara: hammer in right hand, bolt in left hand | Mara shell jacket dry | — | anchor bolts 3/1 | 2 spare bolts hidden in her chest pouch |
```

| Luật | Gate |
| :--- | :--- |
| Đủ 7 cột (tên tiêu đề như trên), mỗi cảnh kb đúng một dòng, ID dạng `001` / `104A` / `054-056` | `LEDGER FORMAT`, `LEDGER COVERAGE` |
| Không ô trống — dùng `—` | `LEDGER CELL` |
| Đạo cụ ghi tay cầm (left/right/both/stowed/clipped…) | `LEDGER HAND` (cảnh báo) |
| Dấu vết / bộ phận cơ khí ghi bên (left/right/centre) | `LEDGER SIDE` (cảnh báo) |
| `real/visible`, visible ≤ real; ít hơn thì nêu lý do bị che | `LEDGER COUNT`, `LEDGER OCCLUSION` (cảnh báo) |
| Policy-Safe Lexicon | Policy |

Kiểm: `audit_gate.py --mode ledger --file EP_XX/continuity_ledger_XX.md --kb EP_XX/kb_XX.md` (hoặc `gate-check --phase 2`).

### 12.2. `decisions_XX.md`, `lessons_XX.md`, `qc_notes_XX.md`

| File | Cột |
| :--- | :--- |
| `decisions_XX.md` (nguồn sự thật #1) | `Date · Decision · Scope (episode / series) · Affected files · Status` |
| `lessons_XX.md` | `Date · Problem (where) · Root cause · Fix (source files) · Rule / detection added · Scope` |
| `qc_notes_XX.md` | `QC # · Clip ID · Time · Frame file · Area · Problem · Expected result · Root cause · Fixed in · Status` |

- QC: chụp khung hình, đánh số, khoanh vùng, ghi mốc thời gian, mô tả lỗi, nêu kết quả mong muốn. Câu đầu file luôn ghi: khoanh đỏ / mũi tên là ký hiệu của người duyệt, không phải chi tiết trong phim.
- ID clip đã duyệt xong được thêm vào `pipeline_state.json → render_review.reviewed_ids`; chỉ người dùng đánh dấu duyệt.

### 12.3. Báo cáo tổng quan `overview_XX.html` (bắt buộc ở phiên tiếp quản / QC)

Một trang HTML tĩnh ưu tiên sơ đồ: tóm tắt truyện · sơ đồ quan hệ nhân vật (ai truy ai, ai cứu ai, nhân vật nhiều dạng) · trạng thái/biến thể theo thời gian · bối cảnh và trục địa lý · **doc map** (file nào, phục vụ gì, liên kết ra sao) · quy trình sản xuất và vị trí hiện tại · danh sách lỗi/mâu thuẫn kèm vị trí. Mục tiêu: người duyệt hiểu và quyết định nhanh.

### 12.4. `viewer_purpose` (tùy chọn, JSON v7)

Trong mỗi phần tử `shots[]`: `"viewer_purpose": "delay the pursuer's identity — only boots in smoke"`. Không có gate; Producer đọc khi duyệt.

### 12.5. Đối chiếu hai bản xuất (`--mode sync`)

Khi cùng một bộ prompt có hai bản (ví dụ `direct_video_XX.md` để đọc và `direct_video_XX.json` để máy dùng), chạy:

```bash
python scripts/audit_gate.py --mode sync --file EP_XX/direct_video_XX.md --against EP_XX/direct_video_XX.json
```

Gate so tập ID và nội dung từng object (`SYNC MISSING`, `SYNC MISMATCH`, `SYNC PARSE`, `SYNC DUPLICATE`). Khi chuyển định dạng (MD / CSV / JSON / HTML) phải giữ nguyên ràng buộc, thứ tự, trạng thái và tham chiếu.

### 12.6. Bảng duyệt render 0,5s và khung cuối (v7.2)

```bash
python scripts/make_review_sheet.py EP_XX/video/001.mp4                      # 001_review_1.jpg … (khung mỗi 0,5s, nhãn t=)
python scripts/make_review_sheet.py EP_XX/video/001.mp4 --last-frame --no-sheet --out EP_XX/continuity   # 001end.png
```

Cần ffmpeg (trên PATH hoặc `pip install imageio-ffmpeg`) và Pillow. Bảng duyệt là bước bắt buộc trước khi người dùng đánh dấu clip đã duyệt.

---

## 13. Bổ sung Định dạng Kịch tính & `Mise-en-Scène` (v7.3 — tương thích parser)

- **Bảng Kịch tính trong `idea_XX.md` (tùy chọn từ EP_06+):** Cho phép thêm bảng Hồ sơ Nội tâm (`CW-01..`), Đối lập 4 Góc (`4C-01..`), Thang giá trị Chủ đề (`TH-01..`) và Bối cảnh Iceberg (`WB-01..`). **Quy tắc bắt buộc:** Cột 1 dùng mã có chữ cái (`CW-01`, `4C-A`), tuyệt đối không dùng số 3 chữ số (`001`) giống bảng Outline ở Mục 1 để `parse_units` không nhận nhầm thành `IdeaRow`.
- **Dòng `Mise-en-Scène` trên Thẻ `kb`:** Trong trường `Cú máy / Dàn dựng` (hoặc ghi chú dưới `Đạo diễn / Ánh sáng`), có thể ghi gọn định lượng: `Parity: Suspense | Proxemics: Personal (0.8m) | Frame: Tight Closed | Placement: Off-center bottom vs Top third | Orientation: 3/4 back | Prop: Compass`. Không làm thay đổi dòng `Bối cảnh` hay bất kỳ trường máy kiểm nào ở §2.

