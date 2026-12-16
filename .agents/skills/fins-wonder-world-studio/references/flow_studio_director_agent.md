---
name: fww-flow-studio-director-agent
description: Mandatory Google Flow & Studio Director (v5.15) Execution Playbook for FIN'S WONDER WORLD (v7.8-FWW). Combines STUDIO_DIRECTOR_AGENT_GUIDE.md (Omni Flash 1.2, Nano Banana 2.1 0-credit images, Draft 360p -> 720p -> 4K, @codename & @NNN:start syntax) with hard-won EP_28 live Flow lessons (5-concurrent wave dispatch, non-blocking 4K Upscaled download policy avoiding reCAPTCHA PUBLIC_ERROR_UNUSUAL_ACTIVITY stalls, smart ref clustering, and export-flow CLI).
---
# SỔ TAY TƯ DUY CỨNG VẬN HÀNH GOOGLE FLOW & `STUDIO DIRECTOR v5.15` (`v7.8-FWW`)

> **Bắt buộc đọc trước mọi phiên đẩy sản xuất Ảnh / Video lên Google Flow (`https://flow.google.com` hoặc `https://labs.google/fx/tools/flow`).** Tài liệu này hợp nhất đặc tả chính thức **`STUDIO_DIRECTOR_AGENT_GUIDE.md` (`v5.15`)** và **bài học thực chiến 54 cảnh từ `EP_28`**.

---

## 1. Tư Duy Cứng Về Model & Cơ Chế Credit Trên Google Flow (Cấm Hiểu Sai Làm Chậm Tiến Độ!)

1. **TẠO ẢNH TRÊN GOOGLE FLOW = `0 CREDIT` (MIỄN PHÍ CREDIT 100%):**
   - Model ảnh mặc định là **`🍌 Nano Banana 2.1`** (tự động chuyển dự phòng sang `Nano Banana Pro` → `Nano Banana 2 Lite` khi chạm hạn mức lượt/ngày).
   - **Luật cứng (`EP_28` Lesson):** Banner cảnh báo `low-credits` trên tài khoản Google Flow **CHỈ áp dụng cho Video, hoàn toàn KHÔNG liên quan đến tạo Ảnh**. Agent **tuyệt đối không được tự ý dừng hay rụt rè nhỏ giọt** khi tạo 54 ảnh sản xuất vì thấy ít credit — phải chạy mạch lạc cho xong toàn bộ `001..054`!
   - **Khóa cài đặt tạo ảnh:** Luôn khóa **`Image` (`🍌 Nano Banana 2.1`) · `16:9` · `x1` (`1` bản/prompt)**. Tuyệt đối không để mặc định `x2` hay `x4` (gây tốn gấp 4 lần hạn mức ảnh/ngày và làm rối danh sách tải file).

