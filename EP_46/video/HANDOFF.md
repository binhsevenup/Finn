# EP46 — HANDOFF (bàn giao tài khoản khác tiếp tục)

Cập nhật: 2026-12-28 12:29 Asia/Bangkok — M15 ĐÃ HOÀN THÀNH, đủ M01–M15 (58 cảnh) · Dự án: FIN'S WONDER WORLD / EP46 "Fin and the Giant Jellyfish" · 58 cảnh, M01–M15
Thư mục dự án trên PC: `E:\Finn\EP_46` · Video: `E:\Finn\EP_46\video` · Prompt: `E:\Finn\EP_46\batches\muse2_20_30s_clips\MXX.txt` (v4.1, bản chuẩn timing/nội dung) · Refs: `E:\Finn\EP_46\refs` (12 PNG) · Ảnh cảnh: `E:\Finn\EP_46\image` (001–058)

## Trạng thái hiện tại (kiểm chứng trên PC 2026-12-28 12:29) — ĐỦ M01–M15, hết 58 cảnh
- `M01.mp4` … `M12.mp4`: HOÀN CHỈNH, mỗi file 22.000s (cảnh 001–048), 1920×1080 upscale từ render 720p (Lanczos + unsharp nhẹ, KHÔNG native 1080p), 24fps, AAC.
  - M01–M04 master gốc; M05 CRF20; M06–M08 CRF22 (master CRF16 M05–M08 ở chat tài khoản cũ).
  - M09 (033–036) hoàn thiện 2026-12-28 neo end-034, CRF16 28.4MB; partial 11s giữ ở `M09_partial_033-034_11s.mp4`.
  - M10 (037–040) 26.1MB, M11 (041–044) 28.1MB, M12 (045–048) 27.1MB — đều master CRF16, hoàn thành 2026-12-28.
