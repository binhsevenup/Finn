# QC NOTES EP_49 — Ref Checkpoint 1 (2026-12-25)

Kết quả: **PASS with notes** — 11/11 ref, 6/6 ref mới đúng 16:9 2560x1440.
Scale winter: Fin 92.6 / Ruby 130.8 / snowman 163.9 (mục tiêu 85/115/170). Hero snowman đúng 3 cầu/3 nút/5 chấm miệng; penguin 4 view đạt; tuyết trắng sạch.
Kiểm tra: đúng lưới env 3x3 / props 5x2 / creature-state 4 view; không trùng người; không deform nặng; màu ~5500K.
Chưa khóa: chờ người dùng duyệt `refs_contact_sheet_49.jpg` (Checkpoint 1) trước Bước 3 KB.

## Bộ `30` Video Sản Xuất `Muse Video 2` (`8–10s` Single-Take tại `video/`, `1280×720 @ 24fps`, tổng `296.0s`, 2026-12-28)
- **Chiến lược & Cổng kỹ thuật:** Biên dịch gói `30` clip từ `batches/muse2_10s_49.json` (`M01a`..`M15b`, dùng trực tiếp `refs/`), qua cổng `ffprobe` (`1280×720`, `aac 48kHz`, đúng thời lượng). Đã cách ly `7` tệp lỗi cũ (`M01b`, `M03b`, `M05a`, `M07a`, `M12a`, `M12b`, `M14a`) vào `archive/rejected_videos/` và render bù sạch.
- **Kiểm duyệt toàn diện `30/30` clip (`0.5s` review sheets + audio/transcript từng `.mp4`, 2026-12-28):**
  - **`USABLE_CLEAN`: `21/30`** (`M01a`, `M02b`, `M03a`, `M05a`, `M05b`, `M06a`, `M06b`, `M08b`, `M09a`, `M09b`, `M10a`, `M10b`, `M11a`, `M11b`, `M12a`, `M12b`, `M13b`, `M14a`, `M14b`, `M15a`, `M15b`).
  - **`PARTIAL_RESCUE`: `3/30`** (`M01b` cắt `4.0s–10.0s` giữ `004`; `M04b` cắt `0.0s–3.2s` giữ `015`; `M13a` cắt `3.6s–9.5s` giữ `050` hoặc render lại cả `M13a`).
  - **`UNUSABLE_100%`: `6/30`** (`M02a`, `M03b`, `M04a`, `M07a`, `M07b`, `M08a`). Lưu ý `2` cờ `auto_qc` tại `qc_reports/auto_qc_49.md` (`M08a` tiếng cười bé, `M10a` tiếng reo `"Yay!"` cả nhà) đều là false positive về âm thanh, nhưng `M08a` vẫn bị loại ở khâu hình vì rò mũ đỏ + khăn teal sớm trước cảnh `031`.
- **Hậu kỳ kế tiếp:** Chờ chốt xử lý `6` clip `UNUSABLE_100%` + `3` nửa clip `PARTIAL_RESCUE` (`003`, `016`, `049`) trước khi chạy FFmpeg upscale `1920×1080` (`Lanczos` + `unsharp` nhẹ, `24fps`, `CRF 16`, `AAC 192k`) và ghép bản master; giữ **`render review pending`**.