2. **TẠO VIDEO TRÊN GOOGLE FLOW — CHỈ DÙNG MODEL ĐANG HOẠT ĐỘNG:**
   - **CẤM TUYỆT ĐỐI** gọi hoặc cấu hình các model đã dừng hoạt động: ~~`Veo 3.1 Fast`~~, ~~`Veo 3.1 Quality`~~, ~~`Omni 1.1 Flash`~~, ~~`Veo Extend`~~.
   - **Model chủ lực mặc định — `Omni Flash 1.2`:**
     - Thời lượng `3–15s` (`3–10s` ở gói miễn phí); **lưu ý kinh tế credit:** từ giây `11–15` chi phí tính **gấp đôi**, nên trong `edit_plan.json` ưu tiên giữ clip đơn `6s / 8s` và clip gộp 2 cảnh `10s`, chỉ dùng `12–15s` cho cụm 3 cảnh cao trào thực sự cần thiết.
     - Nhận tối đa **7 ảnh tham chiếu** (`@001:start` làm First Frame + các thẻ gốc `@char_`, `@env_`, `@props_epXX_grid`; hoặc `@002:start` + `@003` cho clip gộp `002-003`).
     - **Quy trình tiết kiệm gấp 3 lần credit video:** Bật **`Chế độ Nháp 360p` (`1 cr/s`)** để duyệt chuyển động & khẩu hình tiếng Anh A1–A2 trước → đạt chuẩn mới bấm **`Duyệt & Render 720p` (`3 cr/s`)** → **`Upscale (1080p / 4K)`**.
     - Khi clip đã có bố cục tốt nhưng lệch chi tiết nhỏ hoặc hơi thiếu đuôi: ưu tiên dùng **`Tinh chỉnh (Refine — V2V Edit)`** hoặc **`Mở rộng (Extend 3–10s + tối đa 3 ảnh ref)`** ngay trên thẻ thay vì đốt credit render lại từ con số 0!
   - **Model tiết kiệm phụ trợ — `Veo 3.1 Lite`:**
     - Chỉ hỗ trợ `4 / 6 / 8s`, khóa `720p` (`10 cr/clip`, Ultra `5 cr`), tối đa **3 ảnh tham chiếu** và **chỉ gắn được ingredients khi chọn đúng `8s`** (không có Draft 360p, Refine, Extend). Chỉ dùng cho cảnh đơn `8s` ít nhân vật (`<= 3` refs).

---

## 2. Hai Đường Thực Thi Chuẩn Trên Google Flow (Chọn Đường Nhanh Nhất!)

Trước khi mở trình duyệt, **LUÔN chạy lệnh xuất gói dữ liệu chuẩn Flow**:
```powershell
python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py export-flow --ep-dir EP_XX
```
Lệnh này sinh tự động 3 file sạch 100% trong `EP_XX/`:
1. `EP_XX/flow_studio_director_images_XX.txt` — Dán 1 phát toàn bộ 54 ảnh vào tool **Studio Director (`v5.15`)**.
2. `EP_XX/flow_studio_director_videos_XX.json` — Mảng JSON `[...]` chuẩn **Studio Director (`v5.15`)** cho `Omni Flash 1.2`.
3. `EP_XX/flow_browser_manifest_XX.json` — Manifest đã gom nhóm sẵn theo đợt **5 cảnh đa luồng chung bộ Ingredients** cho Browser Subagent.

---

### Đường A (Ưu tiên #1 khi dự án có mở Custom Tool `Studio Director v5.15` trong tab `Tools`):
1. **Nạp Thư viện Tài sản (Sidebar trái):**
   - Các file có tên `char_*`, `env_*`, `props_*` tự động nhận nhóm **`Cố định (fixed)`**. *(Lưu ý: mã `veh_01_family_suv` không thuộc tiền tố tự động `fixed` của Studio Director nên cần kiểm tra/gán đúng `@veh_01_family_suv`; **tuyệt đối không nạp** `group_scale_*` và `props_scale_*` vào thư viện render cảnh!)*
2. **Dán Hàng Loạt (`Soạn Kịch Bản Hàng Loạt`):**
   - Pha Ảnh: Chọn `Hình ảnh` → dán nguyên nội dung `flow_studio_director_images_XX.txt` (`001 | <prompt>` cách nhau đúng 1 dòng trống, chuỗi phụ thuộc `@NNN` sâu `<= 2` bước, 0% `@using_`).
   - Pha Video: Chọn `Video` + `Omni Flash 1.2` + `Nháp 360p` + `1 bản/prompt` → sau khi lưu 54 ảnh đã xong vào Thư viện (`001`..`054`), dán nguyên mảng JSON từ `flow_studio_director_videos_XX.json` (tự động gắn `@001:start` làm First Frame và kiểm nhịp thoại tiếng Anh `~2.5 từ/giây`).
3. **Checkpoint `Xác nhận kịch bản` → `Xác nhận và chạy`:**
   - Rà bảng `Theo Dõi Prompt & Nhịp Phim`, xử lý `0` tag thiếu, `0` lỗi đồ thị phụ thuộc → bấm chạy để **Pool đa luồng (10 ảnh song song / 5 video song song)** tự vận hành và tự Redo ảnh lỗi tạm thời (tối đa 3 lần).

