# EP_31 — QC Notes & Render Triage (`FWW_EP31`)

> **Dự án Google Flow:** `FWW_EP31` (`https://flow.google.com/project/fcc7cc1c-72bb-42d0-93c3-dc8962789ca0`)
> **Tổng tiến độ Ảnh Sản Xuất (`EP_31/image/`):** **`54 / 54` cảnh hoàn chỉnh (`001.jpg`..`054.jpg`, `16:9`)** — đã duyệt trực quan 100% qua 4 contact sheet (`0` ảnh lỗi phải reroll).

## 1. Kết Quả Duyệt Trực Quan 4 Đợt Ảnh (`USABLE_CLEAN: 54/54`)
- **Pilot (`001–004`):** [pilot_001_004_contact.jpg](file:///e:/Finn/EP_31/pilot_001_004_contact.jpg) — **PASS 4/4**.
- **Batch A (`005–015`):** [batchA_005_015_contact.jpg](file:///e:/Finn/EP_31/batchA_005_015_contact.jpg) — **PASS 11/11**.
- **Batch B (`016–030`):** [batchB_016_030_contact.jpg](file:///e:/Finn/EP_31/batchB_016_030_contact.jpg) — **PASS 15/15**.
- **Batch C (`031–043`):** [batchC_031_043_contact.jpg](file:///e:/Finn/EP_31/batchC_031_043_contact.jpg) — **PASS 13/13**.
- **Batch D (`044–054`):** [batchD_044_054_contact.jpg](file:///e:/Finn/EP_31/batchD_044_054_contact.jpg) — **PASS 11/11**.

## 2. Trạng Thái Nâng Cấp `4K Upscaled` (`5504×3072`)
- **Đã tải & ghi đè chuẩn `4K` (`5504×3072`, ~8–9.4 MB) — `10 / 54` cảnh:**
  `039`, `043`, `044`, `046`, `048`, `049`, `051`, `052`, `053`, `054`.
- **Còn lại `pending_4k` (đang có sẵn bản `1K Original size` `1376×768`) — `44 / 54` cảnh:**
  `001`, `002`, `003`, `004`, `005`, `006`, `007`, `008`, `009`, `010`, `011`, `012`, `013`, `014`, `015`, `016`, `017`, `018`, `019`, `020`, `021`, `022`, `023`, `024`, `025`, `026`, `027`, `028`, `029`, `030`, `031`, `032`, `033`, `034`, `035`, `036`, `037`, `038`, `040`, `041`, `042`, `045`, `047`, `050`.
- **Ghi chú kỹ thuật:** Google Flow kích hoạt giới hạn tốc độ `"Upscaling failed!"` tại thẻ thứ 14 (`041`); đã dừng ngay đúng quy tắc chống khóa reCAPTCHA và đỗ sẵn tab `FWW_EP31` tại cảnh `041` để tải bù tiếp sau cooldown (~15–20 phút).


## Opening Hook Camera Upgrade (2026-12-09)
- Upgraded scene `001` in `kb_31.md`, `image_31.md`, `video_31.md`, and `video_prompts_seedance_31.md` to Dramatic Floor-Level Worm's-Eye Tracking Angle (`cell 6`, 15 cm height down the rainbow domino curve). Scenes `002–003` already had dynamic 65 cm low-angle and 180-degree reciprocal framing.
- Archived previous `001.jpg` to `EP_31/archive/001_v1_old.jpg`, re-rendered new `001.jpg` (`1376×768`, `0 credits`, `pending_4k`) on Google Flow `FWW_EP31` (`Children setting up rainbow dominos`), verified visually (exact 15 cm worm's-eye S-curve down mini dominos to yellow bow bell, Fin foreground left, Ruby anatomical-left pink bow placing final domino, Alex cheering, giant foam dominos foreshadowed by left shelf), and rebuilt [pilot_001_004_contact.jpg](file:///e:/Finn/EP_31/pilot_001_004_contact.jpg). **STATUS: COMPLETED & VERIFIED (54/54 USABLE_CLEAN).**


---

## 3. Kiểm Duyệt Chất Lượng Video 4 Tầng (`Audio + Visual Direct QC` — 2026-12-10)
- **Kiểm tra kỹ thuật (`ffprobe`):** `36 / 36` clip `.mp4` trong `EP_31/video/` khớp 1:1 với `edit_plan.json` (`1280×720` `16:9`, có âm thanh AAC, sai số thời lượng `+0.03s–+0.04s`).
- **Phân loại 4 tầng sau khi xem hình + nghe tiếng trực tiếp 100% 36 clip:**
  - **`USABLE_CLEAN` (`26 / 36` clip — `72.2%`):** `001`, `004`, `007-008`, `009-010`, `011`, `012`, `013-014`, `015-016`, `017-018`, `019-020`, `021-022`, `023`, `024-025`, `030`, `031-032`, `034`, `035`, `038`, `039`, `040-041`, `042`, `045`, `046`, `047-048`, `049-050`, `051`.
  - **`PARTIAL_RESCUE` (`4 / 36` clip — `11.1%`):**
    * `005-006`: Shot 2 (`006`) sạch; Shot 1 (`005`) thiếu cụm `"Go, dominos, go!"` (thay bằng tiếng lách cách domino — dùng được ngay hoặc lồng tiếng nhẹ).
    * `026` (`[TEACH]`): Hình & chữ đúng chính tả 100%; nói vấp nhẹ `"they— they"` ở `~0:03.5` → cắt gọn âm lặp trong NLE.
    * `027` (`[TEACH]`): Hình & chữ đúng chính tả 100%; nói vấp nhẹ `"re-reason"` ở `~0:08.0` → cắt gọn âm lặp trong NLE.
    * `028-029`: Âm thanh & Shot 2 (`029`) sạch 100%; Shot 1 (`028`, `0:00–0:04`) có cổng vòm & 2 bóng yoga thu nhỏ ở góc dưới trái (dùng được hoặc chỉ render lại riêng Shot 1 `028`).
  - **`UNUSABLE_100%` — BẮT BUỘC RENDER LẠI (`6 / 36` clip — `16.7%`, đều do nhân bản/hoán đổi nhân vật; thoại sạch 100%):**
    1. **`002-003`:** Lỗi nhân bản **2 Alex** lúc `0:09` (Ruby biến mất) + đường đi rời phòng bị ngược (`0:04`, `0:06`).
    2. **`033`:** Lỗi **Ruby ↔ Alex hoán đổi/morph vị trí tức thời** ở `0:01→0:02`.
    3. **`036-037`:** Lỗi nhân bản cả 2 shot (Shot 1 có **2 Alex**; Shot 2 có **2 Emma** rồi biến thành **2 Ben**).
    4. **`043-044`:** Shot 1 (`043`, `0:00–0:04.5`) sạch 100%; **Shot 2 (`044`, `0:07–0:09`) đẻ thêm 1 Fin thứ 2** (6 người). *(Có thể cắt cứu Shot 1 `043` và chỉ render lại riêng `044`.)*
    5. **`052-053`:** Shot 1 (`052`, `0:00–0:04.5`, chim cuckoo bật ra rất đẹp!) sạch 100%; **Shot 2 (`053`, `0:05–0:09`) nhân bản 2 Emma** đứng hai bên Ben. *(Có thể cắt cứu Shot 1 `052` và chỉ render lại riêng `053`.)*
    6. **`054`:** **Fin thứ 2 xuất hiện thoáng qua lúc `0:01–0:02`** trước mặt Emma rồi biến mất ở `0:03`. *(Nên render lại hoặc `Refine` khóa cứng `"exactly five family members, one Fin, one Emma, zero duplicate characters"`.)*
  - **`MISNAMED` (`0 / 36`):** Không có file sai tên.


---

## 4. Kiểm Duyệt Lô Render Mới (`20261211-1509` & `20261212-*`) — Tổng Hợp Bản Thắng (`35 / 36` Đã Dùng Được!)
- **Lên hạng `USABLE_CLEAN` (+3 clip → tổng `29 / 36` `USABLE_CLEAN`):**
  * `026_20261212-1017_v1.mp4` — Hết hẳn vấp `"they— they"`, bong bóng chữ `[TEACH]` chuẩn 100%.
  * `033_20261212-1016_v1.mp4` — Hết hẳn lỗi Ruby ↔ Alex hoán đổi vị trí, thoại & vật lý mượt 100%.
  * `043-044_20261212-1017_v1.mp4` — Hết hẳn lỗi đẻ Fin thứ 2 ở Shot 2, đúng 5 người, `"MUSIC CHAIN"` chuẩn 100%.
- **Lên hạng `PARTIAL_RESCUE` (hết nhân bản nhân vật — tổng `6 / 36` `PARTIAL_RESCUE`):**
  * `002-003_20261211-1509_v1.mp4` *(Thắng bản `20261212-1012` bị lỗi đi xuyên kính & đâm kệ sách)* — Hết nhân bản Alex, thoại sạch 100% (chỉ còn chi tiết cửa khép sau lưng khi hai anh chị vẫy trong phòng).
  * `005-006_20261211-1509_v1.mp4` *(Thắng bản `20261212-1012` bị mất đàn xylophone)* — Đủ thoại `"Go, dominos, go!"`, Shot 1 sạch 100%; có thể ghép Shot 1 bản này + Shot 2 bản `20261210` để sạch 100%.
  * `027`: **GIỮ bản cũ `027_20261210-1428_v1.mp4`** (bảng chữ sạch 100%, chỉ cắt 0.3s âm `"re-"` ở `0:08`); **LOẠI bản mới `027_20261212-1017_v1.mp4`** vì dính chữ rác `"Because I pone oomino"` ở `0:06–0:08` + vấp `"domi-domino"`.
  * `028-029`: Giữ bản `20261210` hoặc `20261212` (đều sạch âm thanh & Shot 2; Shot 1 còn cổng vòm nhỏ góc dưới trái).
  * `052-053`: **Hết lỗi 2 Emma ở Shot 2 (`20261212-1019`)!** Khuyến nghị ghép **Shot 1 (`0:00–0:04.5`) bản `20261210-1431`** *(không vấp `"clock-clock"`, đúng 1 đồng hồ)* + **Shot 2 (`0:05–0:10`) bản `20261212-1019`** *(không còn 2 Emma)* để có bản sạch ngay.
  * `054_20261212-1019_v1.mp4`: **Hết hẳn lỗi Fin thứ 2** (đúng 5 thành viên vẫy tay mượt; chỉ có đoạn lặp vui `"See you next time!"` của Bố Ben ở `0:03`, dùng luôn được hoặc cắt 1s âm thanh).
- **Còn lại DUY NHẤT `1 / 36` clip `UNUSABLE_100%`:**
  * **`036-037_20261212-1018_v1.mp4`:** Vẫn bị nhân bản nặng (2 Emma, Ruby biến thành Alex thứ 2, đẻ Fin thứ 2 ở `0:09`) → **Bắt buộc render tách thành 2 clip đơn `036` (`[6s]`, `@036:start`) và `037` (`[6s]`, `@037:start`)** theo đúng prompt đã chuẩn bị trong `EP_31/batches/video_rerender_6clips_31.md`.
- **Ghi chú dọn rác:** Toàn bộ file `*_v1 (1).mp4` trong `EP_31/video/` là bản tải trùng y hệt dung lượng của `*_v1.mp4`.


---

## 5. CHỐT BÀN GIAO HOÀN TẤT (`PRODUCTION COMPLETE` — 2026-12-12)
- **Hai clip bổ sung cuối cùng (`036`, `037`):** Đã kiểm duyệt trực tiếp hình + tiếng — **100% `USABLE_CLEAN`** (`036.mp4` đúng 5 người, 0 nhân bản; `037.mp4` đúng 3 người, 0 nhân bản; khẩu hình & thoại chuẩn 100%).
- **Hai clip ghép cứu hoàn chỉnh:**
  * `005-006.mp4` = Shot 1 (`20261211-1509`, đủ thoại `"Go, dominos, go!"`) + Shot 2 (`20261210-1426`).
  * `052-053.mp4` = Shot 1 (`20261210-1431`, không vấp `"clock-clock"`, đúng 1 đồng hồ) + Shot 2 (`20261212-1019`, hết lỗi 2 Emma).
- **Tổng chốt bàn giao (`ffprobe` `bad=[]`):**
  * **`EP_31/video_1080p_sharp/` (Bản Dựng Chính `1920×1080` Sharp):** Đủ **`37 / 37` clip** đặt tên chuẩn **`001.mp4` → `054.mp4`** (gồm `036.mp4` & `037.mp4` tách riêng), tổng thời lượng **`325.23s` (`5m 25s`)**, đủ âm thanh AAC.
  * **`EP_31/video/` (Bản Gốc `1280×720` Sạch):** Đủ **`37 / 37` clip** trùng khớp 1:1 tên `001.mp4` → `054.mp4`.
  * **`EP_31/archive/video_raw_backups/`:** Lưu trữ an toàn toàn bộ bản thô, bản loại và các file tải trùng ` (1).mp4`.


---

## Ghi chú dọn dẹp 2026-12-12

Tập đã hoàn thành. Các file thử nghiệm/phiên bản trung gian được nhắc ở trên (contact sheet `batch*_contact.jpg`/`pilot_001_004_contact.jpg`, QC sheet, `archive/`, `alternates/`, bộ video 720p gốc, `video_1080p_sharp/`, `upscale_*_001.jpg`) đã chuyển vào Thùng rác Windows. **`video/` hiện là bộ Real-ESRGAN 1920×1080 (đổi tên từ `video_1080p_ai/`)**; bản chính thức còn lại: `image/`, `video/`.
Nhật ký chi tiết: `_archive_bootstrap/context_cleanup_20261212/EP26_31_recycle_log.txt`.
