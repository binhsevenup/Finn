# 05. KIẾN TRÚC KHO REF THEO KỊCH BẢN, ĐỐI XỨNG 180° & ĐỒNG BỘ NGƯỢC VISUAL TRUTH (v7.7 – v7.8)

> **Mục tiêu:** Thay thế thói quen ép mọi tài sản vào một mẫu `2×2` cứng nhắc bằng kiến trúc Ref xuất phát 100% từ nhu cầu quang học của kịch bản — triệt tiêu lỗi thiếu góc đảo chiều 180°, nhảy phòng, bịa khuôn mặt nhân vật phụ và đốt credit tạo lại ảnh Ref không cần thiết.

---

## 1. Rà Soát Kịch Bản 100% Trước Khi Chốt Danh Mục Tài Sản (`Script-Wide Asset Audit`)

Trước khi viết prompt tạo ảnh tham chiếu, quét toàn bộ kịch bản phân cảnh để không bỏ sót **3 nhóm tài sản hay bị quên nhất**:

1. **Nhân vật phụ có mặt rõ / có thoại trên hình (`Supporting On-Screen Cast`):**
   - Mọi nhân vật phụ xuất hiện đọc rõ mặt qua nhiều cảnh (sĩ quan trực, lái phụ, người thân...) phải có bảng `3-View 16:9` riêng thay vì mô tả chay bằng chữ (tránh mỗi cảnh AI vẽ một khuôn mặt khác).
2. **Các nấc hư hại / biến đổi trung gian không đảo ngược (`Multi-Stage State Turnarounds`):**
   - Nếu nhân vật/giáp có từ **2 nấc biến đổi kéo dài qua nhiều cảnh** (ví dụ *Nấc 1:* kẹt vai đeo đai nhưng giáp ngực còn nguyên → *Nấc 2:* thêm vết xước sâu ngực phải; hoặc *Nấc 1:* còn đeo dây chuyền → *Nấc 2:* đã tháo trao đi), phải tách thành **các mã biến thể độc lập** thay vì dùng chung 1 ảnh hư hại cuối phim.
   - Trên bảng Turnaround ngang, khóa tường minh chiều **`viewer-left` và `viewer-right` đảo chiều chuẩn xác giữa Mặt trước (`Front`) và Mặt sau (`Back`)**.
3. **Phương tiện / khí tài xuất hiện lẻ:**
   - Mọi tàu/xuồng/trực thăng/xe dù chỉ xuất hiện 1–3 cảnh vẫn phải có ảnh Ref độc lập (`Single 16:9` hoặc `2×2`). **Tuyệt đối cấm gộp 2–3 con tàu hoặc 2–3 công trình khác nhau vào chung một bảng tổng hợp.**

---

## 2. Chọn Đúng Bố Cục Ref Theo Vai Trò Quang Học (`Single 16:9` vs `2×2` vs `3×3`)

| Bố cục | Khi nào sử dụng | Quy tắc khóa hình học bắt buộc |
|---|---|---|
| **`Single 16:9`** *(1 khung 16:9 sạch, không đường chia)* | Đại cảnh mỏ neo chủ (quỹ đạo, toàn cảnh căn cứ/thung lũng) và tàu hộ tống phụ chỉ cần 1 góc chuẩn. | Không vạch chia, không nhãn chữ, giữ trọn độ phân giải cho đại cảnh. |
| **`2×2` (4 ô 16:9)** | **1 phương tiện/con tàu độc lập** hoặc **phòng nhỏ chỉ có 1 trục nhìn chính**. | Với tàu/xe: nên bố trí `3 góc nguyên vẹn + 1 ô trạng thái sau hư hại`. Với phòng nhỏ: có cặp góc nhìn xuôi và ngược. |
| **`3×3` (9 ô 16:9)** *(vạch chia mảnh trung tính, đọc trái→phải trên→dưới)* | **Mọi phòng nội thất chính và khoang phương tiện có nhiều cảnh hội thoại/hành động cắt trục 180°.** | Bắt buộc có **cặp góc đối xứng ngược chiều 180° (`TRUE RECIPROCAL`)**, khóa cố định kích cỡ cửa/ô kính xuyên cả 9 ô, và khóa phủ định số ghế/chi tiết dễ ảo giác (`"STRICTLY TWO tandem seats — NEVER three"`, `"NO ship propellers"`). |