---

### Đường B (Khi Browser Subagent điều khiển trực tiếp giao diện gốc `https://flow.google.com` — 6 Luật Vàng Từ `EP_28`):

1. **Cấm đốt bước tự upload file qua Playwright (`AUTH_REQUIRED` trên origin Google):**
   - Không bao giờ dùng `filechooser` cố upload ảnh lên `flow.google.com` (mất 15–20 bước vô ích rồi bị sandbox chặn).
   - **Cách làm đúng trong 1 bước:** Mở `Add ingredients` → kiểm tra `Select project` / `All projects` xem 6 tài sản gia đình cố định (`char_fin`, `char_ruby`, `char_alex`, `char_emma`, `char_ben`, `env_ui_quiz_board`) đã có sẵn chưa. Nếu thiếu riêng 2 file `[NEW]` của tập (`env_XX_*.png`, `props_epXX_grid.png`), nhắn gọn đúng tên 2 file trong `EP_XX/refs/` để người dùng bấm `Upload media` thả vào trong 5 giây!

2. **Cấm truyền 50 prompt qua chữ chat `send_message` (`Zero Prompt Truncation`):**
   - Luôn copy `EP_XX/flow_browser_manifest_XX.json` vào `<Artifact Directory Path>/browser_sandbox/references/flow_browser_manifest_XX.json` để Browser Subagent đọc bằng `read_file` — đảm bảo 0% đứt chữ ở các prompt dài ~2,300 ký tự.

3. **Nhịp Pilot 4 Cảnh Đầu (`001–004`) → Mở Hết Tốc Lực Đa Luồng 5 Ảnh/Đợt (`005–054`):**
   - Chạy nhanh **4 cảnh mở màn (`001–004`)** trước để xác nhận mặt nhân vật, trang phục, nơ bất đối xứng và bối cảnh khớp 100% (`pilot_001_004_contact.jpg`).
   - Ngay khi Pilot đạt chuẩn: **chạy đa luồng toàn bộ 50 cảnh còn lại theo các đợt `5 ảnh song song` (`Wave of 5 Concurrent Submissions`)**!

4. **Kỹ Thuật Bắn Đa Luồng 5 Ảnh Cực Nhanh & Gọn DOM:**
   - **Tái sử dụng Ingredients đang gắn:** Các cảnh liên tiếp dùng chung bộ thẻ (ví dụ `char_fin + env_XX + props_epXX_grid`) được gom sẵn trong `flow_browser_manifest_XX.json` → **giữ nguyên thẻ trong ô prompt**, chỉ thay nội dung chữ và bấm `Start generation` liên tiếp **5 cảnh back-to-back trong cùng 1 lượt script** (không chờ từng ảnh chạy xong mới gửi ảnh kế tiếp!).
   - **Thu gọn ô Prompt Box ngay sau khi bắn xong đợt 5 cảnh:** Bấm `Clear` / xóa trắng chữ còn sót trong ô prompt để khung nhập thu nhỏ lại, **không che khuất nút mở/tải trên các thẻ ảnh bên dưới**!
   - Lưu ý thứ tự lưới trên Google Flow: ảnh mới nhất nằm ở **đầu lưới (ngược chiều thời gian `014 → 010`)** — luôn đối chiếu tiêu đề thẻ / nội dung prompt trong trang chi tiết trước khi đặt tên `NNN.jpg` để 0% nhầm mã cảnh!

