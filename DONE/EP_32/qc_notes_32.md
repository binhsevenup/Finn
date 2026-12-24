# EP_32 — QC notes (human review)

Khoanh đỏ / mũi tên trên ảnh chụp là ký hiệu của người duyệt, không phải chi tiết trong phim.

## Round 1 & Round 2 — Image Still QC (`001..054`, `1344×756` — 2026-12-12)
- **Trạng thái ảnh sản xuất (`EP_32/image/`):** **`54 / 54` đạt `USABLE_CLEAN` (`001.jpg`..`054.jpg`)** — sẵn sàng bước sang sản xuất Video (`flow_studio_director_videos_32.json`).
- **Round 1:** `49/54` đạt sạch ngay lần đầu; `5/54` (`005`, `008`, `023`, `024`, `044`) bị loại và lưu dự phòng tại `E:\Finn\EP_32\archive\rejected_images_round1\`.
- **Round 2 (2026-12-12 09:29):** Đã soi độ phân giải gốc cả `5/5` ảnh tạo bù (`005`, `008`, `023`, `024`, `044`) — **đạt 100%**, đã đổi tên ghép đủ `54/54` trong `E:\Finn\EP_32\image\`.

| QC # | Clip ID | Time | Frame file | Area | Problem | Expected result | Root cause | Fixed in | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | `005` | Image | `005.jpg` | Bậc thềm cửa bếp | Đảo ngược độ cao bậc thềm & hướng đi so với `006–007`. | Fin & xe kéo đỏ ở trên sàn bếp cao đối diện mép bậc hụt xuống `25 cm`. | Prompt cũ viết `raised kitchen-to-patio exit step`. | `005.jpg` (Round 2) | VERIFIED_CLEAN |
| 02 | `008` | Image | `008.jpg` | Cầu dốc gỗ `#2` | Tấm bảng gỗ bị gác lên ghế đẩu gỗ cạnh đảo bếp thay vì bậc thềm `25 cm`. | Góc cao `60°` tấm bảng gỗ bắc trực tiếp qua bậc thềm sàn gạch `25 cm` (không có ghế đẩu). | Mô tả `cell 7` cũ nhắc `two-step wooden stool`. | `008.jpg` (Round 2) | VERIFIED_CLEAN |
| 03 | `023` | Image | `023.jpg` | Ruby + chong chóng `#4` | Nơ hồng Ruby sai bên + scooter thu nhỏ dị dạng dính chong chóng trên cầu. | Nơ hồng bên trái giải phẫu (`viewer-right`), Ruby cầm tay que chong chóng rời, đúng 6 vịt con. | `prop #4` nhắc cả scooter khiến AI ghép scooter lên cầu. | `023.jpg` (Round 2) | VERIFIED_CLEAN |
| 04 | `024` | Image | `024.jpg` | Ruby + đàn vịt `#8` | Nơ hồng Ruby sai bên + dư 7 vịt con + que chong chóng cắt qua Fin. | Nơ hồng bên trái giải phẫu (`viewer-right`), Ruby cầm chong chóng tách rõ, đúng 6 vịt con. | Thiếu khóa `viewer-right` và số lượng cứng 6 vịt con. | `024.jpg` (Round 2) | VERIFIED_CLEAN |
| 05 | `044` | Image | `044.jpg` | Raccord vị trí đồi cỏ | Fin & xe bánh kem nhảy cóc lên sát bậc chòi picnic trước cảnh `045`. | Fin & xe ở dưới chân đồi (móc xanh cài tay kéo đỏ), Bố Ben trên lan can chòi đỉnh đồi kéo dây. | `cell 2` cũ ghi `near top of grassy slope`. | `044.jpg` (Round 2) | VERIFIED_CLEAN |

---

## Round 1 — Video Audio+Visual QC (`33/33` clips · `1280×720` `24fps` `8.04s` — 2026-12-12)
- **Tổng kết 4 tầng:**
  - **`USABLE_CLEAN`:** **`27 / 33`** clip (`002-003`, `004`, `005`, `006`, `007-008`, `009`, `012-013`, `014`, `015-016`, `019-020`, `021-022`, `023-024`, `025-026`, `029-030`, `031`, `032-033`, `034`, `035-036`, `040`, `041-042`, `043-044`, `045-046`, `047`, `048-049`, `050-051`, `052-053`, `054`).
  - **`PARTIAL_RESCUE`:** **`2 / 33`** clip (`001` — Emma nói lắp `"cake-cake"` ở `00:03–00:04`, nên tạo lại hoặc cắt 1 chữ trên track audio; `039` — bóng mờ chồng hình ở `00:06`, cứu 0 credit bằng cách cắt gọn tại `t = 5.5s`).
  - **`UNUSABLE_100%` (Bắt buộc làm lại):** **`4 / 33`** clip (`010-011`, `017-018`, `027-028`, `037-038`).
  - **`MISNAMED`:** **`0 / 33`** clip.

