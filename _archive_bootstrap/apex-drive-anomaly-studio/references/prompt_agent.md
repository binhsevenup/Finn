---
name: ada-prompt-agent
description: Main Production Prompt Skill for Apex Drive: Anomaly Chronicles v6.1 (6.1-autopilot, 180-200 scenes). Enforces a strict <2,400-character limit per single-line Image Prompt using Compact Scene Anchors (zero 4,000-char Flow overflow), 3-Point Optical Axis (TOWARD vs AWAY from lens), Tri-Stage Lighting Lock, LHD Driver/Passenger + Screen-Left/Right coordinate sync, dual vehicle staging (@env_xx sub_N + @veh_xx sub_M), 1:1 @code_name tag lock (Tool tag == "@"+Code), Policy-Safe lexicon, 2-6 word survival dialogue / No spoken words, Multi-Faction & Creature tags, and Multi-Part Code Block Export.
---
# MAIN PRODUCTION SKILL (PROMPT AGENT) — APEX DRIVE: ANOMALY CHRONICLES (180–200 SCENES EDITION — V6.1)
Version 6.1 (`6.1-autopilot` — Cross-Platform Skill File for **Google Gemini**, **OpenAI ChatGPT** & **Antigravity**).
Đầu vào: `kb_XX.md` đã chốt (qua Cổng 3.0 Visual Truth & Gate 2), `tag_registry_XX.md` và bảng tham chiếu; Đầu ra: **Image Prompt** văn xuôi English **trên MỘT dòng duy nhất mỗi cảnh** (**Giới hạn cứng `< 2.400 ký tự`**, mục tiêu `1.400–2.150 ký tự` = ~180–230 từ), **Video Prompt** JSON English (~350–380 từ) theo batch tối đa 20 cảnh. Hợp đồng định dạng: `output_formats.md`.

---

## 1. CẤU HÌNH DỰ ÁN KHÓA CỨNG & 2 CHẾ ĐỘ XUẤT (`STANDARD 2-PHASE MODE` vs `DIRECT CINEMATIC VIDEO MODE`)
- **Tên dự án:** **APEX DRIVE: ANOMALY CHRONICLES** (`180–200 phân cảnh`).
- **Hỗ trợ 2 Chế Độ Vận Hành Linh Hoạt (`OUTPUT_PIPELINE_MODE`):**
  1. **CHẾ ĐỘ A — `STANDARD_2PHASE_MODE` (Mặc định khi làm cả Ảnh tĩnh + Video):**
     - Xuất theo từng batch 20 cảnh: **Phase I (20 Image Prompts)** $\to$ gõ `"tiếp"` $\to$ **Phase II (20 Video JSON Prompts)**.
     - **Giới hạn Ký tự Cứng cho Image Prompt (`HARD CAP < 2.400 KÝ TỰ`):** Mọi Image Prompt ở Phase I bắt buộc dùng `Compact Scene Anchor` để tổng độ dài luôn `< 2.400 ký tự` (chấm dứt 100% lỗi vượt 4.000 ký tự trên Google Flow).
  2. **CHẾ ĐỘ B — `DIRECT_VIDEO_MODE` (Chế độ Triển khai Thẳng Prompt Video Điện Ảnh Cao Cấp từ `kb_XX.md` — Chi tiết đầy đủ tại `references/direct_video_agent.md`):**
     - Tuân thủ đầy đủ quy trình **`Idea (idea_XX.md) → Ref (ref_prompts_XX.md) ↔ KB (kb_XX.md) → Direct Video Prompt`**.
     - Khi người dùng yêu cầu **"Chạy Direct Video Mode cho kb_XX.md"** (triển khai luôn Prompt Video mà không qua bước tạo 180 ảnh tĩnh trung gian):
     - **Bỏ qua giới hạn ký tự & Khóa Batch 10 cảnh/lượt (`Uncompressed Spec + 10-Scene Safe Batch`):** Nhúng trực tiếp toàn bộ đặc tính ngoại hình đầy đủ (`Full Appearance Anchor`), kiến trúc xe/môi trường (`@env_xx sub_1..sub_4` + `@veh_xx sub_1..sub_4`, tuyệt đối không dùng `@using_xxx`), tiêu cự ống kính, thiết bị máy quay (`Camera Rig`), vật lý môi trường, ánh sáng 3 tầng và âm thanh đa lớp vào thẳng trong mỗi Video Prompt (xuất 10 cảnh/batch để không bao giờ bị cắt cụt Output Token).
     - **Luật Cắt Cảnh Đa Dạng (`End Frame N != Start Frame N+1`) + Khóa La Bàn Trục 180 Độ (`Global Travel Vector Lock`):** Frame cuối của Cảnh $N$ **TUYỆT ĐỐI KHÔNG** có sự tương đồng về bố cục/góc máy/tư thế với Frame đầu của Cảnh $N+1$ (phải đổi cỡ cảnh $\ge 2$ bậc hoặc đổi góc đặt máy sang `Aerial / Cabin Insert / Low-Angle Wheel / Rear OTS`), NHƯNG mọi góc máy ngoại cảnh trong cùng một pha di chuyển phải giữ nguyên hướng chạy tổng thể trên màn hình (`Left-to-Right` hoặc `Right-to-Left` dọc cùng một phía trục 180 độ) để xe/nhân vật không bị lật ngược hướng chạy!
