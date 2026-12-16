# BỘ QUY CHUẨN TOÀN DIỆN SẢN XUẤT PHIM AI (10s/15s · STORYBOARD-TO-VIDEO · ID-PIPE FORMAT)

> **Bản lưu nguồn (v7.0):** chép nguyên văn từ `ai_film_storyboard_10s_playbook.md` do người dùng cung cấp ngày 16/11/2026. Luật đã được tích hợp vào `project_lock.md` §4.17–4.22, `storyboard_video_agent.md`, `output_formats.md` §11, `ada_canon.json` và `scripts/audit_gate.py`. File này chỉ để đối chiếu; khi có khác biệt, các file canon thắng.

> **Tài liệu tổng hợp trung lập (không gắn tên dự án, nhân vật hay tập phim cụ thể)**, đúc kết toàn bộ bài học thực chiến về dàn dựng đạo diễn, kiểm soát không gian, tối ưu quota tạo ảnh, cấu trúc prompt `ID |` và quy trình **Storyboard-to-Video** để áp dụng trực tiếp cho mọi dự án phim AI dài tập.

---

## PHẦN I. DÀN DỰNG ĐẠO DIỄN & CHỐNG BỐ CỤC DÀN HÀNG (`ANTI-LINEUP`)

### 1. Từ chối vĩnh viễn bố cục dàn hàng & chân dung nhóm
- **Các lỗi bị loại bỏ tuyệt đối:**
  - Nhân vật đứng/ngồi thành **hàng ngang cùng độ sâu** (`equal-depth horizontal row`).
  - Chân dung nhóm **đồng loạt nhìn thẳng vào ống kính** (`frontal ensemble portrait`).
  - Dáng đứng phô diễn, trưng bày trang phục (`showcase stance`).
  - Sao chép dáng đứng studio hoặc bố cục chia ô của ảnh tham chiếu (`reference-sheet pose/layout`).
- **Không dựa vào từ khóa phủ định suông:** Chỉ ghi `"no lineup"` trong `negative_prompt` không ngăn được AI dàn hàng. Mọi shot bắt buộc phải xây dựng bằng **6 yếu tố dương tính**:
  1. **Điểm nhìn (`Viewpoint`):** vị trí và cao độ đặt máy cụ thể (thấp sát nền, qua vai, chéo cạnh vật cản, góc nhìn từ trong khe cửa...).
  2. **Tác vụ (`Task`):** từng nhân vật đang thực sự làm một thao tác vật lý cụ thể.
  3. **Mục tiêu (`Target`):** thứ mà ánh mắt, tay hoặc chuyển động đang hướng tới bên trong thế giới của cảnh.
  4. **Tách lớp chiều sâu & chiều cao (`Unequal Depth / Height`):** tiền cảnh – trung cảnh – hậu cảnh có khoảng cách và cao độ khác biệt rõ rệt.
  5. **Vật che chắn có chủ đích (`Useful Occlusion`):** dùng cạnh tường, khung cửa, vai, cột, bàn ghế để tạo chiều sâu và che điểm va chạm dễ lỗi vật lý.
  6. **Đường chuyển động & hệ quả (`Motion Path & State Change`):** nhân vật di chuyển theo trục chéo và tạo ra thay đổi trạng thái vật lý đọc được.

### 2. Tách biệt Reference Sheet khỏi Bố cục Shot
- Ảnh tham chiếu nhân vật **chỉ** cung cấp: danh tính khuôn mặt, giải phẫu, tỷ lệ chiều cao, trang phục và chất liệu. Tuyệt đối không kế thừa tư thế đứng mẫu hay phông nền studio của sheet.
- Ảnh tham chiếu môi trường có kiến trúc đối xứng **không** ép buộc phải đặt máy chính diện vào tâm đối xứng; ưu tiên trục máy **chéo (oblique/diagonal)** qua 2–3 lớp không gian.
- Ảnh chụp màn hình các lần render hỏng chỉ dùng làm *rejection reference* (mẫu nhận diện lỗi cần tránh), không bao giờ dùng làm mẫu bố cục.

