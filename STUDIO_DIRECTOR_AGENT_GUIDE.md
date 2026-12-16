# Studio Director (v5.15) — Hướng Dẫn Sử Dụng Cho AI Agent

> **Dùng tài liệu này cho:** Bất kỳ AI Agent nào (Antigravity, Gemini Gem, ChatGPT, Claude…) cần **viết kịch bản chuẩn cú pháp** để dán vào tool **Studio Director** trên Google Flow, hoặc **vận hành trực tiếp** tool này thay cho người dùng.

---

## 1. Tổng Quan Tool
- **Tên tool:** `Studio Director` (Google Flow Tool, bản `v5.15`, cập nhật 12/2026).
- **Chức năng chính:** Sản xuất **hàng loạt Ảnh & Video** theo kịch bản trên Google Flow, quản lý tài sản tái sử dụng (`@codename`), tự động nối chuỗi phụ thuộc giữa các cảnh (`@<scene_id>`), kiểm tra nhịp thoại & Multishot, tiết kiệm credit với **Chế độ Nháp 360p**, và chỉnh sửa/mở rộng clip gốc bằng **Omni Flash 1.2**.
- **Các model được hỗ trợ (TUYỆT ĐỐI KHÔNG dùng model đã dừng như Veo 3.1 Fast, Veo 3.1 Quality, Omni 1.1 Flash, Veo Extend):**
  - **Video:**
    - `Omni Flash 1.2` *(mặc định)*: `3–15s` (3–10s gói miễn phí), `360p` (1 cr/s) / `720p` (3 cr/s), giây 11–15 tính gấp đôi; tỉ lệ `16:9` / `9:16`; tối đa **7 ảnh tham chiếu**; hỗ trợ First/Last frame, **Refine (V2V Edit)**, **Extend (3–10s + tối đa 3 ảnh ref)**, **Upscale (1080p/4K)**.
    - `Veo 3.1 Lite` *(tiết kiệm)*: chỉ `4 / 6 / 8s`, khóa `720p`, `10 cr/clip` (Ultra: 5 cr); tối đa **3 ảnh tham chiếu** và **chỉ dùng ingredients ở 8s**; **KHÔNG** có Draft 360p, Refine, Extend.
  - **Ảnh (0 credit, có giới hạn số ảnh/ngày):**
    - `Nano Banana 2.1` *(mặc định)* → tự động chuyển dự phòng sang `Nano Banana Pro` → `Nano Banana 2 Lite` nếu hết hạn mức ngày. Tỉ lệ: `16:9`, `9:16`, `1:1`, `4:3`, `3:4`.

---

## 2. Quy Tắc Tài Sản (`Thư viện Tài sản`)
Mọi tài sản được định danh bằng `@<codename>` (chữ thường ASCII `[a-z0-9_]`, `đ`/`Đ` đổi thành `d`, tự thêm `_1`, `_2` nếu trùng).

- **Nhóm `Cố định` (`fixed`):** Tự động nhận diện khi tên bắt đầu bằng `char_`, `env_`, `props_`, `group_`, `unit_`, `creature_`, `item_`, `loc_`, `box_`.
  - *Lưu ý:* Ảnh nhân vật/đạo cụ nên có **nền trơn hoặc tách nền** để giữ nhất quán cao nhất.
- **Nhóm `Cảnh` (`scene`):** Mọi tên khác (ví dụ `001`, `004`, `scene_01`, `042`).
- **Cách nhập tài sản vào tool:**
  - **Tải ảnh lên** hoặc **kéo-thả** vào sidebar trái: không giới hạn số lượng file (nhập 50–100 ảnh 1 phát, tự lấy tên file làm `@codename` và tự phân nhóm).
  - **Từ dự án Flow:** chọn ảnh có sẵn trong Project Gallery.
  - **AI Batch Import:** chọn nhiều ảnh, AI tự phân tích từng đợt 5 ảnh để gợi ý `@codename`, mô tả, nhóm.

---

## 3. Hợp Đồng Cú Pháp Kịch Bản (Prompt Syntax Contract)

Khi viết kịch bản để dán vào ô **"Soạn Kịch Bản Hàng Loạt"**, Agent PHẢI tuân thủ đúng quy tắc sau để tool đọc 100% chính xác ngay lần đầu:

### 3.1. Phân tách nhiều prompt
- **Dạng văn bản:** Mỗi prompt cách nhau bằng **đúng 1 dòng trống**.
- **Dạng JSON:** Dán 1 **mảng JSON** `[{...}, {...}]` (mỗi phần tử = 1 prompt) hoặc nhiều object JSON cách nhau bằng 1 dòng trống.

### 3.2. Gắn mã cảnh (`Scene ID`)
Đặt ở đầu dòng đầu tiên của mỗi prompt (chọn 1 trong các dạng sau; khuyên dùng dạng `ID |`):
- `001 | <nội dung prompt>` *(khuyên dùng — rõ ràng nhất)*
- `[001] <nội dung prompt>`
- `Scene 001 <nội dung prompt>`
- Trong JSON: `"scene_id": "001"`