5. **Chiến Lược Tải `4K Upscaled` (`5504×3072`) KHÔNG CHẶN LUỒNG CHÍNH (`Non-Blocking 4K Policy`):**
   - **Chuẩn chất lượng:** Luôn mở chi tiết ảnh → bấm **`Download media` → `4K Upscaled`** để lấy bản `5504×3072` (~9–11 MB) thay vì nút tải nhanh ngoài lưới (`1K Original size` `1376×768`).
   - **Chống sập anti-bot `PUBLIC_ERROR_UNUSUAL_ACTIVITY` (reCAPTCHA Enterprise):**
     - Chỉ kích hoạt `4K Upscaled` **tuần tự từng ảnh một** (chờ file `_4K.jpg` tải xong hẳn + nghỉ nhịp tự nhiên `3–4 giây` mới bấm `4K Upscaled` cho ảnh kế tiếp; cấm bắn chồng 2 lệnh upscale cùng lúc).
     - **NẾU GẶP TOAST `"Upscaling failed!"`:**
       1. **DỪNG NGAY việc retry `4K Upscaled`** (tuyệt đối không bấm thử lại liên tiếp trên cùng ảnh hay đảo qua 3–4 ảnh khác để thử upscale — hành vi đó đốt điểm reCAPTCHA ngay lập tức!).
       2. **TẢI NGAY BẢN `1K Original size`** cho ảnh đó (ghi vào danh sách `pending_4k_upgrade`) và **TIẾP TỤC CHẠY ĐA LUỒNG CÁC ĐỢT ẢNH TIẾP THEO (`015..054`) KHÔNG CHỜ ĐỢI!**
       3. Hoàn thành sinh đủ 100% 54 cảnh trên project Flow trước là ưu tiên tối thượng; các ảnh `pending_4k_upgrade` sẽ được tải bù `4K` sau vài phút hết cooldown hoặc để người dùng bấm tải 4K trực tiếp trên tab Flow đang mở sẵn đủ 54 cảnh.


---

# PHỤ LỤC A — 6 Nguyên Tắc Cứng Flow (chuyển nguyên văn từ `AGENTS.md` Mục 4, 2026-12-12)

## A. Tư Duy Cứng Vận Hành Google Flow & `Studio Director v5.15` (`EP_28` Live Lessons + `STUDIO_DIRECTOR_AGENT_GUIDE.md`)

Mọi Agent sản xuất tập phim khi bước sang khâu xuất/render trên **Google Flow (`https://flow.google.com`)** hoặc công cụ **`Studio Director v5.15`** bắt buộc tuân thủ 6 nguyên tắc cứng sau (chi tiết đầy đủ tại `.agents/skills/fins-wonder-world-studio/references/flow_studio_director_agent.md` và `E:\Finn\STUDIO_DIRECTOR_AGENT_GUIDE.md`):

1. **Tạo Ảnh Tốn `0 Credit` — Cấm Ngập Ngừng Vì Cảnh Báo Credit Thấp:**
   - Tạo ảnh trên Google Flow dùng mặc định **`🍌 Nano Banana 2.1`** (tự fallback `Nano Banana Pro` → `Nano Banana 2 Lite`) và **tốn `0 Credits`**. Tuyệt đối không dừng luồng tạo ảnh khi thấy banner `low credits` của video!
   - Luôn khóa cứng cấu hình trên Flow UI: **`Image` (`🍌 Nano Banana 2.1`) · Khung ngang `16:9` · Số lượng `x1`** (`1 ảnh/lệnh`, cấm để `x2/x4` làm hao quota ảnh ngày gấp 4 lần).

