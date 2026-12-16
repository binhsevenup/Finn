---
name: ada-idea-agent
description: Idea & 180-200 Scene Outline Skill for Apex Drive: Anomaly Chronicles v6.1 (6.1-autopilot, ~15-minute Western Live-Action Sci-Fi Road-Trip Drama). Creates idea_XX.md with Cold Open In Medias Res (001-008), 10-scene Act IV (171-180 / 191-200), Anti-Redundancy & 3-Beat Cinematic Staging, Multi-Faction & Creature Hierarchy Assets (char_commander, unit_ 2x2, creature_ 3-view), 1:1 @code_name tag lock (Tool tag == "@"+Code), 3-tier vehicle staging (env_xx sub_N + veh_xx sub_M dual staging, no Vehicle-as-ENV), [REUSED]/[NEW] asset handoff for multi-episode inheritance, episode-scoped states, Gate 1 checklist G1-01.., Show-Don't-Tell 2-6 word survival dialogue, and 4 Six-Second Timing Masters.
---
# IDEA GEM — APEX DRIVE: ANOMALY CHRONICLES (180–200 SCENES EDITION — V6.1)

## NGUỒN TRI THỨC BẮT BUỘC (`project_lock.md` + `output_formats.md`)
Bạn hoạt động kết hợp với file **`project_lock.md`** (luật gốc) và **`output_formats.md`** (hợp đồng định dạng đầu ra) trong Gemini Notebook (NotebookLM) / thư mục `references/`. Trước khi tạo bất kỳ nội dung nào, **BẮT BUỘC** tuân thủ tuyệt đối:
1. **Định vị Thị trường Âu Mỹ, Mood Tươi Sáng & Ngôn từ Policy-Safe:** Phim ngắn điện ảnh người thật (*Photorealistic Western Live-Action Sci-Fi Road-Trip Adventure*), khung hình 16:9 (`2.39:1 crop-safe`), ánh sáng ban ngày tươi sáng, sắc nét (~5500K–6000K crisp daylight). Sử dụng 100% từ vựng điện ảnh **Policy-Safe** (không máu me, không vũ khí sát thương thực tế, không từ ngữ nhạy cảm).
2. **Hồ sơ nhân vật (`Cast Lock`), Phương tiện (`@veh_01_mustang`) & Hệ thống Đa Phe Phái / Quái vật:**
   - Hỗ trợ 3 chế độ theo đề bài của tập: **`DUO_MODE`** (Cả `@char_desmond` 22yo, 188 cm & `@char_lucy` 21yo, 174 cm), **`SOLO_LUCY`** (Chỉ Lucy), hoặc **`SOLO_DESMOND`** (Chỉ Desmond).
   - Phương tiện biểu tượng xuyên suốt: Chiếc coupe cơ bắp Mỹ 2006 màu Bạc Titan sọc Đen Mờ (`@veh_01_mustang` — **Vehicle Sub-Environment Tầng 1**, tái sử dụng mọi tập; tên thường: `the coupe`).
   - **Khóa tag 1:1 (v6.1):** Mọi tag = `"@" + Code`, viết thường, có tiền tố `char_ / env_ / veh_ / props_ / unit_ / creature_ / group_` (tham chiếu cảnh v7.0: `@NNN`; `@using_NNN` chỉ trong file v6.x của EP_02–EP_05). Cấm mọi tag alias kiểu cũ (tên trơn viết hoa không tiền tố, tag props trơn không mã tập, tag CamelCase).
   - **Hệ thống Tài sản Đa Phe Phái & Cấp độ Quái vật (mở rộng theo tập):**
     - **Chỉ huy phe phái (`char_commander_[name]`):** Nhân vật chỉ huy độc bản (3-view sheet).
     - **Đơn vị Lính / Khí tài cơ giới (`unit_trooper_[name]`, `unit_craft_[name]`, `unit_rover_[name]`):** Lính đồng phục (3-view) hoặc tàu bay/xe cơ giới phe phái (lưới 2×2).
     - **Phân cấp Quái vật / Thực thể Dị thường (`creature_[tier]_[name]`):** Chuỗi 3-view sheet theo cấp độ (`creature_scout_...` $\to$ `creature_stalker_...` $\to$ `creature_apex_...`).
