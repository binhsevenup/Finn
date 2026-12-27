# EP46 HANDOFF MỚI — tiếp nối từ M05 (cảnh 017) đến M15 (cảnh 058)
Ngày bàn giao mới: 2026-12-27.
Lý do dừng trong tài khoản này: thử M05 cảnh 017 một lần duy nhất, bị chặn vì tạo video không khả dụng ở quốc gia/khu vực của tài khoản (giới hạn lâu dài, không phải hạn mức tuần tạm thời). Đã dừng ngay, không retry/probe, không tạo bản thay thế, không chạy M06-M15.
Batch done trong lần thử này: KHÔNG có batch nào. Không có ep46-jellyfish-017-020-22s-1080p.mp4, không có end-020-anchor.jpg, nên không có output mới để tải về E:\Finn\EP_46\video.

## ĐÃ DONE TỪ TRƯỚC (output đã có ở E:\Finn\EP_46\video)
- M01 cảnh 001-004: ep46-jellyfish-001-004-22s-1080p.mp4
- M02 cảnh 005-008: ep46-jellyfish-005-008-22s-1080p.mp4
- M03 cảnh 009-012: ep46-jellyfish-009-012-22s-1080p.mp4
- M04 cảnh 013-016: ep46-jellyfish-013-016-22s-1080p.mp4
- Anchor nối cảnh: end-016-anchor.jpg (frame cuối 016: Emma ở cổng vòm, dome sứa xẹp foreground) — đính kèm khi chạy M05.
- 2 bản nối nén under50mb (001-008, 001-012) không dùng làm master.

## CÒN LẠI: M05-M15, cảnh 017-058 (11 batch)
Prompt gốc từng batch ở E:\Finn\EP_46\batches\muse2_20_30s_clips\M05.txt ... M15.txt (M13/M14 dài 20s, còn lại 22s).
Chạy LIÊN HOÀN từng batch một trong MỘT tài khoản/dịch vụ mà tạo video khả dụng: batch sau neo frame cuối batch trước (trích end frame, lưu anchors/end-XXX.jpg), xong batch nào đẩy output vào E:\Finn\EP_46\video ngay, đặt tên ep46-jellyfish-0XX-0YY-22s-1080p.mp4 (20s cho M13/M14).
Chạm hạn mức/chặn khu vực thì dừng ngay, không retry, tải các output đã done về và tạo handoff mới ghi cảnh bị chặn.

## LỆNH DÁN VÀO TÀI KHOẢN MỚI (kèm 12 file reference + end-016-anchor.jpg + master 013-016)
tiến hành thực hiện tiếp những cảnh kế tiếp trong EP-46 từ M05 cảnh 017, làm liên hoàn từng batch M05 đến M15 trong một tài khoản để giữ kết nối video trước/sau: mỗi batch neo frame cuối batch trước, tự sửa trước lỗi continuity theo ledger trong HANDOFF-EP46-M05-M15.md, xong batch nào tải output về E:\Finn\EP_46\video ngay. Ngay khi hết hạn mức video trong tuần thì dừng, tải các output đã done về và tạo lệnh bàn giao mới. Prompt từng batch ở E:\Finn\EP_46\batches\muse2_20_30s_clips\M05.txt đến M15.txt

## REFERENCE MỖI BATCH (12 file, đúng tên)
props_scale_ep46.jpg, char_alex.jpg, char_ben.jpg, char_emma.jpg, char_fin.jpg, char_ruby.jpg, creature_sea_turtle_ep46.jpg, env_37_aquarium_ocean_tunnel.jpg, env_38_aquarium_starfish_hall.jpg, env_38_starfish_hall_giant_jellyfish_ep46.jpg, props_ep46_giant_jellyfish_hero.jpg, props_ep46_grid.jpg
Sheet/grid/nền trắng/số prop không bao giờ xuất hiện trong frame. Sứa props grid #2/#3 mắt chấm là SAI — mắt cong của hero thắng.

## SPEC KHÔNG ĐỔI
16:9, 24fps, master 1920x1080 (model render 1280x720, upscale Lanczos + unsharp nhẹ CRF16 AAC192k faststart, nói rõ không phải native 1080p), ~5500K, turquoise sạch, zero yellow/text/subtitle/watermark, single full-frame, hard cut, mỗi cảnh 3.2s action + 2.3s reaction 50mm (M13/M14: 3.8+2.9), tối đa 2 người/shot, thoại English A1-A2 đúng cửa sổ, người không nói khép môi, reaction im lặng thật, không nhạc nền.

## CONTINUITY LEDGER (tóm tắt bắt buộc; bản đầy đủ trong HANDOFF-EP46-M05-M15.md gốc ở E:\Finn\EP_46\video)
- Sứa: đúng MỘT con 140cm hồng pastel, mắt cong cười, má hồng, 11 đốm mint, 8 xúc tu mint/lavender. M05-M06 ướt/rách bụng dưới (dưới má, không giống miệng), xẹp/sagging, M06 cảnh 022 bung rộng hơn; M07-M08 sửa từng bước foam rút, thảm lộ mint 25%->35%; M09 ép khô 45-75%, hồ trong lại, thảm khô; M10 nhồi bông KHÔ 82-98%, vá hồng bụng dưới, dựng đứng cạnh hồ; M11-M15 sạch/khô/phồng, vá hồng còn thấy 045/047. Không phồng sạch trước M10, không ướt/bẩn lại sau M09.
- Foam: M05-M06 ngập nửa+ thảm, núi foam trước cổng vòm; giảm từ M07 theo prompt; hết M09 cảnh 036. Hồ đục sữa đến M08, trong turquoise từ 035.
- Fin85 romper ếch chân trần, suds/bông đến hết M06, sạch từ 042; Ruby115 nơ hồng FULL trái giải phẫu/viewer-right; Alex130 denim dính foam 013, sạch 041; Ben180 foam râu/kính đến 042 mới sạch; Emma167 sạch khô, chỉ tunnel/cổng vòm đến 046 mới vào hall, đồng hồ/camera không chữ/logo/số.
- Địa lý hall: hồ trái foreground, đệm san hô phải, cổng vòm phải-background, kệ sách giữa-background, cửa sổ trái-background. Reaction cùng trục/cùng phía.
- Prop: xô #9 xanh wave trắng; submarine #6 teal cổng vàng cánh quạt đỏ KHÔNG bánh xe, sạch 041; magnifier #8 mint 032/044; sứa nhỏ #1 40cm CHỈ 051; rùa 45cm CHỈ sau kính tunnel 030/053, đúng một con; chai bubble nắp chặt lên kệ 043. Khăn/sticker/vá trơn không chữ.
- Roster vào/ra qua cổng vòm rõ ràng; dialogue dài 025/026/032/047 giữ nguyên văn, không cắt chữ cuối.
- QC M01-M04 đừng lặp: sứa phồng lại, thu nhỏ nền, rách giống miệng, nơ Ruby nhỏ ở wide, xô bị che. Báo lỗi seam thẳng, không gọi seamless nếu chưa sạch.