| Mã QC | Clip / Tệp | Cảnh | Verdict | Kiểm định chi tiết (Review Sheet + Audio/Lip-Sync) |
| :--- | :--- | :---: | :--- | :--- |
| VID-EP49-ALL | `video/M01a_001-002_10s.mp4` .. `video/M15b_057-058_10s.mp4` | `001–058` | `PARTIAL` | `30/30` đúng spec kỹ thuật (`1280×720 @ 24fps`, `aac 48kHz`, `296.0s`), `0` số góc `1..9`; rà thủ công: `21 USABLE_CLEAN`, `3 PARTIAL_RESCUE`, `6 UNUSABLE_100%`. |
| VID-M01a | `video/M01a_001-002_10s.mp4` | `001–002` | `USABLE_CLEAN` | Đủ 4 người + chim cánh cụt `45cm` + người tuyết `170cm` hoàn chỉnh -> sập đầu lúc `4.0s`; tuyết trắng `~5500K`, đúng thoại, `0` BGM. |
| VID-M01b | `video/M01b_003-004_10s.mp4` | `003–004` | `PARTIAL_RESCUE` | **Giữ `4.0s–10.0s` (`004`):** toàn cảnh đống tuyết sập + đồ rơi sạch. `0.0–3.8s` (`003`) lỗi cắt đầu Ben/Alex + người tuyết còn nguyên đầu -> render lại `003`. |
| VID-M02a | `video/M02a_005-006_10s.mp4` | `005–006` | `UNUSABLE_100%` | **Teleport & Sai bối cảnh:** xuất hiện người tuyết nhỏ tan chảy + kẹo gậy ngay trước mặt Emma ở `env_44`, `3.0s` Fin & Alex hiện ra giữa sân băng thay vì cắt về `env_43`. |
| VID-M02b | `video/M02b_007-008_10s.mp4` | `007–008` | `USABLE_CLEAN` | Ben nhấc cầu tuyết quá nặng -> nổ tung bọt tuyết sạch; đúng thoại, `0` BGM. |
| VID-M03a | `video/M03a_009-010_10s.mp4` | `009–010` | `USABLE_CLEAN` | Đắp đầu nón vỡ vụn (`~5500K`, đúng thoại, `0` BGM) *(lưu ý theo prompt `batches/muse2_10s_49.json` vỡ đầu nón chứ không làm gag mũi cà rốt ở bụng; 2 tầng dưới có khăn/nút sớm).* |
| VID-M03b | `video/M03b_011-012_10s.mp4` | `011–012` | `UNUSABLE_100%` | **Lỗi mạch truyện nặng:** Người tuyết `170cm` **đứng nguyên vẹn 100%** suốt `0–9.5s` bất chấp vừa đổ ở `010`; Emma nhìn thẳng người tuyết nguyên vẹn ở `012`. |
| VID-M04a | `video/M04a_013-014_10s.mp4` | `013–014` | `UNUSABLE_100%` | **Biến dị tay & Lộn nơ:** Hai bàn tay Ben biến thành **cành cây phân nhánh** (`1.5–9.5s`); **nơ hồng Ruby lộn sang trái màn hình** suốt clip. |
| VID-M04b | `video/M04b_015-016_10s.mp4` | `015–016` | `PARTIAL_RESCUE` | **Giữ `0.0s–3.2s` (`015`):** Alex lăn cầu tuyết xuống dốc sạch. `3.5–4.5s` (`016`) cầu tuyết **bay lơ lửng ~1.5m giữa không trung** -> render lại `016`. |
| VID-M05a | `video/M05a_017-018_10s.mp4` | `017–018` | `USABLE_CLEAN` | Chuyển ngoặt "nền móng vững": Fin + Ben bên khối tuyết to + chim cánh cụt; sạch, đúng thoại, `0` BGM. |
| VID-M05b | `video/M05b_019-020_10s.mp4` | `019–020` | `USABLE_CLEAN` | Fin giảng to–nhỏ & chim cánh cụt ôm cầu tuyết mini; nơ Ruby đúng bên, `0` BGM. |
| VID-M06a | `video/M06a_021-022_10s.mp4` | `021–022` | `USABLE_CLEAN` | Ben đập phẳng đế, Alex & Ruby lăn tầng giữa; `0` rò mũ/khăn/mặt, đúng thoại, `0` BGM. |
| VID-M06b | `video/M06b_023-024_10s.mp4` | `023–024` | `USABLE_CLEAN` | Đặt tầng giữa + vữa tuyết khít; `0` rò mũ/khăn/mặt, đúng thoại, `0` BGM. |
| VID-M07a | `video/M07a_025-026_10s.mp4` | `025–026` | `UNUSABLE_100%` | Rò khăn/nút sớm + mũ/mặt bật ra giữa không trung (`6.0s`) + **nhân bản mờ lúc `3.5s`** + **nhạc nền BGM ồn (`5–10s`)** đè giọng Ben. |
| VID-M07b | `video/M07b_027-028_10s.mp4` | `027–028` | `UNUSABLE_100%` | **Rò trạng thái sớm:** Người tuyết **đội sẵn mũ đỏ, khăn teal, cà rốt, mắt miệng & nút** từ `0.0s` trước cảnh gắn tay/mặt `028–031`. |
| VID-M08a | `video/M08a_029-030_10s.mp4` | `029–030` | `UNUSABLE_100%` | **Âm thanh sạch** (đính chính `qc_reports/auto_qc_49.md`: tiếng cười bé tự nhiên), nhưng **hình hỏng mạch**: người tuyết đội sẵn mũ đỏ + khăn teal suốt `0–9.5s` trước `031`. |
| VID-M08b | `video/M08b_031-032_10s.mp4` | `031–032` | `USABLE_CLEAN` | Fin đặt mũ đỏ (`031`) + làm người tuyết mini cho chim cánh cụt (`032`); sạch, đúng thoại, `0` BGM. |
| VID-M09a | `video/M09a_033-034_10s.mp4` | `033–034` | `USABLE_CLEAN` | Dọn sạch bãi chấm điểm; người tuyết `170cm` đủ chi tiết, nơ Ruby đúng, `0` BGM. |
| VID-M09b | `video/M09b_035-036_10s.mp4` | `035–036` | `USABLE_CLEAN` | Emma tới cùng khay ca cao + người tuyết lớn/nhỏ; `1s` chuông chuyển cảnh khớp prompt, `0` BGM. |
| VID-M10a | `video/M10a_037-038_10s.mp4` | `037–038` | `USABLE_CLEAN` | Đính chính `qc_reports/auto_qc_49.md`: tiếng `"YAY!"` là tiếng reo đồng thanh cả nhà theo prompt (`0:03`), `5` người + chim cánh cụt sạch. |
| VID-M10b | `video/M10b_039-040_10s.mp4` | `039–040` | `USABLE_CLEAN` | Ben phủi tuyết & high-five cùng Alex; nơ Ruby đúng, `0` BGM. |
| VID-M11a | `video/M11a_041-042_10s.mp4` | `041–042` | `USABLE_CLEAN` | Sảnh sân băng `env_44` + ca cao ấm sạch số góc `1..9`, `0` BGM *(lưu ý nhẹ: lưỡi xẻng hậu cảnh đổi xanh->đỏ lúc `7.5–8.0s` khớp tiếp M12a).* |
| VID-M11b | `video/M11b_043-044_10s.mp4` | `043–044` | `USABLE_CLEAN` | Sân băng xanh nhạt sạch số `1..9`, chim cánh cụt trượt băng mượt, `0` BGM. |
| VID-M12a | `video/M12a_045-046_10s.mp4` | `045–046` | `USABLE_CLEAN` | Pan mượt cất xẻng & ngắm người tuyết `170cm`; zero teleport, `0` BGM. |
| VID-M12b | `video/M12b_047-048_10s.mp4` | `047–048` | `USABLE_CLEAN` | Emma chụp ảnh + Ben nhắc quy tắc đế lớn; đúng thoại, `0` BGM. |
| VID-M13a | `video/M13a_049-050_10s.mp4` | `049–050` | `PARTIAL_RESCUE` | **Ghost-spawn:** Ruby & Emma hiện hình mờ từ không khí lúc `3.0–3.5s` đụng đuôi câu `049`; nền thiếu miệng 5 chấm. Cắt **`3.6s–9.5s`** giữ `050` hoặc render lại `M13a`. |
| VID-M13b | `video/M13b_051-051_8s.mp4` | `051` | `USABLE_CLEAN` | `8s` sạch tại `env_44`, `0` số `1..9`, Alex vỗ vai Fin ấm áp, `0` BGM. |
| VID-M14a | `video/M14a_052-053_10s.mp4` | `052–053` | `USABLE_CLEAN` | Cổng `env_44` sạch số `1..9`, tạm biệt chim cánh cụt, người tuyết vững chãi, `0` BGM. |
| VID-M14b | `video/M14b_054-054_8s.mp4` | `054` | `USABLE_CLEAN` | `8s` sạch: Fin & Alex vui mừng bên người tuyết `170cm`, đúng thoại, `0` BGM. |
| VID-M15a | `video/M15a_055-056_10s.mp4` | `055–056` | `USABLE_CLEAN` | Gag bông tuyết rơi trúng đầu Ben (`1.5s`), đúng thoại & cười tự nhiên, `0` BGM. |
| VID-M15b | `video/M15b_057-058_10s.mp4` | `057–058` | `USABLE_CLEAN` | Ôm & cả nhà vẫy chào kết tập gọn sạch quanh người tuyết `170cm`, `0` BGM. |