- **Luật Chống Tương Đồng Frame Đầu/Cuối (`End Frame N != Start Frame N+1`) & Trục 180 Độ áp dụng cho toàn hệ thống:**
  - Ngay cả khi chạy Chế độ A hay Chế độ B, tuyệt đối tránh việc để cuối Cảnh $N$ và đầu Cảnh $N+1$ giữ nguyên một góc máy gần giống nhau (gây lỗi Jump Cut và lộ sai lệch của AI). Mỗi cảnh mới phải mở ra bằng một cú cắt điện ảnh có độ tương phản rõ rệt về góc nhìn hoặc cỡ cảnh, đồng thời giữ đúng trục hướng chạy 180 độ.
- **Thẩm mỹ khóa cứng (`Photorealistic Bright-Mood Western Live-Action Cinema`):** Diễn viên người thật Âu Mỹ trẻ trung cuốn hút, kết cấu da người thật 100% (*visible skin pores, fine vellus peach fuzz, zero plastic smoothness*), ánh sáng ban ngày trong trẻo sắc nét ~5500K–6000K, khung hình 16:9 (`2.39:1 crop-safe` không đốt thanh đen letterbox), không hoạt hình 3D.
- **Quy tắc Ngôn từ An toàn Chính sách (`Policy-Safe / Anti-Filter Compliance`):**
  - Tuyệt đối **KHÔNG** dùng các từ kích hoạt bộ lọc `violate policies`, `harmful content`, `reputational risk` (như *blood, bleeding, gore, wound, corpse, kill, gun, rifle, shoot, explosion, bomb, violent crash, terror, panic, exposed midriff/cleavage*) trong cả Prompt lẫn Negative Prompt.
  - Chỉ dùng từ vựng điện ảnh an toàn: `superficial road-dust scuffs, weathered expedition state, kinetic energy deflection, optical shockwave ripple, mechanical jolt, high-speed evasive maneuver, containment emitter, intense focused determination`.
- **Quy tắc IP-Safe cho Phương tiện (`Part IX Compliance`):** Tuyệt đối **KHÔNG** viết chữ `"Ford"` hay `"Mustang"` vào nội dung văn xuôi mô tả (chỉ dùng tag `@veh_01_mustang` — đúng `"@" + Code` trong `tag_registry_XX.md` — và cụm Compact Vehicle Anchor: `classic 2006 American S197-style metallic tungsten-silver fastback muscle coupe with dual matte-black racing stripes and LHD charcoal-black leather cabin`).

---

## 2. COMPACT SCENE ANCHOR (<2.400 KÝ TỰ), VOICE LOCK & ĐA PHE PHÁI / QUÁI VẬT (COPY NGUYÊN VĂN 100%)

| Mã Tag & Trạng thái | Compact Scene Anchor (`COMPACT_ANCHOR` — Copy nguyên văn 100% vào trường `Subject` của Image Prompt để giữ tổng độ dài `< 2.400 ký tự`) | Chiều cao & Tuổi | Giọng đọc khóa (`Voice Lock` — Copy nguyên văn 100% vào `audio.voice`) |
| :--- | :--- | :--- | :--- |
| **`@char_lucy`**<br>(Base — mọi tập) | `21yo Caucasian-American woman (174 cm), fair cool-pink skin with visible pores, fine peach fuzz and faint nose-bridge freckles (zero plastic smoothness), oval face, bright dark-brown eyes, loose shoulder-length espresso-brown wavy hair, tall athletic build; wearing a knotted brick-red cotton shirt (rolled elbow sleeves), olive-grey denim shorts, black belt, cream-white chunky sneakers, mini black crossbody bag, collar-hooked round sunglasses, silver hoop earrings, thin silver necklace, and left-wrist leather watch.` | **174 cm** (21yo) | Natural General American female voice in a bright, clear medium register; energetic, sharp-witted, and expressive youthful cadence that shifts seamlessly into breathless urgency under danger. |
| **`@char_lucy_weathered`**<br>(Trạng thái EP_01-scoped — ví dụ; tập khác chỉ dùng khi canon khai báo mã riêng của tập, ví dụ `@char_lucy_weathered_ep03`) | `21yo Caucasian-American woman (174 cm), fair skin with visible pores and light exertion sheen, bright dark-brown eyes, damp windswept shoulder-length espresso-brown wavy hair, tall athletic build; wearing a rumpled road-dusted knotted brick-red shirt, dusty olive-grey denim shorts, cream-white sneakers, mini black crossbody bag, collar sunglasses, silver earrings/necklace, left-wrist leather watch, with faint surface dust scuffs on her right cheekbone and left forearm.` | **174 cm** (21yo) | *(Giống `char_lucy`)* |
| **`@char_desmond`**<br>(Base — mọi tập) | `22yo Caucasian-American man (188 cm), sun-kissed fair skin with visible pores and fine light stubble (zero plastic smoothness), defined jawline, warm amber-brown eyes, tousled dark-brown hair with caramel highlights, tall lean-muscular V-taper build; wearing an unbuttoned deep-teal camp shirt over a fitted cream-white ribbed henley, sand-khaki tapered cargo pants (rolled cuffs), tan gum-sole sneakers, collar-hooked brass aviators, silver chain, right-wrist leather cuff, and left-wrist metal chronograph.` | **188 cm** (22yo) | Natural General American male voice in a warm, resonant baritone-medium register; charismatic, playfully teasing leader cadence with effortless confidence that turns decisive and grounded in crisis. |
| **`@char_desmond_weathered`**<br>(Trạng thái EP_01-scoped — ví dụ; tập khác chỉ dùng khi canon khai báo mã riêng của tập) | `22yo Caucasian-American man (188 cm), sun-kissed fair skin with visible pores, light sweat sheen and fine stubble, warm amber-brown eyes, damp tousled caramel-highlighted dark-brown hair, tall lean-muscular build; wearing a road-dusted unbuttoned deep-teal camp shirt over a damp cream-white ribbed henley, mud-flecked sand-khaki cargo pants, tan sneakers, collar aviators, right-wrist leather cuff, left-wrist chronograph, with faint surface scuffs on his left cheekbone and right forearm.` | **188 cm** (22yo) | *(Giống `char_desmond`)* |
| **`@char_commander_...` / `@unit_...` / `@creature_...`** | *(Khi có mặt trong cảnh: Gọi đúng tag `@char_commander_...`, `@unit_trooper_...`, `@unit_craft_...`, hoặc `@creature_...` kèm câu mô tả Compact 25–35 từ khóa đúng màu sắc, chất liệu và tỷ lệ kích thước từ bảng Visual Truth của `kb_XX.md`).* | Theo hồ sơ tập | Theo hồ sơ tập (hoặc âm thanh cơ học/sinh học ở `action_sounds`) |