### 3. Giới hạn Danh tính Đọc được (`Max 2 Readable Identities / Shot`)
- Mỗi shot chỉ cho phép **tối đa 2 nhân vật/thực thể chính đọc được rõ ràng** (`readable_characters`).
- Nếu clip có > 2 nhân vật, các nhân vật còn lại trong từng shot phải tách vào `background_only` (chỉ hiện diện mờ ở hậu cảnh, bị che khuất phần lớn cơ thể bởi vật cản, hoặc qua mặt phản chiếu).
- Tiếng nói ngoài khung hình, thoại qua bộ đàm/thần giao cách cảm hoặc thực thể ở phòng khác phải đưa vào `offscreen_entities` — **tuyệt đối không** biến thành cơ thể đứng thừa trong khung hình.

---

## PHẦN II. THIẾT KẾ KỊCH BẢN HÀNH ĐỘNG & NHỊP DỰNG `10s / 15s`

### 1. Tách biệt Bản dựng cố định (`10s/15s`) khỏi Kịch bản nguồn
- Khi chuyển đổi kịch bản nhiều cảnh ngắn sang các clip dài cố định (`10s` hoặc `15s`), phải **giữ nguyên ID kịch bản gốc** và quản lý ánh xạ qua một file **`edit_plan.json`** riêng (ghi rõ clip mới phủ các cảnh nguồn nào, thuộc hồi nào, tổng thời lượng và độ lệch thời lượng so với nguồn). Không sửa ngầm hay xóa dữ liệu nguồn.

### 2. Mở đầu bằng biến cố & Thiết kế hành động leo thang
- **Hook ngay giây đầu:** Đưa nguy cơ hữu hình hoặc biến cố trực tiếp lên ngay clip mở màn, tránh mở đầu bằng đối thoại giải thích dàn trải.
- **Khóa địa lý không gian trước khi hành động (nguyên tắc dàn cảnh chiến đấu):** Trước khi nhân vật đổi tuyến hoặc giao tranh, phải xác lập rõ hướng nhìn, lối đạn/tầm với, vật cản, vị trí cao/thấp và đường thoát.
- **Không lặp lại cảnh hành trình/phong cảnh:** Mọi chặng di chuyển đều phải bổ sung **một hiểm họa mới + một lựa chọn đường đi + một hệ quả vật lý**, cấm kéo dài thời lượng bằng montage cảnh đẹp lặp lại.

### 3. Bắt buộc `timed_beats` phủ kín `0–10s` (hoặc `0–15s`)
- Ghi `"duration": "10 seconds"` là chưa đủ. Mỗi clip bắt buộc có mảng **`timed_beats`** chia nhịp liên tục (ví dụ **5 nhịp × 2s** cho clip 10s) phủ kín từ `0` đến `10` **không hở, không chồng lấn**.
- Mỗi beat phải có: **động từ hữu hình + mục tiêu/chướng ngại + đường di chuyển + thay đổi trạng thái**.
- **Cấm tuyệt đối:** viết một hành động chính 5–6s rồi độn 4–5s còn lại bằng dáng đứng chờ, lặp lại cùng một động tác hoặc giữ biểu cảm trống rỗng.
- `timed_beats` là đồng hồ kiểm soát diễn tiến hành động thực tế theo thời gian thực, **không** bắt buộc cắt cảnh liên tục: vẫn giữ **1–3 shots/clip** (mỗi shot tối thiểu `2.0s`), chuyển bằng `"Straight cut."` giữa các shot và `"end of clip"` ở shot cuối.

---

## PHẦN III. QUY TRÌNH THAM CHIẾU `IMAGES-ONLY`, LƯỚI `3×3` & CHI PHÍ 0Đ

