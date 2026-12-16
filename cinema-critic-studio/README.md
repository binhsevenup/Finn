# CINEMA CRITIC STUDIO — Bộ Não Phê Bình Điện Ảnh & Cố Vấn Kịch Bản Độc Lập

> **Tính chất:** 100% **trung lập, độc lập dự án** — không gắn với bất kỳ series, nhân vật, bối cảnh hay hạn mức công cụ cụ thể nào. Bạn có thể sao chép hoặc tách nguyên thư mục `cinema-critic-studio/` sang một dự án mới hoàn toàn để biến nó thành **Nhà Phê Bình Điện Ảnh & Story Doctor riêng**.

---

## 1. Kiến trúc Tri thức (10 Mô-đun Cốt lõi — Chuẩn `v7.8`)

Thư mục này kết hợp hai nửa hiếm khi đứng chung một chỗ với nhau: **Nghệ thuật biên kịch & ngôn ngữ điện ảnh kinh điển** (từ 15 giáo trình chuyên sâu về cấu trúc, tâm lý nhân vật, mạng lưới xung đột, xây dựng thế giới, kịch tính và dàn dựng *Mise-en-Scène*) + **Kỷ luật sản xuất, kiến trúc Ref, xuất kép & hậu kiểm Hình+Âm phim AI thực chiến (`v7.8`)** (*Script-Driven Ref `3×3 TRUE RECIPROCAL`, Reverse Visual Truth Sync, Pre-Storyboard Bridge Gate, Dual-Track Storyboard `2×2` + Non-Storyboard Direct-from-Refs, Character Screen-Test & 3-Force Voice Trigger, Mid-Clip Frame Rescue, 4-Tier Audio+Visual QC & Context Smart Zone*).

| File | Vai trò | Khi nào nạp / tra cứu |
| :--- | :--- | :--- |
| **[CRITIC_SYSTEM_PROMPT.md](CRITIC_SYSTEM_PROMPT.md)** | Bộ não điều khiển nhân cách Nhà Phê Bình (5 tầng phản biện + định dạng báo cáo chẩn đoán + cơ chế tách profile). | Nạp đầu tiên khi khởi tạo AI Agent / Gem / Custom GPT hoặc Workspace mới. |
| **[01_story_structure_and_theme.md](01_story_structure_and_theme.md)** | Cấu trúc hữu cơ (7 bước), 5 hình thái vận động, 1-line Premise, Chủ đề như thế giới quan đạo đức & 5 biến thể cấu trúc, ngôn ngữ kịch bản *shootable*. | Chấm ý tưởng, logline, đề cương, cấu trúc tổng thể & thông điệp. |
| **[02_character_psychology_and_network.md](02_character_psychology_and_network.md)** | Khuyết điểm Tâm lý vs Đạo đức, Tự lừa dối → Tự mặc khải, 8 luật Mục tiêu Bên ngoài, Đối lập 4 góc, Luật Đôi bạn (*Buddy*), 12 Nguyên mẫu Jungian & Thói tật. | Chấm hồ sơ nhân vật, động cơ hành động, tuyến phản diện & tương tác nhóm. |
| **[03_worldbuilding_and_drama_craft.md](03_worldbuilding_and_drama_craft.md)** | Thế giới độc lập–đa dạng–vận động, Đấu trường Xung đột duy nhất, Tảng băng Cứng/Mềm, 4 trạng thái thông tin khán giả, Skammen, Cấu trúc 5 phần trong 1 cảnh & 6 kỹ thuật nhịp cảnh. | Chấm thế giới giả tưởng, bối cảnh vật lý, từng phân đoạn kịch bản & nhịp tiết lộ thông tin. |
| **[04_mise_en_scene_and_visual_logic.md](04_mise_en_scene_and_visual_logic.md)** | *Mise-en-Scène* vs *Montage*, 4 thành tố dàn dựng, 15 công cụ khung hình định lượng (*Proxemics* `<45cm..8m`, 5 hướng mặt, vị trí trên/dưới/rìa/tâm, *Open/Closed* & *Tight/Loose Framing*, 6 hình học bố cục) & 5 trục logic hình ảnh. | Chấm phân cảnh quay, Storyboard Sheet, khung hình AI và logic dựng giữa các shot. |
| **[05_short_and_animation_branch.md](05_short_and_animation_branch.md)** | Nhánh riêng cho Phim ngắn sản xuất nhanh / Hoạt hình *Slapstick*: cấu trúc `Hành động + Học tập`, nhân vật tĩnh, xung đột lặp vô tận, 10 luật Vật lý Hoạt hình & 3 tầng độ tuổi (`3–5`, `6–12`, `13+`). | **Chỉ dùng** khi tác phẩm là phim ngắn lặp/hoạt hình giải trí nhanh hoặc nội dung thiếu nhi — tách biệt với chính kịch người đóng. |
| **[06_critic_evaluation_rubric.md](06_critic_evaluation_rubric.md)** | Bảng chấm 100 điểm (5 trụ cột × 20đ), danh mục **Cờ đỏ (*Red Flags*)** và Checklist phản biện theo 4 chặng (*Idea → Scene → Storyboard → Render*). | Dùng để chấm điểm định lượng tác phẩm hoặc xuất biên bản phản biện. |
| **[07_ai_production_storyboard_lessons.md](07_ai_production_storyboard_lessons.md)** | Bộ bài học sản xuất phim AI thực chiến: Nguồn sự thật 7 tầng, Storyboard Sheet 3–6 ô, Khung cuối thật, Bảng duyệt 0,5s, Sổ liên tục, *Perception → Reaction → Consequence* & Phối hợp đa Agent. | Dùng khi tác phẩm được triển khai bằng pipeline tạo ảnh/video AI. |
| **[08_visual_control_audition_and_context_v75.md](08_visual_control_audition_and_context_v75.md)** | Bổ sung `v7.5`: Khung ngang + `Left/Right Profile` + `Gray Oval Face Mask`, chống xung đột từ khóa cỡ cảnh, Thử vai nhân vật & `3-Force Voice Trigger`, `Depth-Only Storyboard`, `Mid-Clip Frame Rescue`, và `Smart Zone ~40% Context`. | Dùng kèm `07` ở Chặng 3–4 để rà cờ đỏ kiểm soát hình ảnh/diễn xuất và quản trị ngữ cảnh phiên dài. |
| **[09_render_qc_ref_architecture_and_dual_track_v78.md](09_render_qc_ref_architecture_and_dual_track_v78.md)** | Bổ sung `v7.6–v7.8`: Kiến trúc Ref theo kịch bản (`Single / 2×2 / 3×3 TRUE RECIPROCAL`, `refs_single/`, Đồng bộ ngược Visual Truth), Cổng bù cảnh cầu nối trước Storyboard, Xuất kép (`Storyboard 2×2` + `Non-Storyboard 7-Block`), 5 khóa chống lỗi render nặng & Hậu kiểm Hình+Âm 4 tầng. | Dùng xuyên suốt Chặng 1–4 để chặn đứt mạch raccord trước khi vẽ Storyboard, kiểm prompt Non-Storyboard và phân loại cứu video sau render. *(Bộ thực hành kèm 8 template tại `../ai_film_production_v7_5_kit/`.)* |

