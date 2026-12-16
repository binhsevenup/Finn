# PROJECT LOCK, CANON & PRODUCTION PLAYBOOK — `FIN'S WONDER WORLD` (`FWW` — v7.8-FWW)

- **Tên dự án khóa cứng:** **`FIN'S WONDER WORLD`** (Mã dự án: **`FWW`**)
- **Kênh thương mại tham chiếu:** `https://www.youtube.com/@FinsWonderWorld8888`
- **Định dạng & Ngách:** **Series Hoạt hình 3D Gia đình Hài Tình Huống + Học Tiếng Anh Chậm Cho Người Mới Bắt Đầu (`A1–A2 Slow English`)** — vận hành theo mô hình **Hybrid** (*`HYBRID_54` hoặc biến thể `REAL_CONTINUOUS_54` 100% `[REAL]` theo EP_32–40 + Giáo viên tiếng Anh người thật giảng bài trên slide ở hậu kỳ*) hoặc **Full AI** (*tích hợp thêm 5 thẻ từ vựng 3D + CTA*).
- **Kiềng 3 Chân Quản Trị:** `references/project_lock.md` (Văn bản gốc) + `fww_canon.json` (Canon máy đọc) + `scripts/audit_gate.py` & `scripts/fww_autopilot.py` (Cổng kiểm định tất định).

---

## 0. THỨ TỰ NGUỒN SỰ THẬT & ƯU TIÊN TÀI LIỆU (`SOURCE OF TRUTH`)
- **Cấp Quy chuẩn Series (khi tài liệu tĩnh lệch nhau):** `scripts/audit_gate.py` + `fww_canon.json` **>** `references/project_lock.md` **>** `AGENTS.md` **>** `SKILL.md` **>** `references/*_agent.md` & `output_formats.md` **>** `templates_v7/` **>** tài liệu lý thuyết (`cinema-critic-studio/`, `ai_film_production_v7_8_kit/`).
- **Cấp Hồ sơ Tập (`EP_XX` — sửa từ tầng cao xuống tầng thấp):**
  1. Quyết định mới nhất của người dùng ghi trong `EP_XX/decisions_XX.md`
  2. Canon series (`audit_gate.py` + `fww_canon.json` + `references/project_lock.md`)
  3. Bộ ảnh Ref đã duyệt (`EP_XX/refs/`, `EP_XX/00_visual_truth_XX.md`, `EP_XX/tag_registry_XX.md`)
  4. `EP_XX/idea_XX.md`
  5. `EP_XX/kb_XX.md` + `EP_XX/continuity_ledger_XX.md` + `EP_XX/thoai_XX.md`
  6. `EP_XX/edit_plan.json`
  7. Các file Prompt đầu ra (`image_XX.md`, `video_XX.md`, `video_prompts_seedance_XX.md`)

---

## 1. HỒ SƠ THẾ GIỚI, THẨM MỸ 3D & BẢNG CHIỀU CAO GIA ĐÌNH (`CANON BIBLE`)

### 1.1. Phong cách Hình ảnh & Ánh sáng Khóa cứng (`3D Stylized ~5500K Lock`)
- **Visual Aesthetic:** Hoạt hình 3D Stylized chất lượng phim chiếu rạp hiện đại (*high-end 3D stylized animated feature look, soft tactile cartoon shading, subsurface scattering on warm rosy cheeks, sculpted fluffy hair curls, crisp fabric/wood/ceramic micro-textures, vibrant saturated family palette*). **Cấm nhắc tên thương hiệu có bản quyền (`Pixar`, `Disney`, `CoComelon`, `Paw Patrol`)** trong prompt!
- **Lighting & Kelvin Lock:** Ánh sáng trắng trung tính trong trẻo **`~5500K–6000K`**, phơi sáng sáng rõ đều khắp khung hình, bóng đổ mềm tự nhiên theo đúng nguồn sáng phòng/sân vườn trong Ref; **0% ám vàng (`no yellow/sepia cast`), 0% sương mù đục (`no murky haze`), 0% bóng tối kinh dị**.
- **Aspect Ratio:** Toàn bộ ảnh tham chiếu (`refs/`), ảnh sản xuất (`image/`) và video (`video/`) bắt buộc khung ngang **`16:9`** (`5504×3072` / 4K cho ảnh tĩnh, `1920×1080` đồng nhất cho video). **Tuyệt đối cấm ảnh dọc `9:16` hoặc vuông `1:1`** (khắc phục triệt để lỗi `ruby.jpg` `941×1672` của bộ bàn giao cũ).