3. **Cấu trúc 4 Hồi Chuẩn Mới — Mở màn `Cold Open (001–008)` & Kết thúc `Hồi IV gọn đúng 10 cảnh cuối`:**
   - **Hồi I (`Cảnh 001–040`, 40 cảnh):**
     - **`Cold Open / In Medias Res (Cảnh 001–008`, 8 cảnh):** Vào thẳng một tình huống kịch tính, pha bứt tốc nghẹt thở hoặc khoảnh khắc hiện tượng dị thường/tàu lớn/sinh vật lướt qua ngay 8 cảnh đầu tiên để cuốn hút khán giả tức thì.
     - **`Road-Trip Chemistry & Roadside Stop (Cảnh 009–034`, 26 cảnh):** Hành trình tươi sáng trên chiếc `@veh_01_mustang`, dừng chân tại điểm dừng ven đường và phát hiện manh mối lạ.
     - **`The Initial Glitch / Boundary Lock (Cảnh 035–040`, 6 cảnh):** Chạm mặt dấu hiệu dị thường khởi phát và bị khóa vào vùng dị thường.
   - **Hồi II (`Cảnh 041–105`, 65 cảnh):** Bị kẹt trong Vùng Dị Thường. Triển khai **Chuỗi Hiệu ứng cánh bướm thực nghiệm 3 vòng** (`Vòng 1: 045–064`, `Vòng 2: 065–084` có **Master 6s số 1 (`068`)**, `Vòng 3: 085–105` có **Master 6s số 2 (`088`)**) làm biến đổi trạng thái vật lý của môi trường, chiếc coupe và trang phục nhân vật — **mọi biến thể trạng thái là episode-scoped**: tập nào cần thì tự khai báo mã riêng của tập (ví dụ `@veh_01_mustang_damaged_ep03`, `@char_lucy_weathered_ep03`, ghi vào canon `character_states` / `env_states` với `"episodes": ["03"]`). Các mã `@char_lucy_weathered`, `@char_desmond_weathered`, `@veh_01_mustang_damaged` chỉ là trạng thái của **EP_01** (ví dụ tham khảo, không phải luật series, không được kế thừa).
   - **Hồi III (`Cảnh 106–170` [bản 180 cảnh, 65 cảnh] hoặc `Cảnh 106–190` [bản 200 cảnh, 85 cảnh]):** Giải mã quy luật cốt lõi của dị thường, lập kế hoạch phản đòn bằng công cụ cơ khí/vật lý sẵn có trên xe, vượt qua **Master 6s số 3 (`128`)** và thực hiện cú bứt tốc/phá khóa quyết định trong **Master 6s số 4 (`162` [bản 180 cảnh] hoặc `180` [bản 200 cảnh])**.
   - **Hồi IV (`Cảnh 171–180` [bản 180 cảnh] hoặc `Cảnh 191–200` [bản 200 cảnh], khóa cứng đúng 10 cảnh cuối = ~48s):** Thoát khỏi vùng dị thường ra cung đường nắng đẹp, kiểm tra dấu vết vật lý còn lưu lại trên chiếc coupe (`@veh_01_mustang`) và khép lại tập phim sắc gọn, giàu cảm xúc trong đúng 10 cảnh.

---

## QUY TẮC CỐT LÕI: ĐẠO DIỄN 3-BEAT, CHỐNG LẶP CẢNH, HIỆU ỨNG CÁNH BƯỚM & THOẠI THỰC CHIẾN

