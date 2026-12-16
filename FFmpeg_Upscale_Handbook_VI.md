# FFmpeg Upscale — Technical Handbook

**Tài liệu kỹ thuật tiếng Việt | Image Upscaling & Production Pipeline | v1.0**

Phạm vi: upscale ảnh tĩnh, ảnh tham chiếu nhân vật, anime 2D, hoạt hình 3D, background, thumbnail và keyframe. Mục tiêu: tăng kích thước pixel với sai lệch thấp, kiểm soát chất lượng và tự động hóa. Có phần mở rộng cho video và AI super-resolution.

**Trạng thái xác minh:** Các URL bên dưới là địa chỉ tài liệu dự án FFmpeg và thư viện liên quan; không kiểm tra được trực tuyến phiên bản mới nhất trong phiên này. Các cấu hình scale Lanczos, bicubic, zscale Lanczos, unsharp, pad, Lanczos param0 và xuất RGBA đã chạy thành công trên ảnh PNG tổng hợp với FFmpeg 7.1.5 (Linux). Đây là kiểm tra chức năng, không phải benchmark chất lượng hoặc xác nhận trên Windows/Google Flow. Các script Windows và phần mở rộng không được chạy thử trong môi trường này.

## 1. Bộ tài liệu chính thức cần đọc

