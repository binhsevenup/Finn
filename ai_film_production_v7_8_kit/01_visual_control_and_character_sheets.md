# 01. KIỂM SOÁT THỊ GIÁC, CHARACTER SHEET & KỸ THUẬT PROMPT ẢNH (v7.5)

> **Mục tiêu:** Mọi bài toán video AI đều bắt nguồn từ chất lượng và độ kỷ luật của ảnh tĩnh (`1 giây = 24 khung hình`). Kiểm soát chuẩn từ khâu nhận diện nhân vật, ánh sáng và cỡ cảnh sẽ cắt giảm hơn một nửa lỗi biến dạng ở khâu tạo video.

---

## 1. Hệ Thống Nhận Diện Thị Giác 6 Trụ Cột (`Visual System`) & 5 Cấp Độ Thiết Kế Phim

Trước khi sinh footage hàng loạt, dự án cần khóa xong **6 trụ cột thị giác**:

| Trụ cột | Nội dung phải định nghĩa rõ | Đầu ra bàn giao |
|---|---|---|
| **A. Character Design** | Khuôn mặt, tỷ lệ cơ thể, tóc, makeup, trang phục, đạo cụ, biên độ biểu cảm (`expression range`) | Character Turnaround Sheets |
| **B. Environment Design** | Kiến trúc, bố cục không gian, các lớp hậu cảnh, thảm thực vật, thời tiết, thời điểm trong ngày | Environment Grids / Concept |
| **C. Lighting Design** | `Key light`, `Fill light`, `Rim light`, `Practical light`, `Volumetric light`, sương khí quyển | Lighting References + Nhiệt độ màu (Kelvin) |
| **D. Color Script** | Bảng màu theo từng cảnh/hồi, bảng màu cảm xúc, mức độ tương phản và độ bão hòa | Color Script toàn phim |
| **E. Texture & Material** | Bề mặt da thật, chất liệu vải, kim loại, gỗ, đá, nước, bụi, khói | Material & Macro Callouts |
| **F. Cinematic Style** | Chất phim, độ chân thực ống kính, trường ảnh (`DOF`), motion blur, hạt phim (`grain`) | Hero Styleframes / Visual Bible |

**Phân tầng 5 cấp độ thiết kế (không nhảy cóc):**
1. **Level 1 — Chiến lược:** Thể loại, nhịp tổng thể (`pacing`), cung cảm xúc, bản sắc thị giác.
2. **Level 2 — Cấp Cảnh (`Scene`):** Mục tiêu cảnh, cao trào cảnh, mô-típ thị giác (`Scene Breakdown`).
3. **Level 3 — Cấp Shot:** Cỡ cảnh, góc máy, chuyển động máy, thời lượng, chuyển cảnh (`Shotlist`: *"Để tạo trải nghiệm đó, tôi thực sự cần sản xuất những shot nào?"*).
4. **Level 4 — Cấp Frame:** Bố cục, vị trí nhân vật, hướng nhìn (`eyeline`), hướng sáng, phân lớp Tiền–Trung–Hậu cảnh (`Storyboard / Keyframe`).
5. **Level 5 — Thực thi sản xuất:** Tạo footage, duyệt playback, lặp sửa và lặp nối shot.

*(Ghi chú linh hoạt: Với dự án cần thử nghiệm nhanh nhịp kể, có thể vẽ Storyboard thô ở Level 4 trước khi chốt Character Sheet hoàn chỉnh — miễn không để tạo hình nháp trôi vào bước render cuối.)*

---

## 2. Thiết Kế & Nghiệm Thu Character Sheet Chuẩn Sản Xuất

### 2.1. Bốn Quy Tắc Cứng Khi Tạo Character Turnaround Sheet
1. **Bắt buộc khung hình ngang (`16:9` hoặc `21:9`) — CẤM khung vuông `1:1`:**
   - Khi dàn 3–6 góc nhìn dọc trên cùng một tấm ảnh, xuất khung vuông (`1:1`, `1024×1024`, `1536×1536`, `2048×2048`) sẽ ép chật các cột, làm lặp nhân vật và **gây sai giải phẫu nghiêm trọng**.