1. **Quy trình Chỉ dùng Ảnh (`Images-Only`):**
   - Không tạo sự phụ thuộc bắt buộc vào dựng mô hình 3D hay video khảo sát không gian có timestamp.
   - Sử dụng ảnh tĩnh photorealistic làm nguồn chân lý không gian; bổ sung ảnh góc phụ/chi tiết khi shot cần thêm thông tin. Không suy diễn ảnh tĩnh chứng minh được các góc khuất chưa từng xuất hiện trong ảnh.
2. **Khai thác Lưới `3×3` bằng chỉ số ô (`Cell 1–9, row-major`):**
   - Khi bối cảnh hoặc phương tiện được lưu dưới dạng lưới `3×3` (9 góc máy), giữ nguyên file lưới chuẩn và **chỉ định chính xác số ô (`cell 1–9`, đánh số theo hàng ngang từ trái sang phải, trên xuống dưới)** cho từng shot.
   - Luôn kèm câu khóa: `"Single full frame from this cell, no 3x3 grid."` để tránh AI vẽ ra nguyên bảng 9 ô hoặc chia màn hình. Không biến toàn bộ các ô thành dàn diễn viên xuất hiện cùng lúc.
3. **Khóa Chi phí Phát sinh (`Zero Paid Services`):**
   - Không dùng dịch vụ tạo video/ảnh trả phí ngoài luồng chính hoặc tiêu tốn credit ngoài kế hoạch; tận dụng kho ảnh tham chiếu sẵn có và công cụ xử lý tệp miễn phí tại máy.

---

## PHẦN IV. BÀI HỌC THỰC NGHIỆM KHI SINH ẢNH STORYBOARD

1. **Cân bằng Occlusion vs. Độ đọc hành động:**
   - Che chắn quá nhiều (ví dụ vai nhân vật tiền cảnh quá to) sẽ làm người xem không đọc được đòn đánh hay thao tác tay. Chỉ dùng mép vật cản/mảnh vỡ để che **đúng điểm va chạm nhỏ** gây lỗi vật lý AI, giữ cho quỹ đạo cánh tay/vũ khí đọc rõ ràng.
2. **Tránh lỗi giải phẫu ở rìa khung hình:**
   - Khi chỉ lấy một phần cơ thể của thực thể lớn (bàn chân, cánh tay) ở rìa khung hình, rất dễ tạo cảm giác "bộ phận bị cắt rời lơ lửng". Phải nối phần cẳng chân/cánh tay lên phía sau cột hoặc vật che khuất để giữ đúng giải phẫu và tỷ lệ.
3. **Kiểm tra độ trôi giữa các frame & Giới hạn ảnh tĩnh:**
   - Luôn đối chiếu vị trí vật cản cố định, hướng vung vũ khí và khoảng cách phòng giữa frame trước và frame sau cut.
   - Một chuỗi ảnh storyboard đẹp vẫn chưa kiểm chứng được tốc độ nội suy, độ võng bề mặt hay va chạm vật lý khi chuyển thành video `10s/15s` — luôn giữ `render review pending` cho tới khi kiểm tra video xuất ra.

---

## PHẦN V. KIẾN TRÚC `STORYBOARD-TO-VIDEO` (TỐI ĐA 7 ẢNH · CHỐNG QUOTA · CHỐNG MORPHING)

### 1. Ngân sách Frame & Quy tắc Số lượng Ảnh/Clip
- **Giới hạn cứng của trình tạo Video:** Tối đa **7 ảnh tham chiếu/lượt** (`a` đến `g`).
- **Quy tắc số lượng frame storyboard cho 1 clip:**
  - **Cấm dùng storyboard 2 ảnh** (AI Video rất dễ morph/biến hình nhòe từ ảnh 1 sang ảnh 2).
  - **Hạn chế tối đa storyboard 1 ảnh** (chỉ dùng cho ngoại lệ một cú máy đơn liên tục).
  - **Chuẩn mặc định là 3+ ảnh (`a, b, c...` tối đa `g`)**.
