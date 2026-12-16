# PHÂN TÍCH CHUYÊN SÂU VIDEO `Clb_-_Krea_2.mp4`, TÀI LIỆU `docs.txt` & ĐÚC KẾT BÀI HỌC CHO STUDIO

> **Nguồn phân tích:**
> - Video: `E:\Phim\Tài liệu làm phim mới\Clb_-_Krea_2.mp4` (Thời lượng `02:12:55`, 1080p 30fps, diễn giả **Bruce To — F5AI Team**, bối cảnh ghi hình thực tế trên giao diện ~`18/11/2026`). Đã đối chiếu **100% âm thanh toàn thời lượng** kết hợp **399 khung hình giao diện** (20 giây/khung) và kiểm chứng pixel 1080p tại các bảng thông số trọng yếu.
> - Tài liệu kèm theo: `E:\Phim\Tài liệu làm phim mới\docs.txt` (3 đường link Miro + NotebookLM và quy trình 3 bước viết prompt video song ngữ Việt–Anh).
> - **Nguyên tắc kiểm định (đồng bộ chuẩn `v7.4` của Studio):** Tách bạch rạch ròi **kỹ thuật bền vững (Evergreen Craft)** với **nhận định chủ quan của diễn giả** và **thông số/giá cả phụ thuộc thời điểm**; tuyệt đối không đưa mẹo lách tài khoản hay nhận định chưa kiểm chứng vào Canon hệ thống (`project_lock.md`).

---

## PHẦN I. BẢN ĐỒ TỔNG QUAN VIDEO `Clb_-_Krea_2.mp4` (00:00:00 – 02:12:55)

Buổi sinh hoạt CLB (2 giờ 13 phút) giải quyết một câu hỏi thực chiến duy nhất: **Làm sao sở hữu được quy trình tạo ảnh & Character Sheet bằng mô hình mã nguồn mở (trọng tâm là `Krea 2`) đủ chân thực, nhẹ VRAM, ổn định và dễ tự động hóa để nối thẳng sang bước tạo video (`MiniMax H3` / `Seedance`) làm phim thật & MV.**

| Phân đoạn | Mốc thời gian | Trọng tâm chính | Điểm đột phá / Sự cố thực chiến nổi bật |
|---|---|---|---|
| **1. Hạ tầng Local, Pinokio & Nguyên lý Video H3** | `00:00:00–00:20:00` | Khởi chạy ComfyUI local, **Pinokio** (`pinokio.co`), **RMBG-2-Studio**, sửa node đỏ `Load LoRA`, case study **MiniMax H3** chạy 100% local trên 12GB VRAM, bảng 5 model ảnh mới. | Kỹ thuật **cứu clip hỏng giây 4–5** (`Capture → Still Upscale → Continue`); quy luật **tính toán lũy tiến** (cắt số giây `<8–10s`, không giảm sâu Megapixel khi thiếu VRAM). |
| **2. Chọn Model Ảnh, `FL2VA` vs `REF2V` & 12GB VRAM** | `00:20:00–00:40:00` | Bóc tách "4K native" vs `latent upscale`, vì sao phải làm chủ 1 model ảnh nguồn mở (`img → vid`), sửa lỗi mất dây Subgraph (Edge → Chrome), Q&A `FL2VA` vs `REF2V` và card `RTX 3060 12GB`. | **Quy trình lai `REF2V` + `FL2V`** (`FL2V` để khóa `Lighting` & `Composition`); mẹo **drone bay lia liên tục** che lỗi đám đông; tư duy **"Chia để trị"** cho 12GB VRAM. |
| **3. Tối giản Workflow & Debug Prompt trên Krea 2** | `00:40:00–01:00:00` | Gỡ custom node lỗi (`Pixaroma`), 6 vòng benchmark thực tế trên `RunningHub-4090D`, A/B test bằng `seed: fixed`, stress-test VRAM bằng `batch_size = 1 → 2 → 4`. | Phát hiện **xung đột từ khóa** (`sharp focus + focus on eye + blue eye` đá văng `upper body`); sức mạnh **Từ khóa Cha** (`female model`, `old castle`); `grey sky` tạo sáng dịu vô hướng. |
| **4. KSampler, Ablation Test & Reverse-Prompting** | `01:00:00–01:20:00` | Lọc `sampler_name` & `scheduler`, tách biến `volumetric lighting` vs `silhouette` (bắt lỗi gõ `sillhouete.`), dùng Gemini dịch ngược Character Sheet 6 cột có **Tiêu chí nghiệm thu**, chọn `Krea 2` thay vì `MOSS`. | Gửi ảnh PNG qua app chat bị xóa metadata workflow → phải **nén `.zip`**; test **Base Model `INT8`** trước khi gắn LoRA; triết lý **hệ sinh thái chín muồi > model mới ra**. |
| **5. Chạy song song Cloud, Pinokio Sandbox & QC Sheet** | `01:20:00–01:40:00` | Chạy song song RunningHub + Google Flow (`Nano Banana 2.1`), xử lý lỗi `.txt` → `.json`, cài ComfyUI qua Pinokio, quy tắc đặt tên đường dẫn, QC tỷ lệ đầu–thân, phân biệt H3 vs Seedance & `Chunking` vs `Trunk`. | **Quy tắc đường dẫn sạch** (gốc ổ đĩa, không dấu cách, không tiếng Việt có dấu để Claude/CLI không lỗi); **luật bất đối xứng** (bắt buộc đủ `left + right profile`); **H3 thích macro callout, Seedance cần bao quát**. |
| **6. "Từ khóa Cha" Automation & Truy tìm lỗi vỡ ảnh** | `01:40:00–02:00:00` | Tổng quát hóa prompt bằng `figure` + `outfit`, lấy chùa template trên **Comfy Cloud (`cloud.comfy.org`)**, gỡ nhánh `Prompt Enhancement` ẩn, tăng `batch_size = 4` trên GPU 96GB, truy tìm nguyên nhân ảnh vỡ hạt. | Tìm ra chênh lệch "một trời một vực" đến từ node **`ComfyUI-Krea2T-Enhancer`** bị thiếu trên Comfy Cloud; quy tắc **`CFG = 1.0` + `8 steps`** chỉ dành cho model Turbo. |
| **7. Lỗi Khung Vuông, Thiếu Reference & Tối ưu Chi phí** | `02:00:00–02:12:55` | Test batch 4 trên Comfy Cloud, mổ xẻ lỗi sai giải phẫu của Character Sheet khung vuông `1:1`, bài toán chi phí **Google Colab (`A100-40GB`)**, chốt chiến lược chọn model theo thị trường Tây vs Á. | **Character Sheet phải chạy khung ngang** (khung vuông bóp giải phẫu); lấy `width/height` từ `Load Image` **không đồng nghĩa** truyền Reference; định tuyến **`Krea 2` (Tây)** vs **`Qwen 2.1 → Z-Image Turbo` (Á / Short Drama)**. |

---

## PHẦN II. PHÂN TÍCH CHUYÊN SÂU 6 TRỤ CỘT KỸ THUẬT TRONG VIDEO

### 1. Bảng so sánh 5 mô hình ảnh mã nguồn mở (đã kiểm chứng pixel 1080p tại `00:19:10`)

| Tiêu chí (`Category`) | `Qwen-Image 2.1` | `FLUX 3 Image Klein` | `Krea 2` | `MOSS-Image` | `MiniMax-H3-Image` |
|---|---|---|---|---|---|
| **Nhà phát triển** | Alibaba (China) | Black Forest Labs (Germany) | Krea AI (USA) | OpenMOSS (China) | MiniMax (China) |
| **Ngày phát hành** | September 2026 | October 2026 | May 2026 | October 2026 | November 2026 |
| **Kích thước** | `7B (DiT)` | `5.6B (DiT)` | `12.9B (DiT)` | `5B (DiT)` | `33.1B (DiT)` |
| **Edit ảnh gốc** | Yes (Native) | Yes (Native) | No (Cần LoRA cộng đồng) | No (Cần LoRA cộng đồng) | Yes (Native) |
| **Tính năng lõi** | T2I + Precision Editing + RGBA Transparent Layer | T2I + Precision Editing + Bounding Box | Style & Moodboard-focused T2I | Pure T2I + JSON Layout Control | Unified T2I & Editing + 6-step Fast Inference |
| **Ảnh ref tối đa** | Tối đa 10 ảnh | Tối đa 10 ảnh | Tối đa 4 ảnh (Style ref) | Không hỗ trợ (chỉ T2I) | Tối đa 16 ảnh |
| **Độ phân giải gốc** | `2K (2752×2752)` | `Up to 4K` | `2K` | `2K` | `Up to 4K (16MP)` |
| **Giấy phép (License)** | Non-Commercial Research | FLUX Kommunity (Restricted Commercial) | Krea 2 Community (Small-scale Commercial) | **Apache 2.0 (Full Commercial Allowed)** | MiniMax H3 Community (**Excludes KR, US, EU, UK**) |