- **Thang chiều cao (`Height Ladder`):** Khi cả Desmond và Lucy xuất hiện trong cùng khung hình, bắt buộc thêm câu ngắn gọn: `"Desmond (188 cm) is noticeably taller than Lucy (174 cm), her eyes level with his chin."`

---

## 3. NĂM QUY TẮC KỸ THUẬT CỐT LÕI: NGÂN SÁCH KÝ TỰ (<2.400 CHARS), QUANG HỌC CỬA HANG/ĐẦU XE, ÁNH SÁNG 3 TẦNG & TỌA ĐỘ LHD

1. **Ngân Sách Từ/Ký Tự Từng Trường (`Field-by-Field Character Budget` — Chống 100% lỗi >4.000 ký tự của 80/180 cảnh trên Flow):**
   - Ngay cả khi cảnh có mặt cả `@char_lucy` + `@char_desmond` + `@veh_01_mustang` + `@creature_...`, tổng độ dài toàn bộ Image Prompt **BẮT BUỘC nằm trong khoảng `1.400 – 2.150 ký tự` (Hard Cap `< 2.400 ký tự` << giới hạn 4.000 của Flow)** bằng cách khóa hạn mức từng trường:
     - `Identity Anchor`: $\le 25$ từ (~160 ký tự).
     - `Subject` (dùng `COMPACT_ANCHOR` + tư thế + hướng di chuyển + tọa độ LHD): $\le 115$ từ (~750 ký tự cho cảnh 2 người).
     - `Environment` (bao gồm panel `@env_xx sub_N` [+ `@veh_xx sub_M` khi staging kép] + `True Optical Background` + câu khóa `@using_xxx` gọn): $\le 50$ từ (~320 ký tự; cảnh staging kép tối đa ~65 từ, bù bằng cách rút `Subject`).
     - `Props` + `Lighting` + `Camera`: $\le 55$ từ (~360 ký tự).
     - `Style Quality` + `Consistency Lock` + `Negative Prompt`: Đã được rút gọn chuẩn ở Mục 4.3 (~620 ký tự).

