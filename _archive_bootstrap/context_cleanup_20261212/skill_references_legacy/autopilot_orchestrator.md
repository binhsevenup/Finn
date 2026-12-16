---
name: fww-autopilot-orchestrator
description: Human-in-the-Loop Multi-Episode Autopilot Orchestrator for FIN'S WONDER WORLD (v7.8-FWW). Drives init, inherit-refs, slice-kb, heal, and gate-check across Phase 1 (Idea/Refs), Phase 2 (KB/Ledger/EditPlan), and Phase 3 (Default Production Images + Videos).
---
# AUTOPILOT ORCHESTRATOR (`FIN'S WONDER WORLD v7.8-FWW`)

Vận hành tự động theo máy trạng thái `EP_XX/pipeline_state.json` qua `scripts/fww_autopilot.py` với 3 Trạm Dừng Duyệt của người dùng:

1. **Phase 1 (`Idea + [NEW] Ref Prompts + inherit-refs`):**
   - Chạy `fww_autopilot.py init --ep-dir EP_XX --ep-id XX --scenes 54 --cast-mode FIN_RUBY --concept "..."`
   - Viết `idea_XX.md` + `ref_prompts_XX.md` (chỉ `[NEW]`), kế thừa Ref gia đình từ `EP_00_MASTER_REFS` bằng `inherit-refs --prune-unused`, chạy `gate-check --phase 1`.
   - **Trạm Dừng 1:** Duyệt ý tưởng, tạo ảnh Ref `[NEW]` vào `EP_XX/refs/`, xuất `refs_contact_sheet`, thực hiện **Reverse Visual Truth Sync**, cắt `refs_single/` và khóa `00_visual_truth_XX.md`.
2. **Phase 2 (`KB + Thoai + Continuity Ledger + Edit Plan`):**
   - Viết `kb_XX.md`, `thoai_XX.md`, `continuity_ledger_XX.md`, `edit_plan.json` qua **Pre-Prompt Continuity & Bridge Gate**.
   - Chạy `gate-check --phase 2` đạt `0 errors` → **Trạm Dừng 2**.
3. **Phase 3 (`Default Production Image Prompts + Production Video Prompts + YouTube Pack`):**
   - Cắt lát `slice-kb`, xuất `image_XX.md` (`001 |` .. `NNN |` đơn khung `16:9`), `video_XX.md` (`001 |` / `002-003 |` JSON khớp `edit_plan.json`), `video_prompts_seedance_XX.md` (7 khối) và `youtube_pack_XX.md`.
   - Chạy `gate-check --phase 3` và `--mode non_storyboard` đạt `0 errors` → **Trạm Dừng 3 (Render & Hậu Kiểm 4 Tầng)**.
