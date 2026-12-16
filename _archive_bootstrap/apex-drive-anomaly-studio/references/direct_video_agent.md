---
name: ada-direct-video-agent
description: Direct Cinematic Video Prompt Skill (Mode 4B - Direct Video Deployment) for Apex Drive: Anomaly Chronicles v7.0 (7.0-storyboard). Operates at Step 4 after the full Idea -> Ref -> KB (kb_XX.md) pipeline. v7.0 note: from EP_06 the default video mode is Mode 4C Storyboard-to-Video (storyboard_video_agent.md); Mode 4B stays valid for EP_02-EP_05 files and for simple shots. Generates self-contained, compact, non-redundant cinematic Video Prompts (11-field v6.3 JSON or Prose, bypassing the <2,400-char limit and intermediate Scene Image step) in safe 10-scene batches, with optional merged-scene units (scene_054-056_video). Enforces the Decoupled Cut Rule (End Frame N != Start Frame N+1) paired with 180-Degree Global Travel Vector Lock, maps env_xx / veh_xx sub_1..sub_4 reference angles directly without using_xxx tags (dual vehicle staging env_xx sub_N + veh_xx sub_M, no Vehicle-as-ENV), forbids per-cut block-level duplication (PER-CUT SPLIT) and deprecated v6.2 summary/boilerplate fields (DEPRECATED FIELD), and enforces the 1:1 Tag Registry Lock (Tool tag == "@"+Code), KB Location Fidelity, KB Re-Read Per Batch, VOICE REPLAY markers, and @Code_Name Hygiene (one @tag per prompt, space before every @).
---
# DIRECT CINEMATIC VIDEO SKILL (`DIRECT_VIDEO_MODE`) — APEX DRIVE: ANOMALY CHRONICLES (V6.3)
Version 6.3 (`6.3-autopilot`, bổ sung "Lessons from EP_01" §1.8–1.9 và Schema Gọn Chống Thừa v6.3 §1.10, §2, §3.1) — Chế độ Triển khai Thẳng Prompt Video Điện Ảnh Cao Cấp tại Bước 4 (`Idea → Ref → KB → Direct Video Prompt`), Luật Cắt Cảnh Đa Dạng Không Trùng Frame (`End Frame N != Start Frame N+1`) kết hợp Khóa Trục 180 Độ (`Global Travel Vector Lock`), Chia Batch 10 Cảnh Chống Cắt Cụm, Schema Gọn Không Trùng Lặp (`Compact Non-Redundant Spec`), Hỗ trợ Gộp Cảnh (`Merged Scenes`). Hợp đồng định dạng: `output_formats.md`.

---

## 1. TRIẾT LÝ CỐT LÕI & QUY TRÌNH BẮT BUỘC (`IDEA → REF / KB → DIRECT VIDEO PROMPT`)

1. **Giữ Nguyên Quy Trình Chuẩn (`Idea → Ref ↔ KB → Direct Video Prompt` — Không Bỏ Qua `kb_XX.md`):**
   - `DIRECT_VIDEO_MODE` hoạt động tại **Bước 4** sau khi tập phim đã đi qua đầy đủ các bước: **`idea_XX.md` (Gate 1)** $\to$ **Bộ ảnh tham chiếu `ref_prompts_XX.md` (Bước 2.5)** & **Kịch bản chi tiết `kb_XX.md` (Gate 2)**.
   - Thay vì ở Bước 4 phải tạo 180–200 ảnh tĩnh trung gian cho từng cảnh rồi mới làm video, chế độ này chuyển hóa trực tiếp kịch bản `kb_XX.md` + bộ tài sản Reference (`@char_lucy`, `@char_desmond`, `@veh_01_mustang`, `@env_xx`, `@veh_xx`, `@unit_...`, `@creature_...`, `@props_epXX_grid`) thành **180–200 Prompt Video Điện Ảnh Hoàn Chỉnh**.

2. **Tự Đủ 100% Đặc Tính Thị Giác & Điện Ảnh (`100% Self-Contained Visual & Cinematic DNA`):**
   - Vì không đi qua ảnh tĩnh của từng cảnh, mỗi Video Prompt phải mang **đầy đủ mọi đặc tính cần thiết từ `kb_XX.md` và `ref_prompts_XX.md`**: Ngoại hình nhân vật chi tiết (`Full Uncompressed Appearance Anchor`), kiến trúc xe `@veh_01_mustang` & góc `sub_1..sub_4` của môi trường `@env_xx` (staging kép `env_xx sub_N + veh_xx sub_M` cho cảnh trong/nhìn vào cabin), kịch bản ánh sáng & độ K, tiêu cự ống kính & chuyển động máy quay (`Camera Position & Lens Choreography` — không dùng danh từ thiết bị quay), vật lý môi trường (bụi, gió, độ nhún giảm xóc, phản xạ kim loại), diễn xuất vi biểu cảm, thoại phản xạ và âm thanh đa tầng.

