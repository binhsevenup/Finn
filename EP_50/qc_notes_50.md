# QC NOTES EP_50 — Color, Scale & Continuity Overhaul (2026-12-28)

## 1. Bộ Ref Mới (`12/12` PNG · `~5600K` Bright Midday White Balance)
- **Kết quả:** **QC AUTO + VISUAL PASS** (chờ người dùng nghiệm thu cuối [refs_contact_sheet_50.jpg](file:///e:/Finn/EP_50/refs_contact_sheet_50.jpg)).
- **Thông số tổng hợp (`12` file trong `refs/`):** `uw(R-B)=+1.59`, `white(R-B)=+4.04` *(giảm từ `+7.03`)*, `warm_hl=5.6%`, `lum=201.6` *(tăng từ `190.8`)*.
- **Chi tiết từng Ref `[NEW]` / `[VARIANT]` (`2048x1152`):**
  - `refs/env_45_backyard_rocket_launch_pad.png`: `white_rb=-1.35, lum=128.8` — bầu trời xanh trưa trong trẻo, hàng rào trắng sạch, bàn thủ công `65 cm` gỗ sáng trung tính.
  - `refs/env_46_cardboard_moon_landing_set.png`: `white_rb=+7.07, lum=120.0` — sạch ngay lần đầu (`0` tên lửa mini, `0` số góc `1..9`, chân chữ A phía sau rõ cho cảnh `020/051`, bảng trăng sao cerulean `175x240 cm`).
  - `refs/props_ep50_grid.png` (`white_rb=+6.33`): `#1` là hộp dụng cụ thủ công teal (`0` tên lửa mini), đủ 10 đạo cụ.
  - `refs/props_ep50_cardboard_rocket_hero.png` (`white_rb=+3.27`) & `refs/props_ep50_rocket_door_open_ep50.png` (`white_rb=+2.63`): khớp 100% thân bìa trắng ngà `#F3F5F8`, chóp đỏ `155–190 cm`, cửa vòm mở `90°` mang 2 sao, cửa sổ teal `125 cm`, 3 vây teal `0–75 cm`.
  - `refs/char_fin_astronaut_ep50.png` (`white_rb=+4.95`): bám gốc `EP_00 char_fin`, bộ đồ phi hành gia trắng tinh `#F8FAFC` viền teal.
  - `refs/props_scale_ep50.png` (`white_rb=+4.96`, review-only): khớp mốc tương đối giữa 5 nhân vật (`Fin 85 / Ruby 115 / Alex 130 / Emma 167 / Ben 180 cm`) và từng tầng của tên lửa `190 cm`.

## 2. Bộ `58` Ảnh Sản Xuất Mới (`001`–`058` tại `image/`, `2048x1152`)
- **Thông số tổng hợp:** `uw(R-B)=+7.52`, `white(R-B)=+15.90` *(giảm mạnh từ `+22.13`)*, `lum=128.5` *(sáng rõ thêm `+12.0` điểm từ `116.5`)*.
- **Kiểm duyệt thị giác trên [image_contact_sheet_50.jpg](file:///e:/Finn/EP_50/image_contact_sheet_50.jpg):**
  - Chặn `003` (`image/003.jpg`) bản lỗi studio trước đó và render lại cảnh tên lửa đổ `190 cm` ngoài vườn thật.
  - Sửa & render lại `011` (`image/011.jpg`, chặn lỗi chia ô lưới 3x3), `017` (`image/017.jpg`), `028` (`image/028.jpg`, xóa tên lửa ảo mọc sai chỗ trên bãi cỏ/cạnh nhà kho `env_45`).
  - Duyệt thủ công `020, 021, 051` (`image/020.jpg`, `image/021.jpg`, `image/051.jpg`) đạt nền trời/cỏ sáng trung tính và tỷ lệ chuẩn (`Ben 180 cm > bảng trăng 175 cm`).
  - Trạng thái: **`render review pending`** chờ người dùng duyệt lần cuối.

## 3. Bộ `30` Video Sản Xuất `Muse Video 2` (`8–10s` Single-Take tại `video/`, `1280×720 @ 24fps`, tổng `296.0s`)
- **Chiến lược & Cổng kỹ thuật:** Biên dịch gói `30` clip từ `batches/muse2_10s_50.json` (`M01a`..`M15b`, dùng trực tiếp `refs/`), vượt qua cổng chặn `ffprobe` (`1280×720`, `aac 48kHz`, đúng thời lượng). Đã cách ly `2` tệp cũ `124.17s` (`M07a`, `M14b`) vào `archive/rejected_videos/` và render bù sạch.
- **Kiểm duyệt toàn diện `30/30` clip (`0.5s` review sheets + audio/transcript từng `.mp4`, 2026-12-28):**
  - **`USABLE_CLEAN`: `23/30`** (`M01a`, `M01b`, `M03a`, `M03b`, `M04b`, `M05b`, `M06a`, `M06b`, `M07a`, `M07b`, `M08a`, `M09a`, `M09b`, `M10a`, `M10b`, `M11b`, `M12a`, `M12b`, `M13a`, `M13b`, `M14b`, `M15a`, `M15b` — sạch nhất trong 3 tập).
  - **`PARTIAL_RESCUE`: `1/30`** (`M11a`: cắt `0.0s–3.4s` giữ `041`, render lại `042` do tên lửa bị thu còn `~145cm` cạnh Ben `180cm`).
  - **`UNUSABLE_100%`: `6/30`** (`M02a`, `M02b`, `M04a`, `M05a`, `M08b`, `M14a`). Lưu ý `2` cờ `auto_qc` tại `qc_reports/auto_qc_50.md` (`M07a` `'more'`, `M13a` `"ha ha ha"`) đều là false positive và đã xác nhận `USABLE_CLEAN`, nhưng rà thủ công bắt được `6` lỗi hình/BGM/prop mà `auto_qc` bỏ qua.
- **Hậu kỳ kế tiếp:** Chờ chốt xử lý `6` clip `UNUSABLE_100%` + cảnh `042` trước khi chạy FFmpeg upscale `1920×1080` (`Lanczos` + `unsharp` nhẹ, `24fps`, `CRF 16`, `AAC 192k`) và ghép bản master; giữ **`render review pending`**.

| Mã QC | Clip / Tệp | Cảnh | Verdict | Kiểm định chi tiết (Review Sheet + Audio/Lip-Sync) |
| :--- | :--- | :---: | :--- | :--- |
| VID-EP50-ALL | `video/M01a_001-002_10s.mp4` .. `video/M15b_057-058_10s.mp4` | `001–058` | `PARTIAL` | `30/30` đúng spec kỹ thuật (`1280×720 @ 24fps`, `aac 48kHz`, `296.0s`), nắng `~5600K`, `0` số `1..9`; rà thủ công: `23 USABLE_CLEAN`, `1 PARTIAL_RESCUE`, `6 UNUSABLE_100%`. |
| VID-M01a | `video/M01a_001-002_10s.mp4` | `001–002` | `USABLE_CLEAN` | Fin nhảy lên tên lửa `190cm` làm bật cửa vòm & vây teal `4.0–4.5s`; đúng thoại, `0` BGM. |
| VID-M01b | `video/M01b_003-004_10s.mp4` | `003–004` | `USABLE_CLEAN` | Tên lửa đổ gục kéo ngã bảng trăng sao (`2.0–2.5s`) & đổ cốc sơn; đúng thoại, `0` BGM. |
| VID-M02a | `video/M02a_005-006_10s.mp4` | `005–006` | `UNUSABLE_100%` | **Bố cục & Morph:** Emma vẫy ngay sát đống đổ vỡ `1m`, bảng trăng lại dựng đứng, tên lửa lật xoắn 180° & ống nhòm tự mọc ra lúc `3.0–4.0s`. |
| VID-M02b | `video/M02b_007-008_10s.mp4` | `007–008` | `UNUSABLE_100%` | **Thiếu hành động & Sai cửa:** Tên lửa không đổ làm rơi ống nhòm (`007`), cửa tên lửa vẫn đóng kín khi dán băng dính (`008`, lệch M03a), dừng nhìn máy `8.5–9.5s`. |
| VID-M03a | `video/M03a_009-010_10s.mp4` | `009–010` | `USABLE_CLEAN` | Cửa rách rơi vào tay Fin & dính vệt sơn xanh/vàng lên áo trắng (`010`), đúng thoại *(chữ `"suit!"` kết ở `9.5s`, đuôi hơi sát `~0.4–0.5s`)*. |
| VID-M03b | `video/M03b_011-012_10s.mp4` | `011–012` | `USABLE_CLEAN` | `0` tên lửa mini, Ruby & Alex đỡ bảng trăng đối đáp Emma, đúng thoại, `0` BGM. |
| VID-M04a | `video/M04a_013-014_10s.mp4` | `013–014` | `UNUSABLE_100%` | **Tên lửa mini & Mất vết sơn:** Tên lửa mini `~95cm` nằm trên thảm góc dưới trái (`013`), **áo Fin trắng tinh thiếu vết sơn `010–018`**, Ben chèn bóng phía trước bảng. |
| VID-M04b | `video/M04b_015-016_10s.mp4` | `015–016` | `USABLE_CLEAN` | Bảng trăng đổ, Fin **có đủ vết sơn xanh/vàng/hồng**, tên lửa ngã nguyên thước bên phải; đúng thoại, `0` BGM. |
| VID-M05a | `video/M05a_017-018_10s.mp4` | `017–018` | `UNUSABLE_100%` | **Nhạc nền + Nhân bản nẹp + Mất sơn:** Dính **nhạc guitar/ukulele suốt `0–10s`**, `3` thanh nẹp nhân thành **`5`** (`5.5–9.5s`), **áo Fin thiếu vết sơn `010–018`**. |
| VID-M05b | `video/M05b_019-020_10s.mp4` | `019–020` | `USABLE_CLEAN` | Ruby lau sạch vết sơn trên áo Fin từ `0–2.5s`, Ben khóa chân chữ A & bao cát bảng trăng; `0` tên lửa mini, `0` BGM. |
| VID-M06a | `video/M06a_021-022_10s.mp4` | `021–022` | `USABLE_CLEAN` | Gắn sao & bóc băng dính chéo lắp đúng chiều vây teal; đúng thoại, `0` BGM. |
| VID-M06b | `video/M06b_023-024_10s.mp4` | `023–024` | `USABLE_CLEAN` | Nẹp gỗ chắc vây tên lửa & dựng thẳng 3 vây chuẩn thước `190cm > Ben 180cm`; đúng thoại, `0` BGM. |
| VID-M07a | `video/M07a_025-026_10s.mp4` | `025–026` | `USABLE_CLEAN` | Đính chính `qc_reports/auto_qc_50.md`: Fin nói rõ *"Open... close! Strong door!"* + cười tự nhiên, cửa vòm mở/đóng mượt, `0` BGM. |
| VID-M07b | `video/M07b_027-028_10s.mp4` | `027–028` | `USABLE_CLEAN` | Dọn sạch bàn thủ công & bệ phóng rỗng (`0` tên lửa mini theo prompt), đúng thoại, `0` BGM. |
| VID-M08a | `video/M08a_029-030_10s.mp4` | `029–030` | `USABLE_CLEAN` | Gió thổi lá bay qua vẫn vững, tỷ lệ `190cm > Ben 180cm` chuẩn; audio đọc rõ **"Breeze test passed"**, `0` BGM. |
| VID-M08b | `video/M08b_031-032_10s.mp4` | `031–032` | `UNUSABLE_100%` | **Biến mất & Nhân bản khay:** Alex hậu cảnh biến mất sau Emma lúc `2.0s`, đồng thời Ruby hậu cảnh đột ngột spawn **khay bạc thứ 2 đầy bánh/mũ** lúc `2.0–2.33s`. |
| VID-M09a | `video/M09a_033-034_10s.mp4` | `033–034` | `USABLE_CLEAN` | Đủ 5 người chuẩn thước, Fin vào cửa vòm tên lửa `190cm`; đúng thoại, `0` BGM. |
| VID-M09b | `video/M09b_035-036_10s.mp4` | `035–036` | `USABLE_CLEAN` | Đếm ngược `5-4-3-2-1 LIFTOFF!`, cửa vòm mở `90°` đủ 2 sao; đúng thoại, `0` BGM. |
| VID-M10a | `video/M10a_037-038_10s.mp4` | `037–038` | `USABLE_CLEAN` | Fin bước chậm "Moon step" từ cửa vòm giữa pháo sao giấy; đúng thoại, `0` BGM. |
| VID-M10b | `video/M10b_039-040_10s.mp4` | `039–040` | `USABLE_CLEAN` | Cắm cờ ngôi sao & cả nhà vỗ tay; đúng thoại, `0` BGM. |
| VID-M11a | `video/M11a_041-042_10s.mp4` | `041–042` | `PARTIAL_RESCUE` | **Giữ `0.0s–3.4s` (`041`):** Ruby chia bánh sao sạch. `3.5–9.5s` (`042`) **tên lửa co còn `~145cm`**, Ben `180cm` cao hơn hẳn chóp đỏ `~35cm` -> render lại `042`. |
| VID-M11b | `video/M11b_043-044_10s.mp4` | `043–044` | `USABLE_CLEAN` | Fin đóng nhẹ cửa tên lửa & dọn sân sạch; đúng thoại, `0` BGM. |
| VID-M12a | `video/M12a_045-046_10s.mp4` | `045–046` | `USABLE_CLEAN` | `045` đặt Sao Thổ lên bàn (`0` tên lửa mini) -> cut thẳng sang `046` tên lửa `190cm > Ben 180cm` *(vỏ trước thiếu đường viền cửa vòm).* |
| VID-M12b | `video/M12b_047-048_10s.mp4` | `047–048` | `USABLE_CLEAN` | Emma chụp ảnh DSLR, Alex & Fin chạm nắm đấm bên tên lửa `190cm` chuẩn; đúng thoại, `0` BGM. |
| VID-M13a | `video/M13a_049-050_10s.mp4` | `049–050` | `USABLE_CLEAN` | Đính chính `qc_reports/auto_qc_50.md`: tiếng cười tự nhiên khớp `"Fifty adventures / happy backyard"`; `0` tên lửa mini, `0` BGM. |
| VID-M13b | `video/M13b_051-051_8s.mp4` | `051` | `USABLE_CLEAN` | `8s` sạch: Ben & Alex vỗ kiểm chân chữ A bảng trăng + bao cát teal; `0` tên lửa mini, `0` BGM. |
| VID-M14a | `video/M14a_052-053_10s.mp4` | `052–053` | `UNUSABLE_100%` | **Lệch thiết kế hero:** Do `batches/muse2_10s_50.json` thiếu `refs/props_ep50_cardboard_rocket_hero.png`, tên lửa đổi mẫu có 2 sọc teal ngang + viền cửa dày + cửa kính sao tối & mất 6 ngôi sao kem suốt `10s`. |
| VID-M14b | `video/M14b_054-054_8s.mp4` | `054` | `USABLE_CLEAN` | `8s` sạch: Fin & Ben chào điều lệnh nghiêm cạnh đúng tên lửa `190cm`; đúng thoại, `0` BGM. |
| VID-M15a | `video/M15a_055-056_10s.mp4` | `055–056` | `USABLE_CLEAN` | Gag ngôi sao vàng dán mũi Ben -> gắn lên ngực áo, `0` tên lửa mini ở cảnh cận; đúng thoại, `0` BGM. |
| VID-M15b | `video/M15b_057-058_10s.mp4` | `057–058` | `USABLE_CLEAN` | Cả 5 người ôm & vẫy chào kết Tập 50 chuẩn tên lửa `190cm`; audio nói rõ *"Fin"*, `0` BGM. |