- **Tối ưu quota ngày của model tạo ảnh chất lượng cao:**
  - Mục tiêu trung bình toàn tập: **2.5 – 3.0 ảnh/clip**; chỉ dành **5–7 ảnh** cho tối đa **≤ 10% tổng số clip** (các cảnh hành động cắt dồn dập qua nhiều góc).
  - Chỉ sinh thêm frame mới khi xảy ra **1 trong 3 điểm bẻ gãy**:
    1. Đổi trục máy / đổi cỡ cảnh (Cut boundary).
    2. Biến đổi vật lý không thể đảo ngược (vỡ kính, sập cửa, vết thương mới, đổi nguồn sáng).
    3. Khóa điểm kết thúc (`End-frame`) cho một cú máy dài phức tạp.
  - Nếu hai nhịp liên tiếp nằm trên **cùng một góc máy và trục nhìn**, để Video Prompt tự diễn hoạt chuyển động, không sinh thêm ảnh.

### 2. Xóa `@using_xx`, dùng thẳng `@xx` & Chuỗi kế thừa
- **Quy tắc gọi trực tiếp `@xx`:** Bỏ hoàn toàn tiền tố `@using_`. Khi muốn kế thừa ánh sáng/trang phục/không gian từ cảnh hoặc frame trước, gọi thẳng **`@006`**, **`@046`**, **`@001a`**.
- **Giới hạn độ sâu chuỗi kế thừa:**
  - Frame `001a` luôn neo trực tiếp từ `@char_*`, `@env_*` (kèm `cell 1–9`), `@veh_*`, `@props_*` gốc.
  - Các frame tiếp theo dùng `Continuity: @001a ...` (hoặc `@001b`). **Không nối chuỗi quá 2 bước** từ anchor gốc để tránh trôi nét mặt và sai màu; khi cắt góc đảo 180°, gọi lại `@env_*` / `@char_*` gốc kèm `@001a` chỉ để giữ trạng thái.

### 3. Quy tắc Slot Tham chiếu ở Pha Video Prompt (Tổng `@ref ≤ 7`)
- **Clip có 3+ ảnh storyboard (`001a, 001b, 001c`...):**
  - Trường `"references"` **CHỈ gọi các tag storyboard** (`" @001a @001b @001c"`), **không** gọi thêm `@char_*`, `@env_*`, `@veh_*`, hay `@props_*`.
  - *Ngoại lệ duy nhất:* có nhân vật/đạo cụ mới bước vào ở nửa sau clip mà chưa từng xuất hiện trong bất kỳ ảnh storyboard nào của clip đó (vẫn phải đảm bảo tổng `@ref ≤ 7`).
- **Clip ngoại lệ chỉ có 1 ảnh storyboard:**
  - Trường `"references"` gọi `@00Xa` **kèm** các tag gốc `@char_*`, `@env_*`, `@veh_*`, `@props_*` (tổng **≤ 7 ảnh**) để khóa danh tính và không gian.
- **Vệ sinh `@tag` (`@Code_Name Hygiene`):**
  - Mỗi `@tag` chỉ xuất hiện **duy nhất 1 lần** trong `"references"`, luôn có **1 khoảng trắng trước `@`**; toàn bộ các trường mô tả khác chỉ dùng tên thường hoặc tên file ảnh (không gắn `@`).

### 4. Phân công Chuyên môn & Kỹ thuật Khóa Bám Pixel từ Ảnh Đã Render
- **Ranh giới mô tả:**
  - **Image Prompt** gánh phần tĩnh: bố cục 3 lớp, `Screen-Left/Right`, occlusion, tư thế khoảnh khắc, ánh sáng/Kelvin.
  - **Video Prompt** cắt bỏ mô tả kiến trúc/ngoại hình rườm rà đã hiện rõ trên ảnh; giữ **3 phần neo bắt buộc** (`Screen-Left/Right` đầu nhịp, điểm tiếp xúc vật lý đang chuyển động, 1 câu khóa ánh sáng ngắn), và tập trung vào chuyển động máy, `rack focus`, `lip_sync`, âm thanh, `timed_beats`.
