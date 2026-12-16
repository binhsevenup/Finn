# 02. THỬ VAI NHÂN VẬT, DEPTH-MAP STORYBOARD & KỸ THUẬT DÀN DỰNG VIDEO AI (v7.5)

> **Mục tiêu:** Chuyển hóa nhân vật và bối cảnh từ ảnh tĩnh thành diễn xuất điện ảnh có chủ đích, tối ưu độ dài clip theo dung lượng hành động thật, kiểm soát chặt bố cục/ánh sáng và giảm tối đa lãng phí credit khi render lỗi.

---

## 1. Bước 2.75 — Thử Vai Nhân Vật Trước Khi Quay (`Character Screen-Test / Audition`)

> *"Character Sheet chỉ cho thấy nhân vật AI **trông như thế nào**, không cho thấy họ **diễn xuất, di chuyển và nói chuyện ra sao**."*

Trước khi bước vào sản xuất 30–100 clip cho một nhân vật chính hoặc phản diện mới, hãy chạy **1 clip thử vai ngắn (`8–10s`, bối cảnh tối giản kiểu phòng casting/self-tape)** để khóa "linh hồn diễn xuất" của nhân vật:

1. **Casting Read (Đọc tư chất nhân vật):** Đọc Character Sheet như đạo diễn tuyển vai — xác định khí chất, vết thương nội tâm, lớp mặt nạ xã hội, quan hệ với quyền lực, chất giọng và nhịp cơ thể tự nhiên.
2. **Đặt Mục Đích Diễn Xuất (6 biến):** Khóa rõ `Objective` (muốn gì), `Obstacle` (cái gì cản trở), `Tactic` (chiến thuật đạt mục tiêu), `Emotional Shift` (điểm xoay cảm xúc), `Subtext` (điều giấu kín không nói ra) và `Casting Note`.
3. **Thoại Thử Vai Thực Chiến:** Ngắn, nói như đối thoại trong cảnh thật (ngụ ý có người nghe ngoài khung hình), có khoảng lặng trước/sau lời nói; **tuyệt đối cấm giọng thuyết minh trailer hay thoại giải thích cốt truyện (exposition)**.
4. **Luật `3-Force Voice Trigger` (Đạo diễn giọng nói đa tầng):**
   - **Cấm dùng 1 cảm xúc phẳng đơn lẻ** (`"angry"`, `"sad"`, `"scared"`, `"happy"`).
   - Luôn pha trộn **2 đến 3 lực cảm xúc ngắn cách nhau bằng dấu phẩy** (không viết thành câu dài):
     - *Ví dụ:* `authoritative, grief, controlled` · `exhausted, tender, restrained` · `cold, afraid, calculated`.
5. **Luật Biểu Đạt Chân Thực (`Expressive Delivery Rule`):**
   - Kết hợp ít nhất **1 điểm nhấn vi giọng nói** (*stutter, broken start, vocal crack, breathy hesitation, whispered threat, clipped interruption, sudden quiet laugh*) + **vi diễn xuất hình thể** (*blinking, gaze shift, jaw tension, slight head tilt, looking away then back*) + **kết thúc mở chưa giải tỏa (`unresolved ending`)**.
   - Cấm diễn lố (`overacting`, `melodrama`), cấm kiểu tạo dáng pose tĩnh.
   - *(Dùng trực tiếp bộ System Prompt 7 bước trong `templates/seedance_audition_agent.txt`.)*

---

## 2. `DEPTH-ONLY STORYBOARD MODE` (`3×3 Depth-Map Storyboard`)

### Khi nào dùng Storyboard Màu vs Depth-Map Storyboard?
- **Storyboard Màu 1 tấm (3–6 khung):** Mặc định cho đa số cảnh có nhịp rõ ràng, giữ đồng bộ nhanh màu sắc + ánh sáng + nhân vật trong 1 lần gọi.
- **Depth-Map Storyboard (`3×3` thuần bản đồ độ sâu):** Dùng cho **các phân đoạn hành động phức tạp, nhiều lớp che chắn, góc máy khó hoặc khi Storyboard màu liên tục bị hỏng bố cục vì phải gánh đồng thời quá nhiều ràng buộc (mặt + màu + ánh sáng + góc máy)**.

