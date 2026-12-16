# 03. HẠ TẦNG MÃ NGUỒN MỞ, KỶ LUẬT WORKFLOW & ADAPTER THEO ENGINE VIDEO (v7.5)

> **Mục tiêu:** Xây dựng hạ tầng sản xuất ảnh/video ổn định, tiết kiệm chi phí, ít phụ thuộc bên thứ ba, tách biệt rõ ràng giữa **luật sản xuất bền vững** với **radar công cụ thay đổi theo tháng**.

---

## 1. Chiến Lược Lai Mã Nguồn Mở vs Mã Nguồn Đóng

### 1.1. Tại sao mỗi studio nên làm chủ tối thiểu 1 mô hình tạo ảnh Mã Nguồn Mở?
- **Chủ động chi phí & tự động hóa đường ống (`img → vid`):** Tránh phụ thuộc 100% vào công cụ đóng tính phí theo từng tấm ảnh (và hạn chế tình trạng công cụ đóng tự "bịa" chi tiết trang phục/đạo cụ ngoài yêu cầu). Khi làm chủ một pipeline ảnh mở (trên Local hoặc Cloud GPU), có thể cắm nối thẳng luồng tạo ảnh sang luồng tạo video/hậu kỳ.
- **Định tuyến mô hình theo gu thị trường & công đoạn (nguyên tắc chung):**
  - *Thị trường / mỹ học phương Tây (photorealistic live-action):* Chọn mô hình có dữ liệu ánh sáng, kết cấu da và bảng màu trầm–trung tính tự nhiên (tránh màu rực gắt quá bão hòa).
  - *Thị trường Châu Á / cổ trang / short drama:* Khi mô hình giàu dữ liệu văn hóa bị yếu độ nét chi tiết gốc, áp dụng **kiến trúc 2 tầng (`Wide-Data Base → Fast Detail Refiner/Upscaler`)** cùng hệ sinh thái để vừa giữ đúng trang phục vừa sắc nét.
  - *Tách nền tài sản hàng loạt:* Dùng công cụ tách nền mã nguồn mở nhẹ chạy cục bộ (như dòng `RMBG-2.0`) để tạo nhanh kho prop/nhân vật nền trong suốt mà gần như không tốn VRAM.
- **Kỷ luật Chống FOMO (`Mature Ecosystem > Brand-New Shiny Model`):** Không lao vào đổi dây chuyền theo từng mô hình mới ra mắt mỗi tuần. Hãy chốt tổ hợp có hệ sinh thái ổn định để chạy mượt trọn quy trình ra sản phẩm thật trước; chỉ thử nghiệm thay thế khi bài test A/B chứng minh vượt trội rõ rệt về **chất lượng cốt lõi, tốc độ hoặc chi phí**.

### 1.2. Chuẩn Độ Phân Giải, Lượng Tử Hóa & Kiểm Tra Giấy Phép Thương Mại
- **Làm việc chuẩn ở `2K`, không chạy theo mác "4K Native":** Sinh và tinh chỉnh ở mức `~2K` giúp thử nghiệm nhanh và tiết kiệm tài nguyên. Nếu cần nâng độ phân giải, ưu tiên **`Latent Upscale`** tích hợp trong quá trình khuếch tán (giữ cấu trúc tự nhiên) hơn là `Pixel Upscale` hậu kỳ (dễ biến dạng chi tiết).
- **Phân tầng lượng tử hóa (`INT8` vs `FP8`/`BF16`):**
  - Luôn đánh giá **Base Model sạch** trước khi chồng thêm LoRA (LoRA xếp chồng sớm che mất năng lực lõi và làm nặng workflow).
  - Tác vụ tạo ảnh mới (`T2I`) thường đạt hiệu năng/chất lượng tối ưu ở bản nén nhẹ (**`INT8`**); chỉ cần nâng lên độ chính xác cao hơn (**`FP8`/`BF16`**) khi làm tác vụ **chỉnh sửa ảnh chính xác (`Image Editing`)** cần bảo toàn pixel gốc.
- **Cổng kiểm Giấy Phép Thương Mại (`Commercial License Audit`):** Trước khi đưa bất kỳ mô hình mở nào vào sản phẩm phát hành thương mại/quốc tế, **bắt buộc kiểm tra mục License & Giới hạn khu vực** (tránh nhầm mô hình chỉ cấp phép `Non-Commercial Research` hoặc bị giới hạn lãnh thổ phát hành).

---

## 2. Kỷ Luật Kỹ Thuật Khi Vận Hành Node-Based Workflow (ComfyUI / Local & Cloud)

