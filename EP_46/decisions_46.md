# Decisions EP_46
- 2026-12-25 (người dùng): Sản xuất toàn bộ ref Finn 46–50 hoàn toàn độc lập; không được dùng ảnh đã hoàn thành làm ref cho ảnh sau để tránh lỗi deform.
- 2026-12-25 (Muse, theo khuôn EP_41–EP_45): Concept "Fin and the Giant Jellyfish", 11 ref/tập (5 kế thừa EP_00 + 6 mới), env nối số, scale review-only, màu trung tính ~5500K.
- Checkpoint 1: chờ người dùng duyệt contact sheet trước khi khóa visual truth và sang Bước 3 (KB).

- 2026-12-25 (người dùng): Checkpoint 1: người dùng duyệt cả 5 tập EP_46–EP_50; làm tiếp KB EP_46.

- 2026-12-28 (người dùng + duyệt quy chuẩn series): Đại tu đồng bộ từ `kb_46.md` -> `continuity_ledger_46.md` -> `video_46.md` / `video_prompts_seedance_46.md` / `batches/muse2_*` (`v4.1 Cinema Pacing & Room-Presence Continuity`):
  1. Khóa trần cảnh cười ấm áp (`WARM_PAYOFF`) tối đa 4–8 lần/tập (mục tiêu 6 lần/tập), thay thế toàn bộ nhịp kết lặp bằng 8 kiểu chuyển nhịp điện ảnh (`SINGLE_CONTINUOUS_TAKE`, `CONSEQUENCE_INSERT`, `MOMENTUM_CONTINUATION`, `COMIC_FREEZE_OR_SLUMP`, `CRAFT_CLOSEUP`, `OVER_THE_SHOULDER_REVEAL`, `EYELINE_TRANSITION`, `WARM_PAYOFF`). Biên dịch luật trần `<= 8` và khóa ngậm miệng nhân vật hậu cảnh vào `audit_gate.py` + `fww_canon.json`.
  2. Chấm dứt lỗi nhân vật biến mất/xuất hiện đột ngột (`NO-TELEPORT`): giữ tối đa 1–2 nhân vật tiền cảnh (`readable_characters`) theo canon chống AI clone, nhưng theo dõi liên tục toàn bộ nhân vật cùng phòng trong `kb_46.md`, `continuity_ledger_46.md`, `video_46.md` (`background_only` / `offscreen_entities`), và `muse2_20_30s_clips/M01..M15.txt` (có hành động nền tự nhiên + giữ kín miệng khi không nói + có nhịp bước vào/bước ra rõ ràng khi chuyển phòng).
  3. Soi đối chiếu 290 ảnh đã render (`EP_46..50/image/*.jpg`) để liệt kê chính xác cảnh cần re-render bổ sung hậu cảnh (`NEEDS_RERENDER`) hoặc dùng nhịp bước vào (`ENTER_FROM_EDGE`) trước khi chạy pilot `EP_46 M01`.