| QC # | Clip ID | Time | Frame file | Area | Problem | Expected result | Root cause | Fixed in | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| V01 | `001` | `00:03–00:04` | `001_20261212-1059_v1.mp4` | Audio thoại Emma | Emma nói lắp 2 lần chữ `"birthday cake-cake is ready"`. | Phát âm chuẩn `"Our strawberry birthday cake is ready!"` không lặp từ. | AI TTS/speech glitch (`PARTIAL_RESCUE` — sửa track tiếng hoặc render lại). | `001_20261212-1331_v1.mp4` (Round 2) | VERIFIED_CLEAN |
| V02 | `010-011` | `00:05–00:06` | `010-011_20261212-1100_v1.mp4` | Chuyển động Fin + xe | Fin xuyên thân/ngồi đè lên xe bánh kem rồi dịch chuyển sang phải ở `00:07`. | Fin giữ nguyên bên cạnh xe, giật lùi tránh tia nước sạch sẽ không xuyên vật thể. | Morph lỗi khi đổi góc giữa `010` và `011`. | `010-011.mp4` (Round 3 · `10.00s`) | VERIFIED_CLEAN |
| V03 | `017-018` | `00:00–00:03` | `017-018_20261212-1102_v1.mp4` | Nền nhà & cửa gara | Nền tường gạch & cửa gara bị nhòe mờ chồng nền trời xanh (ghost smear) suốt 3 giây đầu. | Nền nhà gạch & cửa gara sắc nét liên tục từ `00:00` đến `00:08`. | Lỗi trộn khung hình đầu (`017`). | `017-018_20261212-1332_v1.mp4` (Round 2) | VERIFIED_CLEAN |
| V04 | `027-028` | `00:00–00:04` | `027-028_20261212-1102_v1.mp4` | Nhân bản nhân vật | Xuất hiện **2 Ruby + 2 Fin + 2 xe bánh kem** cùng lúc (tiền cảnh + đầu cầu phía xa). | Chỉ duy nhất 1 Ruby, 1 Fin và 1 xe bánh kem trong khung hình. | AI nhân bản nhân vật từ ảnh góc cao `027`. | `027-028.mp4` (Round 3 · `10.00s`) | VERIFIED_CLEAN |
| V05 | `037-038` | `00:05–00:07` | `037-038_20261212-1103_v1.mp4` | Nhân bản nhân vật | Xuất hiện **2 Anh Alex cùng lúc** (1 Alex cầm ván trượt bên trái + 1 Alex đẩy xe bên phải). | Chỉ duy nhất 1 Anh Alex vẫy tay/chỉ đường và 1 bé Fin kéo xe. | AI nhân bản nhân vật khi chuyển cảnh `037 -> 038`. | `037-038_20261212-1332_v1.mp4` (Round 2) | VERIFIED_CLEAN |
| V06 | `039` | `00:06` | `039_20261212-1103_v1.mp4` | Chuyển cảnh cuối clip | Bóng mờ chồng hình (ghost cross-dissolve 2 bé Fin) ở `00:06` sau khi đã nói xong thoại. | Hình ảnh sạch không bị chồng bóng. | Cứu 0 credit hoặc render lại. | `039_20261212-1332_v1.mp4` (Round 2) | VERIFIED_CLEAN |

---