### 1.2. Dàn 5 Nhân Vật Gia Đình & Thang Chiều Cao Bất Biến (`Immutable Height Ladder`)
Chấm dứt hoàn toàn lỗi trôi chiều cao của Fin giữa các tập bàn giao cũ (`64 cm` / `68 cm` / `85 cm`):
1. **`@char_fin` (`Fin` — `85 cm`, bé trai toddler):** Em bé trai da sáng hồng hào, má ửng hồng tròn, tóc vàng xoăn ngắn bông xù, mắt nâu sẫm to tròn long lanh, mũi nhỏ. *Trang phục gốc (`char_fin`):* Bộ romper liền thân dây vai (`strap-shoulder`) màu xanh lá tươi (`kelly-green`) in hình mặt ếch xanh trước ngực, không đi giày trong nhà *(trong prompt tiếng Anh tuyệt đối tránh các từ cấm bộ lọc Flow như `3yo`, `chubby`, `sleeveless`, `barefoot` — để ảnh Ref khóa)*. *(Khi đổi trang phục theo tập như romper vịt vàng, yếm bò xanh, đồ ngủ sao trắng → bắt buộc tạo mã riêng theo tập như `char_fin_duck_ep26`, `char_fin_overalls_ep26` và khóa khớp 100% giữa Ref ↔ KB ↔ Prompt!)*
   - **Mốc tỷ lệ vật lý của Fin (`85 cm`):** Khi đứng dưới sàn cạnh mặt bếp/bàn ăn tiêu chuẩn (`85–90 cm`), đỉnh đầu Fin chỉ ngang mặt bàn → **bắt buộc đứng trên ghế đẩu gỗ (`25 cm`)** khi thao tác trên mặt đảo bếp hoặc bồn rửa; khi đứng cạnh xe `@veh_01_family_suv` (`mui cao 165 cm`, `tay nắm cửa 95 cm`), đỉnh tóc Fin thấp hơn tay nắm cửa `10 cm`.
2. **`@char_ruby` (`Ruby` — `115 cm`, ~7 tuổi, chị gái):** Da sáng ấm có tàn nhang nhẹ trên sống mũi, tóc nâu hạt dẻ gợn sóng ngang vai rẽ ngôi lệch có **kẹp nơ hồng pastel bên trái giải phẫu** (*viewer-right khi nhìn trực diện*), mắt nâu to; mặc áo sơ mi trắng tay phồng cổ sen dưới váy yếm nhung tăm màu hồng pastel có thêu bông cúc trắng trước ngực, tất trắng bèo nhún và giày thể thao hồng–trắng. Cao hơn Fin đúng một cái đầu lớn (`115 cm` vs `85 cm`).
3. **`@char_alex` (`Alex` — `130 cm`, ~9 tuổi, anh trai):** Tóc nâu ấm rối tự nhiên, mắt nâu sáng năng động; mặc áo khoác bò xanh dương mở cúc bên ngoài áo thun xanh lá in hình khủng long, quần kaki/jean gọn gàng, giày thể thao xanh–trắng.
4. **`@char_emma` (`Emma` — `167 cm`, Mẹ):** Tóc vàng mật ong gợn sóng ngang vai, đeo kính gọng tròn mảnh thanh lịch, nụ cười dịu dàng ấm áp; mặc áo tím lavender nhạt bên trong áo khoác len cardigan màu kem mở cúc, chân váy hoa pastel ngang gối, giày trắng nhẹ nhàng.
5. **`@char_ben` (`Ben` — `180 cm`, Bố):** Tóc nâu hạt dẻ gợn sóng ngắn, râu quai nón và ria mép tỉa gọn gàng, đeo kính gọng tròn màu đen, dáng cao lớn hiền hậu; mặc áo polo ngắn tay màu xanh rêu/olive cổ bẻ, quần kaki màu be nhạt, giày trắng.