2. **Khóa Model Video Đang Hoạt Động & Tiết Kiệm Credit Bằng `Draft 360p` / `Refine`:**
   - **CẤM GỌI 4 MODEL ĐÃ KHAI TỬ:** `Veo 3.1 Fast`, `Veo 3.1 Quality`, `Omni 1.1 Flash`, `Veo Extend`.
   - **Model Video Chủ Lực — `Omni Flash 1.2`:** Hỗ trợ `3–15s` (lưu ý giây `11–15` đắt gấp đôi credit; ưu tiên chia clip `6s / 8s / 10s`), tối đa **`7` ảnh tham chiếu**, khóa khung đầu `@001:start` (và `@001:end` khi cần). Quy trình chuẩn tiết kiệm gấp 3 lần credit: chạy **`Draft 360p` (`1 cr/s`)** kiểm chuyển động & khẩu hình → đạt mới bấm **`Approve & Render 720p` (`3 cr/s`)** → **`Upscale 1080p/4K`**. Nếu video chỉ lỗi 1 chi tiết nhỏ hoặc hơi cụt đuôi, ưu tiên dùng **`Refine` (V2V Edit)** hoặc **`Extend` (`3–10s`, `<= 3` refs)** thay vì xóa render lại từ đầu.
   - **Model Video Tiết Kiệm — `Veo 3.1 Lite`:** Chỉ `4 / 6 / 8s` (`720p`, `10 cr/clip`), tối đa `3` ảnh tham chiếu và **chỉ nhận Ingredients khi chọn đúng `8s`** (không có `Draft 360p`, `Refine`, `Extend`).

3. **Bắt Buộc Xuất Gói `export-flow` Trước Khi Render (Cấm Gửi Prompt Dài Qua Tin Nhắn Subagent):**
   - Ngay khi `audit_gate.py` đạt `0 errors` ở Bước 4, chạy lệnh:
     `python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py export-flow --ep-dir EP_XX`
   - Lệnh này tự động sinh 3 file sạch 100% không cắt cụt:
     1. `EP_XX/batches/flow_studio_director_images_XX.txt` (chuẩn `001 | <prompt>` cách nhau 1 dòng trống cho tab Batch Image của `Studio Director v5.15`, tự chạy pool **10 ảnh song song**).
     2. `EP_XX/batches/flow_studio_director_videos_XX.json` (chuẩn mảng JSON `[...]` có `@001:start`, `duration`, `dialogue` `~2.5 từ/giây`, `multi_shot_sequence` cho tab Batch Video của `Studio Director v5.15`, pool **5 video song song**).
     3. `EP_XX/batches/flow_browser_manifest_XX.json` (bản JSON sạch đã gỡ `(KB re-read: ...)` và chia sẵn từng `wave` 5 cảnh đồng bộ Ingredients để copy vào `<ArtifactDir>/browser_sandbox/references/` cho Browser Subagent đọc trực tiếp bằng `read_file` — chấm dứt 100% lỗi `MISSING_PROMPT_TEXT` do cắt tin nhắn).

4. **Quản Trị Ingredients Trên Flow — Cấm Auto-Upload FileChooser & Cấm Đính Kèm Bảng Thước Đo Vào Cảnh:**
   - Trên `flow.google.com`, Playwright `filechooser` bị chặn bởi `AUTH_REQUIRED`: **cấm thử upload tự động lặp lại gây tốn bước**. Luôn kiểm tra kho ảnh sẵn có trong `All projects` / dự án trước (tái sử dụng 6 Ref gốc gia đình Fin đã có sẵn) và chỉ nhờ người dùng kéo-thả 1 lần duy nhất 2–3 file `[NEW]` của tập (`env_XX_*.png`, `props_epXX_grid.png`).
   - Trong `Studio Director v5.15`, các tiền tố `char_`, `env_`, `props_`, `group_`, `unit_`, `creature_` tự nhận nhóm **`fixed`**; riêng `veh_` (`veh_01_family_suv`) phải kiểm tra gán nhãn `fixed` thủ công. **Tuyệt đối không đính kèm `group_scale_*` hoặc `props_scale_*` làm Ingredient trực tiếp khi sinh ảnh/video cảnh phim** (để tránh lọt vạch thước đo `cm` vào bối cảnh 3D; chỉ ghi kích thước `cm` bằng chữ trong prompt).

