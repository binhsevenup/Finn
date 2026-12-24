# HAI LUỒNG SẢN XUẤT VIDEO — `start_frame` vs `start_end_frame` (v7.9)

> Nguồn: nghiên cứu Flow *Frames to Video* (khung đầu + khung cuối), hướng dẫn `DT Flow Auto` (`MODE: frames`, `START:`/`END:`, không nhận `REF:`/`@tên`), và thử nghiệm thật ở Kid-song `EP_02` (`ep02_vid_001-002`, `ep02_vid_004-005` render bằng `MODE: frames`). Máy đọc: `video_production_modes` trong canon JSON. Gate: `audit_gate.py` (`VIDEO MODE`, `FRAMES …`, `MULTI-CUT CLONE RISK`). Xuất lô: `export-flow`.

## 1. Hai luồng, tách rõ

| | **Luồng A — `start_frame`** (mặc định) | **Luồng B — `start_end_frame`** (chọn lọc) |
| :--- | :--- | :--- |
| Flow | `MODE: video` (Omni 1.2 Flash) | `MODE: frames` (Omni 1.2 Flash; dự phòng Veo 3.1 Lite ~8s) |
| Đầu vào | Image 1 = ảnh sản xuất `NNN.jpg` (khung đầu chính xác) + `≤ 6` ref gốc (`≤ 7` tổng) | `START: NNN.jpg` + `END: MMM.jpg` hoặc `NNNe.jpg`; **không** ref, **không** `@tag` — danh tính lấy từ 2 khung |
| Cú máy | 1 shot (2 shot chỉ khi bất khả kháng → cảnh báo clone) | **Đúng 1 shot liên tục** (có cắt cứng → Flow làm crossfade/morph) |
| Lô xuất | `batches/dt_flow_auto_videos_start_frame_XX.txt` + `flow_studio_director_videos_XX.json` | `batches/dt_flow_auto_videos_start_end_XX.txt` |
| QC trọng tâm | Nhân bản sau cắt cứng, bịa hành động đuôi | Crossfade/morph & trôi mặt ở 40–60% thời lượng |

Thứ tự render: ảnh `NNN.jpg` → khung cuối `NNNe.jpg` (sửa từ ảnh gốc) → luồng A → luồng B.

## 2. Khi nào dùng `start_end_frame`

**Phải thỏa TẤT CẢ:**
1. Hai khung cùng `@env`, cùng ánh sáng, cùng ô camera (hoặc camera di chuyển vật lý được giữa hai ô).
2. Cùng `≤ 2` nhân vật đọc được ở cả hai khung (vào/ra chỉ từ mép khung).
3. Chuyển động giữa hai khung là **một** hành động liên tục, hợp lý trong thời lượng (`≤ 8s`).
4. Trạng thái cuối quan trọng: đặt/trao đạo cụ, nhân vật tới đúng vị trí, tư thế dừng sau thoại, hoặc clip sau phải bắt đầu đúng trạng thái này.

**Trường hợp điển hình:**
- Clip gộp `NNN-MMM` mà cảnh `MMM` là diễn tiến liên tục của `NNN` → thay clip 2 shot cắt cứng bằng 1 shot nội suy `START: NNN` → `END: MMM` (xóa nguồn `MULTI-CUT CLONE RISK`).
- Clip thoại hay bịa hành động đuôi → khóa tư thế dừng bằng `NNNe.jpg`.
- Trao đạo cụ / đổi vị trí mà `continuity_ledger` theo dõi.

**Giữ `start_frame` khi có BẤT KỲ:** đổi góc/cỡ cảnh (toàn → cận, ngược trục) → tách thành 2 clip `start_frame`; đổi bối cảnh/giờ/ánh sáng; nhân vật mới hiện giữa khung hoặc `> 2` nhân vật; camera xoay lớn/hành động nhanh mà trạng thái cuối không quan trọng; cảnh phản ứng mở. **Đa số cảnh vẫn là `start_frame`.**

## 3. Khung cuối `NNNe.jpg`

