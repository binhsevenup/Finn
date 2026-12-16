# VISUAL TRUTH & BLOCKING LOCK (`EP_35` — `Điệu nhảy không người dẫn` · REVERSE-SYNCED TO RENDERED PIXELS)

> **Trạng thái Ref (`Step 2.5 → 3.0 Reverse Visual Truth Sync`):** Đã kiểm định trực quan 100% trên [refs_contact_sheet_35.jpg](file:///E:/Finn/EP_35/refs_contact_sheet_35.jpg) (`5` bảng `16:9`, đều `1672×941`) và cắt sẵn **21 ảnh góc đơn sạch viền** trong `refs_single/` (`2` chân dung nhân vật + `9` ô `env_12_floor_line_play_zone_cell_1..9.jpg` + `10` ô `props_ep35_cell_01..10.jpg`).

---

## 1. Nhân Vật Gốc Đã Xác Minh (`EP_00_MASTER_REFS` → `EP_35/refs/`)
1. **`@char_fin` (`85 cm`, `refs/char_fin.png` `1672×941`, SHA-256 `EF2F1002...`):** Bé trai tóc vàng xoăn bông xù, mắt nâu sẫm to tròn, má hồng; mặc romper xanh lá tươi (`kelly-green`) in hình mặt ếch cười lớn ở ngực + các mặt ếch nhỏ trên thân quần, chân không mang giày trong nhà. *(Quy tắc vệ sinh từ khóa Flow: cấm viết `barefoot`, `bare toes`, `bare feet`, `sleeveless`, `chubby`, `3yo` trong prompt; dùng `unshod toddler feet without shoes`).*
2. **`@char_emma` (`167 cm`, `refs/char_emma.png` `1672×941`, SHA-256 `B211A68E...`):** Mẹ, tóc vàng mật ong gợn sóng ngang vai, đeo kính tròn gọng tối mảnh; mặc áo tím lavender cài cúc bên trong cardigan len màu kem mở cúc, chân váy trắng in hoa tím–hồng pastel, giày sneaker trắng phối tím lavender nhạt.

---

## 2. Bản Đồ Môi Trường `3×3` (`@env_12_floor_line_play_zone`, `1672×941`, SHA-256 `7505D5BD...`)
- **Kiến trúc bất đối xứng khóa trục phòng (`refs_single/env_12_floor_line_play_zone_cell_1..9.jpg`):**
  - Tường sơn xanh dương pastel nhạt, sàn gỗ sáng nhám phẳng (tuyệt đối `0` gương, `0` kính phản chiếu).
  - Cửa gỗ trắng đóng kín ở chính giữa tường sau (tay nắm đen bên phải cánh cửa khi nhìn chính diện).
  - **Bên TRÁI phòng (vùng Fin):** Cửa sổ kính khung xám có rèm trắng, ghế băng gỗ nệm xanh dương có gối trắng & sao vàng, giỏ mây đựng thảm cuộn tím & xanh dương, **ô sàn chơi vuông viền xanh lá pastel**.
  - **Bên PHẢI phòng (vùng Emma):** Kệ sách gỗ 6 ngăn (chậu cây xanh rủ bên trái kệ, cầu vồng gỗ, tranh thỏ), gấu bông nâu ngồi sàn, thang gỗ tập leo áp tường phải, khối mút tím & vàng, **ô sàn chơi vuông viền hồng pastel**.
  - **Đường giữa cố định:** Dải vải dệt xanh dương nhạt dài `150 cm` chạy dọc trục cửa–tường giữa hai ô chơi (tâm mỗi ô cách dải `65 cm`), đầu sát cửa gỗ trắng gắn cố định **dấu lá nỉ xanh đậm `20 cm`** nằm phẳng trên sàn.
- **Khóa 9 ô (`cell 1..9`):**
  - `cell 1` (Master Wide): Toàn cảnh vuông góc tường sau (ô xanh lá trái, ô hồng phải, cửa trắng + lá `20 cm` ở giữa phía sau).
  - `cell 2` *(Cảnh báo Reverse Sync — KHÔNG DÙNG)*: Ảnh sinh ra bị lật gương trái/phải của `cell 1` (ô hồng sang trái, thang gỗ sang trái). Toàn bộ `kb_35.md` và `image_35.md` không dùng `cell 2`.
  - `cell 3` (`Đỉnh thảm`): Góc `90°` nhìn thẳng từ trên xuống — ô xanh lá trái, ô hồng phải, dải vải xanh dương giữa, lá `20 cm` sát mép cửa ở phía trên khung hình.
  - `cell 4` (`Qua vai Fin`, trục bên trái) ↔ `cell 5` (`Qua vai Emma`, trục bên phải — `TRUE RECIPROCAL`): `cell 4` nhìn chéo từ ô xanh trái qua dải vải về cửa trắng & kệ sách/thang gỗ bên phải; `cell 5` nhìn chéo ngược lại từ ô hồng phải qua dải vải về cửa trắng & cửa sổ/ghế nệm bên trái.
  - `cell 6`: Góc thấp sát sàn nhìn dọc theo dải vải xanh dương thẳng về cửa trắng và lá nỉ `20 cm` (`Chính diện ngang đường` / `Cận tay` / `Ngang vai` / `Trung ngang` / `Cận mặt`).
  - `cell 7`: Cận chi tiết lá nỉ xanh đậm `20 cm` khâu viền chỉ nằm sát chân cửa trắng ở đầu dải vải xanh dương.
  - `cell 8`: Toàn cảnh master ánh sáng trung tính `~5500K` cùng trục `cell 1` (`Trung đôi`).
  - `cell 9`: Nền khóa chuẩn sạch khớp `cell 1` (riêng `031–033 [SCEN_A]` trong `kb_35.md` mượn slot `cell 9` trên bảng trace nhưng hình ảnh sử dụng hoàn toàn mặt phẳng collage vải tím từ `props_ep35_grid` `#5/#10`, không hiện sàn phòng hay nhân vật thật).

---

## 3. Khóa Đạo Cụ `5×2` (`@props_ep35_grid`, `1672×941`, SHA-256 `5661EC9F...`)
Hàng trên (`props_ep35_cell_01..05.jpg`, góc đỉnh) · Hàng dưới (`props_ep35_cell_06..10.jpg`, góc nghiêng `3/4`):
- **`#1 / #6` (Bố cục nền):** Dải vải dệt xanh dương nhạt `150 cm`, lá nỉ xanh đậm `20 cm` ở một đầu, và **4 miếng dấu bàn chân nỉ `18 cm` đối xứng** — **cặp bên trái màu tím lavender (Fin), cặp bên phải màu vàng tươi (Emma)**. *(Lưu ý Reverse Sync: Bảng `props_scale_ep35.png` vẽ cặp chân vàng bên Fin / hồng bên Emma; trong toàn bộ `image_35.md` khóa nhất quán theo `@props_ep35_grid` `#1/#3/#6/#8`: cặp Fin màu tím lavender, cặp Emma màu vàng).*
- **`#2 / #7` (So sánh 2 cỡ lá):** Lá nỉ cố định `20 cm` màu xanh đậm khâu gân nổi (đặt đầu cửa) đặt cạnh **thẻ lá bìa cứng `12 cm`** màu xanh non nhẵn mịn (nhỏ hơn rõ rệt, dùng làm thẻ lượt từ cảnh `028` / `043`).
- **`#3 / #8` (4 dấu bàn chân rời):** Cặp dấu chân nỉ tím lavender bên trái và cặp dấu chân nỉ vàng bên phải đặt đối diện qua dải vải xanh dương (trạng thái `006–027`, chưa có thẻ lá `12 cm`).
- **`#4 / #9` (Thẻ lượt `12 cm`):** Thẻ lá xanh non `12 cm` đặt lệch một bên (`028–042`) rồi đặt nằm phẳng chính giữa dải vải xanh dương (`043–054`, bỏ lượt dẫn).
- **`#5 / #10` (Chèn tưởng tượng `[SCEN_A]` `031–033`):** Trên tấm nỉ tím lượn sóng đính mây kem & bụi cỏ tím, **hai chiếc áo khoác giấy gấp thủ công (trái vàng cúc cam, phải xanh da trời cúc xanh)** mở tay áo xòe ra như đôi cánh cúi chào, không có người thật.

---

## 4. Khóa Vật Lý, Tiến Trình Raccord & Quy Tắc QC
- **Trục nhân vật bất biến:** Trong mọi cảnh `REAL`, Fin (`85 cm`, ô xanh trái, dấu chân tím) luôn đứng bên **TRÁI** khuôn hình master; Emma (`167 cm`, ô hồng phải, dấu chân vàng) luôn đứng bên **PHẢI**; không gương/kính phản chiếu; không chạm người.
- **Mốc xuất hiện đạo cụ theo dòng thời gian:**
  - `001–004`: Chỉ có sàn 2 ô + dải vải `150 cm` + lá cố định `20 cm` đầu cửa (chưa đặt 4 dấu chân rời).
  - `005`: Fin đặt cặp dấu chân tím `18 cm` bên ô trái; `006`: Emma đặt cặp dấu chân vàng `18 cm` đối xứng bên ô phải.
  - `007–027`: Đủ 4 dấu chân rời + dải vải `150 cm` + lá cố định `20 cm`; chưa có thẻ `12 cm`.
  - `028–030`: Emma đặt thẻ lá `12 cm` vào khu vực giữa cạnh dải vải; hai bạn nhắm mắt cuối `030`.
  - `031–033 [SCEN_A]`: Chuyển hoàn toàn sang tranh giấy/vải tím (`props_ep35_grid #5/#10`), chỉ có Fin/Emma `VO` ngoài hình.
  - `034–042`: Quay lại đúng trạng thái cuối `030` với hai mắt mở, chân đứng nguyên trên 4 dấu chân (`0` áo giấy lọt sang `REAL`).
  - `043–054`: Fin đặt thẻ lá `12 cm` nằm phẳng chính giữa dải vải xanh dương (`043`), cùng cúi/đứng/mở tay hướng lá `20 cm` (`048`) và kết bằng gag nháy mắt (`049–054`).
- **Quy tắc bảng `props_scale_ep35.png` (`SHA-256: FD12A0A3...`):** `QC_ONLY_NEVER_INPUT` — chỉ dùng đối chiếu kích thước `cm` khi kiểm tra ảnh, tuyệt đối không gắn làm input sinh hình hoặc xuất hiện trong `image_35.md` / `video_35.md`.
- **Phép thử sáng tạo & Dự phòng:** Giữ nguyên theo `episode.json` (`043–048` chiếu câm cùng đếm; `fallback` quay về toàn thân có lá + 4 dấu chân nếu đảo tay).
