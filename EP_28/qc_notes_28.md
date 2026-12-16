# EP_28 — QC NOTES & 4-TIER PRODUCTION STILL AUDIT (`001.jpg`..`054.jpg` — ALL 54/54 `USABLE_CLEAN`)

> **Trạng thái hiện tại:** Đã hoàn tất & kiểm duyệt **54/54 ảnh sản xuất `16:9` đạt `USABLE_CLEAN` 100%** trong `EP_28/image/001.jpg`..`054.jpg` (dự án Google Flow **`EP_28_Giant_Sponge_TRex`**: `https://flow.google.com/project/24cb475b-98a4-46cc-949f-12ea92da39ca`, chế độ `Nano Banana 2.1 · 16:9 · x1`).
> - **Đã lưu bản gốc cũ trước khi ghi đè (`archive`):** `EP_28/archive/reroll_v1/` (`006`, `014`, `016`, `017`, `018`, `019`, `027`) và `EP_28/archive/1k_original_backup/` (`41` bản `1K Original`).
> - **Độ phân giải đã khóa & kiểm chứng:** **`54 / 54` ảnh đạt chuẩn 4K Upscaled (`5504×3072` `16:9`)** (`0` file thiếu, `0` file dư, `0` file `pending_4k`!).
> - **Bảng duyệt tổng hợp:**
>   - [pilot_001_004_contact.jpg](file:///e:/Finn/EP_28/pilot_001_004_contact.jpg) (`001`–`004`)
>   - [batchA_005_014_contact.jpg](file:///e:/Finn/EP_28/batchA_005_014_contact.jpg) (`005`–`009`, `014`)
>   - [batchB_015_024_contact.jpg](file:///e:/Finn/EP_28/batchB_015_024_contact.jpg) (`015`–`024`)
>   - [batchC_010_013_025_034_contact.jpg](file:///e:/Finn/EP_28/batchC_010_013_025_034_contact.jpg) (`010`–`013`, `025`–`034`)
>   - [batchD_035_044_contact.jpg](file:///e:/Finn/EP_28/batchD_035_044_contact.jpg) (`035`–`044`)
>   - [batchE_045_054_contact.jpg](file:///e:/Finn/EP_28/batchE_045_054_contact.jpg) (`045`–`054`)
>   - [reroll_6_contact.jpg](file:///e:/Finn/EP_28/reroll_6_contact.jpg) (`027`, `016`, `017`, `019`, `006`, `014` — đã xử lý 100% lỗi `PARTIAL_RESCUE`!)

---

## 1. Kết Quả Hậu Kiểm 4 Tầng Sau Vòng Re-Roll (`54/54` Ảnh Sản Xuất)

| Tầng QC | Số lượng | Danh sách cảnh | Trạng thái |
| :--- | :--- | :--- | :--- |
| **`USABLE_CLEAN`** | **54 / 54** | `001`..`054` (trọn tập) | Đạt 100% khuôn mặt, trang phục (Fin romper ếch xanh sát nách, Ruby nơ hồng bên TRÁI giải phẫu, Alex áo khoác bò + áo T-Rex xanh), tỷ lệ bể xanh `~95 cm` đồng nhất (`006`, `008`, `014`), dây nối vòi đồng + viên vàng `SUPER JUMBO` (`014`), kết cấu bọt biển xốp lỗ trên toàn bộ khủng long, chính tả tiếng Anh chuẩn 100% (`011`, `012`, `026`, `027`, `030`, `034`, `"DINO PARK"` `045`–`054`). |
| **`PARTIAL_RESCUE`** | **0** | — | Đã re-roll xong 6/6 (`027`, `016`, `017`, `019`, `006`, `014`). |
| **`MISNAMED`** | **0** | — | Khớp 1:1 `001.jpg`..`054.jpg`. |
| **`UNUSABLE_100%`** | **0** | — | Không còn ảnh lỗi. |

---

## 2. Kết Quả Hậu Kiểm 4 Tầng Bộ Video `1080p` (`36 / 36` Clip trong `EP_28/video/`)
> **Thông số kỹ thuật (`ffprobe`):** Toàn bộ **`36 / 36` clip** đều đạt chuẩn **`1920×1080` (`h264`, `24 fps`, có tiếng `AAC`)**, `0` file thiếu, `0` file hỏng, tổng thời lượng `325.14s` (`edit_plan.json`: `322s`).
> **Bảng duyệt khung hình video:** [video_qc_sheet_1.jpg](file:///e:/Finn/EP_28/video_qc_sheet_1.jpg) · [video_qc_sheet_2.jpg](file:///e:/Finn/EP_28/video_qc_sheet_2.jpg) · [video_qc_closeup.jpg](file:///e:/Finn/EP_28/video_qc_closeup.jpg)

### A. Đã Sửa Tên & Dọn Trùng (`15` file đổi tên + `1` bản lỗi lưu trữ)
- **3 file đặt tên `000*` đã đối chiếu khung hình & đổi tên chuẩn:**
  - `000.mp4` → **`030.mp4`** (`[QUIZ_BOARD]` #1)
  - `000a.mp4` → **`036-037.mp4`** (Cả nhà bước ra hiên & ôm Stegosaurus hồng)
  - `000b.mp4` → **`049-050.mp4`** (Cả nhà cụng ly & Fin ôm khủng long vàng)
- **12 file còn hậu tố hash Flow (`_..._1080p.mp4`) đã làm sạch tên:** `002-003.mp4`, `017-018.mp4`, `038.mp4`, `039.mp4`, `040-041.mp4`, `042.mp4`, `043-044.mp4`, `045.mp4`, `046.mp4`, `047-048.mp4`, `051.mp4`, `052-053.mp4`.
- **Xử lý trùng `054`:** Bản cũ `054.mp4` bị **lỗi nhân đôi nhân vật nặng** (2 Fin, 2 Ruby, 2 Alex) → đã lưu trữ vào `EP_28/archive/video_rejected/054_dup_chars_OLD.mp4`; nâng bản mới **`054_6c5a3ac8_1080p.mp4`** (sạch 10/10 đúng 5 thành viên, không nhân đôi, chữ `"DINO PARK"` chuẩn) lên làm **`054.mp4`**.

### B. Phân Loại 4 Tầng Chất Lượng Video Sau Hậu Kỳ Ghép (`36 / 36` Clip `USABLE_CLEAN`!)
- **Bảng xác minh sau hậu kỳ:** [video_qc_spliced_verify.jpg](file:///e:/Finn/EP_28/video_qc_spliced_verify.jpg)
- **Đã xử lý triệt để 2 clip cuối bằng `ffmpeg` (`1920×1080`, `24 fps`, `h264 crf=16`, `aac 192k 48kHz`, giữ toàn bộ bản thô trong `EP_28/archive/video_rejected/`):**
  - **[001.mp4](file:///e:/Finn/EP_28/video/001.mp4) (`5.000s`, `4.56 MB`):** Cắt gọn Shot 1 (`0.000s → 5.000s`) từ bản render mới `001_05a7e3d7_1080p.mp4` ngay trước điểm cắt `5.041667s` sang cảnh `003` — giữ sạch 100% cảnh mở đầu Alex khoe hũ 50 viên nhộng cho Fin, không lộ sớm khủng long, không lặp `003` đã có trong `002-003.mp4`.
  - **[036-037.mp4](file:///e:/Finn/EP_28/video/036-037.mp4) (`10.000s`, `16.30 MB`):** Ghép chuẩn xác tại đúng khung cắt `t = 5.000s` (frame `120`) giữa **Shot 1 (`0.000s → 5.000s`) bản v1** (đúng 5 người bước ra hiên, không nhân đôi) + **Shot 2 (`5.000s → 10.000s`) bản b** (1 chú T-Rex bọt biển sạch, không bị 2 đầu, Ruby ôm Stegosaurus hồng cực mượt).

| Tầng QC | Số lượng | Danh sách clip | Trạng thái |
| :--- | :--- | :--- | :--- |
| **`USABLE_CLEAN`** | **36 / 36** | Toàn bộ `001.mp4`..`054.mp4` khớp 1:1 `edit_plan.json` | **100% đạt chuẩn `1920×1080` `24 fps` `AAC`, sẵn sàng dựng bản tổng hợp & ghép phần Giáo viên ESL!** |
| **`PARTIAL_RESCUE`** | **0** | — | Đã ghép hoàn chỉnh `036-037.mp4`. |
| **`UNUSABLE_100%`** | **0** | — | Đã thay và cắt sạch `001.mp4` (cùng `054.mp4` trước đó). |
| **`MISNAMED`** | **0** | — | Khớp 1:1 với `edit_plan.json`. |


---

## Ghi chú dọn dẹp 2026-12-12

Tập đã hoàn thành. Các file thử nghiệm/phiên bản trung gian được nhắc ở trên (contact sheet `batch*_contact.jpg`/`pilot_001_004_contact.jpg`, QC sheet, `archive/`, `alternates/`, `qc_video_sheets/`, `video_qc_*.jpg`) đã chuyển vào Thùng rác Windows. Bản chính thức còn lại: `image/`, `video/`.
Nhật ký chi tiết: `_archive_bootstrap/context_cleanup_20261212/EP26_31_recycle_log.txt`.