- **3 kỹ thuật khóa bám pixel khi viết Video Prompt từ ảnh storyboard đã render (`071a.jpg`, `071b.jpg`, `071c.jpg`):**
  1. Gắn **`"keyframe_anchor": "071a"`** trực tiếp vào **từng phần tử trong `timed_beats`** (ngoài `"storyboard_keyframe"` ở `shots`).
  2. Đối chiếu trực tiếp trạng thái thực tế của ảnh đã render trong `opening_frame`, `end_frame`, và `action` (ví dụ: `"Matching 071a.jpg..."`).
  3. Ghi rõ trong `reference_use` danh sách file ảnh đã render (`071a.jpg, 071b.jpg, 071c.jpg`) dùng để khóa nhận diện, trang phục, vật liệu và đúng bố cục thực tế vừa kiểm tra trên từng frame.

---

## PHẦN VI. CHUẨN CẤU TRÚC PROMPT `ID |` CHO MỌI CHẾ ĐỘ

> **Nguyên tắc chung:** Tách ID trần (không `@`, không `[Scene ...]`, không `"scene_id"` thừa) ra dòng riêng dạng **`ID |`**, ngay bên dưới là thân prompt (văn xuôi hoặc JSON), cách khối kế tiếp đúng 1 dòng trống.

### 1. Reference Image (`ref_prompts`)
```text
char_name_variant |
Using the attached base reference image @char_name, keeping 100% identical face, anatomy, proportions and wardrobe, updated ONLY with ... [STYLE_BLOCK]

env_XX_zone_name |
CONTENT (layout, materials, lighting direction & Kelvin). No characters, no people, no hands. [STYLE_BLOCK]
```

### 2. Mode 4A — Image Prompt (< 2.400 ký tự)
```text
007 |
(KB re-read: kb_XX.md lines AAAA–BBBB | kb location: env_XX_zone sub_N) **Identity Anchor:** use references for @char_a, @char_b; keep exact faces, bodies, proportions, wardrobe and hand states. **Subject:** [RIG-01: ...] Character A [Screen-Left] (Compact Anchor); Character B [Screen-Right] (...). t=0.0s: ... **Environment:** @env_XX_zone — panel sub_N: ... @006 continuity-only from scene 006 (keep set, lighting, Kelvin and hand states; shot/pose from this prompt). **Props:** @props_grid — prop #3 (...). **Lighting:** ... **Camera:** RIG-01, WS, eye-level, 35mm prime lens. **Style Quality:** ... **Consistency Lock:** ... **Negative Prompt:** ...
```

### 3. Storyboard-to-Video — Pha I: Image Prompt (`001a |`, `001b |`... < 2.400 ký tự)
```text
001b |
Identity Anchor: use references for @char_a, @char_b. Subject: Character A (...Compact Anchor...); Character B (...). [OBLIQUE DEPTH STAGING] ... **Environment:** @env_XX_zone cell 4 (row 2, column 1, single full-frame view): ... **Props:** @props_grid prop #3 (...). **Continuity:** @001a keeps set, lighting, Kelvin and physical wear states unchanged across this tighter angle. **Camera:** 65mm oblique close-up, focus on ... **Lighting:** ... Photorealistic live-action film still, natural skin and material textures, 16:9 single full-frame edge-to-edge cinema image.
```