### Cơ chế Tách 3 Luồng Độc Lập (3-Stream Video Assembly)
1. **Bước 1 (`templates/convert_to_depth_map.txt`):** Lấy ảnh Hero Styleframe chuẩn (`IMAGE 1`) và trích xuất thành bản đồ độ sâu tuyến tính xám (`IMAGE 2`: `White = gần nhất`, `Black = xa nhất`, xóa sạch màu sắc, texture, ánh sáng, bóng đổ, viền nét).
2. **Bước 2 (`templates/depth_only_storyboard_3x3.txt`):** Sinh 1 lưới `3×3` gồm **9 shot liên hoàn chỉ bằng bản đồ độ sâu** theo vòng kịch tính 9 nhịp điện ảnh:
   `1. Establishing Wide → 2. Movement/Intention → 3. Discovery/POV → 4. Reaction → 5. Preparation → 6. Insert Detail → 7. Main Action → 8. Consequence → 9. Resolution Wide`
   - Khóa cứng quy ước xám đồng nhất trên cả 9 ô (không chuẩn hóa độ tương phản riêng từng ô), cấm tuyệt đối màu RGB, ánh sáng giả, chữ/nhãn/mũi tên.
   - Chạy checklist tự kiểm 14 điểm (Phase 8) trước khi xuất.
3. **Bước 3 (Lắp ghép vào mô hình Video đa tham chiếu):** Nạp đồng thời **3 luồng sạch, không giẫm chân nhau**:
   - **Luồng 1 — Hero Styleframe / Environment Ref:** Khóa *màu sắc, ánh sáng, chất liệu, không khí*.
   - **Luồng 2 — Depth-Map Storyboard:** Khóa *vị trí máy quay, tỷ lệ chủ thể, tiền–trung–hậu cảnh, silhouette và trình tự hành động*.
   - **Luồng 3 — Character Sheet:** Khóa *danh tính khuôn mặt và trang phục*.

---

## 3. Phân Luồng Lai `REF2V` vs `FL2V / Storyboard` & Công Thức Đạo Diễn Video

### 3.1. Khi nào dùng `REF2V` (Reference-to-Video) vs `FL2V` / Storyboard?
- **Không ép 100% cảnh làm `FL2V` từ đầu** nếu ngân sách/nhân lực hạn chế (làm khung đầu–cuối cho toàn bộ phim dễ đòi hỏi hàng trăm ảnh lọc tay).
- **Quy trình lai tối ưu:**
  - **Nhánh nhanh (`REF2V` / Direct):** Dùng ảnh Nhân vật + Bối cảnh cho các cảnh đơn giản (1–2 chủ thể, chuyển động phổ thông) để đi nhanh và dò giới hạn của mô hình.
  - **Bắt buộc nâng cấp lên `FL2V` / `Storyboard-to-Video`** ngay khi cảnh rơi vào 1 trong 3 trường hợp:
    1. Cần **KHÓA CỨNG (`Lock`) `Lighting` (ánh sáng) và `Composition` (bố cục)** ngay từ khung đầu.
    2. Có **tương tác vật lý khó** (va chạm, lật vỡ, ≥ 3 thực thể tương tác).
    3. Nhân vật/trang phục phức tạp hoặc **ít dữ liệu huấn luyện** (trang phục lịch sử, thiết kế dị biệt).

### 3.2. Khung Viết Prompt Đạo Diễn 5 Phần (`Bulletproof Director Framework`)
Thay vì viết câu chú thích tĩnh (`caption`), hãy đạo diễn cảnh bằng cấu trúc 5 khối:
**`Subject + Action + Camera + Style + Constraints`**

1. **`Subject`:** Xác định rõ độ tuổi, trang phục, biểu cảm, tư thế và gắn thẻ tham chiếu (`@(img1)` hoặc `@code_name` tùy nền tảng).
2. **`Action` — Luật "1 Chuyển Động Chính / Shot":**
   - Luôn viết ở **thì hiện tại (present tense)**.
   - **Mỗi shot chỉ tập trung ĐÚNG 1 trục chuyển động chính** — cấm nhồi 2–3 động tác tranh chấp trong cùng 1 cú máy gây méo hình.
   - Căn khớp thời lượng clip với dung lượng hành động thật ngay từ đầu (không nhồi cảnh mỏng vào 15s, không kéo lê dáng đứng chờ cuối clip).
3. **`Camera`:** Chỉ rõ cỡ cảnh (`wide / medium / close-up`) và chuyển động máy (`dolly-in / pan / orbit / handheld / Steadicam`) — **không dùng danh từ thiết bị quay** (`tripod`, `dolly rig`, `crane`) khiến AI vẽ thiết bị vào khung hình.
4. **`Style`:** Ánh sáng, màu sắc, bầu không khí, độ hạt phim hoặc sự "không hoàn hảo có chủ đích" (ví dụ chất lượng máy quay cầm tay tự nhiên cho phong cách tài liệu/UGC).
5. **`Constraints`:** Ràng buộc ổn định bắt buộc (`maintain consistent facial features`, `steady motion`, `no visual distortion`, `exact prop details matching ref`).