### 1.3. Quy Luật Tâm Lý, Vật Lý Hoạt Hình & An Toàn Trẻ Em (`05_short_and_animation_branch.md`)
- **Nhân vật tĩnh đáng yêu (*Static Lovable Archetypes*):** Fin luôn tò mò, nhiệt tình muốn giúp hoặc tự sửa lỗi bằng "tư duy trẻ thơ ngộ nghĩnh" (*dùng nước rửa đường bột thành hồ keo, lấy chổi sân nhiều đất quét xe, cho xe điện uống sữa...*). Người thân (`Ben`, `Emma`, `Ruby`, `Alex`) luôn ấm áp, kiên nhẫn hướng dẫn, **không bao giờ quát tháo dữ tợn hay trừng phạt sợ hãi**.
- **An toàn tuyệt đối cho kênh gia đình/thiếu nhi (`Kids & Brand Safety`):** Mọi đạo cụ gây rắc rối phải 100% vô hại (*bột mì, đường, socola, mì sốt, bọt xà phòng tắm, bùn cỏ sân vườn, bút sáp, khăn giấy, băng dính*). **Cấm tuyệt đối** dao sắc, kéo nhọn, lửa/bếp gas đang cháy, nước sôi bốc khói bỏng, ổ điện, thuốc tẩy (`bleach`) hay hóa chất độc hại.

---

## 2. CẤU TRÚC KỊCH BẢN & SƯ PHẠM TIẾNG ANH `A1–A2 SLOW ENGLISH`

Khắc phục lối viết "6 vòng lặp đơn điệu tại 1 chỗ" của bộ bàn giao cũ, mỗi tập mới được thiết kế chặt chẽ theo **Cấu trúc Nhân–Quả Leo Thang + Sư Phạm Tích Hợp** với 2 chế độ xuất:
- **Chế độ Mặc định `HYBRID_54` (`48–56` cảnh AI, chuẩn `54` cảnh ~5.2–5.8 phút):** Dành cho quy trình ghép thêm ~2 phút Giáo viên người thật đứng bảng giảng từ vựng & luyện nói ở hậu kỳ (khớp 100% kênh `@FinsWonderWorld8888`).
- **Chế độ Tự thân `FULL_AI_60` (`58–65` cảnh AI, chuẩn `60` cảnh):** Render trọn gói cả 5 thẻ `[VOCAB_CARD]` (`055–059`, `10s/thẻ`) + cảnh chào `[CTA]` (`060`).

### Phân bổ 4 Hồi (`HYBRID_54`) / 5 Hồi (`FULL_AI_60`):
1. **Hồi I — Mở đầu & Giao việc rõ ràng (`001–004`, `[REAL]`):** Giới thiệu món đồ/nhiệm vụ gia đình hấp dẫn, người lớn/anh chị dặn dò ngắn gọn rồi tạm rời khung hình (khóa rõ vị trí cửa/lối đi để lát nữa quay lại hợp logic).
2. **Hồi II — Chuỗi Rắc Rối Tư Duy Trẻ Thơ Đợt 1 + Cụm Ngữ Pháp 1 (`005–022`):**
   - Sự cố vô ý khởi phát → Fin tự chữa bằng Công cụ #1 & #2 theo nhân–quả vật lý (`Khô/Rơi → Bụi bay/Tràn → Ướt/Dính keo`), làm rắc rối lan rộng hợp lý.
   - Xen kẽ **Cụm Ngữ Pháp #1 (`2 cảnh [TEACH]`):** Cảnh đầu Fin chỉ trực quan vào hiện trường nói câu mẫu (`4–7 từ`); cảnh hai Fin nhìn ống kính giải thích công thức ngắn gọn kèm khung chữ tiếng Anh chuẩn (`It looks like + [noun]`).
