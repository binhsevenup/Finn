---
name: ada-storyboard-video-agent
description: Mode 4C Storyboard-to-Video agent for Apex Drive: Anomaly Chronicles v7.5 (building on 7.2-7.4). Default video mode from EP_06. Turns kb_XX.md plus continuity_ledger and edit_plan.json into 10s/15s clips. Phase I writes ONE multi-panel landscape storyboard sheet per clip (`001sb |`, 3-6 panels in a single image, time captions outside the frames, fresh generation from references, previous clip's true last frame NNNend.png for panel 01) with quantitative v7.3 Mise-en-Scène, v7.4 Credit-Guard/Veto, and v7.5 framing-tier keyword hygiene + optional Mode 4C-Depth (3x3 depth-only storyboard for ultra-complex blocking). Phase II writes `001 |` video JSON that references @001sb plus root tags (max 7), enforces one primary movement per shot, 3-Force Voice Triggers with vocal/physical micro-acting, audio-driven transitions, camera crowd masking, and Mid-Clip Frame Rescue (`make_review_sheet.py --rescue-at`). Render review uses 0.5 s contact sheets; every clip stays "render review pending" until a human approves it.
---
# STORYBOARD-TO-VIDEO AGENT (`MODE 4C`) — APEX DRIVE: ANOMALY CHRONICLES (V7.6)

Version 7.6 (bổ sung khóa chống lỗi render thực chiến từ hậu kiểm 74 video `EP_07`, 1 phòng = 1 ref sạch, lưới `2×2` ngang cho cả 10s/15s, quy trình hậu kiểm `Hình + Âm` 4 tầng, chuẩn xuất song song `Seedance 2.0 + Veo Omni Flash 2.1` & cổng `DIALOGUE TAIL MARGIN` / `REAL-EARTH MAP RISK` / `GLOWING EYE RISK` `§4.37` trên nền v7.5). Nguồn bài học: Storyboard Playbook (v7.0, [storyboard_playbook_source.md](storyboard_playbook_source.md)), Remake Film (v7.1), kinh nghiệm storyboard EP_05 (v7.2), dàn dựng điện ảnh (v7.3), hậu kiểm EP_03 (v7.4), Krea 2 / Miro / SD2 (v7.5) và hậu kiểm 74 video EP_07 (v7.6). Luật gốc: `project_lock.md` §4.17–4.37. Định dạng: `output_formats.md` §11–§13. Mẫu đạt gate 0 lỗi: `references/templates_v7/`.

> Mode 4C là chế độ video mặc định từ EP_06. **v7.2 bỏ hẳn ảnh khung độc lập** (`001a |`, `001b |`…, gate `INDEPENDENT FRAMES`): mỗi clip có **một tấm storyboard nhiều khung** tạo trong một lần gọi.

---

## 1. Vì sao dùng tấm storyboard thay ảnh độc lập (bài học EP_05)

- Ba lần gọi riêng cho 001a, 001b, 001c khiến mỗi ảnh tự đoán lại mặt, tỷ lệ, vị trí đồ vật, ánh sáng; phải dựng chuỗi `@001a` mà vẫn trôi.
- Một tấm 3–6 khung tạo **trong một lần gọi** giữ danh tính, địa lý, hướng trục và ánh sáng chung; tốn 1 lượt thay vì 3–7; người duyệt đọc được cả nhịp clip trên một trang.
- EP_05 đã render các cảnh 001, 002, 012a, 013, 015 theo cách này (`EP_05/storyboards/`, `EP_05/video/`).

---

## 2. Quy trình

| Bước | Đầu ra | Kiểm |
| --- | --- | --- |
| 0. Kế hoạch clip | `edit_plan.json` (mỗi clip 10s hoặc 15s, không mặc định, giữ ID nguồn) | `--mode edit_plan` |
| 1. Sổ liên tục | `continuity_ledger_XX.md` | `--mode ledger` |
| 2. **Pha I — tấm storyboard** | `storyboard_sheet_XX.md` (`001sb \|`, `002sb \|`…) | `--mode image` |
| 3. Render tấm | `001sb.png` (bản sửa `001sb_v2.png`, giữ bản cũ) | Người duyệt xem từng tấm (Checkpoint 3) |
| 4. **Pha II — prompt video** | `storyboard_video_XX.md` (`001 \|` + JSON) | `--mode direct_video` |
| 5. Render video | `001.mp4` | — |
| 6. Duyệt video | `scripts/make_review_sheet.py 001.mp4` → bảng khung mỗi 0,5s; ghi `qc_notes_XX.md` | Người duyệt |
| 7. Nối clip sau | `scripts/make_review_sheet.py 001.mp4 --last-frame --no-sheet` → `001end.png` | — |

Chạy cả tập theo các đợt append, gate sau mỗi đợt (batch 10 chỉ cho Web/NotebookLM). Bước 4 chỉ bắt đầu khi tấm storyboard của clip đó đã được duyệt. Clip nối thẳng clip trước thì phải có `NNNend.png` của clip trước **trước khi** viết tấm storyboard.

---

## 3. Pha I — Tấm storyboard (`001sb |`)

### 3.1. Nội dung bắt buộc của prompt (gate)

| Yêu cầu | Ví dụ câu | Gate |
| --- | --- | --- |
| Một tấm, đúng N khung (3–6) | `ONE photorealistic cinematic storyboard sheet with EXACTLY FIVE sequential panels for EP 06 CLIP 002, 10 seconds` | `SHEET PANELS` |
| Bố cục | `two large landscape panels in the top row, three in the bottom row, narrow cream gutters, small header "EP 06 · CLIP 002 · 10s"` | — |
| Chú thích thời gian **ngoài khung**, nối liền 0 → duration | `"01 · 00–02s", "02 · 02–04s", …` | `SHEET CAPTIONS`, `CLIP LENGTH` |
| Tạo mới, không sửa storyboard cũ | `Create a BRAND NEW image from scratch … Do not use, reproduce, edit or trace any earlier storyboard` | `SHEET FRESH` |
| Vai trò từng ảnh đầu vào | `image1 = 001end.png (true final frame of clip 001), image2 = Mara identity, image3 = Teo identity, image4 = env_06_ridge cell 7` | `SHEET REFS ROLE` |
| Khung ≠ shot | `These are five key moments within three shots, not a five-shot editing instruction` (≤ 3 shot) | `SHEET SHOTS` |
| Không chữ trong ảnh | `Exactly five pictures, no sixth cell, no text inside the picture area` | `SHEET TEXT` |

Chọn số khung theo nội dung: 3 = một hàng · 4 = 2 + 2 · 5 = 2 lớn + 3 (EP_05) · 6 = 3 + 3. Thường clip 10s 3–4 khung, clip 15s 4–6 khung.

### 3.2. Luật dàn dựng trong từng khung
- **Mỗi khung một hành động đọc được khác nhau**; khung cuối không đứng nghỉ, không “nhìn nhau thở”, nhịp còn đang chạy khi clip kết thúc.
- **Chống dàn hàng:** điểm nhìn cụ thể, tác vụ vật lý, mục tiêu của ánh mắt/tay, tách lớp sâu–cao, vật che có chủ đích, đường chuyển động chéo (§4.17). Ref sheet chỉ cấp danh tính, không cấp tư thế.
- **Dàn dựng `Mise-en-Scène` định lượng (v7.3, `project_lock.md` §4.31):** Khóa **4 công cụ điểm nhấn** (*Kích thước, Focus, Ánh sáng, Màu sắc*), **khoảng cách *Proxemics*** (`<45cm / 45–120cm / 1.2–3.5m / 3.5–8m`), **vị trí khung** (*Sát trên = quyền lực, Sát dưới = yếu thế, Lệch rìa = bị đẩy ra ngoài, Tâm = trọng tâm*), **5 hướng mặt** (*Trực diện..Sau lưng*), `Open/Closed` & `Loose/Tight Framing` và Đạo cụ Chủ đề theo đúng thẻ `kb` — tuyệt đối không phá Khóa Ánh sáng Kelvin (§4.3) hay biến thành dàn hàng đối xứng nhân tạo.
- **≤ 2 nhân vật đọc rõ mỗi khung**; người khác ở hậu cảnh hoặc ngoài khung.
- **Giữ cùng một địa lý cho mọi khung:** cùng vị trí đồ vật cố định (ví dụ chiếc xe đẩy đứng yên suốt clip), cùng phía trục hành động, cùng hướng sáng/Kelvin.
- **Biến hình A → B → C** vẽ thành các khung riêng; không để công cụ tự đoán.
- Mô tả bằng hướng hành động có nguyên nhân: nguy cơ → **tín hiệu nhận biết** → phản ứng → hậu quả (§4.23).
- Lưới tham chiếu 3×3: nói rõ ảnh nào là `cell N`; không biến 9 ô thành dàn diễn viên.
- Không ghi tên tag `@` trong thân prompt tấm storyboard khi công cụ ảnh không đọc tag; dùng “image1 = …”. Nếu công cụ có tag, mỗi tag một lần.

### 3.3. Nối với clip trước
- Clip nối thẳng: **image1 = `NNNend.png`**, khung cuối thật đã giải mã của video trước (`make_review_sheet.py --last-frame`). Không dùng mốc ước lượng (“giây 14”) hay một ảnh rộng cũ của cảnh trước.
- Khung 01 mô tả đúng bố cục của ảnh đó rồi mới phát triển hành động.

### 3.4. Sửa tấm storyboard
- Luôn tạo mới từ ảnh tham chiếu với prompt đã sửa; lưu `001sb_v2.png`, `001sb_v2.prompt.txt`; giữ bản cũ. Bản mới không thừa hưởng trạng thái duyệt của bản cũ.

---

## 4. Pha II — Video JSON (`001 |`)

| Trường | Luật | Gate |
| --- | --- | --- |
| `references` | `" @001sb @char_x @env_xx …"` — đúng **một** tấm của chính clip + tag gốc cần thiết (+ `@NNNend` của clip trước khi nối), tổng ≤ 7 | `SHEET REF`, `@REF LIMIT`, `RACCORD` |
| `storyboard_panels` | Số khung của tấm (3–6) | `MISSING V7 FIELD`, `PANEL ANCHOR` |
| `reference_use` | Gọi tên file `001sb.png`; nói rõ tấm chỉ dẫn bố cục và nhịp, **không vẽ viền khung, chú thích, lưới** | `REFERENCE USE`, `SHEET REF` |
| `shots[]` | 1–3 shot, ≥ 2s, `"Straight cut."` / `"end of clip"`, `readable_characters` ≤ 2, **`storyboard_panel`**: số khung hoặc danh sách (`[3, 4]`), tùy chọn `viewer_purpose` | `SHOT FORMAT`, `PANEL ANCHOR`, `TRANSITION OUT`, `READABLE LIMIT` |
| `timed_beats[]` | Phủ kín 0 → duration; mỗi beat có `storyboard_panel` (số nguyên, không lùi về khung trước); khớp chú thích thời gian của tấm | `TIMED BEATS`, `PANEL ANCHOR` |
| `opening_frame` | `"At 0s, matching panel 01 of the sheet …"` (hoặc `matching 001end.png and panel 01`) | `PIXEL LOCK` |
| `end_frame` | `"At 10s, matching panel 05 of the sheet …"` | `PIXEL LOCK` |
| `negative_prompt` | Thêm `panel borders, captions, storyboard grid, split screen` | — |

Phân vai: tấm storyboard gánh bố cục, vị trí, tư thế khoảnh khắc; prompt video bỏ mô tả đã hiện trên tấm, giữ 3 neo (`Screen-Left/Right` đầu nhịp, điểm tiếp xúc vật lý đang chuyển động, một câu khóa ánh sáng) và tập trung vào chuyển động máy, `lip_sync`, âm thanh, `timed_beats`. Clip Direct 10s/15s không có tấm storyboard thì shot dùng `environment_reference` (mẫu `templates_v7/direct10_06.md`).

---

## 5. Duyệt và sửa

### 5.1. Trước khi tạo video (duyệt tấm storyboard)
- [ ] Đúng số khung, chú thích thời gian khớp `edit_plan.json`, không chữ trong ảnh, không khung thừa.
- [ ] Nhân vật đúng bản chuẩn và tỷ lệ (`group_scale_epXX`); trang phục, đạo cụ, **tay cầm**, **bên cơ thể** khớp `continuity_ledger_XX.md`.
- [ ] Địa lý, vật cố định, phía trục, hướng sáng giống nhau ở mọi khung; khung 01 khớp `NNNend.png` khi nối.
- [ ] Mỗi khung một hành động khác nhau; khung cuối còn chuyển động.
- [ ] Điểm nhấn 3 giây đầu (*Kích thước–Focus–Sáng–Màu*), khoảng cách *Proxemics*, vị trí trên/dưới/rìa và hướng mặt phản ánh đúng quan hệ quyền lực/tâm lý của cảnh (§4.31).
- [ ] Giải phẫu ở rìa khung hợp lý; số lượng đúng, phần bị che hợp lý; không chi tiết ngoài yêu cầu.

### 5.2. Sau khi render video
- Chạy `python scripts/make_review_sheet.py <clip.mp4>` → `<clip>_review_1.jpg…` (khung mỗi 0,5s, có nhãn `t=`). Soát: trôi tỷ lệ (bài học EP_05: Goz 84 cm co thành 20 cm), danh tính, đổi tay/đổi bên, nhảy địa lý, nhân bản nhân vật, đứng chờ cuối clip.
- Ghi lỗi vào `qc_notes_XX.md` (clip, mốc `t=`, file bảng khung, vùng, lỗi, kết quả mong muốn); sửa từ tài liệu gốc (kb/ledger → tấm storyboard mới `_v2` → prompt video); ghi `lessons_XX.md`.
- Chỉ người dùng đổi `render review pending`; ID đã duyệt ghi vào `pipeline_state.json → render_review.reviewed_ids`.

### 5.3. Khi duyệt cả phim
- [ ] Mở đầu tạo tò mò; hiểu được nguyên nhân và diễn biến; nhân vật hành xử đúng năng lực.
- [ ] Góc máy truyền được thông tin/cảm xúc (`viewer_purpose`); nhịp phù hợp, không kéo cho đủ phút.
- [ ] Các clip nối liền nhau qua `NNNend.png`; chuyển động, ánh sáng, màu đạt.

---

## 6. Luật cũ vẫn áp dụng
Policy-Safe lexicon (kể cả trong prompt tấm storyboard — EP_05 015 còn “no weapons / no explosions”: đưa vào phần Negative Prompt riêng hoặc viết lại an toàn), cấm danh từ thiết bị quay, chỉ cắt thẳng, thoại 2–4 từ + `lip_sync` có `t=`, KB Location Fidelity, staging xe 3 tầng, trạng thái theo tập, `@Code_Name Hygiene`, thứ tự nguồn sự thật, không chi phí phát sinh.

---

## 7. Mẫu chuẩn (`references/templates_v7/`, gate 0 lỗi)

| File | Nội dung |
| --- | --- |
| `storyboard_sheet_06.md` | 2 tấm: clip 001 (4 khung, 2 + 2), clip 002 (5 khung, 2 + 3, image1 = `001end.png`) |
| `storyboard_video_06.md` | 2 prompt video: `@001sb` / `@002sb @001end` + tag gốc, `storyboard_panels`, `storyboard_panel` ở shot và beat, `viewer_purpose` |
| `direct10_06.md` | Direct 10s không storyboard |
| `edit_plan.json`, `continuity_ledger_06.md`, `ref_prompts_06.md`, `tag_registry_06.md`, `kb_06.md` | Hồ sơ đi kèm |

---

## 8. v7.4 — BÀI KIỂM TRA XỨNG ĐÁNG 15s, PHẢN BIỆN NGƯỢC & CẤM LÁCH GATE (`project_lock.md` §4.32–4.33, bài học EP_03)

> [!CAUTION] **Mode 4C là lớp phòng tuyến trực tiếp bảo vệ Credit AI!** Mỗi tấm storyboard + mỗi clip video 15s là chi phí thật. Tuyệt đối không vẽ sheet hay viết JSON cho một cảnh quá mỏng chỉ vì "khâu trước đã lỡ chia như vậy".

### 8.1. Pha I (Edit Plan & Storyboard Sheet) — Phản biện ngược KB (`Storyboard-Critiques-KB`)
1. **Bài kiểm tra Xứng đáng 15 giây (`15-Second Worthiness Test`) trước khi chốt `edit_plan.json`:**
   - **Cấp `15s`:** CHỈ khi clip chứa **≥ 3 biến cố vật lý/tâm lý độc lập có biến đổi trạng thái nhìn thấy được** (hoặc 2 biến cố lớn + thoại then chốt cần khoảng thở), vẽ được **4–6 panel khác hẳn nhau** về tư thế, tương tác và hậu quả.
   - **Cấp `10s` (mặc định tiết kiệm credit):** Khi clip chỉ có **1–2 biến cố chính** (1–2 shot, 3–4 panel). Cấm đóng cứng 100% tập đều `15s` (`DURATION MONOCULTURE`).
   - **PHỦ QUYẾT / GỘP CẢNH:** Nếu 1 cảnh KB chỉ có 1 động tác 2–5 giây (đi bộ, tắt đèn, nhìn qua khe, ngón tay rời cò, tuyết phủ, cảnh tĩnh đường ống) hoặc ≥ 2 cảnh mỏng liền kề cùng `@env_xx` không thoại (`CREDIT WASTE MERGE`) → **TRẢ HỒ SƠ về KB/Producer** đề xuất gộp `source_scenes: ["A","B","C"]` vào 1 clip `10s` hoặc `15s`.
2. **Cấm Tuyệt Đối Placeholder Meta-Text trong Mô Tả Panel (`META LEAK` — ERROR):**
   - Nếu khi thiết kế Panel 03/04 bạn không có hành động vật lý cụ thể mà định viết câu hướng dẫn chung chung kiểu `"SAME shot 2: show the next physically distinct phase of that action; hands and props have progressed, no frozen duplicate pose; do not introduce an additional event"` → **DỪNG NGAY LẬP TỨC!** Đó là bằng chứng cảnh đó bị loãng. Phải trả hồ sơ để gộp hoặc hạ xuống `10s` (3–4 panel), **không bao giờ** nhét câu meta vào panel!

### 8.2. Pha II (Video Prompt JSON) — Phản biện ngược Storyboard (`Video-Critiques-Storyboard`)
1. **Phải soi ngược tấm Storyboard & Prompt Pha I trước khi viết JSON:**
   - Kiểm tra xem 3–6 panel có thực sự chứa chuỗi hành động nối tiếp phủ kín **5–8 `timed_beats` (1.5–3.0s)** mà không lặp lại nhau hay không.
   - Nếu phát hiện tấm storyboard có panel tĩnh/lặp hoặc rò câu meta → **XUẤT PHIẾU PHỦ QUYẾT (`VIDEO VETO`)** gửi lại Pha I / Edit Plan yêu cầu gộp clip hoặc hạ `10s` và vẽ lại sheet; **TUYỆT ĐỐI KHÔNG CỐ VIẾT JSON CHO ĐẠT GATE RỒI ĐEM RENDER ĐỐT CREDIT!**
2. **Cấm 3 Chiêu Gian Lận Lách Gate (HARD ERROR trong `audit_gate.py`):**
   - **`FAKE SPLIT BEAT` (ERROR):** Cấm copy-paste cùng 1 mô tả panel làm 2 `timed_beats` liên tiếp rồi dán tiền tố giả `"Opening movement of panel 0X:"` / `"Follow-through transition completing panel 0X:"` (hoặc 2 beat liên tiếp trùng >72% từ vựng thực nghĩa).
   - **`META LEAK` (ERROR):** Cấm để câu chỉ thị meta (`show the next physically distinct phase`, `End during ongoing physical motion`, `no posed rest`, `Final panel remains in motion`, `with the principal hand action...`) hoặc mảnh câu cấm (`NO knees, horizon, bridge...`) xuất hiện trong `shots[].action` hay `timed_beats[].action`.
   - **Cấm Script Băm/Nén Cơ Học Mù Nội Dung:** Không cắt dấu phẩy câu tả ảnh thành `timed_beats` (`THIN BEAT`) và không chạy script nhân tỷ lệ `2/3` để ép 15s → 10s mà không thiết kế lại hành động từng shot/beat.
3. **Phiếu Phản Biện Ngược Bắt Buộc đầu mỗi đợt giao hàng:**
   - Trước khi gửi batch Pha I hoặc Pha II, ghi 1 khối ngắn: **(a) Cảnh đã phủ quyết / đề xuất gộp hoặc hạ 10s**, **(b) Tỷ lệ `10s` vs `15s`**, **(c) 3 cảnh mỏng nhất trong batch đã được kiểm định có đủ hành động thật hay không**.

---

## 9. v7.5 — VỆ SINH TỪ KHÓA CỠ CẢNH, `MODE 4C-DEPTH`, `3-FORCE VOICE TRIGGER`, CHUYỂN ĐỘNG ĐƠN TRỤC & `MID-CLIP FRAME RESCUE` (`project_lock.md` §4.34–4.35)

1. **Chống Xung Đột Từ Khóa Cỡ Cảnh & Rò Template (Pha I & Pha II):**
   - Trong cùng 1 panel/shot đã đặt **`wide shot` / `establishing wide` / `extreme wide` / `long shot`**, **không nhồi** từ khóa đặc tả vi mô mặt (`focus on eye`, `visible skin pores`, `fine vellus peach fuzz`, `individual eyelashes`, `iris catchlights` — cảnh báo `FRAMING CONFLICT`). Chỉ dùng mô tả vi mô cho Close-Up / Portrait.
   - Bắt buộc khung ngang (`16:9` / `21:9`, không đặt `1:1` — cảnh báo `SQUARE SHEET RISK`), sạch 100% biến `[PLACEHOLDER]` chưa điền (lỗi cứng `TEMPLATE LEAK`) và sạch thẻ cũ `--ar` / `8k photorealistic` / `masterpiece` (cảnh báo `LEGACY TOKEN`).
2. **Luật "1 Chuyển Động Chính / Shot", Công Tắc Âm Thanh & Che Lỗi Đám Đông (Pha II):**
   - Viết hành động ở thì hiện tại và giữ **1 trục chuyển động chính mạch lạc trong mỗi shot** (tránh nhồi 2–3 động tác tranh chấp trong cùng cú máy).
   - Ưu tiên **chuyển cảnh dẫn bởi âm thanh vật lý** (cắt/nổi tiếng động đột ngột khi đóng cửa, ngắt thiết bị, hoặc dừng 1 nhịp im lặng trước cú hé lộ).
   - Khi có đông quân/đám đông (`unit_trooper_*`) trong góc rộng, kết hợp giới hạn `≤ 2 readable identities` với **chuyển động máy mượt liên tục** (drone/tracking/pan) để không lộ lỗi mặt nền.
3. **Chỉ Đạo Thoại Bằng `3-Force Voice Trigger` (`FLAT VOICE EMOTION`):**
   - Không ghi 1 tính từ cảm xúc phẳng đơn lẻ (`"angry"`, `"sad"`, `"scared"`) trong chỉ đạo thoại/biểu cảm. Pha trộn **2–3 lực cảm xúc ngắn** (VD: `exhausted, guarded, controlled` · `authoritative, grief, restrained`) kèm **1 vi biểu cảm giọng** (*vocal crack, breathy hesitation, clipped interruption*) và **1 vi diễn xuất hình thể** (*gaze shift, jaw tension, slight head tilt*).
4. **Tùy Chọn `Mode 4C-Depth` (`Depth-Only Storyboard` 3×3 cho Ca Bố Cục Cực Khó):**
   - Khi một phân đoạn hành động nhiều lớp che chắn liên tục bị xung đột mặt–màu–bố cục trên Storyboard màu, có thể chuyển sang tách 3 luồng độc lập: **Hero Styleframe/Env Ref (màu & ánh sáng) + Depth-Only Storyboard 3×3 (thuần bản đồ độ sâu `White = gần, Black = xa`, không màu/bóng/chữ) + Character Sheet (nhận diện)**. *(Xem mẫu chuẩn tại `e:\Phim\ai_film_production_v7_5_kit\templates\depth_only_storyboard_3x3.txt`.)*
5. **Nhánh Cứu Clip Thứ 3 — `Mid-Clip Frame Rescue` (`Capture → Still Enhance → Continue`):**
   - Sau khi chạy `make_review_sheet.py <clip.mp4>` soi bảng `0,5s`: nếu clip **đẹp ở nửa đầu (`0–4,5s`) nhưng biến dạng/trôi từ giây 5 trở đi**, trích ngay frame sạch cuối cùng trước điểm lỗi:
     ```bash
     python scripts/make_review_sheet.py <EP_XX/video/012.mp4> --rescue-at 4.5 --no-sheet --out <EP_XX/refs_rescue> --id 012
     ```
     → xuất `012r_t045.png` → **tăng nét ở dạng ảnh tĩnh** → dùng làm First Frame chạy nối tiếp nửa clip còn lại (tiết kiệm 40–50% credit thay vì bỏ cả clip).
6. **Nhận Thức `Engine Adapters` & Kiểm Nghĩa Song Ngữ:** Khi xuất prompt sang các họ mô hình khác nhau (`Seedance 2.0` vs `Veo Omni Flash 2.1` vs `Veo 3.1` vs `MiniMax H3`), giữ chung Nguồn sự thật (`kb` + `edit_plan` + `storyboard_sheet`) nhưng thích ứng định dạng đầu ra cho đúng thế mạnh từng engine (bản **Veo Omni Flash 2.1** giữ `<= 6` ảnh ref dạng `Image 1..6 / <IMAGE_REF_0..5>`, sạch 100% thẻ `@code_name` trong thân prompt, ghi rõ `Without cutting` vs `Hard cut`, tách riêng mục `Native Synchronized Audio & Dialogue` và thêm `Flow Duration / Extend Hint`); luôn kèm 1 dòng tóm tắt nhịp hành động tiếng Việt để người duyệt kiểm nghĩa nhanh trong 5 giây.

---

## 10. v7.6 — KHÓA CHỐNG LỖI RENDER TỪ 74 VIDEO `EP_07` & HẬU KIỂM HÌNH+ÂM 4 TẦNG (`project_lock.md` §4.37)

1. **1 Phòng = 1 Ref Đơn Sạch + Lưới `2×2` Ngang Cho Cả 10s Lẫn 15s (Pha I):** Không đưa bảng ghép nhiều phòng có chữ UI vào storyboard/video; cắt riêng từng phòng sạch không chữ. Dùng thống nhất lưới **`2×2` ngang 16:9 (4 khung)** cho cả clip 10s và 15s (bỏ bố cục `1×3` ngang).
2. **Bảo Vệ Thoại & Âm Thanh Bản Địa (Pha II):**
   - **Lề đuôi thoại (`DIALOGUE TAIL MARGIN`):** Không đặt mốc thoại sát `< 1.2s` cuối clip (kết thúc thoại có khẩu hình tối thiểu `1.5s` trước `duration` để không bị cắt cụt giữa từ như `EP_07/016`).
   - **Chống rò prompt vào tiếng nói:** Tách biệt sạch sẽ `dialogue.speech` (chỉ nguyên văn câu thoại) khỏi mô tả hiệu ứng/ánh sáng (ngăn nhân vật đọc nguyên câu tả prompt ra miệng như `EP_07/060`).
3. **Chặn 5 Bẫy Render Hỏng 100% Ngay Trong Prompt (Pha I & Pha II):**
   - **Chữ HUD / Bản đồ (`REAL-EARTH MAP RISK`):** Giữ văn bản trên màn hình/HUD ở dạng biểu đồ/sóng trừu tượng và ghép chữ quan trọng ở hậu kỳ; mọi bản đồ chiến lược bắt buộc khóa *"abstract fictional geometric sector grid — strictly NO real-world Earth continents"*.
   - **Mắt đỏ dưới đèn màn hình (`GLOWING EYE RISK`):** Ở cận mặt có đèn/màn hình đỏ–cam, cấm viết mắt phát sáng đỏ và khóa `"natural matte human irises, no glowing red eyes"` trong `negative_prompt`.
   - **Phòng trống không nhân viên nền:** Khóa hai chiều — dương tính (*"deserted room, overturned empty chairs, dark screens, strictly ONLY N people"*) + phủ định (*"seated staff, background operators, desk workers"*).
   - **Nhân vật nằm/mờ tiền cảnh & Trạng thái TẮT trước khi bật:** Neo rõ vùng chiếm khung + mảng màu giáp của nhân vật tiền cảnh (tránh bị AI xóa mất như `062`); cảnh bật nguồn/khởi động phải khóa rõ trạng thái tắt tối đen ở `t=0s` đến trước mốc kích hoạt (`065`).
   - **Trục đi ra/vào & Bẫy bất đối xứng có chữ:** Luôn ghi rõ hướng lưng/mặt theo ống kính + mốc xuất phát → đích đến (`003`, `027`); khóa mốc chiều cao theo người cho mech `> 2.2m` + cấm xe sedan hiện đại (`025`); khóa kép bên giải phẫu + bên màn hình cho tài sản có chữ trên thân (không flip ngang được ở hậu kỳ như `049`).
4. **Quy Trình Hậu Kiểm Video Render 4 Tầng (`Hình + Âm` Bắt Buộc):**
   - Quét kỹ thuật (`duration`, `res`, `fps`, `audio`) → xuất bảng lưới khung (`review_sheets/grid/`) → **xem & nghe trực tiếp `.mp4`** với mọi clip nghi vấn/trùng take/có thoại → phân loại đúng 4 tầng vào `VIDEO_QC_REPORT_XX.md` & `qc_notes_XX.md`:
     - **`MISNAMED`** (kiểm nhầm ID cảnh trước khi đổi tên)
     - **`UNUSABLE_100%`** (chỉ render lại / xóa bản trùng nhóm thật sự không cứu được bằng hậu kỳ)
     - **`PARTIAL_RESCUE`** (cắt NLE / crop / `Mid-Clip Rescue` / **thu ADR tiếng Anh** cho các clip rớt thoại radio hoặc V.O. ngoài khung — tiết kiệm >75% credit)
     - **`USABLE_CLEAN`** (sẵn sàng dựng phim)
   - Trước khi dựng: dọn bản trùng hỏng sang `EP_XX/video/_rejected/`, chuẩn hóa tên `NNN.mp4` và khóa đồng nhất 1 độ phân giải cho cả tập.


---

## 11. v7.8 — CỔNG BÙ CẢNH CẦU NỐI TRƯỚC STORYBOARD & XUẤT KÉP SONG HÀNH (`STORYBOARD 3–6 CUT` + `NON-STORYBOARD DIRECT-FROM-REFS SEEDANCE 2.0`) (`E:\Phim\AGENTS.md`, bài học `EP_11–EP_12`)

1. **Đồng Bộ Ngược Visual Truth & Cắt `refs_single/` Ngay Tại Bước 3.0:**
   - Xuất bảng tổng duyệt `refs_contact_sheet_*.jpg` để kiểm tra đủ 100% ảnh Ref; nếu ảnh Ref đẹp nhưng đảo bên tay cầm đạo cụ / vết sẹo / cánh máy bay / giày dép so với bản nháp, **ưu tiên cập nhật kịch bản, `tag_registry_XX.md`, `decisions_XX.md` và Google Sheet khớp 100% với ảnh Ref thực tế**; sau đó cắt sạch viền bộ `refs_single/` và khóa `00_visual_truth_XX.md`.
2. **Cổng Duyệt Raccord & Bù Cảnh Cầu Nối Trước Storyboard (`Pre-Storyboard Continuity & Bridge Gate`):**
   - Bắt buộc rà toàn bộ cú cắt `001 → NNN` để chặn sớm nhảy cóc địa lý, đứt mạch nhân vật ↔ hộp lõi/kén cứu hộ, thiếu quỹ đạo văng tách rời trên không, hoặc sót mô tả trang phục/visor lệch Ref; chèn ngay cảnh cầu nối `10s` (`DEC-XX`), chạy `audit_gate.py` `0 lỗi` và đồng bộ Google Sheet `EP_XX` (`insert-rows` + `batch`).
3. **Xuất Kép Bắt Buộc Ở Bước 4 (`Dual-Track Delivery`):**
   - **Track A (`storyboard_sheet_XX.md` + `START_PROMPT_CHATGPT_EPXX_STORYBOARDS_1BY1.txt`):** Hệ thống prompt Storyboard `3–6 cut` trong 1 ảnh ngang `16:9` (chuẩn hóa `2×2` = 4 khung `16:9`, chú thích trắng đặt hoàn toàn trong viền đen dưới khung, `< 2,400` ký tự, chạy tuần tự `1-by-1`). Kiểm bằng `--mode image`.
   - **Track B (`video_prompts_seedance_no_storyboard_XX.md` + `video_prompts/seedance_no_storyboard/001.txt..NNN.txt`):** Hệ thống **Non-Storyboard Video Prompt (`Direct-from-Refs Reference2Video`)** cho Seedance 2.0:
     - **Ý nghĩa cốt lõi:** Gọi trực tiếp `<= 6` thẻ `@tag_name` của các ảnh Ref thiết kế gốc (`@env_`, `@veh_`, `@char_`, `@unit_`, `@creature_`, `@props_`), **0% `@NNNsb`, 0% nhắc `"panel 01..04"` hay từ vựng lưới/gutter trong phần dương tính**, không phụ thuộc tiến độ vẽ Storyboard, mọi frame đều là 1 khung điện ảnh `16:9` toàn màn hình duy nhất.
     - Đủ 7 khối (`[Subject & Reference Locks]` có khóa `Off-screen audio channel only` cho thoại `RADIO/V.O.`, `[Opening Frame]`, `[Action]`, `[Beat Timeline]`, `[Camera]`, `[Style & Audio]` có `Voice direction (3-Force)` + lề cuối thoại `>= 1.5s` + `Lip-sync`, `[Constraints]` kết thúc bằng `Negative Prompt:`). Kiểm tự động bằng:
       ```bash
       python scripts/audit_gate.py --mode non_storyboard --file <EP_XX/video_prompts_seedance_no_storyboard_XX.md> --registry <EP_XX/tag_registry_XX.md>
       ```
