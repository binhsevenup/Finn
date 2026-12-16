# BÁO CÁO TIẾP NHẬN, KIỂM TOÁN BỘ BÀN GIAO (`hand-over.zip`) & TINH CHỈNH HỆ THỐNG `v7.8-FWW`

## 1. Kiểm Toán Chi Tiết 5 Thư Mục Trong `hand_over_raw/`

| Thư mục bàn giao | Đối chiếu với kênh `@FinsWonderWorld8888` | Hiện trạng file thực tế | Kết luận xử lý |
| :--- | :--- | :--- | :--- |
| **`Tập 21 ENW Tuan Anh/`** | **KHÔNG thuộc dự án Finn** — nhân vật là *Henry, Leo, Lily, Edward, Amelia* (thuộc kênh đối tác *Henry Daily English / Family Life English*). | 65 ảnh `.jpeg` + 65 clip `8s` + 1 file thoại nháp `Unsaved Document 1`, không có KB/Ref chuẩn. | **Cách ly hoàn toàn** trong `hand_over_raw/`, tuyệt đối không đưa vào kho kế thừa `inherit-refs` của Finn. |
| **`Tập 22 ENG fin/`** | Đã lên sóng YouTube (#1 mới nhất: *One Plate of Noodles… A WHOLE Kitchen Disaster!*). | `kb_22.md` (60 cảnh), `image_22.md`, `video_22.md`, `image/01..54.jpg` (`5504×3072`), `video/` (43 file `.mp4` `1920×1080`, ~319s). | Lưu đối chiếu; trích `ben.jpg` & `Fin.jpg` sang `refs_legacy_handover/`. |
| **`Tập 23 ENG fin/`** | Đã lên sóng YouTube (#2: *Dad's WHITE Car Was CLEAN… Until Fin Played Soccer!*). | `kb_23.md` (60 cảnh), `image/01..54.jpg`, `video/` (46 file `.mp4`, ~324.7s). | Lưu đối chiếu; trích bố cục sân vườn/SUV sang mẫu `@veh_01_family_suv` & `@env_03_garden_driveway`. |
| **`Tập 24 ENG fin/`** | *Teddy's Overflowing Bubble Bath* (dự trữ / sắp đăng). | Sai chính tả thư mục `iamge/`; 54 ảnh + 46 video (~319.9s); có `emma.jpg` và `fin.jpg` (romper vịt vàng). | Lưu đối chiếu; trích `emma.jpg` & `fin_duck` sang `refs_legacy_handover/`. |
| **`Tập 25 ENG fin/`** | *Fin's Giant Sugar-Snow Donut* (dự trữ / sắp đăng). | Sai chính tả thư mục `viedo/`; 54 ảnh + 43 video (~311.9s); `ruby.jpg` bị xuất dọc `941×1672` (`9:16`). | Lưu đối chiếu; chuẩn hóa lại `char_ruby` thành bảng ngang `16:9` 4 góc nhìn trong `EP_00_MASTER_REFS`. |

---

## 2. Sáu Lỗ Hổng Nghiêm Trọng Của Quy Trình Bàn Giao Cũ (Đã Loại Bỏ 100%)

1. **Đứt gãy nghiêm trọng trong `video_22..25.md` (Cắt cụt giữa từ ở cột ~90 ký tự):** Hầu hết các dòng JSON trong `video_25.md` bị cụt ngang giữa từ (`"as Ru"`, `"golden-"`, `"silen"`, `"or a"`), thiếu trường `lighting_lock`, dính từ cấm thiết bị quay (`dolly-in`), và lệch hoàn toàn với các file video gộp thực tế (`02+03.mp4`, `30+31+32.mp4`).
   - **Giải pháp `v7.8-FWW`:** `edit_plan.json` khóa trước danh sách clip đơn & clip gộp (`002-003.mp4`); `audit_gate.py` bổ sung cổng **`TRUNCATED STRING` (HARD ERROR)** chặn đứng mọi chuỗi JSON bị cắt lửng!
2. **Nối đuôi Daisy-Chain 54 bước (`@using_01 → @using_02 → ... → @using_54`) trong `image_22..25.md`:** Gây trôi tỷ lệ đầu–thân và bệt màu về cuối tập.
   - **Giải pháp `v7.8-FWW`:** Mọi cảnh `001 | .. NNN |` trong `image_XX.md` neo trực tiếp về Ref gốc (`@char_`, `@env_`, `@props_epXX_grid`), giới hạn cứng `max_chain_depth <= 2`.
3. **Lệch trắng trợn giữa Kịch bản (`kb`) và Ảnh tham chiếu (`ref`):**
   - `kb_22` tả Fin mặc đồ ngủ sao trắng, `kb_23` tả Fin mặc áo đỏ yếm jean, `kb_25` tả Fin mặc áo xanh dương + tạp dề vàng — nhưng cả 3 tập đều ném chung 1 tấm `fin.jpg` mặc romper ếch xanh chân trần vào render!
   - Chiều cao Fin nhảy loạn xạ: `85 cm` (`EP_22`), `68 cm` (`EP_23`), `64 cm` (`EP_24`), `85 cm` (`EP_25`).
   - **Giải pháp `v7.8-FWW`:** Khóa cứng thang chiều cao bất biến (`Fin 85 cm`, `Ruby 115 cm`, `Alex 130 cm`, `Emma 167 cm`, `Ben 180 cm`) + bắt buộc chạy **Reverse Visual Truth Sync** (Kịch bản phải khớp 100% trang phục trên ảnh Ref thật!).
4. **Ref nhân vật chỉ có 1 góc đứng thẳng & sai khung dọc `9:16` (`ruby.jpg`), thiếu nhân vật `Alex`:**
   - **Giải pháp `v7.8-FWW`:** Thiết lập `EP_00_MASTER_REFS/ref_prompts_00.md` chuẩn `4-View 16:9` cho đủ 5 thành viên gia đình + bảng đo tỷ lệ `group_scale_ep00` + nhà bếp/phòng tắm `3×3 TRUE RECIPROCAL`.
5. **Lệch số cảnh kịch bản (`60` cảnh) vs số cảnh sản xuất thực tế (`54` cảnh):** Bản cũ viết 60 cảnh nhưng bỏ rơi cảnh `55–60` khi render vì hậu kỳ ghép Giáo viên thật đứng giảng.
   - **Giải pháp `v7.8-FWW`:** Tách minh bạch 2 Profile ngay từ `init`: **`HYBRID_54` (Mặc định)** render đúng `54` cảnh AI + xuất kịch bản **18 Slides Giáo viên** trong `youtube_pack_XX.md` (0% lãng phí prompt thừa!), hoặc **`FULL_AI_60`** khi muốn render trọn cả 5 thẻ từ vựng AI + CTA.
6. **Cấu trúc thư mục & đặt tên file lộn xộn (`Tập 24 ENG fin/iamge/`, `viedo/`, `05+06.mp4`):**
   - **Giải pháp `v7.8-FWW`:** Chuẩn hóa 100% theo `EP_XX/` (`image/`, `video/`, `refs/`, `refs_single/`, mã 3 chữ số `001.jpg`, `001.mp4`, `002-003.mp4`).