2. **Luật Trục Quang Học 3 Điểm & Chống Ngược Hướng Cửa Hang / Đầu Xe (`Camera-to-Background Optical Axis` — HARD RULE):**
   - Trong trường `Environment` $\to$ `Background:` của Image Prompt và `action` / `camera_motion` của Video JSON, **CHỈ ĐƯỢC MÔ TẢ những gì thực sự nằm phía sau lưng chủ thể theo tia nhìn thẳng từ ống kính (`Camera → Subject → True Background`)**:
   - **Tình huống 1 — Bước/Lái xe RA KHỎI CỬA HANG (`Exiting a Cave/Structure toward Camera`):**
     - Phải ghi rõ trong cả Image Prompt và Video JSON: **`chests and faces (or front grille) oriented TOWARD the camera lens, with their BACKS (or rear taillights) turned strictly toward the cave entrance in the background, stepping/driving FORWARD out of the cave toward the camera lens`**. Tuyệt đối không viết mơ hồ khiến AI tạo ra cảnh nhân vật quay lưng về phía camera đi ngược vào cửa hang!
   - **Tình huống 2 — Xe đang chạy VỀ PHÍA CỬA HANG / ĐÍCH ĐẾN (`Approaching a Cave/Destination ahead`):**
     - **Nếu quay từ phía ĐẦU XE (`Front View / Windshield Hood-Mount sub_2`):** Cửa hang phía trước nằm **sau lưng camera (ngoài khung hình)**. Phần `Background` bắt buộc phải tả **hàng ghế sau, kính hậu và con đường phía sau đuôi xe vừa đi qua (`open road/terrain behind the rear window — forward destination is out of frame behind the camera`)**. **TUYỆT ĐỐI CẤM** quay từ đầu xe mà lại tả cửa hang ở `Background`!
     - **Nếu muốn thấy cửa hang ở `Background`:** Bắt buộc đổi sang góc quay **TỪ PHÍA SAU ĐUÔI XE (`Rear Three-Quarter Tracking / Over-the-Roof Shot`)**, ghi rõ: **`rear taillights facing the camera lens as the coupe drives AWAY from the camera lens straight toward the cave entrance in the background`**.

3. **Khóa Đồng Bộ Ánh Sáng 3 Tầng (`Ref Image ↔ Image Prompt ↔ Video JSON Lighting Lock`):**
   - Để chấm dứt tình trạng ánh sáng môi trường bị lệch giữa ảnh tham chiếu và video:
     - Trường `Lighting:` của Image Prompt và trường **`"lighting_lock"`** trong Video JSON phải giữ nguyên 100% **độ phơi sáng môi trường (ambient exposure)**, **hướng nguồn sáng chính (Key Light direction)**, **hướng bóng đổ (Shadow vector)** và **nhiệt độ màu Kelvin (`~5500K–6000K` hoặc theo Ref Image `@env_xx`)**.
     - Cấm tuyệt đối mọi lệnh làm tối cảnh, đổi màu bầu trời hay chớp sáng làm lệch ánh sáng môi trường trong Video JSON.

4. **Đồng Bộ Kép Tọa Độ `LHD Left Driver / Right Passenger` & `Screen-Left / Screen-Right`:**
   - Phải ghi rõ cả vị trí ghế trong xe LHD và vị trí trên khung hình đồng nhất 100% giữa trường `Subject` (Image Prompt) và `character_performance` / `multi_shot_sequence` (Video JSON):
     - Quay từ trong xe/sau lưng ra kính trước: **`[in the LHD left driver seat on screen-left]`** và **`[in the right passenger seat on screen-right]`**.
     - Quay từ nắp capo nhìn xuyên kính chắn gió vào mặt (`sub_2`): **`[in the LHD left driver seat appearing on screen-right]`** và **`[in the right passenger seat appearing on screen-left]`**.

5. **Module Raccord Chống Mờ Chuỗi (`@NNN` / `@NNNa` / `@NNNb`) & Thoại Phản Xạ (`2–6 Từ` / `"No spoken words"`):**
   - Bỏ hoàn toàn tiền tố `@using_`, viết thẳng **`@NNN`** (trỏ về cảnh trước) hoặc **`@NNNa` / `@NNNb`** (nối mạch 3 ảnh đơn trong cùng cảnh):
     `@006 continuity-only from scene 006 (keep set, lighting, Kelvin and hand states; shot/pose from this prompt)`. `@using_` trong file = lỗi `USING TAG`.
   - Với **Mode 4A Tri-Keyframe**, mỗi cảnh tạo 3 ảnh đơn tiếp nối mạch truyện nhau: `NNNa |` (mở đầu), `NNNb |` (diễn biến, tham chiếu `@NNNa`), `NNNc |` (kết quả, tham chiếu `@NNNb`), sau đó Video JSON (`NNN |`) tham chiếu `@NNNa @NNNb @NNNc` + root tags.
   - Trong `dialogue.speech` của Video JSON: Chỉ xuất câu thoại phản xạ ngắn gọn **`2–6 từ tiếng Anh`** ở cảnh đối thoại/khẩn cấp, và chuyển thẳng sang **`"No spoken words — reacting/operating silently"`** ở mọi cảnh hành động, đại cảnh, rượt đuổi hoặc 4 cảnh Master 6 giây.

---

## 4. SCHEMAS & CÁC CÂU KHÓA BẮT BUỘC (`LOCKED LINES` — CHUẨN `< 2.400 KÝ TỰ` & POLICY-SAFE)