**Các đúc kết kỹ thuật cốt lõi về chọn Model ảnh:**
1. **Định tuyến theo thị trường & công đoạn (`02:11:15–02:12:25`):**
   - **Hệ Phương Tây / Photorealistic Live-Action:** ưu tiên **`Krea 2`** (chất liệu da, ánh sáng, độ chân thực và gu thẩm mỹ điện ảnh phương Tây nổi trội).
   - **Hệ Châu Á / Short Drama / Cổ trang:** dùng quy trình 2 tầng **`Qwen-Image 2.1` (giàu dữ liệu trang phục Á Đông nhưng thiếu detail) → Upscale phủ chi tiết bằng `Z-Image Turbo`** (nhanh, nhẹ, cùng hệ sinh thái).
   - **Edit ảnh chính xác & Face Swap (`FS`) / Virtual Try-on:** tiếp tục dùng **`Qwen-Image 2.1`**.
   - **Tách nền hàng loạt (Asset / Prop):** **`RMBG-2-Studio`** (`BRIA-RMBG-2.0`) chạy cực nhẹ trên Pinokio, kể cả máy văn phòng ít VRAM.
2. **Đừng chạy theo mác "4K Native" (`00:20:00–00:22:30`):** Tạo ảnh gốc ở **2K** (`1536×2048`) giúp kiểm thử nhanh, tiết kiệm VRAM/credit; nếu cần độ phân giải cao hơn, **`latent upscale`** ngay trong luồng sinh ảnh ("upscale từ trong bụng mẹ") cho độ tự nhiên cao hơn hẳn pixel upscale hậu kỳ ("phẫu thuật thẩm mỹ").
3. **Lượng tử hóa (`INT8` vs `FP8`/`BF16`) & Kiểm thử Base Model (`00:57:30`, `01:17:50–01:19:50`):**
   - Luôn test **Base Model** trước khi gắn LoRA để thấy thực lực lõi (workflow cộng đồng nhồi 2 LoRA + `BF16` gây nặng và che mất bản chất model).
   - Tác vụ **T2I tạo mới** dùng **`INT8` (`int8_convrot`)** rất nhẹ và đẹp (trên RunningHub 4090D 24GB gánh mượt `batch_size = 4` ảnh `1536×2048` trong `1m26s`, suy ra máy `≤16GB VRAM` chạy an toàn); chỉ cân nhắc **`FP8`/`BF16`** cho tác vụ **Edit ảnh** cần giữ chi tiết gốc nghiêm ngặt.
4. **Hiệu ứng bản chất của hệ sinh thái (`ComfyUI-Krea2T-Enhancer` & `CFG` Turbo):**
   - Cấu hình chuẩn đã kiểm chứng cho `Krea 2 Turbo`: `sampler_name = er_sde`, `scheduler = simple`, `steps = 8`, `cfg = 1.0`, `denoise = 1.0`, `ConditioningZeroOut` cho negative, kèm **`ComfyUI-Krea2T-Enhancer`** (`strength: 0.10`) và `ModelAttentionBackend (pytorch_attention)`.
   - **Bẫy chết người:** `cfg = 1.0` chỉ hợp lệ với model **Turbo/Distilled**; áp `cfg = 1.0` cho model base thông thường sẽ làm hỏng ảnh giống lỗi VAE.
   - **Lưu ý Pháp lý (rút thêm từ bảng 1080p):** `Qwen-Image 2.1` giới hạn `Non-Commercial Research`, còn `MiniMax-H3-Image` loại trừ thị trường `KR, US, EU, UK` — đội làm phim thương mại nhắm khán giả phương Tây bắt buộc phải chú ý điều khoản giấy phép khi xuất bản.

---

### 2. Kỹ thuật Kiểm soát Video AI, Quy luật Thời lượng & Cứu Clip Lỗi

1. **Quy luật nội suy lũy tiến & Ưu tiên Megapixel hơn Thời lượng (`00:14:50–00:18:30`):**
   - Với các mô hình video diffusion (đặc biệt chạy local/mã nguồn mở như `MiniMax H3`), chi phí thời gian và VRAM tăng **phi tuyến (lũy tiến)** theo số giây — kéo dài từ `10s → 15s` vừa tốn thời gian gấp bội vừa dễ hỏng toàn bộ clip.
   - **Ngưỡng khuyến nghị cho model mở:** giới hạn `<8–10 giây` (tối ưu nối các đoạn `~5 giây`). Khi thiếu VRAM (`12GB` như `RTX 3060`), **giảm số giây chứ KHÔNG bóp quá sâu Megapixel** để giữ độ sắc nét; kết hợp tư duy **"Chia để trị"** (`quantized` + chạy nhiều vòng `loop` + node nối clip).
2. **Quy trình Cứu Video Lỗi Giữa Chừng (`Capture → Still Enhance → Continue`, `00:15:15–00:16:00`):**
   - Video AI thường đẹp ở `0–4s` và chỉ bắt đầu biến dạng/thừa chi tiết ở giây thứ 4–5.
   - Thay vì bỏ cả clip: **(1) Chụp (capture) frame sạch cuối cùng ngay trước điểm hỏng → (2) Tăng nét/upscale ở dạng ảnh tĩnh (chính xác và ít lệch hơn upscale video rất nhiều) → (3) Cắt bỏ phần lỗi phía sau, dùng frame đã làm nét chạy nối tiếp 5 giây còn lại.**
3. **Ma trận kết hợp `REF2V` vs `FL2VA` (`First–Last to Video + Audio`, `00:33:25–00:38:05`):**
   - Trên `H3`, `FL2V` cho hình ảnh **nét và kiểm soát tốt hơn** `REF2V`, nhưng đòi hỏi khối lượng ảnh đầu vào khổng lồ (diễn giả dẫn kinh nghiệm TVC 60s khó cần sinh tới **600 ảnh** để lọc lấy **60 ảnh** đạt; một cảnh 5s mái nhà bìa carton bị lật riêng đã tốn 5–7 ảnh).
   - **Quy trình lai tối ưu:** Dùng **`REF2V`** (ảnh nhân vật + bối cảnh) làm trục chính để đi nhanh và thăm dò giới hạn model → Chuyển sang **`FL2V`/`FL2VA`** tại các cảnh trọng điểm, cảnh vật lý khó, cảnh thiếu data huấn luyện (ví dụ cổ phục Việt Nam), hoặc khi cần **KHÓA CỨNG (`Lock`) 2 yếu tố điện ảnh là `Lighting` và `Composition`**.
4. **Mẹo che lỗi đám đông bằng chuyển động máy quay (`00:38:15–00:38:40`):**
   - Trong đại cảnh đông người, tuyệt đối **không giữ máy đứng yên** (sẽ lập tức lộ lỗi khuôn mặt/tay chân); dùng cú máy **drone / lia mượt liên tục** để che khuyết điểm.

---

### 3. Nghệ thuật Prompt Engineering, Debug & Character Turnaround Sheet

1. **Kỹ thuật Test A/B & Ablation Test (Tách biến có kiểm soát):**
   - Khóa **`seed: fixed`** và toàn bộ thông số, chỉ đổi **đúng 1 nhóm từ khóa** mỗi lượt (`00:49:50`).
   - Khi nhiều từ khóa cùng mô tả ánh sáng (`volumetric lighting` + `sillhouete.`), phải **tách bỏ từng biến một** để biết từ nào thực sự đang chạy (giúp diễn giả phát hiện lỗi gõ sai chính tả `sillhouete.` ở `01:10:10–01:13:10`).
2. **Chẩn đoán "Xung đột Từ khóa" (`Keyword Conflict`, `00:55:45–00:57:05`):**
   - *Case thực tế:* `female model, sharp focus, focus on eye, pale skin, blue eye, upper body, old castle, grey sky` liên tục tạo ra ảnh cận mặt, bị cắt lệch mép và tách rời khỏi hậu cảnh dù đã đổi seed.
   - *Nguyên nhân gốc:* Cụm **`sharp focus` + `focus on eye` + `blue eye`** kéo model về phân phối ảnh beauty close-up, **đá văng** yêu cầu cỡ cảnh `upper body`.
   - *Cách xử lý thành công:* Xóa sạch cụm ép cận mắt, đổi sang cỡ cảnh phổ biến **`medium shot`** (an toàn hơn thuật ngữ hẹp như `cowboy shot` trên các model chưa train sâu về điện ảnh) → kết quả `female model, medium shot, pale skin, old castle, grey sky.` hòa nhập hoàn toàn chủ thể vào lâu đài cổ với ánh sáng dịu vô hướng.
3. **Chiến lược "Từ khóa Cha" (`Parent Keywords`, `00:48:10`, `00:52:00`, `01:41:10–01:42:05`):**
   - `figure` (bao trùm cả người lẫn động vật/sinh vật, rộng hơn `character`) và `outfit` (chuẩn hóa mọi trang phục) giúp tạo **1 template duy nhất** dùng lại cho tự động hóa cả kênh.
   - Từ khóa ngữ cảnh mạnh như `old castle` tự động kéo toàn bộ nhân chủng/kiến trúc sang châu Âu; `grey sky` triệt tiêu nắng gắt tạo sáng dịu đều.