| Nguyên tắc | Rủi ro nếu vi phạm | Thực hành chuẩn |
|---|---|---|
| **Core-Node Minimalism** | Workflow dùng nhiều custom node cá nhân dễ gãy hàng loạt khi cập nhật ComfyUI hoặc chuyển sang cloud khác. | Gỡ bỏ các node bọc thừa; đấu trực tiếp bằng **Core Nodes mặc định** (~3 khối chính, càng ít phụ thuộc ngoài càng bền). |
| **Gỡ nhánh `Prompt Enhancement` ẩn** | Nhiều template cộng đồng cài sẵn `System Prompt + Generate Text + Concatenate Text` (VD: sao chép phong cách), âm thầm ghi đè prompt của bạn. | Luôn kiểm tra toàn đồ thị trước khi chạy; tháo bỏ hoặc bypass các nhánh nối prompt không phục vụ mục tiêu hiện tại. |
| **Khóa `CFG` & `Steps` theo loại Model** | Dùng `CFG = 1.0` của model **Turbo/Distilled** cho model **Base** thường gây hỏng/đè hình giống lỗi VAE. | Ghi chú rõ cấu hình trên nhãn workflow: Turbo/Distilled (`CFG ≈ 1.0`, ít bước + `ConditioningZeroOut`) tách hẳn với Base (`CFG > 1.0`, nhiều bước). |
| **Tách đường Kích thước vs đường Reference** | Nối `Load Image → Image Resize → Empty Latent` chỉ lấy `width/height`, **không** đưa nhận diện ảnh vào model. | Khi cần giữ nhận diện nhân vật/bối cảnh, bắt buộc nối ảnh vào đúng cổng **Reference Conditioning / Latent Reference** theo kiến trúc của model đó. |
| **Thuật toán Resize & Giữ tỷ lệ** | Dùng `interpolation = nearest` gây răng cưa ảnh thật; dùng `method = stretch` ép méo tỷ lệ khung hình ngang thành vuông. | Dùng **`lanczos`** khi upscale, **`area` hoặc `bicubic`** khi downscale; bật **`keep proportion`** thay vì `stretch` (trừ khi cố ý tạo mask/pixel art). |
| **Kiểm thử tổ hợp có kiểm soát** | Đổi ngẫu nhiên `sampler` / `scheduler` / `steps` tốn hàng giờ không biết do đâu. | Cố định seed và test theo cụm chuẩn (`sampler × scheduler × steps × attention backend`); tận dụng Warm Cache sau lần nạp đầu tiên và tăng `batch_size` trong giới hạn VRAM để tối ưu lượt chạy. |
| **Kiến trúc 2 bản cài dùng chung 1 kho `models/`** | Môi trường sandbox cô lập cài riêng từng app dễ gây **nhân đôi (`×2`) dung lượng ổ cứng**; 1 bản cài duy nhất bị hỏng sau update sẽ làm dừng cả đội. | Sản xuất dài hạn nên giữ **2 bản cài độc lập trỏ chung về 1 thư mục `models/` duy nhất** (vừa tiết kiệm hàng trăm GB, vừa có bản dự phòng tức thì); luôn đối chiếu kết quả Cloud với máy Local. |
| **Bảo toàn Metadata PNG Workflow** | Gửi ảnh PNG trực tiếp qua ứng dụng chat sẽ bị nền tảng nén ảnh, xóa sạch JSON workflow nhúng bên trong. | **Nén thành `.zip`/`.rar`** hoặc gửi ở chế độ tệp gốc (`File/Document`) khi chia sẻ ảnh chứa workflow. |

---

## 3. Bộ Chuyển Ngữ Prompt Theo Họ Engine Video (`Engine Adapters`) & Đối Chiếu Song Ngữ

**Nguyên tắc 1 Nguồn Sự Thật — Nhiều Đầu Ra Theo Engine:**
Dự án chỉ duy trì **MỘT Nguồn Sự Thật duy nhất** (`Kịch bản phân cảnh + Sổ liên tục + Kế hoạch dựng + Storyboard`). Khi bước sang khâu viết prompt video, **không dùng chung 1 văn phong máy móc cho mọi mô hình**, mà chuyển đổi qua **Adapter phù hợp từng họ engine**:

| Họ Engine Video | Thế mạnh đặc trưng | Cách chuyển ngữ Prompt & Asset tối ưu |
|---|---|---|
| **Họ Đa Tham Chiếu / Multi-Shot** *(VD: Seedance 2.0)* | Nhận nhiều tài sản đa phương thức (`text + image + video + audio`), mạnh `Reference2Video`, giữ nhịp `multi-shot` & đồng bộ âm thanh. | Dùng cấu trúc đạo diễn 5 phần (`Subject + Action + Camera + Style + Constraints`), gắn thẻ `@tag` / `@(imgX)` gọn, **1 chuyển động chính/shot**, sheet `2×2` ngang (cho cả 10s & 15s) hoặc `Depth-Map 3×3` cho ca khó, 1 phòng = 1 ảnh ref đơn sạch không chữ UI. |
| **Họ Đa Phương Thức & Flow Liên Mạch** *(VD: Veo Omni Flash 2.1 / Veo 3.1)* | Mạnh mô phỏng vật lý thực, âm thanh bản địa (`native audio`), nối cảnh (`Flow Extend`) và kiểm soát khung đầu–cuối (`Frame2Video`). | Giới hạn `<= 6` ảnh ref theo cú pháp `Image 1..6` (`<IMAGE_REF_0..5>`), **loại sạch thẻ `@code_name`** khỏi thân prompt; viết văn xuôi đạo diễn theo mốc `[0–4s]`, tách rõ `Without cutting` vs `Hard cut`, tách riêng khối `Native Synchronized Audio & Dialogue` + `3-Force Voice Trigger` (kết thúc thoại cách cuối clip `>=1.5s`), kèm gợi ý điểm tách `Flow Extend`. |
| **Họ Nguồn Mở / Chạy Local** *(VD: MiniMax H3, Wan, LTX...)* | Chủ động chi phí, không giới hạn luồng tự động hóa `img → vid`, tùy biến LoRA/ControlNet sâu. | Chia đoạn ngắn (`< 8–10s`, tối ưu `~5s` nối bằng khung cuối thật), dùng `FL2V` khóa sáng/bố cục cho ca khó, bổ sung cột **Macro Detail Callouts** trong Character Sheet cho các model chuộng tiểu tiết. |

### Quy trình Hậu Kiểm Video Render 4 Tầng (`Hình + Âm` — Bài học thực chiến EP_07)
Không bao giờ duyệt video AI chỉ bằng lưới khung ảnh tĩnh — bắt buộc **xem lưới khung + nghe âm thanh trực tiếp trên `.mp4`** để phân tách 4 tầng rõ ràng trước khi quyết định tốn credit render lại:
1. **`MISNAMED`:** Kiểm tra nội dung thực của clip có khớp đúng mã số cảnh không (đặc biệt các file lệch thời lượng hoặc trùng take).
2. **`UNUSABLE_100%` (Bắt buộc render lại / xóa bản trùng):** Cận mặt nói sai đảo nghĩa, nhân vật biến hình thành người khác, chi thể đứt rời/lỗi đảo bên trên vật có chữ (không flip ngang được), bản đồ Trái Đất thật/chữ UI rác đè mặt diễn viên, mắt phát sáng đỏ quỷ, mất hẳn sự kiện/nhân vật cốt lõi, tự mâu thuẫn nhân quả (mắt mech sáng sẵn trước khi cắm điện).
3. **`PARTIAL_RESCUE` (Cứu gọn ở hậu kỳ — tiết kiệm >75% credit):** Cắt đầu/đuôi hỏng hoặc câu đọc rò prompt trong NLE, crop 1.15–1.35× bỏ viền rác, `Mid-Clip Frame Rescue`, hoặc **thu ADR tiếng Anh** cho nhóm clip hình đẹp nhưng bị rớt thoại radio/V.O. ngoài khung.
4. **`USABLE_CLEAN`:** Chuẩn hóa tên `NNN.mp4`, dọn file trùng lỗi vào `_rejected/` và khóa đồng nhất 1 độ phân giải trước khi dựng.

### Quy trình Kiểm Nghĩa Song Ngữ Việt–Anh (Giảm Lỗi Đốt Credit)
Trước khi dán prompt tiếng Anh vào công cụ render tốn phí, xuất prompt kèm **phần tóm tắt/phân rã Beat bằng tiếng Việt** (xem `templates/video_prompt_5part_bilingual.txt`):
1. Nhập đúng **thời lượng mục tiêu** đã khớp với dung lượng hành động.
2. Đạo diễn đọc phần **tiếng Việt trong 5 giây** để kiểm tra đủ 4 yếu tố: *đúng trục không gian, đúng tay/bên đạo cụ, không trùng lặp hành động, không rò câu meta*.
3. Xác nhận đạt → bôi đen sao chép **chỉ phần tiếng Anh** đưa vào mô hình Video.
