# EP_34 — Decisions log (source of truth #1)

Ghi mọi quyết định sáng tạo / kỹ thuật của người dùng. Khi tài liệu lệch nhau, sửa theo thứ tự ưu tiên trong
`project_lock.md` Mục 0 (quyết định ở đây → canon → registry + ref đã duyệt → idea → kb + ledger → edit_plan → prompt).

| Date | Decision | Scope (episode / series) | Affected files | Status |
| --- | --- | --- | --- | --- |
| 2026-12-08 | Nhập gói bàn giao đã kiểm SHA-256 từ `FWW-Proof-c27e74ad/input/FWW-EP32-35/EP34` (`Chiếc răng xanh của ếch`) và phân rã đầy đủ sang cấu trúc chuẩn `v7.8-FWW` tại `E:\Finn\EP_34\` giống `EP_26`–`EP_31`. | episode | `episode.json`, `BOARD.md`, `idea_34.md`, `kb_34.md`, `thoai_34.md`, `continuity_ledger_34.md`, `edit_plan.json`, `tag_registry_34.md`, `ref_prompts_34.md` | Approved |
| 2026-12-08 | Khóa quy tắc chạy Proof: CHỈ tạo 3 ảnh Proof (`K1 012 → K2 023 → K3 045`) bằng `Flow Tool OHYEA!` trong project riêng `FWW_EP34` (`Image · 16:9 · x1 · 0 credit`), dùng ref gốc `char_fin.png` & `char_emma.png`, không dùng Native Composer, không dùng ChatGPT tạo ảnh cảnh, không chạy batch 54 hay video trước khi Chủ dự án duyệt Proof. | episode | `proof_prompts_34.md`, `batches/flow_ohyea_proofs_34.txt`, `pipeline_state.json` | Locked |
| 2026-12-09 | Phiên Kiểm Duyệt Tổng nâng cấp hook mở đầu `001–003` (`001`: 45° High-Angle Tabletop Macro Two-Shot, `002`: Top-Down Overhead Macro, `003`: Dynamic Low Tabletop-Edge Angle), hoàn thiện `video_34.md` (`54` clips/`324s`), `video_prompts_seedance_34.md` (`54` prompts), `youtube_pack_34.md` (`HYBRID_54` + 18 slide giáo viên) và xuất đủ gói `EP_34/batches/` (`0 errors`). Kích hoạt `flow_authorized: true`, `native_composer_allowed: true`, `batch_54_allowed: true` cho pha Ảnh (`0 credit`); vẫn khóa `video_allowed: false`, `credits_authorized: false` chờ QC ảnh xong. | episode | `image_34.md`, `video_34.md`, `video_prompts_seedance_34.md`, `youtube_pack_34.md`, `batches/*`, `pipeline_state.json` | Approved |