4. **Công thức "Dịch ngược Prompt" có Tiêu chí Nghiệm thu (`Reverse-Prompting`, `01:11:50–01:14:50`, `01:36:45–01:38:05`):**
   - Cấu trúc 4 phần gửi cho LLM đa phương thức (Gemini):
     > `phân tích ảnh, dịch ngược lại prompt tạo charactersheet tương tự áp dụng cho mọi nhân vật. tiêu chí nghiệm thu: khi dùng prompt bạn tạo ra lại được chính xác ảnh đầu vào.`
   - Sau đó chuyển phong cách sang điện ảnh siêu thực và **vệ sinh bỏ các thẻ cũ lỗi thời** (`8k photorealistic`, `--ar 21:9`).
   - Kết quả thu được bộ **Master Prompt Character Turnaround Sheet 6 cột** (khung ngang):
     - `Panel 1 (trái, rộng)`: chân dung ngực trở lên (`chest-up portrait`).
     - `Panels 2–5 (giữa)`: 4 góc toàn thân trực giao (`front`, `back`, `left profile`, `right profile`).
     - `Panel 6 (phải)`: 4 ô vuông cận cảnh macro (`[DETAIL_1_HEADWEAR]`, `[DETAIL_2_GLOVES_OR_HANDS]`, `[DETAIL_3_BELT_OR_WAIST]`, `[DETAIL_4_FOOTWEAR]`).
5. **4 Quy tắc sống còn khi dựng & QC Character Sheet (`01:34:05–01:36:45`, `02:01:25–02:07:35`):**
   - **Cấm dùng khung vuông (`1:1`) cho Turnaround Sheet nhiều cột:** Lần chạy `2048×2048` và `1536×1536` (`method = stretch`) trên Comfy Cloud đều làm các góc đứng bị ép chật và **sai giải phẫu** → bắt buộc dùng **khung ngang (landscape)**.
   - **Phân biệt đường Kích thước với đường Tham chiếu:** Nối `Load Image → Image Resize → Empty Latent Image` chỉ copy `width/height`, **không** đưa nhận diện nhân vật vào model — bắt buộc đấu vào cổng **Reference Conditioning** đúng cú pháp model.
   - **Luật Bất Đối Xứng & Thích ứng theo Model Video:** Nhân vật có trang phục/phụ kiện/vết thương bất đối xứng **bắt buộc có đủ cả `left profile` và `right profile`**. Ngoài ra, **`MiniMax H3`** cần các ô macro callout chi tiết để học bề mặt, trong khi **`Seedance`** thiên về tư duy đạo diễn tổng thể nên ưu tiên bố cục rõ ràng bao quát.
   - **QC tỷ lệ nhân vật bằng tỷ lệ đầu–thân (`head-to-body ratio`):** Đặt sát cạnh ảnh gốc và đo tỷ lệ đầu–thân thay vì nhìn cảm tính chiều cao (rất dễ bị giáp phồng hoặc giày thấp tạo ảo giác lùn).

---

### 4. Kỷ luật Vận hành ComfyUI, Đường dẫn Hệ thống & Phối hợp AI Agent

- **Vệ sinh đường dẫn tuyệt đối (cho cả ComfyUI, Pinokio lẫn Claude/AI Agent — `01:30:00–01:34:05`):** Cài gần thư mục gốc (`G:\pinokio`), **cấm khoảng trắng**, **cấm tiếng Việt có dấu**, chuẩn hóa bằng dấu gạch dưới `_` (tránh lỗi đọc trực tiếp khi Agent thực thi lệnh).
- **Quản trị độ bền Workflow & Môi trường Local:**
  - Ưu tiên **Core Nodes mặc định** (~3 khối / 7 node cốt lõi), tránh phụ thuộc custom node cá nhân dễ gãy khi sàn cloud hoặc ComfyUI cập nhật (`Pixaroma`, `Jjk-Nodes`).
  - Luôn rà soát và **tháo bỏ nhánh `Prompt Enhancement` / `System Prompt` ẩn** trong các template cộng đồng (tránh bị ghép ngầm chỉ dẫn style transfer làm hỏng prompt).
  - Bảo toàn metadata workflow nhúng trong ảnh PNG ComfyUI bằng cách **nén `.zip`/`.rar`** trước khi gửi qua ứng dụng chat.
  - Người làm sản xuất chuyên nghiệp nên duy trì **2 bản ComfyUI độc lập dùng chung 1 thư mục `models`** (tránh nhân đôi dung lượng ổ cứng như sandbox Pinokio và luôn có bản dự phòng khi `Update All` gặp sự cố).
- **Lộ trình Chi phí GPU thực dụng:** Tận dụng kho template chính chủ trên Comfy Cloud (`cloud.comfy.org`, mở xem/tải workflow **không bấm Run = 0đ**) → chạy sản xuất trên Cloud giá hợp lý (**RunningHub** hoặc **Google Colab Pro+** `\$49.99/tháng = 600 units`, chạy `A100-40GB` ở mức `5.4 units/giờ` ≈ `14.000đ/giờ`) thay vì đầu tư phần cứng 96GB VRAM (`300–500 triệu VNĐ`) quá sớm.

---

### 5. Điểm cần kiểm chứng & Đính chính kỹ thuật từ video

Để bảo đảm độ chính xác tuyệt đối trước khi đưa bất kỳ kỹ thuật nào vào quy trình sản xuất:
1. **Đính chính về `interpolation = nearest` (`02:04:45`):** Diễn giả gợi ý dùng `nearest` cho mọi trường hợp resize, nhưng về nguyên lý xử lý ảnh chuẩn, `nearest` gây răng cưa/vỡ khối (chỉ phù hợp pixel art hoặc binary mask). Thực tế nên dùng **`lanczos`** khi upscale và **`area` / `bicubic`** khi downscale; đồng thời đặt `method = keep proportion` thay vì `stretch` để tránh bóp méo tỷ lệ ảnh.
2. **Đính chính thêm về lỗi ảnh vỡ hạt trên Comfy Cloud (`01:50:30–01:58:30`):** Ngoài nguyên nhân thiếu node `ComfyUI-Krea2T-Enhancer` mà diễn giả chỉ ra, trên màn hình `01:50:30` còn thấy các thẻ placeholder **`[CHARACTER_DESCRIPTION]`, `[DETAIL_1_HEADWEAR]`... chưa được điền giá trị thật** và kích thước preview nhỏ `512×384`.
3. **Đính chính tên kỹ thuật / thông tin nhỏ trong lời nói:**
   - GPU 96GB VRAM kiến trúc Blackwell của NVIDIA là **RTX PRO 6000 Blackwell** (không phải "A6000 Blackwell", vì RTX A6000 Ampere là 48GB).
   - Tên nhà sáng lập Scale AI là **Alexandr Wang** (bỏ chữ `e`, không phải bỏ chữ `r`).
   - Tên miền thật của Comfy Cloud là **`cloud.comfy.org`** (không phải `comfycloud.org`).
   - Màn hình Google Colab (`02:08:30`) hiện banner mới *"Colab is now part of Google AI Plans"*, nên nhận định Colab tách hoàn toàn với gói AI của Google (như Veo Ultra) cần kiểm tra lại theo chính sách hiện hành.
4. **Tách riêng yếu tố không đưa vào quy chuẩn:** Các mẹo xoay vòng 10 email lấy lượt free, fake IP vùng Thổ Nhĩ Kỳ, nguồn mua tài khoản đầu tháng hay đánh giá chủ quan về cộng đồng Tây/Tàu đều là kinh nghiệm bên lề có rủi ro chính sách — **không đưa vào quy chuẩn vận hành của Studio**.

---

## PHẦN III. PHÂN TÍCH TÀI LIỆU `docs.txt` VÀ 3 ĐƯỜNG LINK

### 1. Khôi phục đầy đủ 3 đường link bị cắt ngắn trong `docs.txt`