3. **Hồi III — Đỉnh Điểm Thảm Họa Hài + Cụm Ngữ Pháp 2 + Bảng Tương Tác Quiz A/B (`023–044`):**
   - Công cụ #3/#4 đẩy hiện trường lên **Cao trào Thị giác Hài hước nhất tập** (*khung hình vàng dùng làm ý tưởng Thumbnail!*), chèn **Cụm Ngữ Pháp #2 (`2 cảnh [TEACH]`)**.
   - Tiếng bước chân / giọng người thân vọng vào (`Off-screen audio cue`) → Fin dừng tay tự hỏi *"What should I do now?"*.
   - **Cụm Quiz Rút Gọn (`5 cảnh`):**
     - `[QUIZ_BOARD]` #1 (`10s`): Nền pastel sạch 16:9, câu hỏi + lựa chọn **A** (*giấu giếm / chữa ẩu buồn cười*) vs **B** (*nói thật & nhờ giúp đỡ*), chọn thử **A**.
     - `[SCEN_A]` (`2–3 cảnh`, `6s–8s/cảnh`): Giả định vui nhộn chứng minh phương án A làm mọi thứ kẹt/bẩn hơn (**Lưu ý raccord cứng: mọi đạo cụ của `SCEN_A` biến mất hoàn toàn khi cắt về thực tại!**).
     - `[QUIZ_BOARD]` #2 (`8s–10s`): Đóng dấu **X đỏ** lên A, chọn **B** bật sáng xanh lá xác nhận đáp án đúng.
4. **Hồi IV — Giải Pháp Từng Bước, Sáng Tạo Mới & Bài Học Gia Đình (`045–054`, `[REAL]`):**
   - Trở lại đúng trạng thái thực tại trước Quiz → Fin dũng cảm nhận lỗi → Người thân mỉm cười khích lệ → **Dọn dẹp hợp lý từng bước thực tế** (*nước ấm làm tan đường, xà phòng pha loãng sạch bùn...*) → Biến sự cố thành thành phẩm sáng tạo vui vẻ & chốt câu bài học nhớ lâu.
5. **Hồi V — Đóng gói Giáo viên & Kênh (`youtube_pack_XX.md` luôn xuất; cộng thêm `055–060` `[VOCAB_CARD]` + `[CTA]` nếu chạy `FULL_AI_60`):**
   - Kịch bản & nội dung 18 slide cho Giáo viên đứng bảng (2 Cấu trúc câu + 5 Từ vựng A1–A2 có IPA, nghĩa đơn giản, câu ví dụ từ phim + Bài điền từ & Shadowing 2 câu) + Bộ Title/Thumbnail/Community Poll/Description chuẩn SEO `@FinsWonderWorld8888`.

---

## 3. QUY TẮC KỸ THUẬT CỐT LÕI CHO ĐẦU RA MẶC ĐỊNH (`PRODUCTION STILL + VIDEO`)

1. **Khóa Tag 1:1 (`Tool tag == "@" + Code`):**
   - Mọi thẻ tài sản bắt buộc viết thường có tiền tố chuẩn (`@char_fin`, `@char_ruby`, `@env_01_family_kitchen`, `@veh_01_family_suv`, `@props_ep26_grid`, `@env_ui_quiz_board`).
   - **Rule A:** Trong mỗi đơn vị prompt (`001 |`), mỗi `@tag` chỉ gọi **đúng 1 lần**; các lần nhắc sau trong cùng prompt dùng **Plain name** (`Fin`, `Ruby`, `the family kitchen`, `prop #2`).
   - **Rule B:** Trước ký tự `@` bắt buộc là khoảng trắng hoặc đầu dòng.
2. **Đầu ra Mặc định Bước 4 — Pha I: Ảnh Sản Xuất Đơn Khung `16:9` (`image_XX.md` → `EP_XX/image/001.jpg`..`NNN.jpg`):**
   - Cú pháp chuẩn v7: Dòng 1 là `001 |` (mã 3 chữ số + `|`), dòng 2 là **1 đoạn văn trên 1 dòng duy nhất `< 2,400` ký tự** bắt đầu bằng `(KB re-read: kb_XX.md lines AAAA–BBBB | kb location: env_xx cell N / sub_N)`.
   - **Chống Daisy-Chain tuyệt đối (`max_chain_depth <= 2`):** Cấm nối đuôi `@001 → @002 → ... → @054`! Mỗi cảnh phải neo lại vào các thẻ gốc (`@char_`, `@env_`, `@props_epXX_grid`) và chỉ tham chiếu tối đa 1 ảnh mốc đầu cụm trạng thái (`@007 continuity-only reference for sugar-mound state`) khi cần giữ raccord vết bẩn phức tạp.
   - **Phân tách Chữ trên Hình (`Text Hygiene`):**
     - Cảnh `[REAL]` & `[SCEN_A]`: **Cấm tuyệt đối mọi loại chữ/phụ đề trên khung hình** (`Negative Prompt: text overlays, subtitles, captions, speech bubbles, watermark`).
     - Cảnh `[TEACH]`, `[QUIZ_BOARD]`, `[VOCAB_CARD]`, `[CTA]`: Ghi chính xác chuỗi chữ tiếng Anh nằm trong ngoặc kép, khóa `English text only, exact spelling, zero Vietnamese text`.