2. **Luật Bất Đối Xứng (`Asymmetry Rule`):**
   - Nếu trang phục/nhân vật hoàn toàn đối xứng, có thể giản lược bớt góc nghiêng.
   - **Nếu có bất kỳ chi tiết bất đối xứng nào** (túi đeo chéo, đồng hồ 1 tay, giáp lệch vai, hình xăm/vết sẹo một bên, áo cài chéo), **bắt buộc có đủ cả `Left Profile` và `Right Profile`** bên cạnh `Front` và `Back` để triệt tiêu lỗi đảo bên khi tạo video.
3. **Thích ứng bố cục Sheet theo Họ Mô hình Video đích:**
   - **Mô hình tư duy đạo diễn tổng thể (như dòng Seedance):** Ưu tiên bố cục sạch 3–5 góc nhìn rõ ràng, không cần cắt vụn quá nhiều chi tiết nhỏ.
   - **Mô hình ưa học tiểu tiết vật liệu (như dòng H3):** Nên dùng bố cục **6 cột ngang** gồm `Panel 1: Chân dung cận ngực` + `Panels 2–5: 4 góc toàn thân trực giao (Front/Back/Left/Right)` + `Panel 6: 4 ô vuông cận cảnh Macro Callouts` cho các chi tiết đặc trưng (mũ/tóc, tay/găng, thắt lưng/vũ khí/đạo cụ, giày/ủng — thay bỏ các vùng trơn không có điểm nhấn).
   - *(Xem mẫu sẵn dùng: `templates/character_sheet_6panel_photoreal.txt`.)*
4. **Thủ thuật Che Mặt Oval Xám (`Gray Oval Face Mask` — `Character Sheet Ultimate`):**
   - *Vấn đề kỹ thuật:* Trên tấm 3-view (`Passport Portrait` + `Full Body Front` + `Full Body Back`), khuôn mặt ở hình toàn thân chỉ chiếm một vùng pixel rất nhỏ nên thường bị mờ/méo nhẹ. Khi nạp vào mô hình video đa phương thức, cơ chế chú ý (attention) có xu hướng **trộn trung bình mặt nét ở ảnh cận với mặt mờ ở ảnh toàn thân**, làm nhân vật bị "nhòe nhận diện".
   - *Giải pháp:* Trong panel **toàn thân chính diện (Center Panel)**, che kín toàn bộ vùng mặt bằng **một hình oval màu xám phẳng đặc (`plain solid opaque gray oval`)** (giữ nguyên toàn bộ mái tóc xung quanh, tuyệt đối không vẽ mắt/mũi/miệng/bóng nét). Nhờ đó mô hình bị ép rút **100% nhận diện khuôn mặt từ ảnh Passport cận cảnh (Left Panel)** và **100% tỷ lệ cơ thể/trang phục từ panel toàn thân**.
   - *(Xem mẫu sẵn dùng: `templates/character_sheet_ultimate_gray_oval.txt`.)*

### 2.2. Nghiệm Thu Tỷ Lệ Nhân Vật (`Head-to-Body Ratio QC`)
- Đặt ảnh Character Sheet mới render **sát cạnh ảnh gốc ban đầu** trên cùng màn hình.
- **Tuyệt đối không phán đoán chiều cao bằng cảm tính mắt thường:** Trang phục giáp hộp, áo khoác phồng hoặc việc đi giày đế bằng thay cho guốc cao gót tạo ảo giác thị giác khiến nhân vật trông thấp đi. Luôn kiểm tra bằng **tỷ lệ kích thước đầu so với tổng chiều cao cơ thể (`head-to-body ratio`)** trước khi kết luận sai tỷ lệ.

---

## 3. Chống Xung Đột Từ Khóa, Test A/B & Reverse-Prompting

### 3.1. Luật Chống "Xung Đột Từ Khóa Cỡ Cảnh" (`Framing Keyword Conflict`)
- **Nguyên nhân lỗi thực chiến:** Đặt hàng loạt từ khóa đặc tả cận mặt/chân dung beauty (`sharp focus, focus on eye, blue eyes, visible skin pores, fine peach fuzz, eye catchlights`) vào chung một prompt yêu cầu cỡ cảnh rộng hơn (`upper body`, `medium shot`, `wide shot`) sẽ **kéo máy ảnh tự zoom sát mặt**, cắt hỏng bố cục và làm nhân vật bị "dán tách rời" khỏi hậu cảnh.
- **Quy tắc phân tầng từ khóa theo cỡ cảnh:**
  - **Close-Up / Extreme Close-Up / Portrait Ref:** Được phép mô tả chi tiết vi mô mắt, lỗ chân lông, ánh bắt sáng đồng tử (`catchlights`).
  - **Medium Shot / Wide Shot / Establishing Shot:** Khóa bằng thuật ngữ cỡ cảnh phổ biến (`medium shot`, `wide shot`, tránh thuật ngữ quá hẹp nếu chưa xác nhận model hiểu rõ), **tiết giảm tối đa mô tả vi mô ở mắt và da** để chủ thể hòa nhập tự nhiên với không gian và ánh sáng bối cảnh.