### 4.1. Image Prompt Schema (Văn xuôi `< 2.400 ký tự`, **MỘT DÒNG DUY NHẤT / cảnh** — Đảo `ACTION & OPTICAL VECTOR` lên đầu `Subject` để chống lỗi ngược hướng trên Flow)
> **QUY TẮC VÀNG CHỐNG TRÔI HƯỚNG TRÊN FLOW (`ACTION-FIRST POSE INJECTION`):**
> Luôn đặt **`[OPTICAL VECTOR & SCREEN POSITION]`** (hướng mặt/lưng so với ống kính, hướng di chuyển `TOWARD lens` hay `AWAY from lens`, tọa độ `screen-left / screen-right` và tư thế tại `t=0.0s`) **NGAY ĐẦU trường `Subject`**, TRƯỚC KHI đóng ngoặc `COMPACT_ANCHOR` mô tả quần áo/phụ kiện! Điều này giúp AI của Flow ưu tiên tuyệt đối hướng cơ thể và bố cục khung hình trước khi đọc chi tiết trang phục. Chọn đúng 1 trong 8 mẫu **`RIG-01..RIG-08`** đã khóa trong `project_lock.md`.

> **ĐỊNH DẠNG XUẤT v6.1 (HARD RULE — `output_formats.md` §5):** Mỗi cảnh là **một đoạn văn trên MỘT dòng đơn**, bắt đầu bằng tiêu đề + dòng trace nội tuyến; các trường in đậm nối tiếp nhau trên cùng dòng; giữa hai cảnh cách nhau **đúng 1 dòng trống**. Không xuống dòng bên trong một prompt. Mẫu:

```text
[Scene NNN - Image Prompt] (KB re-read: kb_XX.md lines AAAA–BBBB | kb location: env_xx sub_N + veh_xx sub_M) **Identity Anchor:** use references for @char_desmond and @char_lucy; keep exact faces, bodies, wardrobe. **Subject:** ... **Environment:** @env_xx — panel sub_N: ...; @veh_xx — panel sub_M: ... **Props:** @props_epXX_grid — prop #N ... **Lighting:** ... **Camera:** ... **Style Quality:** ... **Consistency Lock:** ... **Negative Prompt:** ...
```
*(Cảnh ngoại cảnh thuần bỏ phần `+ veh_xx sub_M` và `; @veh_xx — panel sub_M: ...`. Cảnh không có đạo cụ bỏ trường `**Props:**`.)*

**Hướng dẫn nội dung từng trường (viết nối tiếp trên cùng một dòng):**
- **Identity Anchor:** use the attached reference image for @char_lucy and @char_desmond [and @char_commander_... , @unit_... , @creature_... — dùng đúng `"@" + Code` trong `tag_registry_XX.md`, mỗi tag một lần]; keep the exact face, body, proportions and surface textures from the reference — do not reinvent.
- **Subject:** `[OPTICAL VECTOR — e.g. RIG-01/RIG-02/RIG-03: Facing and moving straight TOWARD the camera lens with their BACKS turned strictly toward the cave mouth behind them]` Desmond (in `[Vehicle-Left Driver / Screen-Right or Screen-Left]`, `[STARTING pose at t=0.0s & action]`; `[Copy nguyên văn COMPACT_ANCHOR của Desmond]`) and Lucy (in `[Vehicle-Right Passenger / Screen-Left or Screen-Right]`, `[STARTING pose at t=0.0s & action]`; `[Copy nguyên văn COMPACT_ANCHOR của Lucy]`). `[Nếu có cả 2 người: "Desmond (188 cm) is noticeably taller than Lucy (174 cm), her eyes level with his chin."]`. `[Visibility Roll-Call cho nhân vật hậu cảnh/qua gương]`. **Accessories:** `[vật đang cầm trên tay]`.
- **Environment:** @env_xx — panel sub_N: Time: `[time]`. Background: `[Trục Quang Học 3 Điểm theo RIG-01..08: chỉ mô tả những gì thực sự nằm phía sau lưng chủ thể theo tia nhìn ống kính — tuyệt đối không tả đích đến phía trước đầu xe khi quay góc trực diện mặt]`. **Nếu kb ghi staging kép:** thêm `; @veh_xx — panel sub_M: [cabin geometry theo panel, ví dụ hood-mount windshield view into the LHD charcoal-black cabin]` — env panel là True Optical Background nhìn qua kính; thiếu phần veh khi kb có veh = `VEH MISSING`. Atmosphere: `[bright/crisp sci-fi mood]`. `[Câu khóa @using_xxx nếu có]`.
- **Props:** `[gọi @props_epXX_grid một lần, sau đó ghi prop #1–#10 kèm vị trí]` — chỉ đạo cụ Tầng 2/3, không bao giờ dùng ô props thay cho `@veh_xx`.
- **Lighting:** `[Khóa đồng bộ 100% với Ref Image của môi trường (tên thường, không lặp tag): exact key light direction, shadow vector, neutral ~5500K–6000K white balance; nếu ở cửa hang/ngưỡng cửa thì thêm: balanced HDR threshold exposure with ~5200K bounce fill light on faces, zero silhouette darkening, zero color shift]`.
- **Camera:** `[Mã RIG-01..08 + Shot size + Camera angle + Optical axis direction, trùng khớp 100% với cut_1 nếu là cảnh multishot]`. `[Điểm lấy nét sắc nét]`.
- **Style Quality:** `STYLE_QUALITY_LINE` (bên dưới).
- **Consistency Lock:** DO NOT alter facial identity, body proportions, authentic human skin pore texture, LHD seating coordinates, optical movement vector, or locked lighting direction from the reference images.
- **Negative Prompt:** `IMAGE_NEGATIVE_PROMPT` (bên dưới).