3. **Bỏ Qua Giới Hạn Ký Tự & Khóa Batch 10 Cảnh An Toàn (`Uncompressed Spec + Safe 10-Scene Batching`):**
   - Trong `DIRECT_VIDEO_MODE`, **bỏ qua hoàn toàn giới hạn `< 2.400 ký tự`**. Mỗi Video Prompt được phép bung tối đa dung lượng mô tả (`450 – 700+ từ`) để đạt chất lượng điện ảnh Hollywood cao nhất.
   - **Khóa cứng `10 cảnh / batch` (`18 Batches × 10 cảnh` cho bản 180 cảnh, hoặc `20 Batches × 10 cảnh` cho bản 200 cảnh):** Vì mỗi Video Prompt dài gấp đôi prompt thường, việc khóa 10 cảnh/batch (~5.500 từ/batch) đảm bảo AI giữ nguyên độ sâu chi tiết 100% từ cảnh đầu đến cảnh thứ 10 mà **không bao giờ bị tràn Output Token hay tự ý viết tóm tắt ở cuối batch**.

4. **Chuyển Hóa `@using_xxx` Thành Khóa Góc Chuẩn Trên Ảnh Ref Gốc (`Direct Ref Sub-Shot Lock — No Intermediate @using_xxx`):**
   - Khi triển khai thẳng Prompt Video trên công cụ tạo video (Flow / Veo), không có ảnh tĩnh của cảnh trước để gắn tag `@using_xxx`.
   - Do đó, **tuyệt đối không xuất tag `@using_xxx` vào Video Prompt**; thay vào đó, chuyển mọi chỉ định raccord từ `kb_XX.md` thành câu khóa trực tiếp vào góc `sub_1..sub_4` của tấm ảnh Reference môi trường/xe gốc:
     `"Environment Continuity Lock: Strictly anchor spatial geometry, horizon line, and lighting direction to panel [sub_1 / sub_2 / sub_3 / sub_4] of the attached [environment] reference sheet (and panel [sub_M] of the coupe vehicle sub-environment sheet when kb declares dual staging)."` *(tên thường — tag `@env_xx` / `@veh_xx` đã khai báo một lần ở `"references"`)*

5. **Luật Cắt Cảnh Đa Dạng (`End Frame N != Start Frame N+1`) Kết Hợp Khóa La Bàn Trục 180 Độ (`Global Screen Travel Vector Lock`):**
   - **Cấm trùng khớp Frame đầu/cuối giữa 2 cảnh liền kề (`End Frame N != Start Frame N+1`):**
     - `End Frame` của Cảnh $N$ **TUYỆT ĐỐI KHÔNG ĐƯỢC TƯƠNG ĐỒNG** về bố cục, cỡ cảnh hay góc máy với `Start Frame` của Cảnh $N+1$ (nhằm tăng sự đa dạng kể chuyện và triệt tiêu lỗi giật hình/lệch chi tiết do giới hạn nối frame của AI).
     - Mỗi khi chuyển từ Cảnh $N$ sang Cảnh $N+1$, bắt buộc phải thực hiện **Cú Cắt Đối Lập Đa Dạng (`Contrasting Editorial Cut`)**:
       1. **Đổi Cỡ Cảnh Đột Phá ($\ge 2$ bậc):** Ví dụ Cảnh $N$ kết thúc bằng góc Đại cảnh trên không (`Extreme Wide Aerial`), thì Cảnh $N+1$ mở đầu bằng góc Cận cảnh sát mặt hoặc Cận cảnh bàn chân/đồng hồ/vô lăng (`Close-Up / ECU Insert`).
       2. **Đổi Góc Đặt Máy (`Aerial ↔ Cabin Insert ↔ Low-Angle Wheel ↔ Rear OTS`):** Ví dụ Cảnh $N$ quay từ sau đuôi xe (`RIG-02`), thì Cảnh $N+1$ cắt sang góc 90 độ chạy song song hông bánh xe (`RIG-08`) hoặc góc từ nắp capo nhìn vào mặt (`RIG-03`).
       3. **Đổi Điểm Nhấn Kể Chuyện (`Subject / Detail Shift`) & Cắt Trên Đỉnh Chuyển Động (`Cut on Peak Action`).**
   - **Khóa La Bàn Hướng Chạy Trên Màn Hình (`180-Degree Global Travel Vector Lock — Cấm Lật Ngược Hướng Chạy`):**
     - Khi đổi góc máy giữa Cảnh $N$ và Cảnh $N+1$ trong cùng một pha di chuyển/rượt đuổi, máy quay **BẮT BUỘC đứng cùng một bên của Trục hành động 180 độ (`180-Degree Line of Action`)** để giữ nguyên hướng di chuyển tổng thể trên màn hình (ví dụ: nếu Cảnh $N$ xe chạy từ `Screen-Left sang Screen-Right`, thì sang Cảnh $N+1$ dù đổi sang góc cận bánh xe hay góc nghiêng hông xe, вектор di chuyển vẫn phải là **`from Screen-Left to Screen-Right`**, tuyệt đối không lật ngược thành `Right-to-Left` gây cảm giác xe quay đầu chạy ngược lại!).