### Nguyên tắc viết cặp góc `TRUE RECIPROCAL` trong bảng `3×3`
- Nếu **Ô A** đặt máy ở hành lang khô ráo nhìn xuyên qua ô kính dọc hẹp vào buồng lạnh bên trong → **Ô B** phải ghi tường minh: **`TRUE RECIPROCAL FROM INSIDE FROSTED CHAMBER looking back THROUGH that exact same narrow vertical viewport toward the dry lit corridor`**, đồng thời khóa tiền cảnh đối diện và khẳng định kích thước ô kính không đổi.
- Với ngoại cảnh đường phố / bờ kè sông biển: chỉ định rõ bên màn hình của lan can/mặt nước ở từng ô (`"balustrade and water strictly on SCREEN-RIGHT"` hoặc `"water BEHIND camera"`) để các ô giữa không lặp lại cùng một góc đứng.

---

## 3. Trạm Duyệt Ref, Đồng Bộ Ngược Visual Truth & Cắt Góc Đơn `refs_single/`

Ngay sau khi tạo xong bộ ảnh Ref ở độ phân giải cao, **bắt buộc dừng tại Trạm Duyệt Ref (`Ref Checkpoint Pause`)** và thực hiện 4 thao tác theo đúng thứ tự trước khi viết Storyboard/Video:

1. **Xuất Bảng Tổng Duyệt (`refs_contact_sheet_*.jpg`):** Kiểm tra trực quan 100% ảnh ở đúng tỷ lệ `16:9` (tay cầm đạo cụ trái/phải, bên vết sẹo/đường ghép, cánh phương tiện trái/phải, có/không có mũ hay visor, mang giày hay chân trần, vị trí đèn/cửa).
2. **Ưu Tiên Tiết Kiệm Credit Bằng "Đồng Bộ Ngược Visual Truth" (`Reverse Visual Truth Sync`):**
   - Nếu một tấm ảnh Ref đã có chất lượng mỹ thuật rất đẹp nhưng AI lỡ vẽ đảo nhẹ một chi tiết bất đối xứng so với bản nháp ban đầu (ví dụ vết xước nằm vai trái thay vì vai phải, hoặc nhân vật không đội mũ visor), **KHÔNG tạo lại ảnh Ref** — hãy **sửa ngược kịch bản, danh mục mã tài sản, biên bản quyết định và bảng phân cảnh chung khớp 100% với pixel ảnh Ref thật**!
   - Nếu bảng `3×3` có 7–8 ô đẹp và chỉ hỏng 1–2 ô (như thừa ghế ở 1 góc), chỉ cần **tạo 1 ảnh lẻ `Single` / `2×2` vá riêng ô lỗi đó (`Targeted Patch`)** thay vì hủy cả bảng `3×3`; lưu bản cũ vào `archive/refs_legacy/`.
3. **Tách Bộ Ảnh Góc Đơn Sạch Không Viền (`refs_single/`):**
   - Từ các bảng `3×3` và `2×2` gốc (kèm danh mục `intended_views` trong `refs_manifest.json`), cắt sẵn các ô phòng/góc quay trọng yếu thành từng file ảnh đơn `16:9` sạch 100% vạch chia và chữ UI (`1 phòng / 1 góc = 1 file sạch`) để nạp trực tiếp vào Storyboard và Video.
4. **Khóa Bản Đồ Trục Nhìn 180° (`00_visual_truth.md`):**
   - Ghi rõ cho từng không gian: *Đặt máy sau vai nhân vật A → hậu cảnh thấy gì; đảo 180° sang sau vai nhân vật B → hậu cảnh đổi sang gì; chi tiết trái/phải đổi theo mốc cảnh nào*.