### 3.3. Gọi tài sản & Phụ thuộc giữa các cảnh (`@tag`)
- **KHÔNG dùng `@using_xxx`** (đã xóa bỏ hoàn toàn từ `v5.5`).
- **Gọi tài sản cố định hoặc ảnh có sẵn trong Thư viện:** dùng trực tiếp `@<codename>` (ví dụ `@char_luke`, `@env_cafe`, `@props_sword`). Tool tự chèn mô tả của tài sản vào prompt và đính kèm ảnh tham chiếu.
- **Gọi kết quả của cảnh trước trong cùng batch (Phụ thuộc):** dùng trực tiếp **`@<scene_id>`** (ví dụ prompt `013` viết `@001`).
  - Tool tự giữ `013` ở trạng thái chờ cho đến khi `001` tạo xong + hiển thị thành công + qua 4s đồng bộ → rồi tự gắn `mediaId` của `001` làm ảnh tham chiếu cho `013` và chạy tự động.
  - **Quy tắc bắt buộc:** Cảnh đứng sau mới được gọi cảnh đứng trước (cấm tham chiếu ngược `001` gọi `@002`, cấm vòng lặp).
  - **Tránh mờ/nhòe ảnh (Anti-chain blur):** Không nối dây chuyền phụ thuộc quá 3 tầng (`001 → 002 → 003 → 004`); hãy trỏ thẳng về ảnh gốc `@001`.
- **Tự gọi ảnh cùng tên trong Thư viện (rất phổ biến khi làm Video từ Ảnh đã tạo):**
  - Prompt `004 | ... @004 ...` hoàn toàn hợp lệ (không còn bị chặn tự tham chiếu). Tool sẽ tự tra ảnh `004` trong Thư viện Tài sản (hoặc job `004` đã hoàn thành trước đó) làm ảnh tham chiếu.
- **Khung hình đầu / cuối (chỉ dùng với tài sản nhóm `Cảnh`):**
  - `@001:start` → gắn làm **Khung hình đầu (First Frame)**.
  - `@001:end` → gắn làm **Khung hình cuối (Last Frame)**.
- **Nguyên tắc viết prompt kèm ảnh tham chiếu:** Prompt chữ phải **bổ trợ, không mâu thuẫn** với ảnh tham chiếu; luôn giữ câu ràng buộc khóa ngoại hình/trang phục nếu cần (ví dụ: `"keep the exact same character face and wardrobe as @char_luke"`).

### 3.4. Chỉ thị ghi đè theo từng prompt (`[...]`)
Đặt trong ngoặc vuông `[...]` ở bất kỳ đâu trong prompt (chỉ khớp đúng các từ khóa sau; mảng JSON như `"cuts": [8]` sẽ được giữ nguyên không bị hỏng):
- Chế độ: `[ảnh]` / `[image]` hoặc `[video]`
- Thời lượng: `[3s]` đến `[15s]` (tự kẹp theo giới hạn của model đang chọn)
- Độ phân giải: `[360p]` hoặc `[720p]`
- Tỉ lệ khung hình: `[16:9]`, `[9:16]`, `[1:1]`, `[4:3]`, `[3:4]`
- Model video: `[omni]` / `[omni 1.2]` hoặc `[veo lite]`

### 3.5. Nhịp thoại & Multishot & KB Trace
- **Nhịp thoại (cho bảng theo dõi realtime):**
  - Văn bản: thêm dòng `Thoại: <lời thoại>` hoặc `Dialogue: <spoken line>`.
  - JSON: dùng trường `"speech"`, `"spoken_line"`, hoặc `"dialogue"`.
  - Ngân sách chuẩn: Tiếng Việt `4.5 âm tiết/giây` (chỉnh được `3.5 / 4.5 / 5.5`), Tiếng Anh `~2.5 từ/giây`. Nếu thoại quá dài, tool sẽ hiện nút 1-click **"Tăng thời lượng lên Xs"**.
- **Multishot (JSON):** Dùng mảng `"multi_shot_sequence"` hoặc `"shots"` với mỗi cut có `"duration"` (ví dụ `"3s"`). Tool tự cộng tổng và cảnh báo nếu lệch thời lượng thẻ.
- **KB Trace (tùy chọn cho workflow có Knowledge Base):** Dòng bắt đầu bằng `KB re-read:` hoặc khóa JSON `"kb_trace"` sẽ tự được tách thành nhãn vị trí trên UI và **xóa sạch trước khi gửi model**.

---

## 4. Quy Trình Vận Hành Chuẩn (SOP Cho Agent / Người Dùng)

1. **Chuẩn bị tài sản:** Tải ảnh nhân vật/bối cảnh/cảnh phôi vào **Thư viện Tài sản** (trái) và kiểm tra đúng `@codename`.
2. **Chọn cài đặt batch:**
   - Chọn **Định dạng đầu ra** (`Hình ảnh` hoặc `Video`).
   - Với Video: ưu tiên **Omni Flash 1.2** + bật **Chế độ Nháp 360p (1 cr/s)** để duyệt chuyển động rẻ gấp 3 lần trước khi render `720p`. Để mặc định **1 bản / prompt**.