- `M13.mp4`: HOÀN CHỈNH 20.000s (cảnh 049–051, 1 generation neo end-048, master CRF16 23.3MB, cut retime về 6.708/13.417s). Anchor `end-051.jpg` đã lưu.
- `M14.mp4`: HOÀN CHỈNH 20.000s (cảnh 052–054, 1 generation neo end-051, master CRF16 31.4MB, cut retime 6.708/13.417s). Anchor `end-054.jpg` đã lưu.
- `M15.mp4`: HOÀN CHỈNH 22.000s (cảnh 055–058, 4 cảnh × 5.5s, ocean tunnel, 2 generation × 11s neo end-054 → end-056, master CRF16 26.6MB, 1920×1080 upscale từ 720p, 24fps, AAC 192k, hoàn thành 2026-12-28 12:29). Hard cut đo được ở 5.500/11.000/16.542s. Anchor `end-058.jpg` đã lưu. Tài khoản trước chạm hạn mức tuần ở 055 lúc 12:18; tài khoản này render 055–058 thành công, không chạm hạn mức, không retry render nào. Lưu ý refs: worker video giữ lại refs rùa/hall/sứa khỏi model để tránh leak (chỉ đưa nhân vật + tunnel + prop tàu ngầm + anchor), dù brief yêu cầu 12 refs — kết quả không có rùa/sứa/hall.
- `anchors\` hiện có: end-016, 020, 022, 024, 028, 032, 034, 036, 040, 044, 048, 051, 054, 058 (.jpg). Mỗi batch trích frame cuối lưu `anchors\end-0XX.jpg` làm neo batch sau (M13→end-051, M14→end-054, M15→end-058).
- Không xóa refs/image/batches/archive.

## LỆNH BÀN GIAO — copy nguyên văn gửi cho tài khoản/agent mới
```
Tiếp nhận dự án E:\Finn\EP_46. Đọc E:\Finn\EP_46\video\HANDOFF.md trước. M01–M12 đã xong (22s/file, cảnh 001–048), M13–M14 đã xong (20s/file, cảnh 049–054). Chỉ còn M15 (22s, cảnh 055–058, neo anchors\end-054.jpg) — tài khoản trước đã chạm hạn mức video tuần ở cảnh 055 nên chưa render được, mỗi batch đọc prompt MXX.txt tương ứng, dùng 12 ảnh refs + anchor cuối batch trước, lưu thẳng vào E:\Finn\EP_46\video tên ngắn MXX.mp4 và anchor anchors\end-0XX.jpg. Sản xuất đến khi hết hạn mức tuần/request video thì dừng ngay, không retry, cập nhật HANDOFF.md. Báo QC trung thực, không gọi seamless nếu chưa sạch.
```

## Cách sản xuất đã chạy tốt
- Batch 4 cảnh/22s = 2 generation × 11s (2 cảnh/generation, hard cut 5.5s). Batch 3 cảnh/20s (M13, M14) = 1 generation 20s, hard cut 6.7s và 13.4s.
- Giới hạn 6 generation/request; hết thì xin chủ dự án gửi tin nhắn mới để reset, hoặc chuyển tài khoản. Đã chạm giới hạn này một lần ở M12 (045–046 bị chặn, không retry; sau tin nhắn mới đã render thành công).
- Master: 1920×1080 Lanczos upscale + unsharp nhẹ, 24fps, H.264 CRF16, AAC 192k, faststart, đúng thời lượng prompt (22.000s hoặc 20.000s).
- Chạm quota tuần/chặn khu vực/giới hạn request: DỪNG NGAY, không retry/probe, giữ file đã xong, cập nhật HANDOFF.md ghi cảnh bị chặn.
- Quyền PC: chủ dự án đã cấp quyền đọc/ghi `E:\Finn\EP_46` qua thiết bị ghép nối; tài khoản mới xin quyền lại nếu hệ thống hỏi ("xin quyền đi, mình sẽ cho phép").

## Nội dung còn lại (theo prompt v4.1)
- M13 (049–051, 20s, hall): 049 Ben fist-bump Fin, Ben "Fix your mistake together!"; 050 Ruby+Alex high-five cạnh bể, Ruby "Best cleanup team ever!"; 051 Fin cầm sứa nhỏ 40cm cạnh sứa khổng lồ 140cm, Fin "Both dry! Both soft!" (sứa nhỏ CHỈ cảnh này).
- M14 (052–054, 20s, ocean tunnel): 052 cả nhà qua archway vào tunnel, Ben nắm tay Fin, Alex mang tàu ngầm, Emma xem camera, Ben "Time to head home, helper!"; 053 rùa biển 45cm sau kính tunnel vẫy vây, Fin "All clean, little turtle!" (rùa CHỈ sau kính, đúng một con); 054 Alex mang tàu ngầm cười với Ruby, Alex "No more soap floods!"
- M15 (055–058, 22s, tunnel): 055 MỘT bong bóng xà phòng duy nhất từ tóc Fin pop trên gọng kính Ben, Ben "Hey! One sneaky bubble left!"; 056 Fin giơ góc khăn khô mặt nghiêm túc, Ben cười lớn, Fin "Step by step! I fix it!"; 057 Emma quỳ ôm Fin, Emma "So proud of you, Fin!"; 058 Fin+Ruby vẫy chào khán giả, Fin "Bye-bye, friends! Clean up together!" — hết tập.

## Khóa hình ảnh & continuity (bắt buộc)
- 3D stylized family animation, 16:9, 24fps, ~5500K, turquoise sạch, zero ám vàng, zero text/subtitle/watermark/border/grid/số prop. 1 khung full-frame/shot, hard cut. Tối đa 1–2 người tiền cảnh nói, nền môi khép. Vào/ra qua archway/mép khung, không teleport/clone. Thoại Anh A1–A2 nguyên văn đúng cửa sổ prompt, không cắt từ cuối; foley diegetic, KHÔNG nhạc nền.
- Ruby 115cm, tàn nhang, tóc nâu sóng, nơ hồng TO trái giải phẫu/phải màn hình, áo trắng tay phồng, yếm hồng hoa cúc, giày hồng-trắng. Ben 180cm, râu tỉa, kính tròn đen, polo sage, chinos be, giày trắng. Fin 85cm, má hồng, mắt nâu to, tóc xoăn vàng, romper xanh kelly ếch, chân trần. Alex 130cm, denim ngoài tee khủng long kelly, shorts khaki, giày xanh-trắng. Emma 167cm, tóc vàng mật ong, kính tròn, lavender + cardigan kem, váy hoa pastel, giày trắng; camera không text/logo/số.
- Sứa khổng lồ: đúng MỘT con 140cm hồng pastel, mắt cười cong, má hồng, 11 đốm mint, 8 xúc tu mint/lavender; từ M11 sạch/khô/căng/dựng cạnh bể, vá hồng bụng dưới thấy ở 045/047. Không ướt/bẩn/xẹp lại. Sứa nhỏ 40cm CHỈ 051. Rùa 45cm CHỈ sau kính tunnel 053 (và 030 cũ), đúng một con.
- Bọt hết từ 036 (ngoại lệ duy nhất: 1 bong bóng gag ở 055), bể trong turquoise từ 035, thảm khô sạch từ 036. Mọi nhân vật sạch/khô từ 042. Emma đã vào hall ở 046.
- Địa lý: hall — bể trái tiền cảnh, đệm san hô phải xếp gọn, archway phải-hậu, kệ sách giữa-hậu, cửa sổ trái-hậu. Tunnel — kính cong turquoise, skylight, bench phải.
- Prop: tàu ngầm teal cửa sổ vàng chân vịt đỏ KHÔNG bánh xe; chai bong bóng đậy nắp trên kệ từ 043 không đổ lại; kính lúp mint chỉ 032/044; khăn/vá trơn không text/hoa văn.

## Lỗi QC đã biết (báo trung thực, đừng lặp lại)
- Chung: nơ Ruby nhỏ/sai phía ở shot rộng-nghiêng, sứa nhỏ lại ở nền/wide, đốm-xúc tu khó đếm ở nền, vá không rõ ở wide. Thoại M05–M12 chưa kiểm chứng ASR.
- M09: cut 035→036 ở 5.458s, sứa tròn/đứng/sạch/nhỏ hơn 140cm ở 036.
- M10: dome co tương đối 038, rách như khe dưới mặt, vá không rõ 040, Alex gần archway hơn kệ.
- M11: vá không rõ frame mẫu, sứa cắt mép đầu 042.
- M12: vá không rõ 045, sứa nhỏ/rời khung đầu 046, Emma cầm vật giống điện thoại trắng ở 047 (camera đúng 048), Fin chạm vá hơn là chỉ.
- M13: nơ Ruby nhỏ/khó thấy ở 050, vá sứa không rõ, chân vịt đỏ tàu ngầm không thấy từ góc trước 051, thoại chưa ASR.
- M14: nơ Ruby nhỏ ở wide 052, rùa lớn hơn 45cm/mắt nhắm frame đầu 053, Fin ngoài khung đầu 053, thoại chưa ASR.
- M15: KHÔNG gọi seamless. 055 một bong bóng bay về kính Ben nhưng điểm pop trên gọng kính chưa verify từng frame; 056 Fin cầm cả khăn trơn hai tay thay vì góc khăn nhỏ, mặt vui-tự hào hơn là nghiêm túc repair-captain, còn 2 bong bóng nhỏ trong nước bể đầu cảnh; 057 đầu Ben bị cắt mép trên ở frame cuối cảnh khi camera đẩy vào, nơ Ruby vừa/nhỏ (đúng phía phải màn hình); tunnel có cửa sổ tròn/porthole khác thiết kế anchor end-054 (continuity mức địa lý/ánh sáng, không frame-matched); tàu ngầm Alex cửa sổ vàng, chân vịt đỏ nhỏ khó thấy, không bánh xe; Emma không vẫy ở 058 (đúng brief). Thoại 4 câu chưa kiểm chứng ASR/nghe người (không có model ASR local), audio mean −23.1dB max −4.0dB, không khoảng lặng >0.8s ở −35dB — cần nghe kiểm tra trước khi khóa tập.