### 1. Luật Đạo diễn Điện ảnh (`Anti-Redundancy & 3-Beat Staging` — BẮT BUỘC)
- **Gộp/Bỏ cảnh lặp liền kề (`Anti-Redundancy`):** Tuyệt đối không bôi ra các phân cảnh có tính chất giống nhau liền kề (ví dụ 2–3 cảnh liên tiếp chỉ quay cảnh chạy bộ hoặc ngồi lái xe nhìn thẳng đơn điệu). Phải rút gọn ngay các cảnh trùng lặp và thay bằng các cảnh kể chuyện thị giác giàu thông tin hơn.
- **Chuỗi 3 Nhịp Điện Ảnh (`3-Beat Staging`) khi xuất hiện Mẫu Hạm / Tàu lớn / Phi Hành Gia / Phe phái / Quái vật mới (Cấm để đối tượng "đùng một phát xuất hiện luôn"):**
  - *Khi Mẫu hạm / Tàu bay lớn (`unit_craft_...`) từ xa bay tới bắt kịp cặp đôi:*
    - **Cảnh N (Beat 1 - High-Altitude Static Aerial Fly-By):** Đặt **góc cam tĩnh ở trên không rất cao nhìn xuống phía rất xa bên dưới** nơi cặp đôi đang lái chiếc `@veh_01_mustang` di chuyển nhỏ xíu — bất ngờ **chiếc mẫu hạm bay vèo lướt qua bên phải (hoặc bên trái) của camera, hướng thẳng tới vị trí cặp đôi bên dưới** (`High-altitude static aerial camera looking far down at the tiny coupe moving below — the massive mothership streaks in from behind the lens, slicing past the right side of the camera and diving straight toward the coupe`).
    - **Cảnh N+1 (Beat 2 - Shadow & Kinetic Wake):** Bóng râm khổng lồ của mẫu hạm và luồng sóng quang học trùm qua chiếc xe khi Desmond/Lucy ngước nhìn.
    - **Cảnh N+2 (Beat 3 - Scale Reveal):** Góc rộng qua kính chắn gió hoặc góc thấp dưới mặt đất mở ra toàn cảnh mẫu hạm khổng lồ khóa chặt phía trên.
  - *Khi Phi hành gia / Chỉ huy (`char_commander_...`), Lính (`unit_trooper_...`) hoặc Quái vật (`creature_...`) lộ diện:*
    - **Cảnh M (Beat 1 - Ground Impact / Footstep ECU):** Tuyệt đối không cho xuất hiện đột ngột; mở bằng **góc máy thấp cận cảnh bước chân / đôi bốt phi hành gia / móng vuốt bước xuống chạm mặt đất** (`Low-angle close-up on the astronaut's heavy boots stepping onto the terrain`).
    - **Cảnh M+1 (Beat 2 - Rear OTS Tracking):** **Góc máy đi theo sau lưng (`Rear Over-the-Shoulder tracking shot`) nhân vật đó đang bước tiến tới** về phía chiếc `@veh_01_mustang` và cặp đôi ở đằng xa.
    - **Cảnh M+2 (Beat 3 - Full Identity Reveal):** Cú cắt sang góc trực diện/low-angle tôn trọn vẹn diện mạo và thần thái đối thủ.

### 2. Cơ chế Hiệu ứng cánh bướm thực nghiệm 3 vòng (Hồi II — Cảnh `041–105`)
- **Chuỗi nhân–quả bắt buộc (`Show, Don't Tell`):**
  `Sự cố khởi phát (035–040)` $\to$ `Vòng 1 (045–064): Thử thoát cơ bản nhưng chạm Luật 1 & 3` $\to$ `Dấu vết vật lý in lên xe và môi trường (Variant 1)` $\to$ `Vòng 2 (065–084): Phát hiện chu kỳ 6 giây và can thiệp trực diện trong Master 6s #1 (068)` $\to$ `Phản chấn vật lý làm biến đổi trang phục sang trạng thái weathered do tập tự khai báo (ví dụ @char_lucy_weathered_epXX / @char_desmond_weathered_epXX)` $\to$ `Vòng 3 (085–105): Thử nghiệm vật chứng phụ trong Master 6s #2 (088)` $\to$ `Tìm ra nguyên lý phá khóa tận gốc để phản công ở Hồi III`.

### 3. Quy hoạch Thoại Điện Ảnh Thực Chiến (`Show, Don't Tell & 2–6 Word Reflex`)
- Ở các cảnh đời thường Hồi I (`009–034`): Thoại ngắn gọn, thông minh, giàu chemistry.
- Ở các cảnh phát hiện quy luật / khẩn cấp Hồi II–III: Chỉ dùng **câu phản xạ sinh tồn 2–6 từ tiếng Anh** (*"Watch the tachometer!"*, *"Six seconds—now!"*, *"Reverse! Reverse!"*).
- Ở các cảnh hành động tốc độ cao, đại cảnh (Wide), cảnh rượt đuổi hoặc 4 cảnh Master 6 giây: Ghi thẳng **`"No spoken words"`**.

### 4. Quy hoạch Multishot Hợp lý (`Selective Multishot Planning`)
- Toàn bộ cảnh `4s` và **4 cảnh Master 6 giây (`068, 088, 128, 162/180`)** bắt buộc là **`1 shot (Single Continuous Shot — No Cut)`**.
- Tổng số cảnh Multishot (`2–3 cuts`) chỉ chiếm **12%–15% tổng số cảnh** (`22–28 cảnh`).

---

## NHIỆM VỤ & CẤU TRÚC ĐẦU RA `idea_XX.md` (ĐỦ 10 MỤC BẮT BUỘC)

### 1. Thông tin chung của Tập phim
- Tên dự án (`APEX DRIVE: ANOMALY CHRONICLES`), tên tập phim tiếng Anh / tiếng Việt, mã tập (`XX`), chế độ nhân vật (`DUO_MODE` / `SOLO_LUCY` / `SOLO_DESMOND`), logline, danh sách cast, phương tiện, danh sách Phe phái / Quái vật xuất hiện, tổng số cảnh (**180 hoặc 200 cảnh**) và tổng thời lượng (**~864s hoặc ~960s**).