| Ưu tiên | Tài liệu | Nội dung cần đọc |
|---|---|---|
| P0 | [FFmpeg Scaler](https://ffmpeg.org/ffmpeg-scaler.html) | libswscale, sws_flags, param0/param1, dither, thuật toán nội suy |
| P0 | [FFmpeg Filters](https://ffmpeg.org/ffmpeg-filters.html) | scale, zscale, format, pad, crop, setsar, unsharp, split, ssim, psnr |
| P0 | [FFmpeg CLI](https://ffmpeg.org/ffmpeg.html) | input/output, -vf, -filter_complex, -pix_fmt, -frames:v, -benchmark, -n |
| P0 | [FFprobe](https://ffmpeg.org/ffprobe.html) | JSON, show_entries, show_streams, select_streams |
| P1 | [FFmpeg Formats](https://ffmpeg.org/ffmpeg-formats.html) | image2, image sequences, update, pattern_type |
| P1 | [FFmpeg Codecs](https://ffmpeg.org/ffmpeg-codecs.html) | encoder PNG, JPEG, WebP; phân biệt encoding và scaling |
| P1 | [FFmpeg Utilities](https://ffmpeg.org/ffmpeg-utils.html) | cú pháp biểu thức, video size, escape, quoting |
| P1 | [zimg](https://github.com/sekrit-twc/zimg) | resampling, color conversion, bit depth; nền tảng của zscale |
| P2 | [libplacebo](https://libplacebo.org/) | GPU processing, các kernel resampling nâng cao |
| P2 | [FFmpeg libswscale API](https://ffmpeg.org/doxygen/trunk/group__libsws.html) | tích hợp mức thư viện C/C++ |
| P2 | [FFmpeg Download](https://ffmpeg.org/download.html) | lựa chọn bản build, nền tảng và mã nguồn |

Nên học P0 trước. Tài liệu online có thể mô tả bản FFmpeg mới hơn binary đã cài; dùng trợ giúp CLI để kiểm tra khả năng thực tế của bản cài đặt.

## 2. Nền tảng kỹ thuật

- Resize: thay đổi số pixel, có thể tăng hoặc giảm kích thước.
- Upscale truyền thống: tính pixel mới từ pixel lân cận; không phục hồi chắc chắn thông tin đã mất.
- Super-resolution: dùng mô hình học máy để ước lượng chi tiết độ phân giải cao; có thể tạo chi tiết sai.
- Sharpen: tăng tương phản cục bộ ở biên; không đồng nghĩa với tăng thông tin thực.
- PNG lossless: không mất dữ liệu của raster sau khi mã hóa, nhưng bước nội suy trước đó vẫn thay đổi pixel.
- 2x chiều rộng và chiều cao = 4x số pixel. 4x mỗi chiều = 16x số pixel; bộ nhớ và thời gian có thể tăng đáng kể.
- 4K UHD = 3840x2160 (16:9); DCI 4K = 4096x2160. Không ép ảnh khác tỷ lệ vào khung 16:9 nếu chưa có chính sách crop/pad.

## 3. Các thuật toán cần nắm

| Kernel | Cú pháp scale | Đặc tính / trường hợp sử dụng |
|---|---|---|
| Nearest neighbor | neighbor | Pixel art; biên bậc thang |
| Bilinear | bilinear | Nhanh, mềm; preview |
| Bicubic | bicubic | Cân bằng; đối chứng chính với Lanczos |
| Lanczos | lanczos | Sắc nét, phù hợp keyframe; có thể ringing/halo ở biên tương phản |
| Spline | spline | Đối chứng cho vùng chuyển sắc và đường viền |
| Sinc | sinc | Kernel có thể tạo ringing; không mặc định tốt nhất |
| Area | area | Thường hữu ích khi downscale; không phải lựa chọn ưu tiên upscale |

Với zscale, các kernel gồm point, bilinear, bicubic, spline16, spline36, lanczos. `scale` và `zscale` không phải hai mô hình AI; kết quả khác nhau tùy kernel, màu, bit depth, tham số và triển khai. Không có thứ hạng chất lượng tuyệt đối.

Lanczos trong libswscale có thể điều chỉnh `param0` (tham số chiều rộng kernel; mặc định 3 theo tài liệu scaler). Thử 2/3/4 và kiểm tra biên thay vì tăng tối đa. Với bicubic, param0/param1 điều khiển tham số kernel B/C. Không giả định giá trị dùng được cho mọi thuật toán hoặc mọi filter.

## 4. Kiểm tra FFmpeg trên Windows

```powershell
ffmpeg -version
ffprobe -version
ffmpeg -buildconf
ffmpeg -hide_banner -filters | Select-String 'scale|zscale|libplacebo|unsharp|ssim|psnr|dnn|sr'
ffmpeg -hide_banner -h filter=scale
ffmpeg -hide_banner -h filter=zscale
ffmpeg -hide_banner -h filter=unsharp
ffmpeg -hide_banner -h encoder=png
ffmpeg -pix_fmts
ffmpeg -hwaccels
```

`-hwaccels` chỉ liệt kê phương pháp có trong bản build, không chứng minh GPU/driver/filter tương ứng vận hành được. zscale cần libzimg. Các filter DNN/GPU phụ thuộc bản build, phiên bản, driver và mô hình.

## 5. Công thức CLI cho ảnh tĩnh

Các ví dụ `input.png` giả định ảnh RGB 8-bit không alpha, trừ mục riêng. `-n` tránh ghi đè, `-update 1` ghi một ảnh tĩnh không cần pattern đánh số. Đổi tên output khi thử phương án mới. Các lệnh 4K cố định chỉ dùng khi ảnh gốc 16:9, trừ ví dụ pad.

### 5.1. Lanczos 2x — baseline ưu tiên

```bash
ffmpeg -hide_banner -n -i input.png -vf "scale=iw*2:ih*2:flags=lanczos" -frames:v 1 -c:v png -pix_fmt rgb24 -update 1 output_2x.png
```

### 5.2. 4K UHD và giữ tỷ lệ tự động

```bash
ffmpeg -n -i input.png -vf "scale=3840:2160:flags=lanczos,setsar=1" -frames:v 1 -c:v png -pix_fmt rgb24 -update 1 output_4k.png
ffmpeg -n -i input.png -vf "scale=3840:-1:flags=lanczos" -frames:v 1 -c:v png -pix_fmt rgb24 -update 1 output_width3840.png
```

`-1` tự tính chiều còn lại. `-2` tự tính và làm tròn về bội số của 2 (hữu ích với video). Ảnh đã lớn hơn mục tiêu có thể bị downscale; chặn bằng logic trước khi gọi lệnh nếu yêu cầu chỉ upscale.

### 5.3. Giữ tỷ lệ và thêm nền trắng đủ 4K

```bash
ffmpeg -n -i input.png -vf "scale=3840:2160:force_original_aspect_ratio=decrease:flags=lanczos,pad=3840:2160:(ow-iw)/2:(oh-ih)/2:color=white,setsar=1" -frames:v 1 -c:v png -pix_fmt rgb24 -update 1 output_fit.png
```

Đây là chế độ fit, không kéo méo ảnh. Không dùng crop tự động cho reference sheet. Nếu cần crop cho thumbnail, xác định vùng an toàn trước.

### 5.4. Các ứng viên A/B

```bash
ffmpeg -n -i input.png -vf "scale=iw*2:ih*2:flags=bicubic" -frames:v 1 -c:v png -pix_fmt rgb24 -update 1 output_bicubic.png
ffmpeg -n -i input.png -vf "scale=iw*2:ih*2:flags=lanczos:param0=3" -frames:v 1 -c:v png -pix_fmt rgb24 -update 1 output_lanczos3.png
ffmpeg -n -i input.png -vf "zscale=w=iw*2:h=ih*2:filter=lanczos" -frames:v 1 -c:v png -pix_fmt rgb24 -update 1 output_zscale.png
ffmpeg -n -i input.png -vf "zscale=w=iw*2:h=ih*2:filter=spline36" -frames:v 1 -c:v png -pix_fmt rgb24 -update 1 output_spline36.png
```

`zscale` có thể yêu cầu thông tin màu đầu vào chính xác với một số pixel format/chuyển đổi. Không tùy tiện gán BT.709 cho mọi ảnh sRGB hoặc ảnh có ICC profile.

### 5.5. Sharpen nhẹ (tùy chọn, không mặc định)

```bash
ffmpeg -n -i input.png -vf "scale=iw*2:ih*2:flags=lanczos,unsharp=5:5:0.3:5:5:0" -frames:v 1 -c:v png -pix_fmt rgb24 -update 1 output_sharp.png
```

5x5 là kích thước kernel; 0.3 là mức sharpen luma; 0 là mức sharpen chroma. Thử 0.15–0.4 như khoảng tham khảo, không phải tiêu chuẩn. unsharp có thể dẫn đến chuyển đổi pixel format RGB/YUV tùy build; kiểm tra màu và alpha. Tránh dùng mặc định cho character/QC reference, chữ và đường viền anime.

### 5.6. PNG trong suốt hoặc 16-bit

```bash
ffmpeg -n -i alpha.png -vf "scale=iw*2:ih*2:flags=lanczos" -frames:v 1 -c:v png -pix_fmt rgba -update 1 output_rgba.png
ffmpeg -n -i source16.png -vf "scale=iw*2:ih*2:flags=lanczos" -frames:v 1 -c:v png -pix_fmt rgb48be -update 1 output_rgb16.png
```

Dùng rgba64be cho PNG RGBA 16-bit nếu bản encoder hỗ trợ. Xuất rgba không đảm bảo viền alpha hoàn hảo; kiểm tra trên nền trắng và nền tối, đặc biệt với alpha bán trong suốt. Chuyển ảnh 8-bit thành 16-bit không tự khôi phục chi tiết. Kiểm tra ICC profile, gamma và metadata riêng; không giả định FFmpeg bảo toàn mọi metadata ảnh.

## 6. Color management — phần quan trọng thường bị bỏ qua

- Kiểm tra pixel format: rgb24, rgba, rgb48be, rgba64be hoặc các dạng YUV.
- Phân biệt màu sRGB, BT.709, primaries, transfer function, matrix và full/limited range. sRGB và BT.709 có cùng bộ primaries thông dụng nhưng transfer không hoàn toàn giống nhau.
- Với ảnh RGB, ưu tiên giữ RGB trong pipeline khi không cần chuyển đổi YUV.
- YUV 4:2:0 giảm độ phân giải chroma, có thể làm biên chữ/đường viền anime bị nhòe. Không nên dùng làm định dạng trung gian cho ảnh master.
- Linear-light resampling có thể cải thiện một số biên/gradient nhưng không luôn đẹp hơn; cần cấu hình transfer đúng, thử đối chứng và chuyển ngược về không gian màu đầu ra. Không gán metadata tùy ý để che lỗi màu.
- Dithering hữu ích khi giảm bit depth; không phải thuật toán tăng chi tiết.
- Với nền #FFFFFF, kiểm tra vùng trắng phẳng sau xử lý. Lanczos có thể tạo ringing gần biên nhân vật. ICC profile cần kiểm tra riêng bằng công cụ đọc metadata hỗ trợ ICC.

## 7. FFprobe và kiểm tra đầu ra

```bash
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,pix_fmt,sample_aspect_ratio,color_range,color_space,color_transfer,color_primaries -of json output_4k.png
```

Các trường màu có thể vắng mặt hoặc `unknown` khi file không ghi metadata. Không được suy ra tự động rằng pixel bị sai màu chỉ từ trường thiếu.

QC kỹ thuật: file đọc được; width/height đúng; đúng tỷ lệ; codec/format hợp lệ; alpha và bit depth đúng chính sách; không ghi đè nguồn. QC hình ảnh: đường viền, halo, noise, họa tiết áo, hình mắt, bàn tay, màu da, chữ nhỏ, vùng gradient, nền trắng và viền trong suốt.

## 8. Batch processing mẫu — Windows PowerShell

Mẫu sau dùng cho thư mục PNG RGB 8-bit không alpha đã được phân loại. Không xử lý đệ quy, không ghi đè, giữ nguyên ảnh gốc; đầu ra nằm trong thư mục khác. Với RGBA/16-bit cần một nhánh riêng. Kiểm tra kích thước và ghi log. Script chưa chạy thử trên Windows trong phiên này.

```powershell
$src = 'E:\Upscale\Input'
$dst = 'E:\Upscale\Output'
New-Item -ItemType Directory -Force -Path $dst | Out-Null
$log = Join-Path $dst 'upscale_log.csv'
$rows = foreach ($f in Get-ChildItem -LiteralPath $src -File -Filter '*.png') {
    $out = Join-Path $dst ($f.BaseName + '_2x.png')
    $sw = [Diagnostics.Stopwatch]::StartNew()
    $status = 'SKIP_EXISTS'
    if (-not (Test-Path -LiteralPath $out)) {
        $status = 'FAIL'
        $raw = & ffprobe -v error -select_streams v:0 -show_entries stream=width,height,pix_fmt -of json $f.FullName
        if ($LASTEXITCODE -eq 0) {
            $s = ($raw | ConvertFrom-Json).streams[0]
            if ($s.pix_fmt -ne 'rgb24') { $status = 'SKIP_FORMAT_REVIEW' }
            else {
                $tmp = Join-Path $dst ($f.BaseName + '_2x.partial.png')
                & ffmpeg -hide_banner -loglevel error -n -i $f.FullName -vf 'scale=iw*2:ih*2:flags=lanczos' -frames:v 1 -c:v png -pix_fmt rgb24 -update 1 $tmp
                if ($LASTEXITCODE -eq 0) {
                    $r = & ffprobe -v error -select_streams v:0 -show_entries stream=width,height,pix_fmt -of json $tmp
                    if ($LASTEXITCODE -eq 0) {
                        $t = ($r | ConvertFrom-Json).streams[0]
                        if ($t.width -eq (2*$s.width) -and $t.height -eq (2*$s.height) -and $t.pix_fmt -eq 'rgb24') {
                            Move-Item -LiteralPath $tmp -Destination $out -ErrorAction Stop
                            $status = 'PASS_TECHNICAL'
                        }
                    }
                }
            }
        }
    }
    $sw.Stop()
    [pscustomobject]@{Input=$f.FullName; Output=$out; Status=$status; Seconds=$sw.Elapsed.TotalSeconds}
}
$rows | Export-Csv -Path $log -NoTypeInformation -Encoding UTF8
```

Lưu ý: PASS_TECHNICAL không có nghĩa đã đạt QC hình ảnh. File partial được giữ lại khi lỗi để chẩn đoán; xem xét/xóa thủ công trước khi retry. Script chạy tuần tự; không sử dụng đồng thời trên cùng thư mục. Đường dẫn E:\Upscale chỉ là ví dụ, thay theo dự án.

## 9. Benchmark FFmpeg với Flow hoặc AI Upscale

### 9.1. Thiết kế thử nghiệm

Chọn ít nhất 5 nhóm ảnh: character reference 3D, anime lineart, background chi tiết, thumbnail/chữ, PNG alpha hoặc gradient. Mỗi nhóm 3–5 ảnh là điểm khởi đầu. Giữ file nguồn, tỷ lệ, độ phân giải đích và định dạng so sánh tương đương.

Các ứng viên: FFmpeg Lanczos, Bicubic, zscale Lanczos, zscale Spline36, Lanczos + sharpen nhẹ, Google Flow upscale (nếu có thể lấy cùng ảnh đầu vào), AI SR local. Nếu Flow không cho cùng input hoặc có kích thước output khác, ghi rõ điều kiện không tương đương; chuẩn hóa về cùng kích thước và lưu cả bản native.

- Kiểm tra crop 100% (1 pixel ảnh = 1 pixel hiển thị), 200%, 400%; kiểm tra cả ảnh ở kích thước sử dụng thực tế.
- Chấm điểm 1–5 theo tiêu chí: giữ nhận dạng/lineart, độ nét tự nhiên, halo, màu, chi tiết giả, gradient/alpha, thời gian và chi phí. Có thể gán trọng số giữ thiết kế cao hơn cho reference.
- Đo runtime trên cùng máy, phiên bản, input/output; thử ít nhất 3 lần, ghi median. Với Flow ghi cả thời gian chờ/upload/download và điều kiện mạng. `-benchmark` hữu ích cho thời gian xử lý FFmpeg, nhưng không đại diện toàn bộ workflow nếu có I/O ngoài.
- Không coi file lớn hơn hoặc 4K là bằng chứng chất lượng cao hơn.

### 9.2. PSNR/SSIM khi có ground truth

Tạo ảnh low-res từ ảnh master high-res theo một kernel đã ghi lại, upscale rồi đối chiếu với master. Đây là thử nghiệm có ground truth, không đại diện đầy đủ cho ảnh AI bị mờ/nhiễu thực tế. Các ảnh phải cùng kích thước và cùng không gian màu; ví dụ dưới dành cho ảnh RGB không alpha.

```bash
ffmpeg -n -i master_4k.png -vf "scale=1920:1080:flags=area" -frames:v 1 -c:v png -pix_fmt rgb24 -update 1 test_low.png
ffmpeg -n -i test_low.png -vf "scale=3840:2160:flags=lanczos" -frames:v 1 -c:v png -pix_fmt rgb24 -update 1 test_up.png
ffmpeg -i test_up.png -i master_4k.png -lavfi "[0:v]format=gbrp[a];[1:v]format=gbrp[b];[a][b]ssim" -f null -
ffmpeg -i test_up.png -i master_4k.png -lavfi "[0:v]format=gbrp[a];[1:v]format=gbrp[b];[a][b]psnr" -f null -
```

SSIM gần 1 và PSNR cao hơn thường nghĩa là gần ground truth theo chỉ số đó; không đủ để quyết định ảnh AI nào nhìn đẹp hơn. Không dùng ảnh low-res được kéo lên bằng chính thuật toán cần đánh giá làm ground truth. Để so độ trung thành của AI SR khi không có master, có thể downscale output về kích thước nguồn rồi so sánh; đó chỉ là kiểm tra gián tiếp, không đánh giá được chi tiết giả ở high-res.

## 10. Preset theo tài nguyên sản xuất

| Preset | Kernel / xử lý | QC ưu tiên |
|---|---|---|
| REFERENCE_SAFE | Lanczos; không sharpen | Mặt, tóc, trang phục, tỷ lệ, họa tiết |
| QC_WHITE | Lanczos; pad trắng nếu cần | #FFFFFF vùng phẳng, baseline, không kéo méo |
| ANIME_LINEART | Bicubic vs Lanczos vs Spline36 | Biên đen, ringing, cel shading |
| 3D_KEYFRAME | Lanczos; sharpen tùy QC | Tóc, mắt, vật liệu, màu |
| BACKGROUND_DETAIL | zscale/Lanczos/Spline36; AI SR tùy QC | Texture, kiến trúc, chi tiết giả |
| THUMBNAIL | Lanczos + sharpen nhẹ tùy ảnh | Chữ, mặt, chất lượng ở kích thước hiển thị |
| ALPHA_MASTER | scale + RGBA/RGBA64BE | Viền bán trong suốt, metadata, alpha |

Các preset là đề xuất khởi điểm, không phải kết quả benchmark. Không upscale bắt buộc nếu ảnh đã đạt yêu cầu hoặc input gốc làm reference tốt hơn. Với Fin’s Wonder World, QC scale sheet chỉ dùng kiểm tra, không đính kèm làm nguyên liệu sinh cảnh.

## 11. Mở rộng GPU, video và AI

- `scale_cuda`, `scale_npp`, `scale_vulkan`, `libplacebo`: các lựa chọn tùy bản build và thiết bị. Cần đọc filter help, cấu hình upload/download frame và đo tổng thời gian. GPU không mặc định sắc nét hơn CPU, và overhead có thể khiến xử lý ảnh lẻ chậm hơn.
- Video cần giữ tỷ lệ hiển thị (DAR/SAR), frame rate/timestamps, màu và audio; upscale frame không tự tăng chi tiết chuyển động. Nếu chuyển qua AI SR từng frame, phải kiểm tra flicker theo thời gian.
- DNN filters như `dnn_processing` hoặc `sr` phụ thuộc phiên bản/backend/model; không bảo đảm có sẵn và không phải công cụ AI upscale dùng ngay.
- Nếu cần tái tạo chi tiết, dùng AI SR riêng, rồi FFmpeg chuẩn hóa output và QC. Ví dụ: [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN), [Real-CUGAN](https://github.com/bilibili/ailab/tree/main/Real-CUGAN). Đây là dự án ngoài FFmpeg, không phải tính năng mặc định. Kiểm tra license, model weights và phần cứng trước triển khai.

## 12. Kiến trúc module upscale local đề xuất

```text
Input (immutable master)
  -> FFprobe / metadata
  -> Classify asset + choose preset
  -> Check dimensions and alpha/bit depth
  -> FFmpeg CPU / optional GPU / optional AI SR
  -> Technical QC
  -> Visual QC (manual or assisted)
  -> PASS: export + manifest | FAIL: retry alternative or review
```

Manifest tối thiểu: input/output path và hash, width/height, pixel format, preset, command line, FFmpeg version, runtime, status, QC notes. Giữ ảnh master bất biến, sử dụng output tạm trước khi xuất bản, không lặp upscale nhiều lần từ bản đã upscale nếu còn nguồn gốc. Có giới hạn kích thước pixel, số job đồng thời và dung lượng đĩa. Chỉ tự động duyệt những trường hợp đã có tiêu chí QC rõ ràng.

**Quy tắc triển khai:** khởi đầu bằng Lanczos và Bicubic; bổ sung zscale nếu benchmark cho thấy lợi ích; chỉ bật sharpen, GPU hay AI SR khi có lý do và kết quả QC. Chất lượng được quyết định từ ảnh thực tế, không phải tên thuật toán hoặc kích thước file.