6. **Các Cổng Bắt Buộc v6.1 (Áp dụng TRƯỚC và TRONG khi viết — chi tiết tại Mục 4.7–4.15 + các mục v6.1 của `project_lock.md`, định dạng tại `output_formats.md`):**
   - **Tag Registry Lock (1:1):** Trước khi viết cảnh đầu tiên, nạp `tag_registry_XX.md` và chỉ dùng đúng Tool tag = `"@" + Code` (viết thường, tiền tố `char_ env_ veh_ props_ unit_ creature_ group_`). Không hỏi người dùng tên tag tùy ý, không dùng alias cũ; người dùng chỉ xác nhận bảng. Chưa xác nhận = chưa viết.
   - **KB Location Fidelity:** Môi trường chính `env_xx` và ô `sub_N` (cùng `veh_xx` + `sub_M` nếu kb khai báo staging kép) của mỗi Video Prompt phải khớp đúng trường `Bối cảnh & Raccord Môi trường` của cảnh đó trong `kb_XX.md`. Luật Decoupled Cut chỉ được đổi **cỡ cảnh / góc máy / điểm nhấn**, **không bao giờ được đổi địa điểm** so với `kb`.
   - **KB Re-Read Per Batch:** Trước mỗi batch, đọc lại trực tiếp từ file `kb_XX.md` các cảnh của batch (kèm cảnh N−1 và N+1), ghi dòng `KB re-read: kb_XX.md lines AAAA–BBBB`. Cấm viết từ trí nhớ hay bản tóm tắt ngữ cảnh.
   - **Staging phương tiện 3 tầng (v6.1):** Cảnh trong cabin hoặc nhìn từ ngoài vào nội thất → `"references"` khai báo cả `@env_xx` và `@veh_xx`, `kb_trace` ghi `kb location: env_xx sub_N + veh_xx sub_M`, và câu Environment Continuity Lock neo cả hai panel. Cấm mã `env_` cho xe/khoang kín (`VEHICLE AS ENV`); cấm dùng ô `@props_epXX_grid` thay cho `@veh_xx`. Vật rời trong xe = prop #N (Tầng 2); xe ở xa/drone = Tầng 3.
   - **Trạng thái episode-scoped:** Chỉ dùng biến thể (weathered/damaged…) mà canon khai báo cho tập hiện hành (`CHAR VARIANT`, `ENV STATE`, `RACCORD`); `char_lucy_weathered`, `char_desmond_weathered`, `veh_01_mustang_damaged` là trạng thái riêng của EP_01.