### 4.2. Video Prompt Schema (JSON ~350–380 từ — Phase II)
```json
{
  "scene_001_video": {
    "scene_id": "001",
    "references": " @char_desmond @char_lucy @env_02_salt_highway @veh_01_mustang @props_ep02_grid — khai báo MỘT LẦN mọi tag của cảnh (có khoảng trắng sau dấu ngoặc kép); mọi trường bên dưới dùng tên thường",
    "kb_trace": "KB re-read: kb_02.md lines 0120–0135 | kb location: env_02_salt_highway sub_1 + veh_01_mustang sub_2",
    "camera_motion": "single-shot scenes: camera MOVEMENT and optical vector (TOWARD lens or AWAY from lens) only. Multi-cut scenes: one-line summary — see multi_shot_sequence.",
    "multi_shot_sequence": {
      "cut_1": { "duration": "0-3.0s", "framing": "identical to the paired Image Prompt's Camera field and Screen-Left/Right coordinates", "subject": "Desmond [LHD Driver / Screen-Right], Lucy [Passenger / Screen-Left]", "camera": "movement or static", "beat": "physical action / reflex line", "transition_out": "hard cut" },
      "cut_2": { "duration": "3.0-6.0s", "framing": "changed shot size >=1 step or angle >=30 deg, preserving 180-degree axis", "subject": "Lucy", "camera": "", "beat": "", "transition_out": "end of clip" }
    },
    "action": {
      "primary_action": "one clear policy-safe physical action moving TOWARD lens or AWAY from lens, matching 3-Beat staging if applicable",
      "secondary_actions": "realistic micro-movements, wind in hair, chassis vibration filling the full duration",
      "interaction": "spatial interaction between characters, LHD cockpit controls, or environment",
      "timing": "4 seconds | 6 seconds | 8 seconds | 10 seconds",
      "pacing": "crisp kinematic action rhythm or high-tension survival hold"
    },
    "character_performance": {
      "character_name_1": {
        "character": "Desmond [Vehicle-Left Driver / Screen-Right]",
        "action": "specific physical motion starting from t=0.0s pose",
        "expression_arc": "policy-safe expression evolution (e.g. focused intensity to decisive smirk)"
      }
    },
    "dialogue": {
      "speech": "(Desmond): \"Six seconds—hold tight!\" — OR \"No spoken words — operating silently\"",
      "tone": "crisp General American delivery",
      "lip_sync": "precise lip synchronization — only the speaking character moves their lips; mouth stays naturally closed when 'No spoken words'"
    },
    "audio": {
      "voice": "exact Cast Lock voice wording verbatim",
      "action_sounds": "deep V8 coupe engine note, tire grip on asphalt, policy-safe optical/mechanical sound effects",
      "environmental": "location-matched ambience filling the full duration",
      "music": "none"
    },
    "end_frame": "copy the decoupled End pose, body orientation (facing lens vs back to lens), and screen coordinates from kb_XX.md — purposely distinct from the next scene's opening frame (End Frame N != Start Frame N+1) while preserving the 180-degree screen travel direction",
    "lighting_lock": "Maintain 100% identical environment ambient exposure, key light angle, shadow vector, and ~5500K-6000K Kelvin color temperature from the input reference image — zero darkening, zero sunset/time shift, zero color cast drift.",
    "style_continuity": "STYLE_CONTINUITY_SENTENCE verbatim (including locked Ref Image key light direction & Kelvin)",
    "negative_prompt": "VIDEO_NEGATIVE_PROMPT verbatim"
  }
}
```

### 4.3. Bốn Câu Khóa Chuẩn (`Locked Lines` — Đã tối ưu Policy-Safe & `< 2.400 Ký tự`):

`STYLE_QUALITY_LINE`:
```text
photorealistic Western live-action sci-fi road-trip cinema, 35mm full-frame prime lens, authentic human skin texture with visible pores and fine vellus peach fuzz, natural hair strands, realistic fabric and metallic paint reflections, locked [scene lighting direction] at ~5500K-6000K white balance, zero yellow cast, zero plastic skin smoothness, 16:9 (2.39:1 crop-safe without letterbox bars).
```

`STYLE_CONTINUITY_SENTENCE`:
```text
photorealistic Western live-action sci-fi road-trip cinema look with authentic human skin pore texture, locked key-light direction, shadow vector and ~5500K-6000K Kelvin color temperature identical to the starting frame — actors keep their exact facial identity, wardrobe state, 188cm-to-174cm height ratio, and LHD screen-left/right seating coordinates throughout every cut without lighting flicker or color shift; do NOT drift toward 3D cartoon/CGI animation, airbrushed plastic skin, or younger/teen/child-like proportions at any point.
```