File [`docs.txt`](file:///e:/Phim/Tài%20liệu%20làm%20phim%20mới/docs.txt) ban đầu bị cắt cụt đuôi bằng dấu `...` (do sao chép từ mô tả YouTube bị rút gọn). Qua đối chiếu nguồn mô tả công khai của F5AI Team, tôi đã **khôi phục chính xác 100% cả 3 đường link gốc**:

| STT | Nội dung trong `docs.txt` | Link đầy đủ đã khôi phục | Trạng thái truy cập trình duyệt sau khi đăng nhập (đã xác minh) |
|---|---|---|---|
| **1** | Mindmap nghiên cứu AI cập nhật liên tục (`https://miro.com/app/board/uXjVHO8apJ...`) | `https://miro.com/app/board/uXjVHO8apJw=/?share_link_id=819951639790` | **ĐÃ TRUY CẬP & TRÍCH XUẤT 100%** — Bảng **`F5 AI Fellowship`** (26 frames, đã tải xuất nguyên bản file CSV `111.9 KB` / 641 dòng và đọc toàn văn). Xem **Phần VI**. |
| **2** | Công cụ viết Prompt **Veo 3.1** (`https://notebooklm.google.com/noteboo...`) | `https://notebooklm.google.com/notebook/c1a8d702-70a7-42a3-a9a0-a379e4660aef` | **VẪN BỊ CHẶN XÁC THỰC (`accounts.google.com`)** — Tài khoản Google hiện tại (`binhsevenup@gmail.com`) mở được Link 3 nhưng Link 2 vẫn bị chuyển hướng đăng nhập (nhiều khả năng sổ tay Veo 3.1 yêu cầu tài khoản khác hoặc F5AI đã thu hồi quyền chia sẻ công khai). |
| **3** | Công cụ viết Prompt **Seedance 2.0 & Kling** (`https://notebooklm.google.com/noteboo...`) | `https://notebooklm.google.com/notebook/20f30d25-1720-4730-b458-e081d4866821` | **ĐÃ TRUY CẬP & TRÍCH XUẤT 100%** — Sổ tay **`🎞️ SD2`** (`8 nguồn · 20/04/2026`), đã lấy toàn bộ 8 nguồn nguyên văn + hỏi đáp trích xuất khung prompt và ví dụ song ngữ. *(Lưu ý kiểm chứng: thực tế 8 nguồn chỉ viết cho **Seedance 2.0**, hoàn toàn không có tài liệu về **Kling** như mô tả trong `docs.txt`.)* Xem **Phần VII**. |

*(Tài nguyên liên quan tìm thấy cùng bộ mô tả của F5AI Team: kho tài nguyên mã nguồn mở cho PC tại `https://huggingface.co/f5aiteam`.)*

> **Ghi chú về Link 2 (NotebookLM Veo 3.1):** Nếu bạn tự mở trực tiếp link `https://notebooklm.google.com/notebook/c1a8d702-70a7-42a3-a9a0-a379e4660aef` trên trình duyệt cá nhân và thấy nó yêu cầu quyền truy cập (`Request access`), chứng tỏ F5AI đã đóng công khai sổ tay này; còn nếu bạn có tài khoản Google khác mở được, chỉ cần dán nội dung nguồn hoặc báo tôi sau khi chuyển tài khoản trên tab trình duyệt.

### 2. Phân tích sâu kiến trúc quy trình ẩn sau `docs.txt`

Dù nội dung bên trong 3 link đang khóa đăng nhập, chính **cấu trúc phân tách công cụ và 3 bước sử dụng trong `docs.txt`** đã bộc lộ 4 nguyên lý thiết kế hệ thống rất đáng giá:

1. **Tách biệt RAG / Trợ lý Prompt theo Họ Mô hình Video (không dùng 1 prompt chung cho mọi engine):**
   - F5AI tách hẳn **`Veo 3.1`** sang 1 NotebookLM riêng và gộp **`Seedance 2.0 & Kling`** sang 1 NotebookLM riêng.
   - *Bản chất kỹ thuật:* `Veo 3.1` (Google DeepMind) mạnh về vật lý điện ảnh liền mạch, âm thanh bản địa (`native audio`) và điều khiển khung đầu–cuối (`Frame2Video`); trong khi `Seedance 2.0` & `Kling` tối ưu theo tư duy đa tham chiếu (`Reference2Video`), đa shot và kiểm soát nhịp chuyển động chi tiết. Dùng chung 1 cấu trúc prompt cho hai họ engine khác nhau sẽ làm giảm chất lượng đầu ra của ít nhất một bên.
2. **Bước 1 bắt buộc: Khớp Thời lượng Video với Dung lượng Hành động trước khi viết Prompt:**
   - Nguyên văn `docs.txt`: *"1. Nhập thời lượng video (nên căn khớp thời gian hành động diễn ra với độ dài video đầu ra)"*.
   - Đây là minh chứng độc lập trùng khớp hoàn toàn với **`15-Second Worthiness Test` (Credit-Guard `v7.4`)** của chúng ta: không bao giờ để thời lượng mặc định chạy trước rồi nhồi/độn hành động sau.
3. **Quy trình Đầu vào Tiếng Việt Chi tiết → Đầu ra Song ngữ Việt–Anh (Cổng QC Ngữ nghĩa trước khi tốn Credit):**
   - Bước 2 & 3 cho phép đạo diễn mô tả giàu sắc thái bằng tiếng Việt, nhận bản đối chiếu **song ngữ Việt–Anh** để **đọc kiểm nghĩa bằng tiếng Việt trước**, xác nhận đúng ý đồ rồi mới bôi đen phần tiếng Anh dán sang `Frame2Video` hoặc `Reference2Video`.
4. **Tách "Bản đồ Công cụ Động" (`Miro` — cập nhật liên tục) khỏi "Quy chuẩn Làm phim Cốt lõi":**
   - Công cụ và mô hình AI biến động theo tháng; dùng một bảng Radar động (như Miro hoặc Pinokio Discover) giúp theo dõi tiến hóa công nghệ mà **không làm nhiễu hay phá vỡ bộ luật sản xuất cốt lõi**.

---

## PHẦN IV. ĐÚC KẾT BÀI HỌC CHIẾN LƯỢC CHO STUDIO CHÚNG TA (`APEX DRIVE ANOMALY STUDIO v7.4` & `CINEMA CRITIC STUDIO`)

Đối chiếu trực tiếp với hệ thống sản xuất hiện tại của chúng ta (`v7.4`: Mode 4C Storyboard-to-Video 10s/15s, `ref_image_prompts.md` 3-View Sheet, `continuity_ledger`, `Credit-Guard`, `EP_06`/`EP_07` phim live-action khoa học viễn tưởng phương Tây), dưới đây là **8 bài học nâng cấp thực chiến** (được phân tầng theo chuẩn 3 cấp của Studio):

### A. Những điểm hệ thống `v7.4` của chúng ta ĐÃ ĐI ĐÚNG HƯỚNG (Được kiểm chứng độc lập)
1. **`Credit-Guard` & Khớp thời lượng theo hành động (`v7.4`):** Trùng khớp tuyệt đối với cả Bước 1 của `docs.txt` lẫn quy luật nội suy lũy tiến trong video.
2. **Chế độ `Mode 4C` (Storyboard-to-Video) khóa `Lighting` & `Composition`:** Video chứng minh `REF2V` nhanh nhưng dễ lỗi ở nhân vật phức tạp/vật lý khó, phải lên `FL2V` để khóa ánh sáng và bố cục — khẳng định kiến trúc Pha I (Storyboard Sheet) → Pha II (Video JSON) của chúng ta là hoàn toàn đúng đắn.
3. **Tách thông tin biến động khỏi Canon (`v7.1`) & Tone màu Tây (`5500K–6000K`):** Hoàn toàn đồng điệu với nguyên tắc không chạy đua tool và gu màu trầm-lạnh/trung tính thu hút khán giả phương Tây.

---

### B. 8 BÀI HỌC NÂNG CẤP CỤ THỂ CHO STUDIO CHÚNG TA

#### 1. [Nâng cấp `Step 2.5` — Series Canon] Bổ sung Góc Nghiêng Trái/Phải cho Nhân vật Bất Đối Xứng & Chuẩn hóa Khung Ngang
- **Lỗ hổng hiện tại:** Trong [`ref_image_prompts.md`](file:///e:/Phim/.agents/skills/apex-drive-anomaly-studio/references/ref_image_prompts.md), `char_lucy` (túi đeo chéo một bên, đồng hồ tay trái), `char_desmond` (vòng da tay phải, đồng hồ tay trái, móc khóa bên hông) và các `char_commander_*` hiện chỉ dùng **3-View Sheet (`Front + Back + Close-Up`)**, thiếu 2 góc nghiêng (`Left Profile` & `Right Profile`). Đây là nguồn gốc ngầm làm tăng tỷ lệ lỗi đảo bên/đảo phụ kiện khi chạy sang video.
- **Bài học áp dụng:**
  - Với mọi nhân vật `[NEW]` từ các tập sau có **trang phục/phụ kiện/vết thương bất đối xứng** (hoặc khi cần refine ref), cân nhắc mẫu **5-View / 6-Panel Turnaround ngang (`16:9` hoặc `21:9`, tuyệt đối không dùng `1:1`)**: `Chest-Up Portrait + Front + Back + Left Profile + Right Profile` (+ cột `4 Macro Detail Callouts` nếu chạy trên model chuộng tiểu tiết như `MiniMax H3`, còn chạy trên `Seedance` giữ 4–5 view sạch sẽ).
  - Tích hợp **QC tỷ lệ đầu–thân (`head-to-body ratio`)** vào `Step 3.0 Visual Truth Audit` và `group_scale_epXX` thay vì ước lượng chiều cao bằng mắt thường.

#### 2. [Nâng cấp `Mode 4C / Render QC` — Universal] Bổ sung Nhánh Cứu Clip Thứ 3: `Mid-Clip Frame Rescue`
- **Lỗ hổng hiện tại:** Sau khi rà bảng duyệt `0.5s` (`make_review_sheet.py`), quy trình hiện mới chia 2 nhánh: *cắt ngắn cứu dựng* hoặc *làm lại toàn bộ từ Storyboard Sheet*.
- **Bài học áp dụng:** Bổ sung nhánh **`Mid-Clip Rescue (Capture → Still Enhance → Continue)`**:
  - Khi một clip 10s/15s **đạt chuẩn từ `0s–5s` nhưng bắt đầu lỗi/trôi nhân vật từ giây 5**, dùng `ffmpeg` trích đúng frame sạch cuối cùng ngay trước điểm lỗi (`NNNr_t045.png`) → **tăng nét/upscale ở dạng ảnh tĩnh** → dùng làm ảnh neo chạy nối tiếp nửa sau thay vì bỏ phí toàn bộ clip (tiết kiệm ~40–50% credit render).

#### 3. [Nâng cấp Prompting & Audit Gate — Universal] Kiểm soát "Xung đột Từ khóa Cỡ Cảnh" & Quy trình `Ablation Test`
- **Vấn đề thường gặp:** Nhồi quá nhiều mô tả vi mô khuôn mặt (`visible skin pores, eye catchlights, freckles, focus on eye`) vào các shot **Medium Shot / Wide Shot** dễ kích hoạt xung đột từ khóa, khiến model tự kéo camera cận mặt và làm nhân vật tách rời hậu cảnh.
- **Bài học áp dụng:**
  - **Luật Phân tầng Chi tiết theo Cỡ Cảnh:** Giữ mô tả micro-detail (lỗ chân lông, đồng tử, tàn nhang) cho **Close-Up / Portrait / Ref Sheet**; ở **Medium / Wide Shot** trong `storyboard_sheet_XX.md`, ưu tiên khóa cỡ cảnh phổ biến (`medium shot`, `wide shot`), tiết giảm đặc tả vi mô ở mắt/da để bảo toàn hòa trộn chủ thể–bối cảnh.
  - **Kỷ luật Debug 1 biến (`Ablation Test`):** Khi 1 ảnh/sheet/video lỗi không rõ nguyên nhân, giữ cố định seed & thông số, chỉ gỡ/đổi **đúng 1 cụm từ khóa** và kiểm tra lỗi chính tả trước khi sửa dây chuyền.
  - **Cảnh giác Placeholder Leak:** Nhìn bài học demo lỗi trên Comfy Cloud (`[CHARACTER_DESCRIPTION]` chưa thay giá trị), tiếp tục duy trì chặt gate `META LEAK` của `v7.4` và bổ sung kiểm tra dấu ngoặc vuông `[...]` chưa điền trong mọi prompt ảnh.

#### 4. [Nâng cấp Kiến trúc Xuất Bản — Universal] Bộ Chuyển Ngữ Prompt Theo Họ Model Video (`Engine Adapters`) + Dòng Soi Nghĩa Tiếng Việt
- **Bài học từ `docs.txt` + Video:** `Veo 3.1`, `Seedance 2.0/Kling`, và `MiniMax H3` phản ứng tốt nhất với các định dạng đầu vào khác nhau (cả về bố cục prompt lẫn mật độ chi tiết trên Character Sheet).
- **Áp dụng cho Studio:**
  - Giữ **1 Nguồn Sự Thật duy nhất** (`kb_XX.md` + `edit_plan.json` + `storyboard_sheet_XX.md`).
  - Ở bước xuất prompt video cuối cùng, chuẩn bị **Adapter theo từng engine đích** (ví dụ: `Seedance 2.0` dùng `@001sb` + `timed_beats` JSON; `Veo 3.1` ưu tiên `Frame2Video` liên mạch + native audio; `MiniMax H3` cắt clip `<8s` + First Frame + macro ref sheet).
  - Cân nhắc xuất kèm **1 dòng tóm tắt nhịp hành động bằng tiếng Việt** bên trên khối JSON/English prompt để Showrunner duyệt nghĩa trong 5 giây trước khi bấm render (học tinh thần song ngữ kiểm nghĩa của `docs.txt`).

#### 5. [Nâng cấp Đạo Diễn / Routing — Universal] Phân Luồng Lai `REF2V` vs `Mode 4C / FL2V` & Kỹ thuật Che Lỗi Đám Đông
- **Bài học áp dụng:**
  - Với các cảnh đơn giản (1–2 nhân vật, bối cảnh rõ, không có tương tác vật lý phức tạp), có thể chạy nhanh theo nhánh nhẹ (`Direct / REF2V`) thay vì ép dựng storyboard phức tạp cho 100% cảnh.
  - Bắt buộc đẩy qua **`Mode 4C` / `FL2V`** ngay khi rơi vào 1 trong 3 điều kiện: (a) cần khóa cứng **`Lighting` & `Composition`**; (b) tương tác vật lý khó / ≥3 thực thể; (c) trang phục/đạo cụ hiếm data huấn luyện.
  - Với các đại cảnh có lực lượng đông đảo (`unit_trooper_*` / đám đông), kết hợp quy tắc `≤2 readable identities` với **chuyển động máy quay mượt liên tục** (tracking/drone/pan) — tránh cú máy đứng im tĩnh lâu lộ lỗi mặt nền.

#### 6. [Nâng cấp Chi Phí & Tự Động Hóa Ảnh — ADA & Studio] Đánh giá Tích hợp 1 Model Ảnh Nguồn Mở (`Krea 2`) + Công cụ `RMBG-2.0`
- **Cơ hội trực tiếp cho ADA:** Vì **Apex Drive** là phim **live-action phương Tây siêu thực**, **`Krea 2` (`INT8`/`FP8` + `ComfyUI-Krea2T-Enhancer`)** là ứng viên cực sáng giá để tự chủ sinh ảnh bối cảnh/storyboard/asset chất lượng điện ảnh phương Tây với chi phí siêu thấp (chạy trên RunningHub / Google Colab `A100` / máy local `≥12–16GB VRAM`), tránh phụ thuộc 100% vào công cụ đóng dễ tốn phí hoặc tự "bịa đồ" (như demo Nano Banana ở `01:51`).
- Kèm theo là **`RMBG-2-Studio`** (Pinokio) để tách nền đạo cụ/nhân vật hàng loạt phục vụ dựng bảng `props_epXX_grid` hoặc `group_scale_epXX` cực nhanh mà hầu như không tốn VRAM.
- *Lưu ý triển khai:* Luôn test **Core-node workflow sạch**, kiểm tra & xóa bỏ các nhánh `Prompt Enhancement` ẩn, dùng **2K** làm chuẩn thao tác, và kiểm tra kỹ **License thương mại** trước khi chọn model cho bản phát hành chính thức.

#### 7. [Nâng cấp Vệ Sinh Hệ Thống Ngay Lập Tức — Workspace Hygiene] Chuẩn hóa Đường Dẫn Không Dấu, Không Khoảng Trắng
- **Quan sát thực tế ngay trong `e:\Phim`:** Hiện workspace đang có các thư mục chứa tiếng Việt có dấu và khoảng trắng như `E:\Phim\Tài liệu làm phim mới`, `E:\Phim\EP_06\storyboard 4A`, `E:\Phim\EP_06\APEX 06`.
- **Bài học áp dụng:** Chuẩn hóa mọi thư mục mới tạo bằng **chữ không dấu + dấu gạch dưới `_`** (ví dụ `tai_lieu_lam_phim_moi`, `storyboard_4a`, `apex_06`), vừa tránh lỗi đường dẫn trên Python/FFmpeg/ComfyUI/Pinokio, vừa giúp AI Agent thao tác CLI trực tiếp trơn tru 100% không phải copy trung gian. Khi chia sẻ ảnh PNG xuất từ ComfyUI để tái sử dụng workflow, bắt buộc nén `.zip`.

#### 8. [Nâng cấp Tư Duy Quản Trị Sản Xuất — Universal] Kỷ luật Chống "FOMO Công Cụ" & Quy Trình `Reverse-Prompting`
- **Chống chạy đua công cụ (`Mature Ecosystem > Shiny New Model`):** Học tinh thần quyết đoán của Bruce To khi chủ động bỏ qua `MOSS-Image` để khóa combo `Krea 2 → H3` ra sản phẩm thật. Studio của chúng ta giữ nguyên tắc: **khóa dây chuyền sản xuất mượt cho `EP_06` / `EP_07` trước**; chỉ đưa model mới vào pipeline khi có bài benchmark A/B chứng minh vượt trội rõ về **chất lượng cốt lõi, tốc độ hoặc chi phí**.
- **Nhân bản thành công bằng `Reverse-Prompting` + `Từ khóa Cha`:** Mỗi khi tìm được một tấm ảnh/ref/storyboard đạt chuẩn nghệ thuật cao, dùng ngay công thức 4 bước (`Phân tích ảnh → Dịch ngược → Tổng quát hóa bằng Từ khóa Cha figure/outfit/[PLACEHOLDER] → Tiêu chí nghiệm thu tái tạo ảnh gốc`) để biến một lần thành công ngẫu nhiên thành **tài sản template tái sử dụng cho cả series**.

---

## PHẦN V. CÂU NHỚ NHANH & HÀNH ĐỘNG ĐỀ XUẤT TIẾP THEO

> **Câu nhớ nhanh đúc kết từ buổi học (bổ trợ cho `v7.4`):**
> **Đường dẫn sạch — Chọn hệ chín muồi — Khóa ảnh đầu (2K, ngang, đủ 2 góc nghiêng khi bất đối xứng, không xung đột từ khóa) — Video ngắn vừa sức (`REF2V` đi nhanh, `FL2V` khóa sáng & bố cục) — Hỏng giữa chừng thì chụp frame sạch tăng nét nối tiếp — Tách prompt theo họ engine & tách radar tool khỏi luật gốc.**

### Đề xuất 3 bước hành động tiếp theo (chờ bạn chốt):
1. **Mở khóa 3 link Miro & NotebookLM:** Nếu bạn muốn tôi phân tích sâu nốt nội dung bên trong bảng Mindmap Miro và 2 sổ tay NotebookLM (`Veo 3.1` + `Seedance 2.0 & Kling`), bạn chỉ cần đăng nhập Miro & Google trên cửa sổ trình duyệt rồi nhắn lại để tôi tiếp tục thu thập ngay.
2. **Chọn bài học để tích hợp vào phiên bảo trì skill `v7.5` (nếu muốn):** Đề xuất ưu tiên 3 hạng mục nhẹ nhưng hiệu quả cao nhất: (a) Quy tắc `Mid-Clip Frame Rescue` trong `make_review_sheet.py` / quy trình QC; (b) Luật chống `Keyword Conflict` cỡ cảnh & `Asymmetry Left/Right Profile` cho nhân vật mới; (c) Bổ sung `Engine Adapters` (Veo 3.1 vs Seedance 2.0/Kling vs H3) trong tài liệu tham khảo `cinema-critic-studio`.
3. **Thử nghiệm A/B `Krea 2` cho 1 cảnh `EP_07`:** Nếu muốn giảm chi phí tạo ảnh/storyboard hệ phương Tây, có thể chạy 1 bài test so sánh `Krea 2 (2K, INT8 + Enhancer)` với công cụ hiện tại trên cùng 1 khung cảnh của `EP_07`.

---

## PHẦN VI. PHÂN TÍCH CHUYÊN SÂU MIRO MINDMAP — `F5 AI Fellowship` (ĐÃ ĐỌC NGUYÊN BẢN 641 DÒNG CSV)

Bảng Miro `F5 AI Fellowship` (`26 frames`, 111.9 KB dữ liệu văn bản) không chỉ là danh sách công cụ mà là một **bản đồ tri thức 4 tầng** của Bruce Ta / F5AI: **(1) Điện ảnh & Quy trình làm phim AI → (2) Kỹ thuật Prompt & Context Engineering cho Agent → (3) Bản chất kỹ thuật Diffusion/ComfyUI → (4) Radar mô hình AI mới**. Dưới đây là các mảng kiến thức đắt giá nhất đã trích xuất trực tiếp từ CSV gốc:

### 1. Kiến trúc Làm phim AI 5 Cấp độ & Hệ thống Nhận diện Thị giác 6 Trụ cột (`Visual System`)
- **3 Sai lầm biến 1 bộ phim AI thành 1 video AI:** `(1) Xác định sai trọng tâm` — `(2) Chưa lựa chọn đúng công cụ phù hợp` — `(3) Chưa có bộ workflow làm nghề`.
- **Châm ngôn trọng tâm:** *"Nếu không tư duy như đạo diễn thì cả đời chỉ là công nhân tạo rác AI"* · *"AI không thể thay bạn suy nghĩ. Nó chỉ khuếch đại suy nghĩ của bạn hoặc phơi bày sự thiếu suy nghĩ của bạn."*
- **6 Trụ cột của `VISUAL SYSTEM` (phải khóa trước khi chạy footage hàng loạt):**
  1. `A. Character Design`: Khuôn mặt, Tỉ lệ cơ thể, Tóc, Makeup, Costume, Props, Expression range.
  2. `B. Environment Design`: Architecture, Layout, Background layers, Vegetation, Weather, Time of day.
  3. `C. Lighting Design`: Key, Fill, Rim, Practical, Volumetric light, Atmospheric fog.
  4. `D. Color Script`: Tone màu từng scene, Emotional palette, Contrast level, Saturation control.
  5. `E. Texture & Material`: Skin, Fabric, Metal, Wood, Stone, Water, Dust, Fog.
  6. `F. Cinematic Style`: Film look, Camera realism, Depth of field, Motion blur, Grain, Compression feel.
  *(Ghi chú linh hoạt rất hay trên bảng: "thực tế có những dự án bạn hoàn toàn có thể storyboard thô trước khi khóa character sheet".)*
- **Phân tầng 5 Cấp độ Thiết kế Phim:**
  - `Level 1 — Chiến lược`: Thiết kế trải nghiệm tổng thể (genre, pacing, emotional arc, visual identity).
  - `Level 2 — Cấp Cảnh (Scene)`: Mục tiêu, cảm xúc, cao trào, visual motif của từng cảnh.
  - `Level 3 — Cấp Shot`: Shot size, angle, movement, duration, transitions → Shotlist (`"Để tạo ra trải nghiệm đó, tôi thực sự cần sản xuất những shot nào?"`).
  - `Level 4 — Cấp Frame`: Composition, placement, eyeline, lighting direction, Foreground/Midground/Background layering.
  - `Level 5 — Thực thi sản xuất`: Biến storyboard thành footage, review playback, lặp sửa/lặp nối shot.
- **Nhịp độ phân bổ độ dài clip tham chiếu:** Storyboard beats cho `dialogue/reaction` · `6–12s` cho hành động · `12–15s` cho sequence phức tạp hoặc multi-shot.

### 2. Kỹ thuật Đột phá #1 trên Miro: `DEPTH-ONLY STORYBOARD MODE` (`3×3 Depth Map Storyboard`)
Đây là một trong những kỹ thuật sản xuất phim AI sắc sảo nhất trên toàn bộ bảng Miro:
- **Nguyên lý cốt lõi:** Storyboard màu thông thường nhồi cả màu sắc, ánh sáng, texture, phong cách vào cùng một ảnh → mô hình tạo ảnh dễ bị "quá tải mục tiêu" (vừa giữ mặt, vừa giữ màu, vừa dựng bố cục). **Depth-Map Storyboard** loại bỏ toàn bộ màu/ánh sáng/texture và **chỉ khóa thuần túy hình học không gian**: *vị trí máy quay, tỷ lệ chủ thể, tiền–trung–hậu cảnh, silhouette và quan hệ không gian (`White = nearest, Black = farthest`)*.
- **Quy trình 3 bước khép kín:**
  1. **`Convert 2 depth map`**: Lấy 1 ảnh Style/Visual Reference chuẩn (`IMAGE 1`), trích xuất bản đồ độ sâu tuyến tính xám (`IMAGE 2`, xóa hết màu/texture/bóng đổ/ánh sáng/viền nét).
  2. **`DEPTH-ONLY STORYBOARD MODE` (System Prompt 8 Pha chuẩn hóa)**: Sinh 1 tấm lưới `3×3` gồm **9 shot liên hoàn** chỉ bằng bản đồ độ sâu, theo đúng kịch tính 9 nhịp điện ảnh:
     `1. Establishing Wide → 2. Movement/Intention → 3. Discovery/POV → 4. Reaction → 5. Preparation → 6. Insert Detail → 7. Main Action → 8. Consequence → 9. Resolution Wide`
     *(Đi kèm Phase 4 Continuity, Phase 5 Cinematic Depth Layering — foreground occlusion, OTS silhouettes, frames within frames, leading depth lines — và Phase 8 gồm 14 điều kiện tự kiểm QC trước khi xuất ảnh, tuyệt đối không chữ/nhãn/màu RGB.)*
  3. **Hội tụ 3 luồng tách bạch vào `Seedance 2.0`**:
     - **Ảnh Visual Reference gốc** → kiểm soát *phong cách, màu sắc, ánh sáng, chất liệu*.
     - **Bảng Depth-Map Storyboard** → kiểm soát *máy quay, góc máy, bố cục, chiều sâu không gian*.
     - **Bảng Character Sheet** → kiểm soát *nhận diện khuôn mặt & trang phục*.

### 3. Kỹ thuật Đột phá #2 trên Miro: `Character Sheet Ultimate` với Thủ thuật **Che Mặt Hình Oval Xám (`Gray Oval Face Mask`)**
- Bố cục ngang 3 panel bằng nhau trên nền trắng sạch, ánh sáng studio dịu, viền đen mảnh:
  - **Left Panel**: Ảnh thẻ/Passport (`Head and shoulders only`, chính diện hoàn hảo, biểu cảm trung tính, không méo phối cảnh).
  - **Center Panel**: Toàn thân đứng thẳng chính diện (`Full body frontal`) — **CHE KÍN TOÀN BỘ KHUÔN MẶT BẰNG 1 HÌNH OVAL MÀU XÁM PHẲNG ĐẶC (`plain solid opaque gray oval`)**, giữ nguyên toàn bộ tóc xung quanh, không vẽ mắt/mũi/miệng/bóng khuôn mặt.
  - **Right Panel**: Toàn thân nhìn từ sau lưng (`Full body rear view`), giữ đúng tỷ lệ với panel giữa.
- **Tại sao thủ thuật Oval Xám lại cực thông minh về mặt kỹ thuật AI?** Trong một ảnh 3-view, khuôn mặt trên hình toàn thân chỉ chiếm diện tích pixel rất nhỏ và thường bị méo/nhòe nhẹ. Khi đẩy vào model video (như Seedance 2.0), cơ chế attention có xu hướng trộn lẫn mặt nét ở panel cận với mặt mờ ở panel toàn thân gây tụt độ giống. **Che mặt bằng oval xám phẳng buộc mô hình lấy 100% nhận diện khuôn mặt duy nhất từ ảnh Passport cận cảnh (Left Panel) và 100% tỷ lệ cơ thể/trang phục từ panel toàn thân (Center/Right Panel)!**

### 4. Kỹ thuật Đột phá #3 trên Miro: `Seedance Cinematic Audition Prompt-Writer Agent` (Thử Vai Diễn Xuất Trước Khi Quay!)
- **Triết lý vàng từ bảng Miro:** *"Bảng mô tả nhân vật chỉ cho bạn thấy nhân vật AI **trông như thế nào**, chứ không cho bạn thấy **khả năng diễn xuất** của chúng... Mục tiêu không chỉ là làm cho nhân vật trông nhất quán, mà là tìm ra cách họ **di chuyển, nói chuyện, phản ứng và thể hiện** trước khi tạo ra các cảnh quay thực tế."*
- **Quy trình 7 bước Casting & Screen-Test (`< 3500 ký tự` cho Seedance 2.0):**
  1. `STEP 1 — CASTING READ`: Đọc Character Sheet như Đạo diễn tuyển vai (*thần thái, vết thương nội tâm, lớp mặt nạ bên ngoài, quan hệ với quyền lực, chất giọng & phong cách chuyển động tự nhiên*).
  2. `STEP 2–3 — ROLE OPTIONS & AUDITION PURPOSE`: Chọn 1 trong 3–6 tuyến vai và khóa bộ 6 biến diễn xuất (`Objective, Obstacle, Tactic, Emotional Shift, Subtext, Casting Note`).
  3. `STEP 4 — AUDITION LINES`: Viết 3 câu thoại ngắn giàu ẩn ý (subtext), ngụ ý có người đối thoại ngoài khung hình, chừa khoảng lặng trước/sau lời nói — **cấm giọng trailer, cấm exposition giải thích lore**.
  4. `STEP 5 — VOICE TRIGGERS` (**Công thức đạo diễn giọng nói cực đắt giá**): Không dùng 1 cảm xúc phẳng (`"angry"`, `"sad"`) mà trộn tối đa **3 lực cảm xúc ngắn cách nhau bằng dấu phẩy** (VD: `authoritative, grief, controlled` · `exhausted, tender, restrained` · `cold, afraid, calculated`).
  5. `STEP 6–7 — FINAL AUDITION PROMPT` với 3 luật cứng:
     - **`Role Reset Rule` & `Divergence Rule`**: Đổi tuyến vai phải dựng lại logic diễn xuất từ đầu, không sửa câu chữ nông.
     - **`Expressive Delivery Rule`**: Bắt buộc có tối thiểu **1 điểm nhấn biểu cảm giọng nói** (*stutter, broken start, vocal crack, breathy hesitation, whispered threat, clipped interruption, sudden quiet laugh*) + **vi diễn xuất hình thể** (*blinking, gaze shifts, jaw tension, slight head tilt, looking away then back*) + **kết thúc mở chưa giải tỏa (`unresolved ending`)**, cấm diễn lố/melodrama/tạo dáng pose.

### 5. Kỹ thuật Context Engineering, Compaction & 9 Kỹ năng Prompt (Claude Team) cho Vận hành Đa Agent
- **Chuyển dịch từ Prompt Engineering → Context Engineering → Agent Engineering** (trích dẫn `anthropic.com/engineering/effective-context-engineering-for-ai-agents`):
  - **Vùng thông minh (`The Smart Zone` ~40% context window) vs Vùng suy thoái (`The Dumb Zone`)**: Càng nhồi nhiều lịch sử chat, AI càng dễ ảo giác (`Hallucination`), nịnh bợ (`"You're absolutely right"`), kém tái lập (`less Reproducible`) và sinh nợ kỹ thuật (`Brownfield / Technical Debt`).
  - **Thứ tự mức độ nguy hại của lỗi Context:** `1. Thông tin sai (Incorrect)` > `2. Thiếu thông tin (Missing)` > `3. Quá nhiều nhiễu (Too much Noise)`.
  - **4 trục tối ưu Context:** `Correctness — Completeness — Size — Trajectory`.
  - **`Frequent Intentional Compaction` + `Sub-Agents`**: Đẩy các bước đọc/nghiên cứu nặng sang **Sub-Agent** để bảo vệ context sạch & có cấu trúc cho **Parent Agent**; tách luồng việc lớn thành **3 pha độc lập (`Research → research.md` → `Planning → plan.md` → `Implementation`)**, mở phiên mới (`Refresh Context`) thay vì cãi qua lại đến cạn bộ nhớ.
  - **Cấu trúc hóa & Tối ưu Token:** Dùng **XML/Markdown** phân ranh rõ ràng, dùng **JSON** cho tự động hóa, tận dụng **Prompt Caching**, **Semantic Chunking (`BREAK`)**, **Parameterized Prompt** (`CHARACTER = ... / ENV = ... / LIGHT = ...`), triết lý **`no slop` ("không rác")**, và lặp lại chỉ dẫn trọng yếu ở prompt rất dài.
- **9 Kỹ năng cốt lõi theo quan điểm Claude Team:** `(1) Lập trình bằng ngôn ngữ tự nhiên`, `(2) Viết chính xác không mơ hồ`, `(3) Conceptual Engineering` *(phân rã khái niệm trừu tượng như "cinematic" thành thông số kiểm chứng được)*, `(4) Creating Evals with a scientific mindset`, `(5) Product thinking`, `(6) Stress/Edge-case Testing`, `(7) Hiểu bản chất LLM`, `(8) Tổng hợp & sửa Failure Modes`, `(9) Scalability trên đa dạng đầu vào`.

### 6. Radar Mô hình Video/Audio & ComfyUI Nâng cao trên Miro (Lưu trữ ở tầng Radar Động)
- **Hệ sinh thái Video mới đáng theo dõi:**
  - **`Wan 2.2`**: Kiến trúc **Dual Transformer** (model `high-noise` lo bố cục & cấu trúc thô → bàn giao chính xác tại mốc **`87.5%` timesteps** sang model `low-noise` tinh chỉnh texture/chi tiết); có **`Wan2GP`** chạy cho máy cấu hình yếu & hướng dẫn train LoRA `<\$5`.
  - **`BERNINI`** (ByteDance — `bernini-ai.github.io`, `arxiv.org/pdf/2605.22344`): *Latent Semantic Planning for Video Diffusion* (`SA3D RoPE`), dùng system prompt chuyên biệt theo tác vụ (như `RV2V`), có **`lora obscura`** để xóa vật thể khỏi video.
  - **`SCAIL 2`**: Chuyển động & thay thế nhân vật tương tác 2 người, đổi trang phục/người mẫu trong video, chuyển động video dài không giới hạn độ dài.
  - **`LTX 2.3`** (kèm LoRA edit đa năng), **`Kiwi Edit`** (chỉnh sửa video miễn phí kiểu Omni Kling 3), **`CogVideoX1.5-5B`** (lan truyền texture từ keyframe đã sửa xuyên suốt chuỗi video, phục hồi/tô màu vượt FlashVSR).
- **Audio / Music:** ByteDance `All in one - TTS`, **`MIDI Muscriptor`** (tách âm thanh ra từng track MIDI nhạc cụ riêng biệt).
- **Nhóm Node quản trị Workflow ComfyUI chuyên sâu (`Comfy Advanced`):** `Fast Groups Muter/Bypasser (rgthree)`, `Context Switch (rgthree)`, `Switch (Any) - Impact-Pack`, `INT Constant (KJNodes)` (đổi cấu hình toàn workflow từ 1 nút), `Florence 2` (auto-caption cho upscaler), `Open Pose Studio`, `4xNomos8k_atd_jpg`, các app đóng gói sẵn trên RunningHub (Tăng nét `Uni Balance` / `4x Ultra Sharp`, Sửa giải phẫu tay, Faceswap LoRA).

---

## PHẦN VII. PHÂN TÍCH CHUYÊN SÂU NOTEBOOKLM `🎞️ SD2` (SEEDANCE 2.0)

### 1. Kiểm chứng thực tế nội dung sổ tay (`8 nguồn · 20/04/2026`)
- **Phát hiện kiểm chứng quan trọng:** Dù `docs.txt` ghi nhãn link này là `Seedance 2.0 & Kling`, toàn bộ **8 nguồn bên trong sổ tay `🎞️ SD2`** đều chỉ tập trung vào **Seedance 2.0** (gồm 2 ảnh hướng dẫn nền tảng + 6 kịch bản mẫu 15 giây thuộc 6 thể loại: `Animation`, `Commercial`, `Fashion`, `Motion Design`, `UGC`, `Videogame`). Không có tài liệu so sánh với **Kling** và không định nghĩa tách bạch `Frame2Video` vs `Reference2Video`.

### 2. Bộ quy chuẩn Prompt `Seedance 2.0` rút ra từ 8 nguồn gốc
1. **Tư duy cốt lõi — "Đạo diễn kịch bản, KHÔNG viết chú thích (Caption)":** Seedance 2.0 xử lý tới **tối đa 15 tài sản đa phương thức** (văn bản, ảnh, video, âm thanh) trong 1 lần chạy và dùng cú pháp **`@(img1)`** để neo trực tiếp đối tượng/sản phẩm trong mạch câu văn (minh chứng ở `UGC.txt`: `She holds the @(img1) (LUNA Aurora Serum bottle) up to the camera`).
2. **Khung cấu trúc chuẩn 5 thành phần (`Bulletproof Framework`):**
   `Subject + Action + Camera + Style + Constraints`
   - **`Subject`**: Độ tuổi, trang phục, biểu cảm, tư thế cụ thể.
   - **`Action`**: Bắt buộc viết ở **thì hiện tại (present tense)** và tuân thủ luật **MỘT hành động chính cho mỗi shot (`One primary movement per shot`)** — cấm nhồi nhiều chuyển động tranh chấp trong 1 cú máy.
   - **`Camera`**: Khóa cỡ cảnh (`wide`, `medium`, `close-up`) và chuyển động máy (`dolly-in`, `pan`, `orbit`, `handheld`, `Steadicam`).
   - **`Style`**: Ánh sáng, phân màu (`color grading`), bầu không khí, độ chân thực/không hoàn hảo có chủ đích (VD: `UGC.txt` chủ động yêu cầu *"slightly imperfect — natural phone quality, not color graded, no ring light, direct from phone mic"* để đạt độ thật tối đa).
   - **`Constraints`**: Ràng buộc chống lỗi bắt buộc (`maintain consistent facial features`, `steady motion`, `no visual distortion`, `exact product details matching @(img1)`).
3. **6 Mẫu ngôn ngữ dàn dựng nhịp điệu (Pacing Grammars) trong 15 giây từ 6 file mẫu:**
   - **`Commercial.txt` (Single Unbroken Continuous Shot + Audio-Driven Cut-in/Cut-out):** 1 cú Steadicam duy nhất đi xuyên 5 không gian qua các khung cửa/tấm vải không cắt cảnh; **âm thanh đóng vai trò công tắc chuyển thế giới** (đeo tai nghe → nhạc bật & không gian biến đổi; tháo tai nghe → nhạc tắt đột ngột nhường chỗ cho tiếng gió và xe cộ).
   - **`Videogame.txt` (Cung bậc điện ảnh sử thi):** `Wide Establishing → Tilt-up tiết lộ quy mô (tượng vua đổ) → Bùng năng lượng/Va chạm → Fast Combat Cuts → Slow-motion giữa không trung → Đại cảnh đường chân trời → Extreme Close-Up 1 giọt nước mắt ánh sáng → Cắt đen hiện tiêu đề`.
   - **`Animation.txt` (Tương phản ánh sáng theo cảm xúc):** Ánh sáng tối u ám (`moody green/purple`) cho cảnh ngầu đối lập hoàn toàn với ánh sáng `bright pastel` cho montage hài hước.
   - **`Fashion.txt` (Mixed Media + Split Screen theo nhịp nhạc):** Ghép cảnh quay thực với lớp đồ họa cắt giấy/vẽ tay phản ứng trực tiếp theo chuyển động người mẫu + chia 4 màn hình 4 bối cảnh 4 bảng màu cùng nhảy 1 nhịp.
   - **`Motion Design.txt` (Biến đổi theo xung nhịp `Pulse`):** Xung 1 → Xung 2 → Xung 3 → Giữ tĩnh 1 nhịp trong im lặng (`holds for one beat in silence`) → Bùng sáng logo.
   - **`UGC.txt` (Jump Cuts tự nhiên & Nhịp thoại đời thực):** Chuỗi jump-cut thay đổi nhẹ góc/cự ly như dựng từ nhiều take thật + lời thoại tự nhiên có ngập ngừng và tiếng cười.
4. **Định dạng đầu ra song ngữ chuẩn thực chiến:** Luôn tách rõ **Phần 1: English Prompt chuẩn 5 khối** (kèm mốc thời gian `0–5s`, `5–10s`) và **Phần 2: Phân tích tiếng Việt theo từng Beat** để đạo diễn duyệt nhịp trước khi render.

---

## PHẦN VIII. 5 ĐỘT PHÁ NÂNG CẤP BỔ SUNG CHO STUDIO CHÚNG TA (TỪ MIRO + `SD2`, GHÉP NỐI VỚI 8 BÀI HỌC TỪ VIDEO)

Tổng hợp chéo **Video `Clb_-_Krea_2.mp4` + Miro `F5 AI Fellowship` + NotebookLM `🎞️ SD2`**, dưới đây là **5 đòn bẩy nâng cấp mới** bổ sung trực tiếp vào bộ 8 bài học ở Phần IV để hoàn thiện phiên bản tiếp theo của studio (`v7.5` & `cinema-critic-studio`):

| # | Đột phá học được từ Miro & `SD2` | Điểm chạm trực tiếp với Studio hiện tại (`v7.4`) | Đề xuất áp dụng cụ thể |
|---|---|---|---|
| **9** | **Thủ thuật `Gray Oval Face Mask` trong `Character Sheet Ultimate`** | `ref_image_prompts.md` hiện để lộ mặt nhỏ độ phân giải thấp trên hình toàn thân `Front View`, dễ gây trộn nét/nhòe mặt với ảnh `Face Close-Up` khi đưa vào Seedance 2.0. | Giữ `Left/Right Profile` cho nhân vật bất đối xứng, đồng thời **thử nghiệm A/B phiên bản che mặt bằng oval xám phẳng trên hình toàn thân** đối với các nhân vật hay bị trôi mặt khi render video. |
| **10** | **Bước `Step 2.75: Character Screen-Test / Audition` & Luật `3-Force Voice Trigger`** | Pipeline hiện nhảy thẳng từ ảnh tĩnh `Step 2.5` → Kịch bản → 40–60 clip video mà chưa kiểm thử "diễn xuất & giọng nói" của nhân vật `[NEW]`; chỉ dẫn thoại trong `Mode 4C` còn thiên về trạng thái đơn. | Với mỗi nhân vật chủ chốt `[NEW]` (như chỉ huy phe mới ở `EP_07+`), chạy **1 clip Screen-Test 10s** khóa cách họ chớp mắt, đổi ánh nhìn và chất giọng; áp dụng chuẩn **Voice Trigger trộn 2–3 lực cảm xúc** (VD: `exhausted, guarded, tender`) + **1 vi biểu cảm giọng/hình thể** (`breathy hesitation`, `jaw tension`, `gaze shift`) vào trường `dialogue`/`lip_sync` của Video JSON. |
| **11** | **Phương án `Mode 4C-Depth` (`Depth-Only Storyboard`) cho cảnh hành động/bố cục cực khó** | Storyboard màu 3–6 khung hiện tại đôi khi bị xung đột giữa giữ giống mặt, giữ Kelvin ánh sáng và dàn lớp chiều sâu `Anti-Lineup` phức tạp. | Giữ Storyboard màu `Mode 4C` cho đa số cảnh; nhưng với các phân đoạn hành động phức tạp (nhiều lớp che chắn, rượt đuổi, góc máy khó bị hỏng bố cục), bổ sung tùy chọn **tách 3 luồng vào Seedance 2.0: Styleframe (màu/sáng) + Depth-Map Storyboard (khóa cứng máy quay & chiều sâu) + Character Sheet (khóa nhận diện)**. |
| **12** | **Luật `One Primary Movement Per Shot` & `Audio-Driven Transitions` từ `🎞️ SD2`** | `Mode 4C` giới hạn `≤3 shots / 15s`, nhưng bên trong 1 shot nhiều beat đôi khi vẫn bị tham mô tả 2–3 hành động cạnh tranh khiến AI méo động tác. | Chốt quy tắc bổ trợ cho `timed_beats`: **mỗi shot chỉ mang 1 trục chuyển động chính ở thì hiện tại** + bắt buộc có `Constraints` chống biến dạng; khai thác **công tắc âm thanh** (cắt/nổi tiếng động nền đột ngột theo hành động vật lý như `Commercial.txt`, hoặc dừng 1 nhịp im lặng trước cú reveal như `Motion Design.txt`) để tăng lực điện ảnh. |
| **13** | **Kỷ luật `Smart Zone ~40% Context` + `Frequent Intentional Compaction` cho Đa Agent** | Khi chạy sản xuất dài hơi `180–200 scenes` (`EP_06`, `EP_07`), phiên hội thoại kéo dài rất dễ rơi vào `Dumb Zone` gây `Late-Act Fatigue` (hụt hơi Q4), lặp lỗi hoặc quên luật `project_lock.md`. | Chính thức hóa quy trình 3 pha tách phiên (**`Research/Audit → Plan/Edit Plan → Batch Implementation`**), đẩy các khâu đọc/rà soát nặng sang **Sub-Agent** trả báo cáo nén gọn, giữ phiên điều phối chính trong ngưỡng **~40% context**, và ưu tiên tự động hóa kiểm lỗi theo **thứ tự ưu tiên: `Sai thông tin > Thiếu thông tin > Nhiễu`**. |

### Tóm lược 1 dòng toàn bộ bài học tổng hợp (Video + `docs.txt` + Miro + `SD2`):
> **Bảo vệ bộ nhớ Agent trong Smart Zone (~40%) — Đường dẫn sạch & Chọn hệ chín muồi — Thử vai nhân vật (`Audition` + `3-Force Voice Trigger`) trước khi quay đại trà — Khóa nhận diện không bị trộn mặt (khung ngang, đủ góc nghiêng bất đối xứng, thử nghiệm `Gray Oval` / `Depth-Map Storyboard` cho ca khó) — Mỗi shot 1 chuyển động chính không xung đột từ khóa — Hỏng giữa clip thì `Mid-Clip Frame Rescue` — Và tách bộ luật viết prompt theo từng họ engine video.**