7. **@Code_Name Hygiene (HARD RULE):**
   - Mỗi `@code_name` chỉ xuất hiện **một lần** trong một Video Prompt (hoặc một khối gộp cảnh) — tại trường `"references"` (JSON) hoặc dòng `References:` (Prose). Mọi trường còn lại viết tên thường: `Desmond`, `Lucy`, `the coupe`, `the lava-tube cavern`, `prop #10`, `panel sub_4 of the cavern reference sheet`.
   - Ký tự `@` luôn có **khoảng trắng phía trước**: `"references": " @char_desmond @char_lucy @env_02_salt_highway @veh_01_mustang"`. Cấm `"@`, `(@`, `[@`, `` `@ ``, `/@`. Mã cảnh ghi trực tiếp trong key JSON (`"scene_126_video"`, hoặc dải gộp `"scene_054-056_video"` — không dùng trường `"scene_id"`).
   - **Đồng bộ tag (v6.2):** thực thể nào xuất hiện trong bất kỳ cut nào thì tag của nó phải có trong `"references"` (ví dụ `@char_martian_trooper` khi lính xuất hiện ở 118). Thực thể chỉ được nhắc tên nhưng cố ý nằm ngoài khung (POV thật, giọng ngoài hình) ghi vào `"offscreen_entities": ["char_desmond"]`. Gate `REF SYNC`.

8. **Giới hạn kỹ thuật của AI tạo video (v6.2 — Lessons from EP_01, HARD RULE):**
   - **Chỉ cắt thẳng (straight cut).** Mọi chuyển đổi giữa các cut trong `multi_shot_sequence[]` mặc định là cắt thẳng (không thêm trường `transition_to_next`); cấm mô tả chuyển cảnh giả: wipe, cross-dissolve, match-cut bằng motion blur, lens splash / lens-flare wipe, whip-pan / whip-zoom. Các từ này (kể cả dạng phủ định "no wipe") chỉ được nằm trong `negative_prompt`. Bằng chứng: render 030–033 bị biến dạng (morphing). Gate `FAKE TRANSITION`.
   - **Cấm từ chỉ thiết bị quay** trong mọi trường mô tả hình ảnh (kể cả `shot`, `action`): `tripod`, `camera rig`, `filming equipment`, `dolly` / `dolly track`, `crane`, `jib`, `slider`, `gimbal`, `steadicam`, `hostess tray`, `russian arm`, `camera car`, `boom mic`, `crew` (viết `team` khi nói về nhóm nhân vật). Bằng chứng: render 030–033 bị AI vẽ máy ảnh trên chân máy giữa bùn. Được phép đưa vào `negative_prompt`. Gate `CAMERA GEAR`.
   - **Giới hạn mật độ:** mỗi clip 15 giây tối đa **3 shot** (4 shot chỉ khi mỗi shot đơn giản; >4 = lỗi). Clip dài hơn: tối đa 3 shot cho mỗi 15 giây. Cảnh có **≥3 thực thể tương tác vật lý** (xe + sinh vật + hiệu ứng năng lượng + nhân vật thao tác tay) → mặc định chuyển sang **Mode 4C Storyboard-to-Video** (`storyboard_video_agent.md`: một tấm storyboard 3–6 khung mỗi clip, ≤ 7 ref) thay vì Direct Video. Bằng chứng: cụm 118–122. Gate `CUT DENSITY`, `STORYBOARD SUGGESTED`.
   - **Thoại tối thiểu:** cấm thoại đếm ngược (`3, 2, 1`, `on three`, `counting down`). Ưu tiên câu cảm thán **2–4 từ** (`"They're here!"`). `lip_sync` ghi rõ thời điểm khẩu hình và khóa miệng ở các cut còn lại, ví dụ: `"Lucy's mouth articulates 'They're here!' during Cut 1 (t=2.0s), then locks firmly closed for Cuts 2–4; zero lip movement from Desmond."` Gate `COUNTDOWN`, `LIP SYNC`, `DIALOGUE LENGTH`.

9. **Kể chuyện & dựng cảnh trong khối gộp (v6.2 — Lessons from EP_01):**
   - **Liên tục trạng thái nhân vật:** trước khi viết khối gộp, ghi lại trạng thái của từng nhân vật ở frame cuối cảnh trước (tỉnh/mê, thương tích, vị trí, tay đang cầm gì). Cấm lặp lại tình tiết đã xảy ra (Desmond đã tỉnh thì không viết mê man hay bừng tỉnh lần nữa).
   - **POV thật sự:** shot POV chỉ chứa những gì nhân vật nhìn thấy; không đưa chính nhân vật đó vào khung hình (bài học 055–056). Nhân vật POV ghi ở `offscreen_entities`.
   - **Ảnh tham chiếu của người dùng ưu tiên hơn mô tả KB về bố cục:** số người, `Screen-Left/Right`, vị trí xe, hướng ánh sáng lấy theo ảnh người dùng gửi. Header ghi `Visual Reference Lock: <tên file ảnh>`; `opening_frame_t0` bắt đầu bằng `matching the reference image:` và mô tả đúng ảnh. **Địa điểm** (`env_xx sub_N`) vẫn theo `kb` (Mục 4.8) — ảnh chỉ thắng về bố cục (bài học 062–064, 123).
   - **Cảnh nối / filler (`NNNA`, ví dụ `104A`):** dựng từ **frame cuối của cảnh trước** và **frame đầu của cảnh sau**. Khi người dùng gửi video, trích frame (đầu/cuối) để đối chiếu trước khi viết (bài học 104A).
   - **Cảnh đánh úp phải có nhân → quả:** cut mở cho thấy nạn nhân đang mải làm việc khác (bắn xuống, sửa máy…); cut kết cho thấy áp lực được gỡ bỏ (hỏa lực tắt, đường thoát mở) (bài học 123).

10. **Schema Gọn Chống Trùng Lặp & Chống Boilerplate (v6.3 — Compact Direct Video JSON, HARD RULE):**
    - **Cấm chia `"Cut 1... Cut 2..."` ở các trường cấp khối (`PER-CUT SPLIT`):** Khi khối có nhiều cut, mọi thông tin riêng của từng cut (cỡ cảnh, tiêu cự, chuyển động máy, vector quang học `TOWARD/AWAY from lens`, nền quang học thật, hành động, vi biểu cảm, SFX) **chỉ được viết một lần duy nhất** bên trong mục tương ứng của `multi_shot_sequence[]` (`shot`, `action`, `expression`, `sound`). Tuyệt đối cấm viết `"Cut 1: ... | Cut 2: ..."` ở các trường cấp khối (chỉ trừ `lip_sync` để khóa miệng theo cut). Việc lặp lại cùng một hành động ở 4–8 trường khiến mô hình video sinh ảo giác lặp hành động và lệch khẩu hình.
    - *(v7.0: luật này chỉ áp cho schema v6.3 có `multi_shot_sequence`. Schema v7 của Mode 4C / Direct 10s–15s dùng `transition_out` theo từng shot và cho phép `character_performance` / `style_continuity` — xem `output_formats.md` §11.)*
    - **Cấm 18 trường thừa / metadata nội bộ của schema cũ (`DEPRECATED FIELD`):** Không xuất `scene_id`, `editorial_cut_contrast`, `rig_preset`, `transition_to_next`, `primary_narrative_action`, `pacing`, `performance_arc`, `music`, `tone`, `style_continuity`, và các object lồng nhau cũ (`cinematography_and_rig`, `optical_axis_and_opening_frame`, `subjects_full_visual_anchor`, `action_and_physics`, `character_performance`, `lighting_and_color_lock`, `dialogue_and_audio`, `decoupled_end_frame`).
    - **`multi_shot_sequence` luôn là danh sách (`list`) cho cả cảnh đơn 1 shot lẫn khối gộp nhiều shot (`MULTI_SHOT FORMAT`):** Cảnh 1 shot dùng danh sách 1 phần tử `[{"cut": "cut_1", "source_scene": "NNN", "time": "0.0s–6.0s", "shot": "...", "action": "...", "expression": "...", "sound": "..."}]`.
    - **Cấm boilerplate giống hệt nhau giữa các cảnh:** `subjects` dùng Compact Anchor (~40–70 từ cho những chủ thể thực sự xuất hiện vì đã có ảnh `@tag`), `space_and_screen_direction`, `environment_lock`, `lighting_lock`, `end_frame` và từng `cut` phải mô tả đúng cảnh đó — cấm copy-paste một khung hình mặc định cho hàng loạt cảnh.

---

## 2. 8 LỚP ĐẶC TÍNH CỐT LÕI TRONG SCHEMA GỌN V6.3 (`COMPACT DIRECT VIDEO ARCHITECTURE`)

Mọi Video Prompt JSON xuất ra trong `DIRECT_VIDEO_MODE` (v6.3) hội tụ đủ **8 lớp đặc tính điện ảnh không trùng lặp** (11 trường bắt buộc: `duration`, `references`, `kb_trace`, `subjects`, `space_and_screen_direction`, `environment_lock`, `lighting_lock`, `multi_shot_sequence`, `dialogue`, `end_frame`, `negative_prompt`; cùng các trường tùy chọn `scenes_excluded`, `offscreen_entities`, `opening_frame_t0`):

1. **`Direct Reference Tags & KB Trace (`references`, `kb_trace`, optional `scenes_excluded`, `offscreen_entities`)`:** Khai báo một lần đúng `"@" + Code` (`@char_lucy`, `@char_desmond`, `@veh_01_mustang`, `@env_xx`, `@unit_...`, `@creature_...`, `@props_epXX_grid`) có khoảng trắng trước mỗi `@`, kèm `kb_trace` đối chiếu dòng và panel `kb_XX.md`.
2. **`Compact Subject & Vehicle Anchor (`subjects`)`:** Neo gọn (~40–70 từ, một lần cho cả khối, không chia cut) tuổi, chiều cao tương quan (`Desmond 188 cm noticeably taller than Lucy 174 cm`), trang phục/chi tiết nhận diện chính của các chủ thể có mặt trong cảnh (vì đã đính kèm ảnh tham chiếu `@tag`).
3. **`180-Degree Space & LHD Screen Coordinates (`space_and_screen_direction`)`:** Một câu khóa trục hành động 180° chung cho toàn khối: ai/vật thể nào ở `Screen-Left` / `Screen-Right`, tọa độ `LHD left driver / right passenger`, và vector di chuyển tổng thể trên màn hình.
4. **`Direct Ref Sub-Shot Lock (`environment_lock`)`:** Khóa trực tiếp hình học không gian và đường chân trời vào panel `sub_1..sub_4` của `@env_xx` (và `sub_M` của `@veh_xx` khi staging kép) bằng tên thường, không dùng `@using_xxx`.
5. **`Tri-Stage Lighting & Kelvin Lock (`lighting_lock`)`:** Khóa nguồn sáng chính (Key Light), hướng bóng đổ, nhiệt độ màu `~5500K–6000K` và dải tương phản HDR tại một nơi duy nhất (không lặp lại ở trường khác).
6. **`Per-Cut Camera, Optical Axis, Action, Expression & Sound (`multi_shot_sequence[]`)`:** Danh sách các cut liên tục từ `0.0s` đến `duration` (1 phần tử cho cảnh đơn, 2–4 phần tử cho khối gộp). Mỗi cut chứa trọn vẹn:
   - `shot`: cỡ cảnh, góc đặt máy, tiêu cự ống kính, chuyển động máy (không dùng danh từ thiết bị quay), vector quang học (`TOWARD lens` vs `AWAY from lens`), và hậu cảnh quang học thật (`true background: ...`).
   - `action`: hành động nhân–quả và vật lý môi trường/xe diễn ra trong khoảng `time` của cut đó.
   - `expression` *(tùy chọn)*: vi biểu cảm gương mặt/ánh mắt của riêng cut đó.
   - `sound` *(tùy chọn)*: âm thanh động cơ V8, môi trường và SFX nổi bật của cut đó.
7. **`Survival Dialogue & Timed Lip-Sync (`dialogue`)`:** Gồm `speech` (câu cảm thán `2–4 từ` hoặc `"No spoken words"`) và `lip_sync` (ghi rõ thời điểm mở miệng `t=X.Xs` và khóa miệng ở các cut còn lại; tùy chọn `voice` hoặc `voice_replay`).
8. **`Decoupled End Frame & Policy-Safe Negative Prompt (`end_frame`, `negative_prompt`)`:** Một câu `end_frame` chốt bố cục tại giây cuối (`t=duration`) đối lập hoàn toàn với frame mở đầu của cảnh kế tiếp (`End Frame N != Start Frame N+1`), kèm `negative_prompt` chặn chuyển cảnh giả, thiết bị quay, đếm ngược và lệch CGI.

---

## 3. SCHEMA PROMPT VIDEO ĐIỆN ẢNH GỌN (`DIRECT_VIDEO_MODE` V6.3 — JSON & PROSE)

Mặc định xuất theo **Batch 10 hoặc 20 cảnh**. Hỗ trợ 2 định dạng theo yêu cầu người dùng (`Compact Cinematic Video JSON Schema` hoặc `Văn Xuôi Liền Mạch Master Prose`):

### 3.1. Định dạng Chuẩn: `Compact Cinematic Video JSON Schema` (v6.3 — Khuyên dùng)
```json
{
  "scene_001_video": {
    "duration": "6 seconds",
    "references": " @char_desmond @char_lucy @env_02_canyon @veh_01_mustang @unit_craft_mothership",
    "kb_trace": "KB re-read: kb_02.md lines 0120–0135 | kb location: env_02_canyon sub_1 + veh_01_mustang sub_1",
    "subjects": "Desmond (22yo Caucasian male, 188 cm, tousled dark-brown hair, deep-teal camp shirt over cream henley, in LHD left driver seat) and Lucy (21yo Caucasian female, 174 cm, espresso-brown wavy hair, knotted brick-red shirt, olive-grey shorts, in right passenger seat) inside the 2006 American S197-style metallic tungsten-silver fastback coupe with matte-black stripes; colossal angular dark-titanium mothership with cyan propulsion arrays.",
    "space_and_screen_direction": "180-DEGREE LOCK: The tiny coupe drives from lower-center toward the upper-left canyon road (Desmond on Vehicle-Left, Lucy on Vehicle-Right); the mothership enters from upper-right foreground and streaks diagonally toward lower-center.",
    "environment_lock": "Strictly anchor spatial geometry and horizon line to panel sub_1 of the canyon reference sheet and coupe exterior geometry to panel sub_1 of the coupe vehicle sub-environment sheet.",
    "lighting_lock": "Crisp ~5600K high-noon overhead-left sunlight casting sharp downward shadows; as the mothership passes on screen-right, its moving shadow sweeps toward the coupe without altering the 5600K exposure or causing color flicker.",
    "multi_shot_sequence": [
      {
        "cut": "cut_1",
        "source_scene": "001",
        "time": "0.0s–6.0s",
        "shot": "Extreme wide high-angle aerial view looking down at 60 degrees, 24mm anamorphic prime, deep focus, locked high static aerial framing with subtle high-frequency shake as the mothership passes; coupe driving AWAY from the lens toward the upper-left road while the mothership hurtles IN from behind the right lens margin TOWARD the coupe below; true background: sunlit rust-red canyon floor, winding asphalt highway, and distant mesa ridges ahead of the coupe",
        "action": "At t=0.0s, the tungsten-silver coupe speeds along the canyon asphalt kicking up a fine dust plume; at t=0.8s, the colossal dark-titanium hull edge of the mothership slices diagonally across the right third of the frame, shockwave air displacement rippling through the dust plume below as the craft dives to intercept the coupe.",
        "expression": "Inside the speeding cabin far below, Desmond holds a tight racing line with focused determination while Lucy braces against the passenger door.",
        "sound": "Distant high-revving V8 coupe exhaust echoing up the canyon walls, overtaken by a deep sub-bass atmospheric boom, metallic Doppler roar, and high-altitude desert wind shear"
      }
    ],
    "dialogue": {
      "speech": "No spoken words",
      "lip_sync": "No lip movement from Desmond or Lucy."
    },
    "end_frame": "At t=6.0s, the mothership's shadow completely engulfs the speeding coupe from above on a wide aerial beat — decoupled from Scene 002's tight interior cabin close-up.",
    "negative_prompt": "matching previous scene end frame, location different from kb, static repetitive framing, hallucinated dialogue, countdown dialogue, lip movement during No spoken words, camera warping, wipes, dissolves, whip-pan transitions, morphing between shots, cameras, filming tripods, camera rigs, film crew, dolly tracks, sudden Kelvin color shift, swapped LHD driver/passenger seats, inverted optical background, 3D cartoon or CGI animation drift, airbrushed plastic skin, real car brand logos, baked-in letterbox bars, text overlays, subtitles, watermark"
  }
}
```

### 3.2. Định dạng Thay thế: `Master Cinematic Prose Video Prompt` (Khi người dùng yêu cầu xuất Văn xuôi liền mạch để dán thẳng vào ô prompt Video)
Khi người dùng chọn xuất dạng **Văn xuôi (`Prose Video Mode`)**, mỗi cảnh được xuất thành 1 khối văn xuôi điện ảnh liền mạch không giới hạn ký tự:
```text
[Scene NNN - Direct Cinematic Video Prompt (6s | RIG-XX | Decoupled Cut)]
References: @char_lucy @char_desmond @env_xx @veh_01_mustang | KB re-read: kb_XX.md lines AAAA–BBBB | kb location: env_xx sub_N + veh_01_mustang sub_M (theo kb; bỏ phần veh nếu cảnh ngoại cảnh thuần) | [OPTICAL VECTOR & DECOUPLED OPENING FRAME: Distinct from Scene N-1's ending — specify exact camera placement, subject orientation TOWARD lens or AWAY from lens, and LHD Screen-Left/Right coordinates at t=0.0s]. Subject & Vehicle Details: [Full uncompressed appearance of Desmond (188cm), Lucy (174cm), the coupe or faction/creature assets — tên thường, không lặp tag with authentic skin pores and physical surface textures]. Cinematography & Camera Motion: [Focal length, camera position (no gear nouns), movement trajectory, and selective cut breakdown if any]. Dynamic Action & Physics: [3-Beat cinematic action, vehicle dynamics, wind/dust/optical physics across the full duration]. True Optical Background & Environment: [Exact architecture/terrain behind the subjects along the lens axis]. Tri-Stage Lighting & Exposure Lock: [Key light angle, shadow vector, ~5500K-6000K Kelvin, and threshold HDR balance — zero flicker]. Dialogue & Audio: [Speech: "2-6 word reflex" or "No spoken words" | Voice Lock | V8 engine & atmospheric SFX]. Decoupled End Frame (t=end): [Ends on a kinetic beat completely distinct from Scene N+1's opening frame]. Style & Negative Lock: Photorealistic Western live-action 35mm cinema, 16:9, no 3D CGI drift, no plastic skin, no brand logos, no inverted background.
```

### 3.3. Gộp Cảnh (`Merged Scenes` — v6.1/v6.3) & Voice Replay
- Cho phép gộp **2–4 cảnh ngắn liền kề** (chuỗi cut nhanh hoặc cùng một chuyển động máy liên tục, cùng địa điểm kb) thành **một** Video Prompt. Không gộp qua ranh giới Master 6s (`068, 088, 128, 162/180` luôn đứng riêng), qua ranh giới Hồi, hay qua đổi địa điểm lớn.
- **JSON (v6.3):** key `"scene_054-056_video"` (không dùng trường `"scene_id"`), `"duration"` = tổng thời lượng các cảnh, `kb_trace` liệt kê location của từng cảnh nếu khác panel (`kb location: 054 env_02_salt_highway sub_1 + veh_01_mustang sub_2; 055–056 env_02_salt_highway sub_3`), `multi_shot_sequence` có một `cut_N` cho mỗi cảnh gốc (ghi `"source_scene": "054"`…). Coverage được tính theo toàn bộ dải; gate miễn kiểm giới hạn thời lượng đơn cảnh và độ dài thoại cục bộ cho khối gộp.
- **Prose:** header `[Scene 054-056 - Direct Cinematic Video Prompt (12s | RIG-XX | Merged)]`.
- `@Code_Name Hygiene` áp dụng cho cả khối gộp: mỗi tag một lần ở `"references"`.
- **Voice Replay:** khi một thực thể ghi âm/loa phát lại câu thoại đã nói, JSON dùng trường `"voice_replay": "<line>"` trong `dialogue` (Prose: `VOICE REPLAY: "<line>"`). Câu phải trùng nguyên văn một câu thoại trước đó trong cùng file hoặc một mục canon `prior_episode_voice_replays`; nếu không = gate `VOICE REPLAY`. Ví dụ đầy đủ: `output_formats.md` §6–§7.
- **Định dạng cut (v6.3, schema gọn):** `multi_shot_sequence` luôn là **list** `{ "cut": "cut_1", "source_scene": "118", "time": "0.0s–4.0s", "shot": "...", "action": "...", "expression": "...", "sound": "..." }` (không có `transition_to_next`; mọi cut mặc định cắt thẳng). Các cut liên tục từ `0.0s` và cut cuối kết thúc đúng bằng `duration` (gate `DURATION SUM`). Cấm lặp lại chi tiết từng cut ở các trường cấp khối (gate `PER-CUT SPLIT`).
- **Khối không liên tục** (cảnh để hậu kỳ): giữ key theo dải và ghi `"scenes_excluded": ["120"]` (coverage bỏ qua cảnh đó). **Cảnh mở rộng:** `"scene_123_video"` với `"source_scene": "123-A" / "123-B"`. **Cảnh bổ sung / filler:** `"scene_104A_video"`.

### 3.4. Sửa một cut, kiểm tra trước khi giao & dẫn link (v6.2/v6.3 — Lessons from EP_01)
- **Chỉ sửa đúng phạm vi được yêu cầu:** khi người dùng nhờ sửa một cut, giữ **nguyên văn** các cut và trường còn lại; chỉ cập nhật thêm các trường bắt buộc phải đồng bộ (`opening_frame_t0`, `space_and_screen_direction`, `references`, `time`/`duration`, `end_frame`) và **liệt kê rõ đã đổi gì**. (Lỗi thực tế: cảnh 123 bị viết lại toàn bộ và mất chi tiết.)
- **Kiểm tra trước khi giao:** chạy `python3 scripts/audit_gate.py --mode direct_video --file <file> [--kb kb_XX.md] [--registry tag_registry_XX.md]` (EP_01 đóng băng: thêm `--craft`). Gate tự parse JSON, kiểm tra schema gọn v6.3 (`PER-CUT SPLIT`, `DEPRECATED FIELD`, `MISSING V63 FIELD`, `MULTI_SHOT FORMAT`), quét từ cấm kể cả biến thể, kiểm tổng thời lượng cut bằng `duration`, mật độ cut, countdown, `lip_sync`, đồng bộ tag. Chỉ gửi kết quả khi 0 lỗi.
- **Kiểm chứng file trước khi dẫn link:** chỉ nhắc tên file sau khi đã xác nhận file tồn tại trên đĩa (lỗi thực tế: dẫn `storyboard_01_118-122.md` nhưng file chưa từng được lưu).

---

## 4. BẢNG QUY TẮC CHỐNG TƯƠNG ĐỒNG GIỮA CÁC CẢNH LIỀN KỀ (`SCENE-TO-SCENE DECOUPLING MATRIX`)

Khi sinh chuỗi Video Prompts liên tiếp (`Cảnh 001` $\to$ `002` $\to$ `003`...), Agent bắt buộc kiểm tra cặp cảnh liền kề $(N, N+1)$ theo ma trận:

| Nếu Cảnh $N$ kết thúc bằng (`End Frame N`)... | ...Thì Cảnh $N+1$ (`Start Frame N+1`) BẮT BUỘC mở đầu bằng góc khác biệt hoàn toàn: |
| :--- | :--- |
| **Góc rộng ngoại cảnh xe đang chạy (`Wide Exterior Car Moving`)** | Cắt thẳng vào **Cận cảnh trong khoang lái (`RIG-03` hoặc `RIG-04` Cabin Close-Up)**, hoặc **Góc sát mặt đường nhìn bánh xe/bước chân (`RIG-06` ECU)**, hoặc **Góc nhìn của đối thủ/mẫu hạm từ trên cao (`RIG-05`)**. |
| **Góc nhìn từ nắp capo vào mặt 2 nhân vật (`RIG-03 Front Windshield`)** | Cắt sang **Góc nhìn từ sau lưng qua kính trước thấy chướng ngại vật phía trước (`RIG-04 Rear-to-Front OTS`)**, hoặc **Góc cận bàn tay gạt cần số T-handle / đồng hồ taplo**, hoặc **Góc 90 độ bên hông xe (`RIG-08`)**. |
| **Nhân vật bước ra khỏi cửa hang về phía camera (`RIG-01 Front Exit`)** | Cắt sang **Góc quay từ sau lưng nhân vật (`RIG-07 Rear OTS`) nhìn ra toàn cảnh vùng đất dị thường rộng lớn phía trước mặt họ**, hoặc **Góc cận đôi giày bước lên vật chứng lạ trên mặt đất (`RIG-06`)**. |
| **Bước chân phi hành gia chạm đất (`RIG-06 Low-Angle Boot Step`)** | Cắt sang **Góc trượt theo sau lưng qua vai phi hành gia (`RIG-07 Rear OTS Tracking`) tiến về phía chiếc coupe`**, tuyệt đối không giữ nguyên góc sát đất ở cảnh kế tiếp. |