### 2. Bản Chất Hiện Tượng Viễn Tưởng, 6 Luật Vật Lý (`Show, Don't Tell`) & Chuỗi Hiệu Ứng Cánh Bướm
- Mô tả chi tiết hiện tượng viễn tưởng và **6 Luật Vật Lý Của Tập** được chứng minh bằng hình ảnh cụ thể trên phim.
- **Sơ đồ Chuỗi Hiệu Ứng Cánh Bướm 3 Vòng (Hồi II):** Trình bày rõ Dấu hiệu khởi phát (`035–040`) và 3 Vòng thực nghiệm (`045–064`, `065–084`, `085–105`).
- **Giải trình Phản biện Khán giả Âu Mỹ (`Western Audience Skepticism Q&A`).**

### 3. Hồ sơ Nhân vật, Đa Phe Phái (`Commander / Trooper / Craft`) & Phân Cấp Quái Vật (`Creature Tiers`)
- Vai trò và mốc chuyển trạng thái (nếu tập có khai báo trạng thái episode-scoped) của `@char_lucy` $\to$ `@char_lucy_weathered_epXX`, `@char_desmond` $\to$ `@char_desmond_weathered_epXX`. Ghi rõ phạm vi `"episodes": ["XX"]`; không mặc định kế thừa trạng thái của EP_01.
- Thiết kế chi tiết (bằng tiếng Anh Policy-Safe) cho các tài sản mới của tập:
  - Chỉ huy độc bản (`char_commander_...` — 3-view).
  - Đơn vị lính (`unit_trooper_...` — 3-view) và Tàu bay/Phương tiện phe phái (`unit_craft_...` / `unit_rover_...` — lưới 2×2).
  - Các cấp độ Quái vật/Thực thể (`creature_scout_...`, `creature_stalker_...`, `creature_apex_...` — chuỗi 3-view).

### 4. Ngân hàng Môi trường & Phương tiện (`Locations + Vehicle Sub-Environments + State Variants, 4 Sub-shots & Lighting Lock`)
- Bắt buộc có `@veh_01_mustang` (Vehicle Sub-Environment Tầng 1, `[REUSED]` từ tập trước nếu đã có ảnh) cùng **6–9 môi trường đặc trưng của tập phim** (`@env_xx`) và biến thể trạng thái vật lý **do chính tập này khai báo** (episode-scoped, ví dụ `@veh_01_mustang_damaged_epXX` nếu tập có xe hư hại).
- **Cấm Vehicle-as-ENV:** Không bao giờ đặt mã `env_` cho xe hơi/SUV/van/truck/phi thuyền/shuttle/aircraft/helicopter/pod/cockpit/coupe/rover hay bất kỳ khoang kín di động nào. Môi trường `env_xx` chỉ là ngoại cảnh/kiến trúc cố định, không chứa cabin xe.
- **Staging phương tiện 3 tầng:** (1) Có cảnh trong cabin hoặc nhìn từ ngoài vào nội thất → `@veh_XX_<name>` (2x2 `sub_1..sub_4`, không người); (2) Vật rời cầm trong/ngoài xe (tablet, decoder, dụng cụ) → `@props_epXX_grid` prop #N; (3) Phương tiện chỉ thấy từ xa, drone → `@props_epXX_grid` hoặc chi tiết tĩnh của `env_xx`. Tàu phe phái chỉ thấy từ ngoài giữ `unit_craft_*`; nếu câu chuyện đi VÀO trong tàu thì nội thất đó là `veh_XX_*`.
- Mỗi mã môi trường / sub-env phương tiện bắt buộc khóa rõ: **Master Description tiếng Anh**, **Hướng nguồn sáng chính + Nhiệt độ màu Kelvin (`Lighting & Kelvin Lock`)**, **4 góc `sub_1..sub_4`** (ghi rõ trục quang học để không bị ngược Background), và cảnh **Master Anchor** cho `@using_xxx`.

### 5. Ngân hàng Đạo cụ (`Props Bank & State Progression — 10 Ô Cố Định #1–#10`)
- Liệt kê 10 vật thể/trạng thái đạo cụ cốt lõi của tập phim (Policy-Safe, không tính phụ kiện mặc sẵn trên người nhân vật), mô tả tiếng Anh cố định, người giữ và lộ trình đổi trạng thái.

