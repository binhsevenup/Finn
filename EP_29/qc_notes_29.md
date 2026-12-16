# EP_29 — QC Notes & 4-Tier Audio+Visual Render Triage (`v7.8-FWW`)

## 1. Ảnh Sản Xuất (`EP_29/image/001.jpg..054.jpg`) — APPROVED (`54/54 USABLE_CLEAN`)
- **Project Google Flow:** `FWW_EP29` (`https://flow.google.com/project/6fab2369-3bba-4c45-adcc-19cecbab99b1`), `Image · Nano Banana 2.1 · 16:9 · x1` (`0 credits`).
- **Đã nâng cấp 4K (`5504×3072`) cho 9 cảnh** từ 9 file `.jpg` 4K đặt lẫn trong `EP_29/video/` (đã chuyển về `EP_29/image/` và lưu bản `1K` cũ vào `EP_29/archive/1k_upgraded_to_4k/`): `005`, `006`, `013`, `019`, `026`, `043`, `045`, `047`, `053`.
- **Opening Hook Camera Upgrade (`001`, `002`, `003`):** Đã re-render & duyệt `100% PASS` trên [pilot_001_004_contact.jpg](file:///e:/Finn/EP_29/pilot_001_004_contact.jpg).
- **Còn lại `pending_4k` (`45` ảnh):** `001–004`, `007–012`, `014–018`, `020–025`, `027–042`, `044`, `046`, `048–052`, `054` (đều đã thả tim `Favorites` trên `FWW_EP29`).

---

## 2. Đổi Tên & Kiểm Duyệt 4 Tầng Audio+Visual Video (`EP_29/video/` — `35/35` Khớp `edit_plan.json`)
- **Đổi tên 1:1 hoàn tất:** Toàn bộ `35/35` file `.mp4` (`1920×1080`, có âm thanh tiếng Anh rõ nét) đã được đối chiếu bằng bảng Contact Sheet 3 khung/clip và đổi tên khớp 100% `EP_29/edit_plan.json` (`001.mp4`, `002-003.mp4`, ..., `054.mp4`).
- **Tách bản dư & vệ sinh thư mục:**
  - `Man_and_boy_sorting_toys.mp4` (bản phụ của `001` bị nhảy đảo trục 180° ở `t=3.5s`) đã chuyển sang `EP_29/video/alternates/001_alt_axis_flip.mp4`; giữ bản tốt hơn (`Boy_holding_magnet_and_toy_car….mp4`) làm `001.mp4`.
  - `9` file ảnh `.jpg` 4K lẫn trong `EP_29/video/` đã chuyển đúng về `EP_29/image/`.

### Bảng Phân Loại 4 Tầng (`Audio + Visual QC`)
| Tầng QC | Số lượng | Danh sách Clip & Chẩn đoán chi tiết | Hướng xử lý nhanh (Tiết kiệm Credit) |
| :--- | :--- | :--- | :--- |
| **`USABLE_CLEAN`** | **`29/35`** | `001`, `002-003`, `004`, `005`, `008`, `009-010`, `011-012` (`[TEACH #1]` chuẩn chính tả & khẩu hình), `013`, `014-015`, `016`, `017`, `018-019`, `020`, `021-022`, `024-025`, `026-027` (`[TEACH #2]` chuẩn chính tả & khẩu hình), `033`, `034` (`[QUIZ #2]` chuẩn chính tả & thoại), `035`, `036-037`, `040`, `041-042`, `043-044`, `045-046`, `047`, `048-049`, `050-051`, `052-053`, `054` (outro 5 thành viên xuất sắc) | Đưa thẳng vào timeline dựng! |
| **`PARTIAL_RESCUE`** | **`6/35`** | 1. **`006-007.mp4`:** Thoại & hành động 10/10; Shot 1 (`0.0–4.8s`) có bo góc đen nhẹ ~2%.<br>2. **`023.mp4`:** Thoại & biểu cảm 10/10; `0.0–3.5s` có viền phim 35mm (`36 CM / 3500K`) sát 2 mép trái-phải (~3%).<br>3. **`028-029.mp4`:** `0.0–1.2s` có bo góc tối nhẹ; từ `1.5–10.0s` sạch 100%.<br>4. **`030.mp4` (`[QUIZ #1]`):** Chữ 100% đúng chính tả nhưng do render `7.93s` nên giọng đọc đọc xong A nhảy qua `"Or B... Let's test A!"` (lướt mất câu tiếng Anh của đáp án B).<br>5. **`031-032.mp4` (`[SCEN_A]`):** Shot 2 (`5.0–10.0s`) xuất sắc 10/10; Shot 1 (`0.0–4.9s`) in chữ `"Prop #8"` lên thân thùng carton nâu.<br>6. **`038-039.mp4`:** Thoại & cảm xúc 10/10; giữa clip (`5.0–6.5s`) có viền tròn ống kính đen bao quanh khung hình. | **Cứu 0 credit trong NLE (5 clip):**<br>- `006-007`, `023`: Zoom/Scale nhẹ `104%` (cắt viền ~3% ở đoạn đầu).<br>- `028-029`: Cắt bỏ `1.2s` đầu.<br>- `031-032`: Phủ patch màu nâu carton che chữ `"Prop #8"` (`0–4.9s`).<br>- `038-039`: Zoom nhẹ `118%` đoạn `5.0–6.5s` (hoặc re-render `038-039`).<br>**Đề xuất thu/chèn VO hoặc render lại `10s`:** `030.mp4` để đọc đủ trọn câu phương án B cho học sinh ESL. |
| **`UNUSABLE_100%`** | **`0/35`** | Không có clip nào hỏng hoàn toàn! | — |
### Trạng Thái Sau Hậu Kỳ Cứu Clip (`ffmpeg CRF 16` + Giữ Nguyên 100% Âm Thanh Gốc)
- **Đã sao lưu bản gốc** của 5 clip vào `EP_29/video/archive_pre_rescue/` và xử lý hậu kỳ sạch 100% (đã kiểm duyệt pixel sau xử lý):
  1. `006-007.mp4`: Crop sạch `5%` (`1824×1026 -> 1920×1080`) toàn clip, xóa viền bo góc đen ở cả 2 shot. -> **`USABLE_CLEAN`**
  2. `023.mp4`: Crop sạch `5%` (`1824×1026 -> 1920×1080`) toàn clip, xóa sạch 100% viền phim 35mm (`36 CM / 3500K`). -> **`USABLE_CLEAN`**
  3. `028-029.mp4`: Crop sạch `4%` đoạn Shot 1 (`0–4.95s`), giữ nguyên 100% âm thanh đầu clip, xóa sạch bo góc tối. -> **`USABLE_CLEAN`**
  4. `031-032.mp4`: Xóa chữ `"Prop #8"` trên thùng carton nâu bằng `delogo` (`x=1015, y=785, w=265, h=148`, `0–4.95s`) — hòa nền carton phẳng hoàn toàn vô hình! -> **`USABLE_CLEAN`**
  5. `038-039.mp4`: Crop cận trung điện ảnh (`1160×652 -> 1920×1080`) cho Shot 2 (`4.95–10s`), xóa sạch 100% viền tròn ống kính đen và giữ trọn biểu cảm Fin–Ben–Emma. -> **`USABLE_CLEAN`**
- **Tổng kết cuối cùng (`35/35 USABLE_CLEAN` — MASTER READY):**
  - `030.mp4` (`[QUIZ_BOARD #1]` bản `10.00s` mới): Đã nghe & kiểm hình trực tiếp — giọng đọc chậm rõ trọn vẹn cả A lẫn B (*"Tell Dad the truth and slide them off safely. Let's test A!"*), 0% lỗi chữ → **`USABLE_CLEAN`**.
  - **Bản Master Hoàn Chỉnh:** `EP_29/EP_29_master_1080p.mp4` (`1920×1080`, `24fps`, `H.264 CRF 17`, `AAC 192k 48kHz`, chuẩn hóa âm thanh `-16 LUFS`, thời lượng **`05:19` / `318.95s`**, dung lượng `222.9 MB`) sẵn sàng ghép đoạn Giáo viên Tiếng Anh ~2 phút (`HYBRID_54`) để lên sóng YouTube!


---

## Ghi chú dọn dẹp 2026-12-12

Tập đã hoàn thành. Các file thử nghiệm/phiên bản trung gian được nhắc ở trên (contact sheet `batch*_contact.jpg`/`pilot_001_004_contact.jpg`, QC sheet, `archive/`, `alternates/`, `images_contact_sheet_29_p*.jpg`) đã chuyển vào Thùng rác Windows. Bản chính thức còn lại: `image/`, `video/`, `EP_29_master_1080p.mp4`.
Nhật ký chi tiết: `_archive_bootstrap/context_cleanup_20261212/EP26_31_recycle_log.txt`.