- Chỉ dùng khi khung cuối **không** phải ảnh sản xuất có sẵn của cảnh kế tiếp.
- Viết trong `image_XX.md` dưới tiêu đề `NNNe |`, mô tả **chỉ phần thay đổi** (tư thế, biểu cảm, vị trí đạo cụ) và khóa: *same camera, same framing and lens, same lighting, same background as NNN*.
- `export-flow` tự thêm `REF: epXX_img_NNN` để Flow tạo `NNNe` như một **bản sửa** của `NNN.jpg` (0 credit). Có thể dùng `flow_edit_image` thay thế. Không tạo mới từ đầu.
- `verify-render` chấp nhận tên `NNNe.jpg`, báo `FRAMES NOT READY` nếu thiếu và `FRAMES SIZE MISMATCH` nếu hai khung khác kích thước.

## 4. Trường JSON trong `video_XX.md`

```json
{
  "video_mode": "start_end_frame",
  "start_frame_image": "013.jpg",
  "end_frame_image": "015.jpg",
  "duration": "8 seconds",
  "shots": [ { "start": 0, "end": 8, "image_anchor": "013.jpg", "transition_out": "end of clip", "...": "..." } ]
}
```
- Không ghi `video_mode` ⇒ `start_frame`. `edit_plan.json` có thể ghi `"video_mode"` cho từng clip; gate báo `VIDEO MODE SYNC` nếu lệch.
- `references` vẫn khai báo để gate kiểm `REF SYNC`/registry, nhưng luồng B **không** gắn ref nên không tính `@REF LIMIT`.
- Prompt luồng B mô tả **hành trình** giữa hai khung (camera + chuyển động + nhịp + thoại), không mô tả lại điểm đầu/điểm cuối.

## 5. Mã lỗi gate

| Mã | Mức | Ý nghĩa |
| :--- | :--- | :--- |
| `VIDEO MODE` | ERROR | Giá trị `video_mode` không hợp lệ |
| `FRAMES START` / `FRAMES END` / `FRAMES END MISSING` / `FRAMES ORDER` | ERROR | Sai tên/thiếu/ngược thứ tự khung |
| `FRAMES HARD CUT` | ERROR | Luồng B có `> 1` shot |
| `FRAMES IMAGE MISSING` | ERROR | Khung không có prompt `NNN |`/`NNNe |` trong `image_XX.md` |
| `FRAMES ENV JUMP` | ERROR | Khung đầu/cuối khác `@env` trong `kb` |
| `FRAMES CAMERA JUMP` / `FRAMES MORPH RISK` / `FRAMES DURATION` | WARNING | Khác ô camera / `> 2` nhân vật / `> 8s` |
| `MULTI-CUT CLONE RISK` | WARNING | Luồng A có `≥ 2` shot cắt cứng |

---

## 6. Ánh xạ sang nhánh **Meta Muse Video 2 (`muse-video-2.0`)** *(chi tiết: `references/muse2_production_agent.md`)*

- Muse Video 2 không dùng cặp `START:`/`END:` như Flow `MODE: frames`, mà thay thế bằng bộ đôi:
  1. **Khóa đầu + biên dừng (`@Image1` + `STOP.`):** Ảnh `NNN.jpg` làm Clean First Frame + ảnh nhân vật/bối cảnh/đạo cụ trực tiếp từ `EP_XX/refs/` (kèm khóa `single uninterrupted full-frame 16:9, zero grid borders`) + khóa tư thế kết thúc kèm từ khóa `STOP.` để chặn bịa hành động đuôi.
  2. **Nối cảnh liên tục (`previous_video` + Delta Prompt) & Sửa cục bộ (`reference_videos`):** Dùng cho các chuỗi hành động dài trong cùng phòng/ánh sáng (thay cho clip gộp cắt cứng dễ sinh clone) và sửa `1–2` chi tiết lỗi mà giữ nguyên diễn xuất.
- Ưu tiên Muse Video 2 cho các cảnh cần **khóa giọng định kỳ bằng `@Audio1`** hoặc cần **`> 7` ảnh tham chiếu đơn**. Luôn upscale từ `720p @ 24fps` gốc lên `1080p`/`4K` ở hậu kỳ.