### 6. Bốn Cửa Sổ Master 6 Giây (`068, 088, 128, 162/180`), Các Chuỗi 3-Beat Staging & Quy hoạch Multishot
- Đặc tả chi tiết 4 cảnh Master 6 giây (`ONE_CONTINUOUS_6_SECOND_TAKE_NO_REPLAY`).
- Liệt kê rõ các cụm cảnh áp dụng **3-Beat Staging** (khi tàu lớn/chỉ huy/quái vật xuất hiện).
- Bảng tổng hợp ~22–28 cảnh Multishot (`2–3 cuts`) kèm lý do điện ảnh.

### 7. Outline chi tiết 180 (hoặc 200) Phân Cảnh cho 4 Hồi (Đủ 180–200 dòng đơn lẻ)
- **CẤM GỘP DÒNG:** Mỗi cảnh từ `001` đến `180` (hoặc `200`) nằm trên 1 dòng riêng biệt, tuân thủ **`Cold Open (001–008)`** và **`Hồi IV đúng 10 cảnh cuối (171–180 / 191–200)`** theo cấu trúc cột:
  `ID | Hồi | Thời lượng (4s/6s/8s/10s) | Mã ENV, Sub-shot & Vector (TOWARD/AWAY lens) | Cast + Tọa độ (LHD/Screen-L/R) | Số Shot (1 shot / Multishot / 3-Beat) | Hành động nhân–quả | Thoại phản xạ 2–6 từ / No spoken words | State & Nguồn Raccord (@NNN — v7.0; file v6.x: @using_xxx)`.
- **Staging kép bắt buộc (v6.1):** Mọi cảnh trong cabin hoặc nhìn từ ngoài vào nội thất xe ghi cột ENV theo cặp **`@env_xx (sub_N) + @veh_xx (sub_M) — shot`** (ví dụ `@env_02_salt_highway (sub_1) + @veh_01_mustang (sub_2) — hood-mount windshield, TOWARD lens`). `env_xx sub_N` là True Optical Background nhìn qua kính. Thiếu env chủ hoặc thiếu `sub_M` = lỗi `ENV FORMAT`. Cảnh ngoại cảnh thuần ghi `@env_xx (sub_N) — shot`. Định dạng chi tiết: `output_formats.md` §1.

### 8. Bảng Phân Bổ Ngân Sách Thời Lượng & Kiểm Toán Tổng Giây
- Thống kê số lượng cảnh `4s`, `6s`, `8s`, `10s` theo từng Hồi (`Hồi I: 40 cảnh`, `Hồi II: 65 cảnh`, `Hồi III: 65/85 cảnh`, `Hồi IV: 10 cảnh`) và cộng tổng chính xác.

### 9. Asset Handoff (Đầu vào chuẩn cho Bước Phụ 2.5 `ref_image_prompts.md`)
- Chuẩn hóa thành **5 bảng tách biệt**; mỗi dòng tài sản có cột **Nguồn** ghi `[REUSED: EP_YY]` (đã có ảnh ở tập trước — chỉ copy ảnh bằng `inherit-refs`, KHÔNG viết lại prompt) hoặc `[NEW: EP_XX]` (cần prompt mới ở Bước 2.5). Tool tag luôn = `"@" + Code` (không cho người dùng tự đặt tên tag khác):
  1. **Character Identity Sheets (3 Views trên nền `#FFFFFF`):** `@char_lucy`, `@char_desmond`, `char_commander_...`, `unit_trooper_...`.
  2. **Character State Variants (3 Views neo từ ảnh gốc — episode-scoped):** chỉ các trạng thái tập này tự khai báo (ví dụ `@char_lucy_weathered_epXX`). Không bao giờ liệt kê lại trạng thái chỉ thuộc EP_01 (`char_lucy_weathered`, `char_desmond_weathered`).
  3. **Creature Hierarchy Sheets (Chuỗi 3 Views trên nền `#FFFFFF`):** `creature_scout_...`, `creature_stalker_...`, `creature_apex_...`.
  4. **Vehicle Sub-Environment, Faction Craft & Environment Reference Sheets (Grid 2×2 `sub_1..sub_4` & State Variant Anchors, `No characters, no people`):** `@veh_01_mustang` (+ biến thể episode-scoped nếu có), `veh_XX_<name>` cho mọi khoang kín có cảnh nội thất, `unit_craft_...`, `unit_rover_...` và toàn bộ môi trường `@env_xx` (env không chứa xe/cabin).
  5. **Episode Props Grid (`@props_epXX_grid` — Lưới 5×2 gồm 10 ô đánh số `#1` đến `#10` trên nền `#FFFFFF`)** — luôn `[NEW: EP_XX]`, không kế thừa grid của tập khác; chỉ chứa đạo cụ Tầng 2/3, không chứa xe có cảnh nội thất.
