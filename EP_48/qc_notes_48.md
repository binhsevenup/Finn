# QC NOTES EP_48 — Color, Scale & Continuity Overhaul (2026-12-28)

## 1. Bộ Ref Mới (`12/12` PNG · `~5600K` Neutral White Balance)
- **Kết quả:** **QC AUTO + VISUAL PASS** (chờ người dùng nghiệm thu cuối [refs_contact_sheet_48.jpg](file:///e:/Finn/EP_48/refs_contact_sheet_48.jpg)).
- **Thông số tổng hợp (`12` file trong `EP_48/refs/`):** `uw(R-B)=+0.73`, `white(R-B)=+2.76` *(giảm mạnh từ `+12.36`)*, `warm_hl=5.5%` *(từ `12.6%`)*, `lum=205.9`.
- **Chi tiết từng Ref `[NEW]` / `[VARIANT]` (`2048x1152`):**
  - `refs/env_41_cozy_library_hall.png`: `white_rb=+6.72, lum=178.7` — tường trắng ngọc trai, trần skylight daylight, gỗ silver-birch, có bục trưng bày nghiêng `85 cm` cho cảnh `048`, zero wall sconces, zero text.
  - `refs/env_42_reading_nook_story_corner.png`: `white_rb=-3.44, lum=177.1` — ghế cong trắng ngà mát, thảm tròn teal `200 cm` rỗng, khay xanh dương nhạt trên kệ `95 cm`, zero amber glow.
  - `refs/env_42_nook_giant_castle_open_ep48.png`: `white_rb=+0.98, lum=178.1` — biến thể lâu đài `130 cm` đặt đúng giữa thảm teal.
  - `refs/props_ep48_grid.png` (`white_rb=+1.45`), `refs/props_ep48_popup_castle_hero.png` (`white_rb=+2.13`), `refs/creature_plush_dragon_ep48.png` (`white_rb=+2.18`).
  - `refs/props_scale_ep48.png` (`white_rb=+2.35`, review-only): đo pixel `Fin 502px < Ruby 609px < Castle 747px ≈ Alex 767px < Ben 994px`.

## 2. Bộ `58` Ảnh Sản Xuất Mới (`001`–`058` tại `image/`, `2048x1152`)
- **Thông số tổng hợp:** `uw(R-B)=+4.65`, `white(R-B)=+8.77` *(giảm từ `+32.02`)*, `warm_hl=12.8%`, `lum=172.7`.
- **Kiểm duyệt thị giác trên [image_contact_sheet_48.jpg](file:///e:/Finn/EP_48/image_contact_sheet_48.jpg):**
  - `003` (`image/003.jpg`) sửa biểu cảm lo lắng (bỏ nụ cười thừa và dụng cụ băng dính rơi vãi).
  - `027, 029` (`image/027.jpg`, `image/029.jpg`) sửa thành tường hở nóc phẳng đúng trước bước lắp mái nón `030–031`.
  - `035` (`image/035.jpg`) sửa khay đồ thủ công đặt gọn lên kệ `95 cm`, không phát sinh lâu đài mini trên sàn.
  - `037, 039, 040` (`image/037.jpg`, `image/039.jpg`, `image/040.jpg`) khóa lâu đài đặt phẳng trực tiếp trên thảm tròn teal, loại bỏ hoàn toàn bàn kê thấp dưới lâu đài.
  - `047, 048` (`image/047.jpg`, `image/048.jpg`) gấp kín sách teal `60x75 cm` với ngôi sao vàng `#8` và đặt lên bục trưng bày `85 cm`; `049–058` sạch hoàn toàn không rò lâu đài ảo (`image/057.jpg` đã tách `@props_ep48_grid` khỏi cảnh chỉ cầm rồng bông `050, 054, 057, 058` và render lại sạch sàn gỗ, `uw=+6.5, whl=12.9%, lum=185`).
  - Trạng thái: **`render review pending`** chờ người dùng duyệt lần cuối.

## 3. Bộ `30` Video Sản Xuất `Muse Video 2` (`8–10s` Single-Take tại `video/`, `1280×720 @ 24fps`, tổng `296.0s`)
- **Chiến lược & Cổng kỹ thuật:** Biên dịch gói `30` clip từ `batches/muse2_10s_48.json` (`M01a`..`M15b`, dùng trực tiếp `refs/`), vượt qua cổng chặn `ffprobe` (`1280×720`, audio `aac 48kHz`, đúng thời lượng). Đã cách ly `3` tệp sai cũ (`M09b`, `M13b`, `M14a`) vào `archive/rejected_videos/` và render bù sạch.
- **Kiểm duyệt toàn diện `30/30` clip (`0.5s` review sheets + audio/transcript từng `.mp4`, 2026-12-28):**
  - **`USABLE_CLEAN`: `19/30`** (`M01a`, `M02b`, `M03a`, `M05a`, `M06a`, `M06b`, `M07a`, `M07b`, `M08a`, `M08b`, `M09a`, `M11a`, `M11b`, `M12a`, `M12b`, `M13a`, `M13b`, `M14b`, `M15b`).
  - **`PARTIAL_RESCUE`: `2/30`** (`M10a` cắt `0.0s–3.2s` giữ `037`, render lại `038`; `M15a` giữ `3.5s–10.0s` cho `056` hoặc sửa tiếng `"Shh!"` cảnh `055`).
  - **`UNUSABLE_100%`: `9/30`** (`M01b`, `M02a`, `M03b`, `M04a`, `M04b`, `M05b`, `M09b`, `M10b`, `M14a`). Lưu ý `auto_qc` tại `qc_reports/auto_qc_48.md` chỉ gắn cờ `M09b` và `M15a`, bỏ lọt `7` ca lỗi hình/BGM/giọng nói/tỷ lệ khác; `M09b` ban đầu tưởng đạt theo text thoại nhưng khi soi frame+audio xác nhận Ben teleport `0.33s`, cuộn băng dính morph thành khay thứ 2 và lời Fin phát bằng giọng nữ khi Fin mím môi.
- **Hậu kỳ kế tiếp:** Chờ chốt phương án render lại `9` clip `UNUSABLE_100%` + `2` nửa clip `PARTIAL_RESCUE` (`038`, `055`) trước khi chạy FFmpeg upscale `1920×1080` (`Lanczos` + `unsharp` nhẹ, `24fps`, `CRF 16`, `AAC 192k`) và ghép bản master; giữ **`render review pending`**.

| Mã QC | Clip / Tệp | Cảnh | Verdict | Kiểm định chi tiết (Review Sheet + Audio/Lip-Sync) |
| :--- | :--- | :---: | :--- | :--- |
| VID-EP48-ALL | `video/M01a_001-002_10s.mp4` .. `video/M15b_057-058_10s.mp4` | `001–058` | `PARTIAL` | `30/30` đúng spec kỹ thuật (`1280×720 @ 24fps`, `aac 48kHz`, `296.0s`); rà thủ công toàn bộ: `19 USABLE_CLEAN`, `2 PARTIAL_RESCUE`, `9 UNUSABLE_100%`. |
| VID-M01a | `video/M01a_001-002_10s.mp4` | `001–002` | `USABLE_CLEAN` | Fin 85cm trèo thành lâu đài 65cm -> sập phẳng sạch lúc `4.5s`; nơ Ruby trái giải phẫu; đúng thoại, `0` BGM. |
| VID-M01b | `video/M01b_003-004_10s.mp4` | `003–004` | `UNUSABLE_100%` | Bị **nhạc nền BGM** (`3.5–10.0s`) đè thoại Ben; ảo giác **`6` chóp mái teal** trên thảm; zoom-out cắt đầu Ben & mép Alex (`3.0–4.5s`). |
| VID-M02a | `video/M02a_005-006_10s.mp4` | `005–006` | `UNUSABLE_100%` | Ảo giác **lâu đài mini ~35–40cm** trên sách nhỏ; Emma đứng ngay sau Fin/Ruby (`1.0–3.5s`) trên cùng thảm; có hợp âm nhạc `0–1s`. |
| VID-M02b | `video/M02b_007-008_10s.mp4` | `007–008` | `USABLE_CLEAN` | Chóp ngược & cầu rút oặt xuống thảm sạch; đúng thoại Alex/Ruby, `0` BGM *(tiểu tiết nhỏ: mảnh tam giác san hô phụ trên trang sách)*. |
| VID-M03a | `video/M03a_009-010_10s.mp4` | `009–010` | `USABLE_CLEAN` | Tay Fin dính băng dính vào rồng bông 45cm & mảnh tường gãy sạch; đúng thoại, `0` BGM. |
| VID-M03b | `video/M03b_011-012_10s.mp4` | `011–012` | `UNUSABLE_100%` | Chóp phải mọc sẵn rồi **biến mất** (`1.5s`), tháp 2 **không đổ** vẫn dựng đứng `0–9.5s`, băng dính teleport lên kính Ben, lẫn tiếng cười trẻ lạ. |
| VID-M04a | `video/M04a_013-014_10s.mp4` | `013–014` | `UNUSABLE_100%` | Từ mảnh phẳng (`0–2s`), ở `3.0s` bỗng **mọc lâu đài mini ~40cm nguyên vẹn 2 chóp** giữa gối Ruby & Alex ngay trước mắt Emma. |
| VID-M04b | `video/M04b_015-016_10s.mp4` | `015–016` | `UNUSABLE_100%` | **Sai giọng nói:** lời `016` của Alex phát bằng **giọng nữ**; đống sách gãy **morph thành pháo đài nguyên vẹn** (`5.5–7.0s`); Emma đứng ngay trong góc đọc sách nhìn thẳng đống đổ rồi xoay đi. |
| VID-M05a | `video/M05a_017-018_10s.mp4` | `017–018` | `USABLE_CLEAN` | Lâu đài kê gối/sách đổ sập lúc `4.5–5.5s` đè rồng bông; đúng thoại Ruby/Ben, `0` BGM *(Ben cười vào máy câu "Timber!").* |
| VID-M05b | `video/M05b_019-020_10s.mp4` | `019–020` | `UNUSABLE_100%` | Hình ảnh sạch, nhưng dính **nhạc nền acoustic/marimba liên tục `0.0–10.0s`** dưới toàn bộ thoại Fin & Ben (không cắt cứu được). |
| VID-M06a | `video/M06a_021-022_10s.mp4` | `021–022` | `USABLE_CLEAN` | Fin vuốt đáy phẳng, Alex bóc băng dính rối, Ruby xếp 2 chóp rời; sạch chóp sớm, đúng thoại, `0` BGM. |
| VID-M06b | `video/M06b_023-024_10s.mp4` | `023–024` | `USABLE_CLEAN` | Ép nếp đáy & nẹp thẳng khớp vách `#1`; cả 2 mái nón vẫn nằm dưới thảm; đúng thoại Ben/Alex, `0` BGM. |
| VID-M07a | `video/M07a_025-026_10s.mp4` | `025–026` | `USABLE_CLEAN` | Tường 65cm hở nóc sạch (cả 2 chóp còn trên thảm); dán nối thẳng vách `#2`; đúng thoại, `0` BGM. |
| VID-M07b | `video/M07b_027-028_10s.mp4` | `027–028` | `USABLE_CLEAN` | Tường hở nóc sạch, gia cố bản lề cầu rút phía dưới; đúng thoại Fin/Ben, `0` BGM. |
| VID-M08a | `video/M08a_029-030_10s.mp4` | `029–030` | `USABLE_CLEAN` | Fin mở/đóng cầu (`029` không chóp), Ruby lắp chóp `#1` lên tháp trái (`030`); đúng thoại, `0` BGM. |
| VID-M08b | `video/M08b_031-032_10s.mp4` | `031–032` | `USABLE_CLEAN` | Alex lắp chóp `#2` + cờ san hô, Fin đặt ngôi sao vàng 25cm; đúng thoại, khớp miệng, `0` BGM. |
| VID-M09a | `video/M09a_033-034_10s.mp4` | `033–034` | `USABLE_CLEAN` | Lâu đài 130cm trên thảm tròn teal, rồng 45cm, xếp sách lên giá & đệm vòng tròn; đúng thoại, `0` BGM. |
| VID-M09b | `video/M09b_035-036_10s.mp4` | `035–036` | `UNUSABLE_100%` | **Teleport + Morph + Sai giọng:** Cuộn băng dính morph thành **khay thứ 2** gộp vào kệ (`2.67–3.67s`); Ben teleport qua mặt Ruby (`4.00–4.33s`); lời Fin (`036`) phát **giọng nữ** trong khi miệng Fin khép suốt `4.5–7.5s`. |
| VID-M10a | `video/M10a_037-038_10s.mp4` | `037–038` | `PARTIAL_RESCUE` | **`0.0s–3.2s` (`037`) đạt sạch.** Từ `3.25s` trở đi (`038`) dính **BGM piano/glockenspiel** và Emma teleport từ cửa vòm vào sau lâu đài trong `0.33s` (`4.33–4.67s`). Cần cắt giữ `0.0s–3.2s` + render lại `038`. |
| VID-M10b | `video/M10b_039-040_10s.mp4` | `039–040` | `UNUSABLE_100%` | **Sai đạo đức/liên tục & tỷ lệ:** Fin đứng chân trần **lên mặt sách giấy** của lâu đài (trái lệnh `033` & `image/039.jpg`), chóp mái co còn `~95–100cm`. |
| VID-M11a | `video/M11a_041-042_10s.mp4` | `041–042` | `USABLE_CLEAN` | Emma đọc truyện mở, Fin nhún rồng bông 45cm lên cầu rút; đúng thoại, BG mím môi, `0` BGM. |
| VID-M11b | `video/M11b_043-044_10s.mp4` | `043–044` | `USABLE_CLEAN` | Alex & Ben khen Fin dịu dàng; đúng thoại, `0` BGM *(cụm tay chào cách nhau qua lâu đài).* |
| VID-M12a | `video/M12a_045-046_10s.mp4` | `045–046` | `USABLE_CLEAN` | Lật chậm phần kết & gấp chóp/bìa theo nếp (`8.7s` thành bìa teal trơn); đúng thoại, `0` BGM. |
| VID-M12b | `video/M12b_047-048_10s.mp4` | `047–048` | `USABLE_CLEAN` | Cài dấu sao vàng (`047`) -> Ben mang sang sảnh đặt lên bục nghiêng `85cm` (`048`), `0` bóng lâu đài mở. |
| VID-M13a | `video/M13a_049-050_10s.mp4` | `049–050` | `USABLE_CLEAN` | Ruby & Alex xếp sách lên xe đẩy mint, Fin ôm rồng 45cm; `0` lâu đài ảo, đúng thoại, `0.7s` tiếng lấp lánh sạch. |
| VID-M13b | `video/M13b_051-051_8s.mp4` | `051` | `USABLE_CLEAN` | `8s` sạch: Emma & Ben ôm vai dịu dàng tại `env_41`, `0` lâu đài ảo, đúng thoại, `0` BGM. |
| VID-M14a | `video/M14a_052-053_10s.mp4` | `052–053` | `UNUSABLE_100%` | **Hụt từ & Đóng băng khẩu hình:** Alex đọc *"Shh... high-five, builder!"* **bỏ sót từ `"quiet"`** (`052`); Ruby nói `053` mở miệng lúc `4.5s` rồi **mím môi cười đóng băng `1.5s`** (`5.0–6.0s`) giữa câu. |
| VID-M14b | `video/M14b_054-054_8s.mp4` | `054` | `USABLE_CLEAN` | `8s` sạch: Fin nhón chân dắt tay Ben qua `env_41` ôm rồng 45cm; đúng thoại, `0` BGM. |
| VID-M15a | `video/M15a_055-056_10s.mp4` | `055–056` | `PARTIAL_RESCUE` | **Hình sạch 100%** (1 dải băng dính bóc gọn khỏi lưng áo Ben). Lỗi âm `055` (`qc_reports/auto_qc_48.md` warn): Fin **hít vào `*gasp*`** thay vì nói **`"Shh!"`**. **`3.5s–10.0s` (`056`) sạch tuyệt đối** (có thể giữ cả clip nếu lồng nhẹ `"Shh!"` ở `0.4s` hoặc cắt `3.5–10s` render lại `055`). |
| VID-M15b | `video/M15b_057-058_10s.mp4` | `057–058` | `USABLE_CLEAN` | Emma ôm Fin (`057`), cả nhà & rồng 45cm vẫy chào sạch (`058`), `0` lâu đài/băng dính, đúng thoại, `0` BGM. |