3. **Dán kịch bản & rà soát bảng bên phải (`Theo Dõi Prompt & Nhịp Phim`):**
   - Kiểm tra cảnh báo nhịp thoại, Multishot, hoặc bấm **Gộp với prompt dưới** (tối đa 3 prompt video liền kề; bật **Nhãn phân cảnh** để tự chèn `Phân cảnh K, từ giây X đến giây Y:`).
4. **Bước duyệt bắt buộc — Bấm `Xác nhận kịch bản` (Checkpoint):**
   - Kiểm tra tổng số prompt, tổng credit ước tính (chú ý cảnh báo khi `>10s` hoặc `>1` bản), xử lý tag thiếu (Gán asset / Thêm từ Flow / Bỏ tag), và lỗi đồ thị phụ thuộc.
   - Xác nhận ổn hết mới bấm **Xác nhận và chạy**.
5. **Theo dõi Hàng Đợi Sản Xuất (2 Pool độc lập: mặc định 10 ảnh / 5 video):**
   - Đổi **Chế độ xem** (6 chế độ: *Rất lớn / Lớn / Vừa / Nhỏ Storyboard / Chi tiết bảng / Nội dung đối chiếu*) và **Sắp xếp** để quản lý lô 20–50+ cảnh.
   - Phân biệt rõ trạng thái thẻ:
     - `Đang xếp hàng` / `Đang chờ cảnh @<id> hoàn thành...` → đang chờ slot hoặc chờ cảnh nguồn.
     - `Đang chạy...` → đang gọi Flow sinh media.
     - `Đã tạo xong — đang tải ảnh (Xs)...` → đã tạo xong trên Flow, đang tải preview về trình duyệt (có nút `Tải lại preview` và `Tạo lại thủ công`).
     - `Hoàn thành` (xanh ngọc) → ảnh/video đã hiển thị thật sự lên màn hình.
     - `Lỗi` (đỏ) → ảnh lỗi tạm thời sẽ tự Redo tối đa 3 lần; video dừng lại báo lỗi rõ để tránh đốt credit.
6. **Hậu kỳ & Tối ưu sau khi chạy xong:**
   - **Tạo lại ảnh phôi (Cascade Regenerate):** Bấm tạo lại trên thẻ phôi `001` → giữ nguyên thẻ `001` (tạo `Bản n+1`) và **tự động xếp hàng tạo lại** toàn bộ các cảnh phụ thuộc (`005`, `013`, `015`…) bằng `mediaId` mới của `001` (nếu có video phụ thuộc sẽ hỏi xác nhận credit trước).
   - **Omni-native trên thẻ Video:** Dùng **Duyệt & Render 720p** (từ bản nháp 360p), **Tinh chỉnh (Refine — V2V Edit)** để sửa chi tiết thay vì tạo lại từ đầu, **Mở rộng (Extend 3–10s + tối đa 3 ảnh ref)**, **Handoff (I2V / I2I)**, **Lưu thẻ đã xong** vào Thư viện, **Lưu vào Flow**, hoặc **Tải về tất cả**.
   - **Kiểm tra lỗi:** Mở tab **Studio Intel** để xem nhật ký lỗi và bấm 1-click **Sao chép prompt gốc**. Mở tab **Tra cứu Tag** để quản lý khóa tag dùng 1 lần.

---

## 5. Ví Dụ Kịch Bản Mẫu Chuẩn 100%

### Mẫu A — Batch Ảnh có phụ thuộc chuỗi (`Hình ảnh`, 0 credit)
```text
001 | Photorealistic studio portrait of @char_luke wearing a dark leather jacket in a neon-lit alley, medium close-up, warm rim light

002 | Wide establishing shot of @env_cafe at rainy dusk, glowing warm windows, cinematic framing

003 | Medium shot of @001 stepping inside @002 and shaking water off his jacket, keep exact same face and leather jacket from @001 and exact interior from @002
```

### Mẫu B — Batch Video JSON có Multishot + Thoại Tiếng Việt (`Video`, Omni Flash 1.2)
```json
[
  {
    "scene_id": "001",
    "prompt": "Slow dolly-in on @001:start inside @env_cafe as rain streaks down the window, warm tungsten lighting. Keep face and wardrobe identical to @001. No on-screen text.",
    "duration": "6s",
    "dialogue": "Anh đã chờ em ở đây suốt cả buổi chiều rồi.",
    "multi_shot_sequence": [
      { "duration": "3s", "description": "Wide shot through rainy glass pushing inward" },
      { "duration": "3s", "description": "Close-up on character turning toward the door" }
    ]
  },
  {
    "scene_id": "002",
    "prompt": "Over-the-shoulder shot continuing from @001 as the café door opens with a soft chime, shallow depth of field. No on-screen text.",
    "duration": "6s"
  }
]
```