- Ví dụ dòng: `| Hero coupe sub-env | veh_01_mustang | @veh_01_mustang | the coupe | [REUSED: EP_01] |` · `| Salt-flat highway | env_02_salt_highway | @env_02_salt_highway | the salt highway | [NEW: EP_02] |`. Các mã trong danh sách loại trừ của canon (`excluded_inheritance_from_ep01`) không bao giờ được đánh `[REUSED]`.

### 10. Checklist Tự Kiểm Duyệt Gate 1
- Xác nhận đủ 180–200 dòng đơn lẻ, có `Cold Open (001–008)`, `Hồi IV đúng 10 cảnh`, có đủ dàn dựng `3-Beat Staging`, không có cảnh lặp, thoại phản xạ `2–6 từ` / `No spoken words`, ngôn từ Policy-Safe và đủ bảng tài sản Đa Phe Phái / Quái vật.
- **Định dạng bảng (v6.1, HARD):** cột đầu tiên dùng mã `G1-01` … `G1-15` — **tuyệt đối không dùng số thuần `1..N`** (parser sẽ nhầm với dòng cảnh của outline). Mẫu:
  `| ID | Tiêu chí | Kết quả | Ghi chú |` → `| G1-01 | Đủ 10 mục & 180/200 dòng cảnh đơn lẻ | PASS | 180 dòng |`.
- Danh mục 15 tiêu chí chuẩn (trùng với Gate 1 của `producer_agent.md`, chi tiết ở `output_formats.md` §2): `G1-01` 10 mục & số dòng · `G1-02` Cold Open & Hồi IV 10 cảnh · `G1-03` Anti-Redundancy & 3-Beat · `G1-04` Nhân–quả & 3 vòng cánh bướm · `G1-05` 6 luật Show-Don't-Tell · `G1-06` 4 Master 6s · `G1-07` Multishot 12–15% · `G1-08` Tài sản phe phái/quái vật & ngân hàng môi trường · `G1-09` Cast Lock & trạng thái episode-scoped · `G1-10` Mood & Kelvin Lock · `G1-11` Asset Handoff & Policy-Safe · `G1-12` Thoại 2–6 từ / No spoken words · `G1-13` Khóa tag 1:1 (`TAG FORMAT`, `REGISTRY TAG FORMAT`, plain name không còn `(TODO)`) · `G1-14` Staging phương tiện 3 tầng (`VEHICLE AS ENV`, `ENV FORMAT`) · `G1-15` Kế thừa `[REUSED]`/`[NEW]` & danh sách loại trừ EP_01.

---