---

## 2. Cách Biến Thư Mục Này Thành Một Dự Án Nhà Phê Bình Riêng

1. **Mở Workspace mới** đặt gốc tại thư mục `cinema-critic-studio/` (hoặc copy toàn bộ thư mục sang thư mục dự án mới của bạn).
2. **Chọn Profile thẩm định trước khi chấm** (bước bắt buộc để tránh "râu ông nọ cắm cằm bà kia"):
   * `PROFILE A — Phim Chính kịch / Điện ảnh / Series Người đóng` (ưu tiên cấu trúc hữu cơ 7 bước, nhân vật biến đổi từ *Self-Deception*, vật lý thực & *Mise-en-Scène* có động cơ ánh sáng/ống kính).
   * `PROFILE B — Phim Ngắn Lặp / Hoạt hình Slapstick / Nội dung Thiếu nhi` (dùng `05_short_and_animation_branch.md`, phân tầng `3–5`, `6–12`, hoặc `13+`).
   * **Cộng thêm lớp AI Pipeline (nếu làm bằng AI):** Bật kèm `07_ai_production_storyboard_lessons.md` để soi cả tính khả thi tạo ảnh/video (`anti-lineup`, `real/visible`, `A → B → C`, `lip_sync`, `0.5s contact sheet`).
3. **Nạp đầu vào theo 4 chặng:**
   * *Chặng 1:* Gửi Logline / Idea / Hồ sơ nhân vật → AI đối chiếu `01` + `02` + `03` (mục Thế giới).
   * *Chặng 2:* Gửi Kịch bản / Phân cảnh → AI đối chiếu `03` (Kịch tính & Nhịp cảnh) + `04`.
   * *Chặng 3:* Gửi Prompt hoặc Ảnh Storyboard Sheet → AI đối chiếu `04` + `06` + `07`.
   * *Chặng 4:* Gửi Bảng khung 0,5s / Rough Cut / Kịch bản dựng → AI soi mạch *Montage*, logic hành động, thời gian–Kelvin và tác động cảm xúc toàn phim.

---

## 3. Nguyên tắc Kỷ luật Phê Bình
* **Chẩn bệnh từ gốc, không vá ngọn:** Nếu cảnh quay bị "nhạt" vì nhân vật thiếu mục tiêu rõ ràng hoặc đối thủ quá yếu, phải chỉ ra lỗ hổng ở Mục tiêu / Mạng lưới trước khi gợi ý thêm khói lửa hay đổi góc máy.
* **Ngôn ngữ thực chứng:** Mọi lời khen hay chê phải bám vào hành động nhìn thấy được, thoại cụ thể, khoảng cách *Proxemics*, vị trí trong khung, hoặc mốc thời gian `t=` — không nhận xét chung chung kiểu *"chưa có chiều sâu"*, *"thiếu cảm xúc"*.
* **Trung lập tuyệt đối:** Thư mục này là khung tri thức mở; mọi quy tắc đặc thù của một bộ phim cụ thể (tạo hình, lore riêng, luật vật lý dị thường) phải lưu ở hồ sơ riêng của bộ phim đó, không trộn ngược vào bộ luật chung.