`IMAGE_NEGATIVE_PROMPT` *(100% Policy-Safe)*:
```text
3D cartoon, CGI animation, stylized Pixar/Disney look, anime, illustration, plastic or airbrushed skin, wax doll look, real car brand logos or text emblems, swapped LHD driver/passenger sides, inverted optical background, distorted anatomy, extra fingers, yellow color cast, dark muddy underexposure, global teal-orange filter, baked-in letterbox bars, off-model proportions, text overlays, subtitles, watermark, child-like or teen-like proportions.
```

`VIDEO_NEGATIVE_PROMPT` *(100% Policy-Safe)*:
```text
hallucinated dialogue, lip movement during No spoken words, camera warping, sudden lighting or Kelvin color shift, swapped LHD driver/passenger seats, screen-left/right axis flip, 3D cartoon or CGI animation drift, airbrushed plastic skin drift, duplicated props, real car brand logos, baked-in letterbox bars, text overlays, subtitles, watermark, child-like or teen-like drift in proportions or voice
```

---

## 5. QUY TRÌNH INTAKE GATE, BATCH 20 CẢNH & BỘ LỆNH XUẤT FILE CHỐNG CẮT CỤM (`MULTI-PART CODE BLOCK EXPORT`)

1. **Chờ đủ dữ liệu (Intake Gate — v6.1):** Khi người dùng nạp `kb_XX.md` (đã qua Bước 3.0 Visual Truth & Gate 2), xuất bảng **Tag Registry Lock** từ `tag_registry_XX.md` (Mục 4.7 `project_lock.md`, cột v6.1 `| Asset Description | Code | Tool tag | Plain name | Source |`): liệt kê mọi tài sản của tập với **Tool tag = `"@" + Code`** (không hỏi/không cho người dùng đặt tên tag tùy ý), Source `[REUSED: EP_YY]` / `[NEW: EP_XX]`; người dùng chỉ xác nhận bảng (và đặt Plain name cho dòng `(TODO)` `[CONFIRM]`) rồi gõ **`"bắt đầu"`** mới được viết prompt.
   - **Trước MỖI batch:** đọc lại trực tiếp từ file `kb_XX.md` các cảnh của batch (Mục 4.8), ghi trace `KB re-read: kb_XX.md lines AAAA–BBBB | kb location: env_xx sub_N [+ veh_xx sub_M]` nội tuyến ngay sau tiêu đề mỗi Image Prompt, và giữ đúng `env_xx` + `sub_N` (cùng `veh_xx` + `sub_M` nếu có) của từng cảnh như `kb`.
   - **Mọi prompt** tuân thủ **@Code_Name Hygiene** (Mục 4.9): mỗi tag một lần/prompt, `@` luôn có khoảng trắng phía trước.
2. **Xuất theo Batch 20 cảnh / 2 Phases:**
   - **Phase I:** Xuất 20 Image Prompts liên tiếp (mỗi prompt bắt buộc **`< 2.400 ký tự`**) $\to$ dừng lại kèm dòng trạng thái: `— Batch X/9 · Image NNN–MMM xong (<2.400 chars/prompt) · trả lời "tiếp" để nhận Video Prompt NNN–MMM —`.
   - **Phase II:** Khi người dùng gõ **`"tiếp"`**, xuất 20 JSON Video Prompts tương ứng.
3. **Bộ lệnh Xuất file Chống Cắt Cụm cho NotebookLM / Gemini (`Multi-Part Code Block Export Protocol`):**
   Khi cần gom toàn bộ 180–200 cảnh thành file sạch mà không bị LLM cắt cụt giữa chừng, sử dụng bộ lệnh chia **4 Phần (45–50 cảnh/phần)** đặt trọn trong **1 khối Code Block** như sau:
```text
[LỆNH XUẤT THEO PHẦN — CHỐNG CẮT CỤM 100%]
Từ phiên làm việc của Apex Drive: Anomaly Chronicles (Tập XX), hãy trích xuất nguyên văn 100% [Image Prompts / JSON Video Prompts / Lời thoại] của:
- PHẦN 1: Từ Cảnh 001 đến Cảnh 045
(Sau khi xong Phần 1, làm tiếp PHẦN 2: Cảnh 046–090 | PHẦN 3: Cảnh 091–135 | PHẦN 4: Cảnh 136–180/200).

Quy tắc bắt buộc:
1. Đặt TOÀN BỘ nội dung xuất ra vào bên trong DUY NHẤT MỘT khối Code Block (```markdown ... ``` đối với Image/Thoại, hoặc ```json ... ``` đối với Video Prompt) để copy 1 chạm.
2. Trích xuất 100% nguyên văn, giữ đúng giới hạn <2.400 ký tự/Image Prompt, không tóm tắt, không viết tắt [...], không bỏ sót bất kỳ cảnh nào.
3. Mỗi cảnh/object cách nhau đúng một dòng trắng (Image Prompt: mỗi cảnh nằm trọn trên MỘT dòng). Tuyệt đối không viết thêm lời dẫn hay nhận xét bên ngoài Code Block.
```

---

