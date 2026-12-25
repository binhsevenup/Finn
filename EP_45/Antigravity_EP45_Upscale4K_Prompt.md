# [PHIM] EP_45 — AI Upscale 4K toàn tập (M01–M15) + ghép master

Bạn là Antigravity, chạy trên PC của người dùng (RTX 5060). Đây là vòng **[PHIM]** độc lập: chỉ upscale + ghép phim EP_45. **Cấm** sửa hệ thống/quy trình/tài liệu chuẩn trong vòng này, cấm đụng EP khác.

## Đọc trước khi làm
1. `E:\Finn\AGENTS.md`
2. `E:\Finn\FFmpeg_Upscale_Handbook_VI.md` (§10 preset, §11 video/AI, §12 manifest)
3. `E:\Finn\EP_45\qc_notes_45.md` (15/15 USABLE_CLEAN, 14 seam pixel-chained, tổng 310.79s, 1280x720@24fps)
4. Manifest mẫu chuẩn cột: `E:\Finn\DONE\EP_34\video_4k_ai\upscale_video_4k_manifest.csv`

## Phương thức đã chốt (không tự đổi)
- **Real-ESRGAN `realesr-animevideov3` scale x3**: 1280x720 → 3840x2160 đúng hệ số, không resample phụ. Đây là phương thức đã chứng minh ở EP_32–EP_35 (~53s cho clip 8s, ~55MB/clip 8s ở 4K).
- Exe: `E:\Tools\realesrgan-ncnn-vulkan\realesrgan-ncnn-vulkan.exe`, model files `realesr-animevideov3-x3.*` đã có sẵn trong `models\`.
- **Cấm** thay bằng Lanczos/FFmpeg scale thuần nếu gặp lỗi — dừng và báo lỗi nguyên văn. Lanczos chỉ là fallback khi người dùng duyệt riêng.
- Nguồn bất biến: `E:\Finn\EP_45\video\M01.mp4` … `M15.mp4` (M09 tên file là `M09-phuong-an-sai.mp4`, vẫn là M09 theo qc_notes). Không ghi đè, không đổi tên nguồn.

## Kiểm tra trước (bắt buộc, báo số liệu)
- Dung lượng trống ổ E: cần tối thiểu ~15GB trống (output 4K ước ~2.1GB + frame tạm từng clip). Thiếu thì dừng báo.
- `ffmpeg -version`, `ffprobe` chạy được; exe Real-ESRGAN tồn tại.

## Pilot trước — M09 (12.06s, ngắn nhất)
1. Trích frame PNG từ M09 ở đúng 24fps, giữ nguyên thứ tự/đếm frame (kỳ vọng ~289 frame).
2. Chạy Real-ESRGAN: `-n realesr-animevideov3 -s 3 -f png` trên toàn bộ frame, GPU Vulkan.
3. Ghép lại video 3840x2160@24fps, `yuv420p`, tag màu `tv/bt709/bt709/bt709`, libx264 CRF17 preset medium, mux audio gốc của M09 nguyên vẹn (`-c:a copy` ở bước clip; loudnorm chỉ làm một lần ở master cuối).
4. QC pilot: ffprobe (3840x2160, 24fps, duration khớp nguồn ±0.1s, có audio), trích 3 frame (đầu/giữa/cuối) + crop 100% vùng mặt Fin và chữ/đạo cụ, so với frame nguồn upscale Lanczos đối chứng. Kiểm flicker bằng cách xem 2 giây liên tục quanh frame giữa.
5. **Chỉ khi pilot PASS mới chạy batch.** Pilot FAIL (lệch màu, flicker nặng, mất frame, sai duration) thì dừng, giữ bằng chứng, báo cáo — không chạy tiếp 14 clip còn lại.

## Batch M01–M15
- Lặp đúng quy trình pilot cho từng clip, output `E:\Finn\EP_45\video_4k_ai\M01.mp4` … `M15.mp4`.
- Xử lý từng clip một: trích frame → upscale → ghép → verify → **xóa frame tạm của clip đó** rồi mới sang clip kế (frame PNG 4K rất nặng, cấm tích cả tập).
- Ghi `E:\Finn\EP_45\video_4k_ai\upscale_video_4k_manifest.csv` đúng cột mẫu EP_34: `clip_id,input,output,model,src_res,dst_res,pix_fmt,color_vui,duration,audio,size_mb,seconds,status`. Model ghi `realesr-animevideov3 x3 -> 4K BT.709`. Status `PASS_TECHNICAL` chỉ khi ffprobe khớp 3840x2160 + duration + audio.
- Clip nào đã có output PASS thì skip (ghi SKIP_EXISTS), không render lại.

## Ghép master 4K + chuẩn âm
1. Concat M01→M15 theo thứ tự bằng concat demuxer `-c copy` (giữ nguyên frame seam), ra bản trung gian.
2. Loudnorm 2-pass toàn tập về **-14 LUFS, TP=-1.5, LRA=11**, chỉ re-encode audio (`-c:v copy`, AAC 192k 48kHz), faststart. Output cuối: `E:\Finn\EP_45\EP45_full_episode_4K.mp4`.
3. Verify master: ffprobe duration ~311.2s (5m11s), 3840x2160@24fps, đo lại loudness sau render và báo số thật; trích contact sheet mỗi 20 giây `E:\Finn\EP_45\contact_sheet_4k_45.jpg`; kiểm 14 điểm nối (frame trước/sau mỗi seam không đen, không freeze, không mất tiếng).

## Báo cáo cuối (bắt buộc đủ)
- Bảng 15 clip: duration, size MB, giây xử lý, status — khớp manifest CSV.
- Master 4K: đường dẫn, size, duration, loudness đo sau render.
- Pilot QC kết luận + mọi bất thường (flicker, lệch màu, frame lỗi) — nói thẳng, không tô hồng.
- Không tự cập nhật pipeline_state/qc_notes trong vòng này; việc ghi trạng thái để vòng verify riêng của Muse sau khi người dùng duyệt master.