3. **Đầu ra Mặc định Bước 4 — Pha II: Video Sản Xuất (`video_XX.md` + `video_prompts_seedance_XX.md` → `EP_XX/video/001.mp4`..`NNN.mp4` / `002-003.mp4`):**
   - Mọi quyết định đi đơn cảnh (`001`, `6s/8s/10s`) hay gộp 2–3 cảnh liền kề thành 1 clip đa cú máy (`002-003` `10s`, `030-032` `15s`) phải được khai báo trước trong **`edit_plan.json`** để tên file `.mp4` (`002-003.mp4`) khớp 1:1 với header `002-003 |` trong `video_XX.md`!
   - Trong `video_XX.md` (JSON v7): trường `"references"` gọi ảnh sản xuất của chính cảnh/cụm cảnh đó (`@001` hoặc `@002 @003`) kèm các thẻ gốc (`@char_fin @env_01_family_kitchen @props_ep26_grid`), tổng số thẻ đính kèm `<= 7` (`<= 6` thẻ gốc cho `video_prompts_seedance_XX.md`; `<= 3` cho `Veo 3.1 Lite`; **cấm gắn `@group_scale`/`@props_scale`**). Lưu ý thực tế `Omni Flash 1.2` luôn trả clip ~`8.04s` `720p`: ưu tiên clip đơn `8s` `<= 2` nhân vật để giảm nhân bản, đặt điểm cắt/trim đuôi trong `edit_plan.json`.
   - **Chống cắt cụt chuỗi (`Zero Truncation Gate`):** Mọi trường JSON và văn xuôi phải trọn câu hoàn chỉnh (chặn đứng lỗi cắt ~90 ký tự kiểu `"as Ru"` / `"golden-"` của `video_25.md` bàn giao cũ).
   - **Khẩu hình & Âm thanh A1–A2:** Câu thoại tiếng Anh chậm rãi rõ chữ (tối đa **`<= 2.5 từ/giây`**, ưu tiên `4–18` từ cho thoại nhân vật, tới `26` từ cho VO giáo dục ở clip `10s+`), có `lip_sync` ghi mốc `t=X.Xs–Y.Ys` với **lề đuôi tối thiểu `1.2s` (khuyến nghị `1.5s`) trước cuối clip**, khóa miệng nhân vật không nói và nhân vật `Off-screen`!
4. **Thực Thi Cao Tốc Trên Google Flow & `Studio Director v5.15` (Bước 4.5 — `references/flow_studio_director_agent.md`):**
   - Ngay sau khi `audit_gate.py` đạt `0 errors`, chạy `python scripts/fww_autopilot.py export-flow --ep-dir EP_XX` để xuất đồng bộ gói dán batch `Studio Director v5.15` (`flow_studio_director_images_XX.txt` + `flow_studio_director_videos_XX.json`) và gói manifest JSON chống cắt chữ cho Browser Subagent (`flow_browser_manifest_XX.json`).
   - Tuân thủ tuyệt đối: Tạo ảnh `🍌 Nano Banana 2.1 · 16:9 · x1` tốn `0 credit` (không dừng vì `low credits`); Video dùng `Omni Flash 1.2` (`Draft 360p -> Approve 720p -> Upscale 1080p/4K`, `Refine` / `Extend`, cấm gọi 4 model cũ đã khai tử); không đính kèm `group_scale_*`/`props_scale_*` vào Ingredients cảnh phim; bắn đa luồng `5 cảnh/đợt` trên Flow UI và áp dụng chính sách **Non-Blocking 4K Upscaled** (gặp `"Upscaling failed!"` thì lưu `1K Original size` + ghi `pending_4k` và chạy thẳng các đợt ảnh tiếp theo không chờ).