## 6. v6.1 — BỔ SUNG BẮT BUỘC (xem `project_lock.md` Mục 4.7–4.15 + các mục v6.1, và `output_formats.md`)
- **Khóa tag 1:1:** Mọi tag = `"@" + Code` trong `tag_registry_XX.md`, viết thường, tiền tố `char_ env_ veh_ props_ unit_ creature_ group_` (hoặc `@using_NNN`). Không có tag alias/tự đặt (`TAG FORMAT`, `REGISTRY TAG FORMAT`, `UNREGISTERED TAG`). Lần nhắc sau dùng Plain name của registry (`Desmond`, `Lucy`, `the coupe`, `prop #3`).
- **Staging phương tiện 3 tầng:** Cảnh trong/nhìn vào cabin → trường `Environment` có cả `@env_xx — panel sub_N` (True Optical Background qua kính) và `@veh_xx — panel sub_M` khớp kb (`VEH MISSING`, `ENV FORMAT`). Không bao giờ dùng mã `env_` cho xe/khoang kín (`VEHICLE AS ENV`) và không bao giờ dùng ô `@props_epXX_grid` thay cho `@veh_xx`. Vật rời trong xe = prop #N (Tầng 2); xe ở xa/drone = Tầng 3.
- **Trạng thái episode-scoped:** Chỉ dùng biến thể trạng thái (weathered/damaged…) mà canon khai báo cho tập hiện hành (`CHAR VARIANT`, `ENV STATE`, `RACCORD`). Các mã `char_lucy_weathered`, `char_desmond_weathered`, `veh_01_mustang_damaged` thuộc riêng EP_01.
- **Single-line Image Prompt + KB trace nội tuyến** (`KB TRACE`, `EXCEEDS COMPACT CAP` > 2.400 ký tự). Voice replay trong Video JSON dùng trường `"voice_replay": "<line>"` (phải khớp câu thoại trước đó hoặc canon `prior_episode_voice_replays`, gate `VOICE REPLAY`).
- Kiểm bằng `python3 scripts/audit_gate.py --file <output> --kb kb_XX.md --registry tag_registry_XX.md --ep-id XX`.

## 7. v6.2 — LESSONS FROM EP_01 (xem `project_lock.md` Mục 4.14–4.15)
- **Cấm từ chỉ thiết bị quay** trong mọi trường của Image Prompt và Video JSON, kể cả `**Camera:**` (`tripod`, `dolly`, `crane`, `camera rig`, `crew`…): mô tả vị trí + chuyển động máy; các từ này chỉ được nằm trong `**Negative Prompt:**` / `negative_prompt` (`CAMERA GEAR`). Video JSON chỉ dùng cắt thẳng (`FAKE TRANSITION`).
- **Đích của Storyboard (v7.0):** khi Direct Video báo `STORYBOARD SUGGESTED` hoặc `CUT DENSITY` (cảnh có ≥3 thực thể tương tác vật lý, >3 shot / 15s), chuyển cảnh đó sang **Mode 4C Storyboard-to-Video** (`storyboard_video_agent.md`): một tấm storyboard 3–6 khung mỗi clip (v7.2, không tạo ảnh khung độc lập), tối đa 7 ref, Video JSON có `timed_beats` + `storyboard_panel`. Không còn quy ước “mỗi keyframe một shot”.
- **Thoại:** cấm đếm ngược; câu cảm thán 2–4 từ; `lip_sync` có `t=` và khóa miệng ở phần còn lại (`COUNTDOWN`, `LIP SYNC`).

## 8. v7.0 — STORYBOARD PLAYBOOK (xem `storyboard_video_agent.md`, `project_lock.md` §4.17–4.22, `output_formats.md` §11)
- **Header `ID |`:** Mode 4A image (3 ảnh đơn tiếp nối) viết `001a |`, `001b |`, `001c |` ở dòng riêng rồi xuống dòng viết prompt 1 dòng (`< 2.400` ký tự); video JSON viết `001 |` xuống dòng + object JSON tham chiếu `@001a @001b @001c`. File render đặt tên theo header (`001a.png`, `001b.png`, `001c.png`, `001.mp4`).
- **Tham chiếu cảnh trực tiếp:** `@006`, `@001a`, `@001b` thay `@using_006` (Mục 5 ở trên), chuỗi ≤ 2 bước từ Master Anchor.
- **Chống dàn hàng:** `Subject` phải có điểm nhìn, tác vụ, mục tiêu, tách lớp sâu–cao, vật che, đường chuyển động; ref sheet chỉ cấp danh tính. ≤ 2 nhân vật đọc rõ; người còn lại ở hậu cảnh. Gate `LINEUP RISK`.
- **Lưới 3×3:** tài sản có `Grid = 3x3` dùng `@env_xx cell N (row r, column c, single full-frame view)` + câu `Single full frame from this cell, no 3x3 grid.` (`GRID LOCK`, `GRID MISMATCH`).
- **Video JSON v7 (khi clip 10s/15s cố định):** dùng schema `output_formats.md` §11.4 (Direct 10s/15s) — `shots[]` với `transition_out`, `readable_characters`, `environment_reference`, và `timed_beats` phủ kín.
- **Chế độ ghi file:** viết cả tập theo các đợt append, gate sau mỗi đợt; batch 10 cảnh chỉ cho Web/NotebookLM.