5. **Đa Luồng `5 Cảnh / Đợt` (`5-Concurrent Wave Dispatch`) Khi Chạy Trực Tiếp Trên `flow.google.com`:**
   - **Pilot 4 cảnh đầu (`001–004`)** để xác nhận đúng tỷ lệ chiều cao, trang phục và ánh sáng `~5500K`; ngay khi đạt, bắn cuốn chiếu từ `005 → NNN` theo **từng đợt `5 cảnh song song` (`Wave of 5`)** trong 1 lượt thao tác.
   - Gom các cảnh dùng chung bộ Ingredients (`char_fin + env_XX + props_epXX_grid`) vào cùng đợt để giữ nguyên thẻ đính kèm trên ô nhập, dán & bấm gửi liên tiếp 5 lệnh cho Flow tự render đa luồng ở hậu cảnh.
   - **Mẹo giao diện bắt buộc (`EP_28`):** Ngay sau khi bấm gửi lệnh cuối của đợt, **xóa trắng ô nhập prompt** để thanh soạn thảo thu gọn lại, không che khuất nút bấm của các thẻ ảnh bên dưới. Lưu ý lưới kết quả của Flow xếp **mới nhất lên đầu (`014 → 010`)**, bắt buộc đối chiếu nội dung/mã cảnh trước khi đặt tên file `NNN.jpg`.

6. **Tải `4K Upscaled` (`5504×3072`) Không Chặn Luồng (`Non-Blocking 4K Policy`) & Chuẩn Upscale Local GPU (`fww_upscale.py`):**
   - Thao tác tải `Download media → 4K Upscaled` trên Flow bắt buộc đi **tuần tự từng ảnh một** (chờ tải xong + nghỉ `3–4s` tự nhiên; cấm bấm chồng nhiều lệnh upscale cùng lúc).
   - Nếu Google Flow báo toast **`"Upscaling failed!"`** (`PUBLIC_ERROR_UNUSUAL_ACTIVITY` / giới hạn tốc độ reCAPTCHA) — hoặc để chạy batch 4K toàn tập không phụ thuộc web: **tải ngay bản `1K Original` (`1344×756`)** rồi chạy script cố định **`fww_upscale.py`** trên GPU local (`RTX 5060`, `Real-ESRGAN x4plus` → FFmpeg `flags=area,setsar=1` chuẩn `3840×2160` + hậu kiểm `ffprobe` + manifest CSV):
     `python .agents/skills/fins-wonder-world-studio/scripts/fww_upscale.py --input EP_XX/image --output EP_XX/image_4k_ai --preset 3D_KEYFRAME_ESRGAN`
   - **Quy tắc chọn preset bắt buộc (từ `FFmpeg_Upscale_Handbook_VI.md`):**
     - `EP_XX/image/` (cảnh sản xuất 3D): dùng `3D_KEYFRAME_ESRGAN` (đạt ~95% độ nét Flow AI 4K, `~6.4s`/ảnh, 0 credit, không reCAPTCHA) hoặc `3D_KEYFRAME_FFMPEG` (`Lanczos + unsharp 0.3`) khi cần chữa cháy CPU tức thì.
     - `EP_XX/refs/` & `refs_single/`: chỉ dùng `REFERENCE_SAFE` (`Lanczos` thuần PNG `rgb24`, **cấm AI SR / cấm `unsharp`** để không biến dạng mặt nhân vật). Luôn giữ thư mục ảnh gốc bất biến và ghi file tạm atomic trước khi đổi tên.

## Phụ lục V — Hai luồng video khi chạy Flow (`v7.9`)
- Chạy lô theo thứ tự: ảnh `NNN` → khung cuối `NNNe` (bản sửa, có `REF:` ảnh gốc) → `dt_flow_auto_videos_start_frame_XX.txt` (`MODE: video`, `REF: epXX_img_NNN, <ref gốc>`) → `dt_flow_auto_videos_start_end_XX.txt` (`MODE: frames`, `START:`/`END:`, **không** `REF:`/`@tên`).
- Luồng `start_end` chỉ gửi khi `verify-render` không báo `FRAMES NOT READY` / `FRAMES SIZE MISMATCH`. Nếu model đang chọn không có ô khung cuối, đổi sang `Veo 3.1 - Lite` (8s cố định) và ghi `decisions_XX.md`.
- Chi tiết: `references/video_production_modes.md`.
