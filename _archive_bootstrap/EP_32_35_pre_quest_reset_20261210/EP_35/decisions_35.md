# EP_35 — Decisions log (source of truth #1)

Ghi mọi quyết định sáng tạo / kỹ thuật của người dùng. Khi tài liệu lệch nhau, sửa theo thứ tự ưu tiên trong
`project_lock.md` Mục 0 (quyết định ở đây → canon → registry + ref đã duyệt → idea → kb + ledger → edit_plan → prompt).

| Date | Decision | Scope (episode / series) | Affected files | Status |
| --- | --- | --- | --- | --- |
| 2026-12-08 | Nhập gói bàn giao đã kiểm SHA-256 từ `FWW-Proof-c27e74ad/input/FWW-EP32-35/EP35` (`Điệu nhảy không người dẫn`) và phân rã đầy đủ sang cấu trúc chuẩn `v7.8-FWW` tại `E:\Finn\EP_35\` giống `EP_26`–`EP_31`. | episode | `episode.json`, `BOARD.md`, `idea_35.md`, `kb_35.md`, `thoai_35.md`, `continuity_ledger_35.md`, `edit_plan.json`, `tag_registry_35.md`, `ref_prompts_35.md` | Approved |
| 2026-12-08 | Khóa quy tắc chạy Proof: CHỈ tạo 3 ảnh Proof (`K1 006 → K2 015 → K3 048`) bằng `Flow Tool OHYEA!` trong project riêng `FWW_EP35` (`Image · 16:9 · x1 · 0 credit`), dùng ref gốc `char_fin.png` & `char_emma.png`, không dùng Native Composer, không dùng ChatGPT tạo ảnh cảnh, không chạy batch 54 hay video trước khi Chủ dự án duyệt Proof. | episode | `proof_prompts_35.md`, `batches/flow_ohyea_proofs_35.txt`, `pipeline_state.json` | Locked |
