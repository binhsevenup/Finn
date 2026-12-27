# EP46 HANDOFF — tiếp nối từ M05 (cảnh 017) đến M15 (cảnh 058)
Ngày bàn giao: 2026-12-27. Lý do: tài khoản cũ chạm hạn mức video 7 ngày tại cảnh 017 (video_daily_budget_exhausted), đã dừng, không retry/probe.

## ĐÃ DONE (output đã tải về E:\Finn\EP_46\video trên PC)
- M01 cảnh 001-004: ep46-jellyfish-001-004-22s-1080p.mp4 (đã ghép bản tạo lại 002/004)
- M02 cảnh 005-008: ep46-jellyfish-005-008-22s-1080p.mp4 (đã ghép bản tạo lại 007)
- M03 cảnh 009-012: ep46-jellyfish-009-012-22s-1080p.mp4
- M04 cảnh 013-016: ep46-jellyfish-013-016-22s-1080p.mp4
- 2 bản nối nén under50mb (001-008 44s, 001-012 66s) còn trong folder, chờ rút vào Recycle Bin (chưa duyệt Allow) — không dùng làm master.
- Anchor nối cảnh: end-016-anchor.jpg (frame cuối 016: Emma ở cổng vòm, Ben giữ dome chắn núi foam) — đính kèm khi chạy M05.

## CÒN LẠI: M05-M15, cảnh 017-058 (11 batch)
Prompt gốc từng batch ở E:\Finn\EP_46\batches\muse2_20_30s_clips\M05.txt ... M15.txt (M13/M14 dài 20s, còn lại 22s). Chạy LIÊN HOÀN từng batch một: batch sau neo frame cuối batch trước (trích end frame, lưu anchors/end-XXX.jpg), xong batch nào đẩy output vào E:\Finn\EP_46\video ngay, đặt tên ep46-jellyfish-0XX-0YY-22s-1080p.mp4 (20s cho M13/M14). Chạm hạn mức thì dừng ngay, không retry, ghi lại cảnh bị chặn.

## LỆNH DÁN VÀO TÀI KHOẢN MỚI (kèm đính kèm 12 file reference + end-016-anchor.jpg + master 013-016)
"tiến hành thực hiện tiếp những cảnh kế tiếp trong EP-46 từ M05 cảnh 017, làm liên hoàn từng batch M05 đến M15 trong một tài khoản để giữ kết nối video trước/sau: mỗi batch neo frame cuối batch trước, tự sửa trước lỗi continuity theo ledger trong HANDOFF-EP46-M05-M15.md, xong batch nào tải output về E:\Finn\EP_46\video ngay. Ngay khi hết hạn mức video trong tuần thì dừng, tải các output đã done về và tạo lệnh bàn giao mới. Prompt từng batch ở E:\Finn\EP_46\batches\muse2_20_30s_clips\M05.txt đến M15.txt"

## REFERENCE ĐÍNH KÈM MỖI BATCH (12 file, đúng tên)
props_scale_ep46.jpg, char_alex.jpg, char_ben.jpg, char_emma.jpg, char_fin.jpg, char_ruby.jpg, creature_sea_turtle_ep46.jpg, env_37_aquarium_ocean_tunnel.jpg, env_38_aquarium_starfish_hall.jpg, env_38_starfish_hall_giant_jellyfish_ep46.jpg, props_ep46_giant_jellyfish_hero.jpg, props_ep46_grid.jpg
Chỉ dùng file đính kèm + anchor/master batch trước, không tái dùng ảnh workspace cũ khác. Sheet/grid/nền trắng/số prop không bao giờ xuất hiện trong frame. Sứa trong props grid #2/#3 mắt chấm là SAI — khóa mắt cong của hero thắng.

