# Decisions EP_47
- 2026-12-25 (người dùng): Sản xuất toàn bộ ref Finn 46–50 hoàn toàn độc lập; không được dùng ảnh đã hoàn thành làm ref cho ảnh sau để tránh lỗi deform.
- 2026-12-25 (Muse, theo khuôn EP_41–EP_45): Concept "Fin and the Runaway Toy Train", 11 ref/tập (5 kế thừa EP_00 + 6 mới), env nối số, scale review-only, màu trung tính ~5500K.
- Checkpoint 1: chờ người dùng duyệt contact sheet trước khi khóa visual truth và sang Bước 3 (KB).

- 2026-12-25 (người dùng): Checkpoint 1: người dùng duyệt cả 5 tập EP_46–EP_50; làm tiếp KB EP_46.

- 2026-12-28 (người dùng + duyệt quy chuẩn series): Đại tu đồng bộ từ `kb_47.md` -> `continuity_ledger_47.md` -> `video_47.md` / `video_prompts_seedance_47.md` / `batches/muse2_*` (`v4.1 Cinema Pacing & Room-Presence Continuity`):
  1. Khóa trần cảnh cười ấm áp (`WARM_PAYOFF`) tối đa 4–8 lần/tập (mục tiêu 6 lần/tập), thay thế toàn bộ nhịp kết lặp bằng 8 kiểu chuyển nhịp điện ảnh (`SINGLE_CONTINUOUS_TAKE`, `CONSEQUENCE_INSERT`, `MOMENTUM_CONTINUATION`, `COMIC_FREEZE_OR_SLUMP`, `CRAFT_CLOSEUP`, `OVER_THE_SHOULDER_REVEAL`, `EYELINE_TRANSITION`, `WARM_PAYOFF`). Biên dịch luật trần `<= 8` và khóa ngậm miệng nhân vật hậu cảnh vào `audit_gate.py` + `fww_canon.json`.
  2. Chấm dứt lỗi nhân vật biến mất/xuất hiện đột ngột (`NO-TELEPORT`): giữ tối đa 1–2 nhân vật tiền cảnh (`readable_characters`) theo canon chống AI clone, theo dõi liên tục toàn bộ nhân vật cùng khu vực ray/ga tàu (`background_only` / `offscreen_entities`), và đồng bộ ngược màu hero từ `00_visual_truth_47.md` (ống khói `teal`, bánh xe `teal` tâm kem).
  3. Soi đối chiếu ảnh đã render (`EP_47/image/*.jpg`) liệt kê chính xác cảnh `NEEDS_RERENDER` vs `ENTER_FROM_EDGE` trước khi render video.