## Round 2 — Video Audio+Visual QC (`6` clip render bù · `1280×720` `24fps` `8.00s` — 2026-12-12 13:36)
- **Đã lưu trữ 6 bản lỗi Round 1 vào:** `E:\Finn\EP_32\archive\rejected_videos_round1\` — thư mục `E:\Finn\EP_32\video\` hiện còn sạch đúng **`33 / 33`** clip khớp 1:1 `edit_plan.json`.
- **Kết quả kiểm duyệt 6 clip Round 2 (soi trực tiếp cả video + audio + bảng lưới `0.5s`):**
  - **`4 / 6` đạt `USABLE_CLEAN` 100% (cả hình & tiếng):**
    - `001_20261212-1331_v1.mp4`: Hết hoàn toàn lỗi nói lắp; Emma đọc rõ `"One shiny ribbon latch. Our strawberry birthday cake is ready!"` (kết thúc ~`00:05`, dư ~3s đuôi sạch), hình ảnh đẹp tuyệt đối.
    - `017-018_20261212-1332_v1.mp4`: Tường gạch & cửa gara sắc nét 100% từ `00:00–00:08`, Fin giũ nước dù và gấp dù mượt, thoại trọn vẹn `"Whew! We made it past the water spray. Shake, shake, dry. Next stop, the park path."`.
    - `037-038_20261212-1332_v1.mp4`: Hết hoàn toàn lỗi nhân bản Alex (chỉ 1 Alex nhặt ván trượt chỉ đường và chạy trước + 1 Fin kéo xe), thoại đầy đủ cả câu của Fin và Alex.
    - `039_20261212-1332_v1.mp4`: Hết hoàn toàn bóng mờ chồng hình ở `00:06`, hình ảnh sạch suốt `8s`, thoại đầy đủ `"Oh, look up there. That green park hill is so steep."` kèm tiếng cười nhỏ dễ thương.
  - **`2 / 6` đạt `PARTIAL_RESCUE` (Hình ảnh 100% sạch — chỉ hụt 1–2 âm tiết cuối ở giây `8.0s`, cứu `0 credit` bằng cắt gọn đuôi khi dựng):**
    - `010-011_20261212-1331_v1.mp4`: **Hình ảnh sạch 100%** (hết hoàn toàn lỗi xuyên xe bánh kem, Fin giật lùi tránh tia nước tự nhiên). **Audio:** hụt chữ `"up!"` ở cuối (`"...Psh! Oh no, back—"` bị cắt ngang tại `t = 8.0s`). **Cách cứu 0 credit:** cắt gọn tại `t = 7.45s` ngay sau `"Oh no!"` (câu cảm thán tròn nghĩa) hoặc dùng `Extend` nếu muốn giữ `"back up!"`.
    - `027-028_20261212-1332_v1.mp4`: **Hình ảnh sạch 100%** (hết hoàn toàn lỗi nhân bản 2 Ruby/2 Fin, Ruby đi scooter có chong chóng rời đi mượt). **Audio:** hụt cụm `"the top!"` ở cuối (`"...See you at—"` bị cắt ngang tại `t = 8.0s` do 26 từ trong khung `8s`). **Cách cứu 0 credit:** cắt gọn tại `t = 7.55s` ngay sau `"See you!"` (lời chào tròn nghĩa khi Ruby lướt scooter đi).
- **Tổng kết toàn tập `EP_32` sau Round 2 (`33 / 33` clip):**
  - **`USABLE_CLEAN`:** **`31 / 33`** clip
  - **`PARTIAL_RESCUE` (Cứu 0 credit bằng trim đuôi khi dựng):** **`2 / 33`** clip (`010-011` trim `@ 7.45s`, `027-028` trim `@ 7.55s`)
  - **`UNUSABLE_100%`:** **`0 / 33`** clip
  - **`MISNAMED`:** **`0 / 33`** clip

---

## Round 3 — Video Audio+Visual QC (`2` clip mới `10.00s`) & AI Super-Resolution `1080p` (`33/33` clips — 2026-12-12 14:16)
- **Kiểm duyệt 2 clip render mới (`1280×720` `24fps` `10.00s`):**
  - `010-011.mp4`: **`USABLE_CLEAN` 100%** — hình ảnh sạch (hết lỗi xuyên xe, nhảy lùi tránh tia nước mượt), thoại đủ 100% `"Wait, what is that clicking sound? Shh... tiptoe, tiptoe... Psh! Oh no, back up!"` + tiếng cười nhỏ ở cuối.
  - `027-028.mp4`: **`USABLE_CLEAN` 100%** — hình ảnh sạch (không nhân bản, Ruby đi scooter rời đi mượt), thoại đủ 100% `"Good job, Captain Fin. Watch out for those bumpy tree roots ahead. I will tell Dad you are halfway there, Fin. See you at the top!"`.
  - Đã chuyển 2 bản Round 2 cũ vào `E:\Finn\EP_32\archive\rejected_videos_round2\`.
- **Tổng kết kiểm kê `EP_32/video/`:** **`33 / 33` `USABLE_CLEAN`** (`0 PARTIAL_RESCUE`, `0 UNUSABLE_100%`, `0 MISNAMED`).
- **AI Super-Resolution `1080p` (`E:\Finn\EP_32\video_1080p_ai\`):**
  - Pipeline: `Real-ESRGAN` (`realesr-animevideov3-x2`, GPU RTX 5060) → `FFmpeg` (`scale=1920:1080:flags=area,setsar=1`, `libx264 -crf 17`, `yuv420p`, `-c:a copy`) + hậu kiểm `ffprobe`.
  - Kết quả: **`33 / 33` `PASS_AI_SR`** (`0` lỗi, thời gian chạy `18m0s`), đặt tên chuẩn `001.mp4`..`054.mp4` khớp 1:1 `edit_plan.json`, manifest lưu tại `E:\Finn\EP_32\video_1080p_ai\upscale_manifest_32.csv`.
- **AI Super-Resolution `4K` chuẩn màu `BT.709` (`E:\Finn\EP_32\video_4k_ai\` — 2026-12-12 16:10):**
  - Pipeline: `Real-ESRGAN` (`realesr-animevideov3 -s 3`, `1280×720 → 3840×2160`, GPU RTX 5060) → `FFmpeg` (`scale=in_range=full:in_color_matrix=bt601:out_range=limited:out_color_matrix=bt709,format=yuv420p,setsar=1`, `h264_nvenc -preset p5 -cq 18 -pix_fmt yuv420p`, khóa đủ 5 thẻ VUI `BT.709`, `-c:a copy`, `-movflags +faststart`) + ghi qua `.partial.mp4` + hậu kiểm `ffprobe`.
  - Kết quả: **`33 / 33` `PASS_4K_BT709`** (`0` lỗi, thời gian chạy `33m9s`), xác minh `3840x2160` + `yuv420p/tv/bt709/bt709/bt709`, giữ nguyên `EP_32/video/` bất biến; manifest lưu tại `E:\Finn\EP_32\video_4k_ai\upscale_4k_manifest_32.csv`.
  - *Trạng thái `pipeline_state.json`: `approved` (`PHASE_5_COMPLETE_APPROVED`).*