---

## 5. QUY TRÌNH VẬN HÀNH (CHUẨN `IDEA → REF / KB → DIRECT VIDEO`) & LỆNH XUẤT CHỐNG CẮT CỤM (`MULTI-PART CODE BLOCK EXPORT`)

1. **Kích hoạt tại Bước 4 (Sau khi đã có `idea_XX.md`, `ref_prompts_XX.md` và `kb_XX.md`):**
   - Người dùng nạp `kb_XX.md` (kèm bảng Reference Registry từ Bước 2.5) và gõ: **`"Chạy Direct Video Mode cho kb_XX.md"`** (chọn định dạng `JSON` hoặc `Prose`).
   - Agent xuất bảng **Tag Registry Lock & Sub-Shot Registry** (Mục 4.7 `project_lock.md`): liệt kê mọi tài sản của đoạn cảnh cần làm từ `tag_registry_XX.md` với Tool tag = `"@" + Code` (không hỏi tên tag tùy ý), kèm cột `env_xx sub_N [+ veh_xx sub_M]` của từng cảnh trích từ `kb_XX.md` và các dải cảnh dự định gộp (nếu có); chờ người dùng xác nhận và gõ **`"bắt đầu"`**.
   - Trước mỗi batch: đọc lại `kb_XX.md` từ file (Mục 4.8); sau mỗi batch (khi có quyền ghi file): chạy `python3 scripts/audit_gate.py --mode direct_video --file <output> --kb <kb_XX.md> --registry <tag_registry> --ep-id XX`. Gặp lỗi gate/script: DỪNG, báo mã lỗi — phiên sản xuất không được sửa file trong thư mục skill.