### 3.3. 6 Ngôn Ngữ Dàn Dựng Nhịp Điệu & Mẹo Điện Ảnh Thực Chiến
- **6 mẫu dàn dựng đã kiểm chứng trong khung 10–15s:**
  1. *Single Unbroken Continuous Shot:* 1 cú máy lia liền mạch qua các khung cửa/kiến trúc không cắt cảnh.
  2. *Epic Escalation Multi-Shot:* `Wide Establishing → Tilt-up quy mô → Hành động/Va chạm → Fast Cuts → Slow-Mo → Đại cảnh → Extreme Close-Up cảm xúc → Cắt đen`.
  3. *Natural Jump Cuts:* Chuỗi cắt nhanh thay đổi nhẹ cự ly/góc máy kiểu ghép từ nhiều take tự nhiên.
  4. *Lighting-Mood Contrast:* Đối lập ánh sáng tối u ám cho nhịp căng thẳng với ánh sáng tươi/mở cho nhịp giải tỏa.
  5. *Pulse-Synced Morphing:* Biến chuyển nhịp nhàng theo từng xung (`pulse`), chừa **1 nhịp dừng im lặng** trước cú hé lộ (`reveal`).
  6. *Audio-Driven Transitions (Công tắc âm thanh):* Dùng hành động vật lý (đeo/tháo tai nghe, đóng cửa hầm, ngắt nguồn máy) làm công tắc cắt/nổi nhạc hoặc âm thanh môi trường đột ngột để khuếch đại chuyển trạng thái.
- **Mẹo che lỗi đám đông bằng chuyển động máy (`Camera Motion Crowd Masking`):** Với đại cảnh thành phố hoặc đội quân đông người, **tuyệt đối không để máy quay đứng yên tĩnh quá lâu** (lộ ngay lỗi mặt/chi ở nền); giữ chuyển động **drone / tracking / pan mượt liên tục** để mắt khán giả bám theo chuyển động tổng thể.

---

## 4. Quy Luật Thời Lượng Phi Tuyến & Quy Trình Cứu Clip Hỏng (`Mid-Clip Frame Rescue`)

### 4.1. Quy Luật Thời Lượng & Ưu Tiên Megapixel
- Thời gian tính toán, mức tiêu thụ VRAM và tỷ lệ trôi/hỏng hình tăng **phi tuyến (lũy tiến)** theo số giây video.
- Với mô hình chạy local/mã nguồn mở hoặc máy VRAM hạn chế (`12GB`), **giới hạn mỗi đoạn sinh ở ngưỡng ngắn (`< 8–10s`, tối ưu nối các đoạn `~5s`)** và **ưu tiên giảm số giây chứ KHÔNG bóp quá sâu Megapixel** (độ phân giải không gian) để giữ độ sắc nét; áp dụng chiến thuật **"Chia để trị"** (`quantized` + chia vòng lặp ngắn + ghép nối).

### 4.2. Nhánh Cứu Clip Thứ 3: `Mid-Clip Frame Rescue` (`Capture → Still Enhance → Continue`)
Khi rà soát bảng duyệt video mỗi `0,5 giây`, phân loại clip lỗi thành **3 nhánh xử lý** thay vì chỉ 2 nhánh:

| Tình trạng clip sau duyệt bảng `0,5s` | Nhánh xử lý | Thao tác chuẩn |
|---|---|---|
| Hỏng ngay từ đầu hoặc sai trục kể chuyện/bố cục | **Nhánh 1 — Làm lại từ gốc** | Sửa kịch bản / Sổ liên tục / Storyboard Sheet (`_v2`) rồi gen lại. |
| Đủ ý sớm, chỉ bị chậm nhịp hoặc thừa đuôi đứng chờ | **Nhánh 2 — Cứu dựng** | Cắt gọn đoạn thừa ngay ở khâu dựng (không ép đủ 10s/15s). |
| **Đẹp ở `0–4,5s` đầu, chỉ bắt đầu biến dạng/trôi từ giây 4–5 trở đi** | **Nhánh 3 — `Mid-Clip Frame Rescue`** | **(1) Trích xuất chính xác frame sạch cuối cùng ngay trước điểm lỗi (`<ID>r_t045.png`) bằng `ffmpeg` → (2) Upscale/tăng nét ở dạng ảnh tĩnh (chính xác và ít lệch hơn upscale video rất nhiều) → (3) Cắt bỏ phần đuôi lỗi, dùng ảnh đã tăng nét làm First Frame chạy nối tiếp nửa clip còn lại.** |

*Hiệu quả thực tế:* Giữ trọn phần mở đầu đẹp đã tốn credit, cứu được ~40–50% chi phí render lại cho các clip hỏng nửa sau.