## SPEC KHÔNG ĐỔI
16:9, 24fps, master 1920x1080 (model render 1280x720, upscale Lanczos + unsharp nhẹ CRF16 AAC192k faststart, nói rõ không phải native 1080p), ~5500K, turquoise sạch, zero yellow/text/subtitle/watermark, single full-frame, hard cut, mỗi cảnh 3.2s action + 2.3s reaction 50mm (M13/M14: 3.8+2.9), tối đa 2 người/shot, thoại English A1-A2 đúng cửa sổ, người không nói khép môi, reaction im lặng thật, không nhạc nền.

## CONTINUITY LEDGER + LỖI DỄ XẢY PHẢI SỬA TRƯỚC TRONG PROMPT
- Sứa: đúng MỘT con 140cm hồng pastel, mắt cong cười, má hồng, 11 đốm mint, 8 xúc tu mint/lavender. Trạng thái theo pha, KHÔNG thụt lùi: M05-M06 ướt/rách bụng dưới (vết rách LOWER BELLY dưới má, không bao giờ giống miệng), xẹp/sagging, M06 cảnh 022 bung rộng hơn; M07-M08 bắt đầu sửa từng bước foam rút dần, thảm lộ mint 25%->35%; M09 ép khô 45-75% (khăn khô, xúc tu hết nhỏ giọt, hồ trong lại, thảm khô); M10 nhồi bông KHÔ 82-98%, vá hồng bụng dưới, dựng đứng cạnh hồ; M11-M15 sạch/khô/phồng, vá hồng còn thấy ở 045/047. Không dựng phồng sạch trước M10, không ướt/bẩn lại sau M09.
- Foam: M05-M06 ngập nửa+ thảm, núi foam trước cổng vòm; chỉ giảm từ M07 theo % tiến độ ghi trong prompt; hết hẳn M09 cảnh 036. Hồ: đục sữa đến M08, trong turquoise từ 035.
- Nhân vật: Fin85 romper ếch chân trần, suds/bông trên romper đến hết M06, sạch từ 042; Ruby115 nơ hồng FULL bên trái giải phẫu/viewer-right không bao giờ thành kẹp; Alex130 áo denim dính foam 013, sạch 041; Ben180 râu/kính foam đến 042 mới lau sạch; Emma167 sạch khô, chỉ tunnel/cổng vòm đến 046 mới vào hall, đồng hồ/camera không chữ/logo/số.
- Địa lý hall: hồ trái foreground, đệm san hô phải, cổng vòm phải-background, kệ sách giữa-background, cửa sổ trái-background. Reaction cùng trục/cùng phía, giữ yếu tố continuity ở mép frame, chỉ đổi biểu cảm.
- Prop: xô #9 xanh wave trắng; submarine #6 teal cổng vàng cánh quạt đỏ KHÔNG bánh xe (trượt thân, âm thanh không tiếng bánh xe), sạch 041; magnifier #8 mint ở 032/044; sứa nhỏ #1 40cm CHỈ xuất hiện 051; rùa 45cm CHỈ sau kính tunnel 030/053, đúng một con; chai bubble nắp chặt lên kệ 043, không đổ nữa. Khăn giấy/khăn tắm/sticker/vá: trơn, không chữ/họa tiết.
- Roster vào/ra: ghi rõ ai vào từ cổng vòm/ai ra, tránh xuất hiện/biến mất vô cớ do giới hạn 2 người.
- Dialogue dài sát cửa sổ (025, 026, 032, 047): giữ nguyên văn, pacing real-time, không cắt chữ cuối.

## QC ĐÃ BIẾT Ở M01-M04 (đừng lặp lại)
Sứa hay bị dựng phồng lại (006, 015, 016), thu nhỏ ở nền (004, 011, 013), vết rách đọc giống miệng (003, 010, 014), nơ Ruby nhỏ ở wide shot (009, 013), xô bị che (008). Kiểm seam từng mối nối, báo lỗi thẳng, không gọi là seamless nếu chưa sạch. Thoại chưa transcribe kiểm chứng độc lập ở mọi batch.