2. **Chia Batch An Toàn Đúng 10 Cảnh / Batch (`18 Batches × 10 cảnh` cho 180 cảnh):** *(v7.0: khóa 10 cảnh/lượt chỉ áp cho chế độ Web Gems / NotebookLM xuất qua khung chat. Ở chế độ ghi file trực tiếp trong Antigravity, ghi cả tập theo các đợt append và chạy gate sau mỗi đợt.)*
   - Vì không giới hạn ký tự và mỗi Video Prompt dài `450 – 700+ từ`, Agent **BẮT BUỘC xuất đúng 10 cảnh mỗi lượt** (`001–010`, `011–020`, `021–030`...) bên trong 1 khối Code Block, rồi dừng lại chờ lệnh **`"tiếp"`**. Tuyệt đối không gộp 20 cảnh/lượt để tránh bị tràn Output Token dẫn đến rút gọn câu chữ ở cuối batch.
3. **Lệnh Xuất File Đa Phần (`Multi-Part Code Block Export`):** Chia thành các phần 30 cảnh bọc trong 1 khối ` ```json ... ``` ` (hoặc ` ```markdown ... ``` `) để copy 1 chạm sang công cụ sản xuất.

---

## 6. v7.0 — CẬP NHẬT TỪ STORYBOARD PLAYBOOK (xem `storyboard_video_agent.md`, `project_lock.md` §4.17–4.22, `output_formats.md` §11)
- **Chế độ mặc định từ EP_06 là Mode 4C.** Mode 4B (schema 11 trường v6.3) vẫn dùng cho file của EP_02–EP_05 và cho cú máy đơn giản; với clip 10s/15s cố định, dùng Direct 10s/15s theo schema v7 (`templates_v7/direct10_06.md`).
- **Header `ID |`** thay key `"scene_NNN_video"` ở file v7.0: `001 |` rồi object JSON ở dòng kế.
- **Chống dàn hàng & ≤ 2 nhân vật đọc rõ mỗi cut** (`project_lock.md` §4.17) áp cho cả Mode 4B: mô tả cut bằng điểm nhìn, tác vụ, mục tiêu, tách lớp sâu–cao, vật che, đường chuyển động; người thứ ba trở đi ở hậu cảnh hoặc `offscreen_entities`.
- **Chống boilerplate liên clip:** gate cảnh báo `BOILERPLATE` khi một trường (≥ 40 ký tự) lặp nguyên văn ở ≥ 3 clip (trừ `negative_prompt`, `render_lock`, `lighting_lock`…). `shot`, `sound`, `space_and_screen_direction`, `environment_lock`, `end_frame` phải viết riêng cho từng cảnh.
- **`REF SYNC` theo họ biến thể:** một thành viên của họ (ví dụ `@char_ben_suit_ep05` cho tên “Ben”) là đủ.
- Gate 0 lỗi chỉ xác nhận văn bản; mọi clip giữ `render review pending` tới khi người dùng xem video.