### 4. Storyboard-to-Video — Pha II: Video Prompt JSON (`001 |`)
```text
001 |
{
  "duration": "10 seconds",
  "references": " @001a @001b @001c",
  "offscreen_entities": [],
  "reference_use": "Storyboard-to-video mode using rendered keyframe images (001a.jpg, 001b.jpg, 001c.jpg) for identity, anatomy, wardrobe, and material continuity only; honor the exact framing and physical state seen in these frames without grid layouts.",
  "camera": {"framing": "...", "movement": "...", "lens": "...", "true_background": "..."},
  "subjects_and_staging": {"cast_positions": "...", "opening_frame": "At 0s, matching 001a.jpg, ..."},
  "shots": [
    {
      "start": 0,
      "end": 2,
      "framing": "...",
      "action": "Continuous real-time progression: 00–02s: Matching 001a.jpg, ... No pause between these beats.",
      "transition_out": "Straight cut.",
      "readable_characters": ["char_a"],
      "background_only": [],
      "storyboard_keyframe": "001a",
      "set_zone_note": "env_XX_zone cell 4 (row 2, column 1)"
    }
  ],
  "lighting_lock": "...",
  "dialogue": {"speech": "No spoken words", "lip_sync": "..."},
  "audio": {"on_set_sound": "..."},
  "end_frame": "At 10s, matching 001c.jpg, ...",
  "negative_prompt": "lineup, frontal ensemble portrait, reference-sheet pose, ...",
  "render_lock": "...",
  "timed_beats": [
    {"start": 0, "end": 2, "action": "...", "keyframe_anchor": "001a"},
    {"start": 2, "end": 4, "action": "...", "keyframe_anchor": "001b"},
    {"start": 4, "end": 6, "action": "...", "keyframe_anchor": "001b"},
    {"start": 6, "end": 8, "action": "...", "keyframe_anchor": "001c"},
    {"start": 8, "end": 10, "action": "...", "keyframe_anchor": "001c"}
  ],
  "ten_second_action_lock": "...",
  "action_coverage_lock": "..."
}
```

### 5. Direct `10s` (không Storyboard Keyframes) & Mode 4A/4B chuẩn
- **Direct 10s (`001 |`):** dùng cùng cấu trúc JSON trên, nhưng `"references"` gọi thẳng `" @char_a @env_XX_zone"`, trong `shots` dùng `"environment_reference"` thay cho `"storyboard_keyframe"`.
- **Mode 4A / 4B chuẩn (`047 |`):** dùng cấu trúc JSON `"references"`, `"camera"` / `"camera_motion"`, `"action"`, `"character_performance"`, `"dialogue"`, `"audio"`, `"end_frame"`, `"lighting_lock"`, `"style_continuity"`, `"negative_prompt"` (không dùng `dolly`/`tripod`/`crane`, chuyển cut chỉ dùng `"Straight cut."`).

---

## PHẦN VII. QUY TRÌNH VẬN HÀNH & KIỂM ĐỊNH (`2-PHASE FULL-EPISODE`)

1. **Chạy 2 Pha Toàn Tập (Không nghẽn theo batch nhỏ):**
   - **Pha I:** Sinh trọn bộ Storyboard Image Prompts (`001a |`, `001b |`...) cho cả tập trong một lượt → chạy kiểm tra tự động → xuất thẳng vào thư mục dự án.
   - **Pha II:** Sau khi render và kiểm tra ảnh storyboard thực tế (`001a.jpg`...), mới sinh trọn bộ Video Prompts cho cả tập (gắn `keyframe_anchor` theo đúng ảnh thật) → chạy kiểm tra tự động → xuất thẳng vào thư mục dự án.
2. **Checklist Kiểm Định Tự Động (`Audit Gate`) & Duyệt Render:**
   - Tự động đặt tên file tải về theo header `ID |` (`001a |` → `001a.png`, `007 |` → `007.png`).
   - Audit tự động kiểm tra: không có `@using_`, độ dài `< 2.400` ký tự (image), tổng `@ref ≤ 7`, cấm storyboard 2 ảnh, đúng quy tắc giữ/bỏ tag gốc (`1` vs `3+` ảnh), `readable_characters ≤ 2`, `timed_beats` phủ đủ `0–10s`, `"transition_out": "Straight cut."`, không danh từ thiết bị quay, không trùng lặp `DUPLICATE BEAT` / `BOILERPLATE`, và khóa `lip_sync` theo timestamp.
   - **Nguyên tắc vàng:** Đạt `0 errors` ở Audit chỉ xác nhận cấu trúc văn bản; trạng thái sản xuất luôn giữ **`render review pending`** cho tới khi con người kiểm tra trực tiếp từng khung hình/video đầu ra. Mọi bản viết lại phải lưu trữ bản cũ và không tự động kế thừa duyệt cũ.