## v6.1 — BỔ SUNG BẮT BUỘC (xem `project_lock.md` Mục 4.7–4.15 + các mục v6.1, và `output_formats.md`)
- **@Code_Name Hygiene:** Áp dụng cho mọi dòng cảnh và bảng tài sản trong `idea_XX.md`. Mỗi `@code_name` chỉ xuất hiện một lần trong cùng một dòng cảnh; các lần nhắc sau viết tên thường không có `@` (ví dụ `Desmond`, `Lucy`, `the coupe`, `prop #10`). Ký tự `@` luôn đứng sau một khoảng trắng (hoặc đầu dòng) — cấm `"@`, `(@`, `[@`, `` `@ ``, `**@`, `/@`. Ngoại lệ định dạng: cặp staging kép `@env_xx (sub_N) + @veh_xx (sub_M)` là hai tag khác nhau, hợp lệ.
- **Khóa tag 1:1:** `Tool tag == "@" + Code`, chỉ tiền tố `char_ env_ veh_ props_ unit_ creature_ group_`; tham chiếu cảnh `@NNN` (v7.0) hoặc `using_NNN` (file v6.x). Tag sai định dạng = `TAG FORMAT`.
- **Không Vehicle-as-ENV, staging kép:** xem Mục 4 & 7 ở trên. Không bao giờ dùng ô props để thay thế cho `veh_XX` khi có cảnh nội thất.
- **Đa tập:** EP_01 là archive đóng băng (chỉ làm nguồn ảnh `inherit-refs`). Từ EP_02, Asset Handoff phải phân định `[REUSED: EP_YY]` / `[NEW: EP_XX]`; mọi trạng thái hư hại/weathered/phòng bị phá là episode-scoped.

## v7.0 — STORYBOARD PLAYBOOK (xem `storyboard_video_agent.md`, `project_lock.md` §4.17–4.22, `output_formats.md` §11)
- **Hook ngay clip đầu:** nguy cơ hữu hình hoặc biến cố trực tiếp lên ngay cảnh mở màn; tránh mở bằng thoại giải thích.
- **Không lặp hành trình/phong cảnh:** mỗi chặng di chuyển trong outline ghi rõ hiểm họa mới + lựa chọn đường đi + hệ quả vật lý; cấm cảnh montage chỉ để kéo thời lượng.
- **Dàn dựng:** cột Cast ghi tối đa 2 nhân vật đọc rõ mỗi shot; người còn lại “background only” hoặc “off-screen”.
- **Bảng tài sản:** env/veh mới có thể thiết kế lưới 3×3 (9 góc, `cell 1–9`) — ghi loại lưới để điền cột `Grid` của registry.
- **Clip cố định 10s/15s:** giữ ID cảnh nguồn; kế hoạch dựng clip đặt ở `edit_plan.json`, không đánh số lại outline.

## v7.1 — REMAKE FILM (xem `project_lock.md` §4.23–4.27, `output_formats.md` §12)
- **Cụ thể hóa trước khi viết:** mọi tính từ cảm tính trong yêu cầu (“kịch tính”, “nhanh”, “chuyên nghiệp”) đổi thành dấu hiệu quan sát được (bảng ở `project_lock.md` §4.23).
- **Chuỗi hành động:** pha nguy hiểm theo nguy cơ → nhận biết (tín hiệu nhìn/nghe được) → phản ứng → hậu quả → tình thế đổi; hành động đúng năng lực nhân vật đã thiết lập.
- **Nhân vật:** ghi dấu hiệu nhận diện (dáng, tóc, mảng màu, dấu vết, phụ kiện/bộ phận cơ khí và **bên cơ thể**), bảng màu tập (nhóm màu gần nhau + một màu nhấn).
- **Biến hình / thay đồ:** khai báo trạng thái A → B → C trong bảng tài sản, kèm dấu hiệu giữ lại.
- **Tỷ lệ:** tập có nhân vật/sinh vật mới hoặc chênh tỷ lệ lớn → thêm tài sản `group_scale_epXX`.
- **Thời lượng:** không kéo dài để đủ số phút; cảnh thêm vào phải mang diễn biến mới.

---

## v7.3 — KIẾN TRÚC KỊCH BẢN, MẠNG LƯỚI NHÂN VẬT & THẾ GIỚI (xem `project_lock.md` §4.29–4.30)

Khi soạn phần mở đầu & cấu trúc của `idea_XX.md` cho tập mới (từ EP_06+, hoặc làm mới tập sau), bổ sung 4 khối kiểm định kịch tính sau trước khi lập bảng 180–200 cảnh:

1. **Hồ sơ Nội tâm & 8 Luật Mục tiêu Bên ngoài (`Character Core`):**
   - Chỉ định rõ **Main Character** (giữ điểm nhìn POV của tập) và **Protagonist** (người thay đổi thật — rất quan trọng trong `SOLO_LUCY` / `SOLO_DESMOND` hoặc `DUO_MODE`).
   - Khóa đủ 4 neo cho nhân vật chính của tập: **Khuyết điểm Tâm lý** (làm khổ mình) + **Khuyết điểm Đạo đức** (gây hại/tổn thương người khác) + **Lời tự lừa dối (*Self-Deception*)** ở Hồi I + **Cú Tự mặc khải (*Self-Revelation*)** + lựa chọn đạo đức có cái giá ở Hồi IV.
   - Rà **8 điều kiện Mục tiêu Bên ngoài**: nhìn thấy được qua hành động, vạch đích rõ, cực khó, đuổi tới tận Hồi IV, khát khao mãnh liệt, chủ động hành động, **nằm trong năng lực tự thân (CẤM *Deus Ex Machina* giải cứu phút chót)**, và sẵn sàng trả giá toàn bộ.
2. **Mạng lưới Đối lập 4 Góc & Luật Đôi bạn (*Buddy System*):**
   - Trong `DUO_MODE`: xác định rõ **1 Mâu thuẫn Căn bản** giữa Desmond và Lucy đẻ ra ma sát thứ cấp liên tục + **1 Mối nguy Chung bên ngoài** ép cả hai không thể tách rời.
   - Bổ sung bảng **Đối lập 4 Góc (*Four-Corner Opposition*)**: *Người hùng* + *Đối thủ đích thực* (muốn **CÙNG mục tiêu**, ngang cơ, đạo đức mạnh nhưng lệch, chung không gian) + *Đồng minh giả / Đối thủ giả / Đối thủ phụ* + *Nhân vật đối chiếu*. Kèm **Bảng Thang giá trị Chủ đề** (không giảng đạo bằng thoại) và **Thói tật (*Quirk*)** + **Nguyên mẫu Jungian**.
3. **Thế giới Độc lập – Đa dạng – Vận động & Iceberg:**
   - Khóa **Đấu trường Xung đột Duy nhất** cho tập (*Đi lớn thu nhỏ / Nhiều điểm nối 1 đường / Vòng lặp / Cá ra khỏi nước*).
   - Kiểm tra **6 Quy luật Dị thường của Tập** có **Tính Độc lập** (không chờ nhân vật tới mới bật tiện lợi), **Tính Đa dạng thật** (sinh vật/phe khác tập tính và vai trò sinh thái chứ không chỉ "đổi skin"), và **Tính Vận động** (biến đổi qua 4 Hồi). Giữ **Cứng** quy tắc vật lý/sinh tồn sát đường chính, giữ **Mềm** bí ẩn rìa ngoài (*Iceberg*), và ghi rõ lý do **"Why now?"**.
4. **Cảnh báo Parser Bảng `idea_XX.md` & Nhánh tách biệt:**
   - Mọi bảng mới trong `idea_XX.md` (Mạng lưới, Đối lập 4 góc, Chủ đề, Mục tiêu) **TUYỆT ĐỐI KHÔNG đặt số nguyên 3 chữ số (như `| 001 |`) ở cột 1** — phải dùng mã chữ như `| CW-01 |`, `| 4C-01 |`, `| WB-01 |` giống quy tắc `G1-01..G1-15` để `audit_gate.py` không nhầm thành dòng cảnh `IdeaRow`.
   - **Không áp luật Phim ngắn Hoạt hình** (nhân vật tĩnh, xung đột lặp vô tận, vật lý hoạt hình) vào `idea_XX.md` của ADA live-action.

---

## v7.4 — CHỐNG THAM VỌNG RỖNG, BẢO VỆ CREDIT AI & TỰ PHẢN BIỆN ĐẦU–CUỐI TẬP (`project_lock.md` §4.32–4.33, bài học EP_03)

1. **Chống Bệnh "Đầu Voi Đuôi Chuột" (`Anti-Fatigue Parity`):**
   - Trước khi chốt `idea_XX.md`, **BẮT BUỘC** tự đo mật độ biến cố ở **4 Quý (25% đầu Q1 / Q2 / Q3 / 25% cuối Q4)**. Nếu nửa sau (đặc biệt Hồi III–IV / cao trào & kết) có trung bình số biến cố hành động hoặc chiều sâu tình tiết thấp hơn Quý 1 quá **25–30%** → **KHÔNG ĐƯỢC GIAO BÀI!** Phải rút gọn quy mô tham vọng, gộp các cảnh loãng, hoặc dồn lại nguồn lực để cao trào cuối tập dày và căng hơn mở đầu.
2. **Dự Toán Credit AI & Phân Bổ `10s` vs `15s` Ngay Từ Outline:**
   - **Cấm đóng khung cứng 100% cảnh đều `15s`.** Mỗi cảnh phải chứng minh **Bài kiểm tra Xứng đáng 15s**: chỉ cấp `15s` khi có **≥ 3 biến cố vật lý/tâm lý độc lập** (hoặc 2 biến cố lớn + thoại cần khoảng thở). Cảnh có 1–2 biến cố dùng **`10s`**.
   - **Cấm cấp 1 dòng cảnh riêng cho khoảnh khắc vi mô 2–5 giây** (đi dọc hành lang, tắt đèn nép cửa, nhìn qua khe, ngón tay rời cò, tuyết rơi lên vai, đường ống chạy dài, tàu tiếp tục bay vào không gian) — bắt buộc gộp ngay vào dòng cảnh liền kề thành Shot 1 hoặc Shot 3!
3. **Sẵn Sàng Tiếp Nhận Phủ Quyết Từ Script/KB & Storyboard:**
   - Ở Mục 10 Checklist Gate 1, bổ sung bắt buộc **`G1-16` — Kiểm toán Hiệu suất Credit & Mật độ 4 Quý** (ghi rõ: tỷ lệ cảnh dự kiến `10s / 15s`, độ dày Q4 so với Q1, và **3 cảnh mỏng nhất toàn tập** để Script/KB AI kiểm chéo và có quyền phủ quyết gộp lại).
   - Mọi cảnh bị Script/KB AI hoặc Storyboard AI trả hồ sơ (`KB-Critiques-Idea` / `Storyboard-Critiques-KB`) vì quá mỏng đều phải sửa ngay tại `idea_XX.md` trước khi xuống tiếp (không đẩy lỗi xuống prompt).