- **Từ khóa ánh sáng ngoài trời hữu ích:** Khi cần triệt tiêu ánh nắng gắt chiếu lệch một bên mặt ngoài trời, dùng **`grey sky`** để tạo nguồn sáng tán xạ dịu, vô hướng.

### 3.2. Kỷ Luật Debug Ảnh Bằng `Ablation Test` (`Seed: Fixed`)
- **Không sửa cùng lúc 4–5 yếu tố.** Khóa **`seed: fixed`** và giữ nguyên toàn bộ thông số (`steps`, `cfg`, `sampler`, độ phân giải), chỉ thay đổi **đúng 1 nhóm từ khóa** mỗi lượt chạy để quan sát chính xác tác động của từ khóa đó.
- Khi 2 từ khóa ánh sáng đi chung nhau (ví dụ `volumetric lighting` và `silhouette`), phải **tách bỏ từng biến một** để kiểm chứng biến nào thực sự đang hoạt động và kịp phát hiện lỗi gõ sai chính tả (như `sillhouete.` thay vì `silhouette`).

### 3.3. "Từ Khóa Cha" (`Parent Keywords`) & Vệ Sinh Từ Khóa Lỗi Thời
- **Từ khóa Cha cho Tự động hóa Template:** Thay vì viết cứng danh từ hẹp, dùng từ khóa bao trùm để một bộ template chạy được cho cả kênh/nhiều tập:
  - Dùng **`figure`** (bao trùm cả con người lẫn sinh vật/động vật, rộng hơn `character`).
  - Dùng **`outfit`** (thay cho tên từng món quần áo cụ thể trong template chỉnh sửa).
  - Khai thác từ khóa ngữ cảnh mạnh (như `old castle`, `editorial fashion model`) để gói gọn đồng bộ bối cảnh, sắc thái và ánh sáng mà không cần viết 20 tính từ rời rạc.
- **Vệ sinh Prompt hiện đại (Cấm 2 loại rác):**
  1. **Từ khóa cũ lỗi thời (`Legacy Tokens`):** Xóa bỏ `8k photorealistic`, `masterpiece, best quality`, `--ar 21:9`, `--v 6` khi dùng cho các mô hình thế hệ mới có giao diện chọn tỷ lệ riêng và hiểu ngôn ngữ tự nhiên.
  2. **Rò biến chưa điền (`Template Leak`):** Luôn rà soát trước khi render để bảo đảm không còn sót bất kỳ thẻ `[CHARACTER_DESCRIPTION]`, `[DETAIL_1_HEADWEAR]` nào trong prompt chạy thật.

### 3.4. Quy Trình 4 Bước "Dịch Ngược Prompt" Có Tiêu Chí Nghiệm Thu (`Reverse-Prompting`)
Mỗi khi có một ảnh mẫu hoặc tấm storyboard đạt thẩm mỹ xuất sắc và muốn nhân bản thành template dùng lâu dài, nạp ảnh vào LLM đa phương thức theo cấu trúc 4 thành phần:
1. **`Phân tích ảnh`** — buộc mô hình (hoặc Sub-Agent) phân tích cấu trúc thị giác trước khi viết.
2. **`Dịch ngược lại prompt tạo [loại tài sản]`** — neo đúng thể loại (Character Sheet, Styleframe, Environment Grid...).
3. **`Tương tự, áp dụng tổng quát cho mọi đối tượng`** — tham số hóa bằng Từ khóa Cha và biến `[PLACEHOLDER]`.
4. **`Tiêu chí nghiệm thu: khi dùng prompt bạn tạo ra có thể tái tạo chính xác bố cục và chất lượng của ảnh đầu vào`** — tạo vòng tự kiểm định trước khi xuất câu trả lời.
*(Nếu cần chuyển phong cách — ví dụ từ 3D sang phim người đóng siêu thực — gửi thêm 1 lệnh chuyển hệ phong cách ở lượt kế tiếp rồi quét sạch các từ khóa cũ lỗi thời.)*
