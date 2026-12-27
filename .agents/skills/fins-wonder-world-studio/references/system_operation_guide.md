# HƯỚNG DẪN VẬN HÀNH HỆ THỐNG `FIN'S WONDER WORLD STUDIO` (`v7.9-FWW`)

## 1. Sơ Đồ Thư Mục Toàn Dự Án (`E:\Finn`)
- `AGENTS.md` — Quy tắc tự động kích hoạt cho mọi phiên làm việc.
- `.agents/skills/fins-wonder-world-studio/` — Bộ máy sản xuất chính thức (`SKILL.md`, `fww_canon.json`, `references/`, `scripts/`).
- `STUDIO_STATUS.md` & `studio_status.json` — Bảng trạng thái toàn studio sinh tự động bởi `fww_autopilot.py status-all` (**KHÔNG sửa tay**).
- `studio_queue.json` — Hàng đợi sản xuất do người dùng chỉnh sửa (`EP_41` `active_next`, `EP_42–EP_45` `queued`) + giới hạn WIP (`max 1` KB/prompt, `max 1` render).
- `CHECKPOINT1_REVIEW_41_45.md` — Gói duyệt Checkpoint 1 một lần cho `EP_41–EP_45`.
- `LESSONS_LEGACY_DIGEST.md` — Tóm tắt bài học & bảng ánh xạ cổng kiểm soát rút từ `DONE/EP_26..EP_40`.
- `EP_00_MASTER_REFS/` — Kho Ref gốc chuẩn hóa của đại gia đình Fin.
- `DONE/EP_26..EP_40/` — Các tập **Closed Legacy** (`fww_canon.json → closed_legacy_episodes`, xác nhận 2026-12-23): chỉ đọc để rút bài học, không đưa vào hàng đợi mở hay đề xuất Auto-QC/master/publish.
- `EP_41/` .. `EP_45/` — Các tập đang hoạt động (`delivery_mode: muse2_macro`, `58` cảnh `100% [REAL]`).

## 2. Lệnh CLI Thường Dùng

```powershell
# Khởi tạo tập mới (tự nhận delivery_mode từ decisions_XX.md hoặc truyền --delivery-mode)
python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py init --ep-dir EP_46 --ep-id 46 --scenes 58 --delivery-mode muse2_macro --concept "..."

# Đồng bộ trạng thái đĩa & đo Phase 1 readiness (dry-run; thêm --apply để ghi; tự sao lưu state cũ vào archive/)
# Lưu ý: từ chối chạy trên closed legacy EP_26..EP_40 trừ khi truyền --allow-legacy
python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py sync-state --ep-dir EP_41
python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py sync-state --ep-dir EP_41 --apply

# Xuất bảng trạng thái toàn studio (mặc định chỉ liệt kê tập đang mở; thêm --include-legacy để xem bảng legacy chỉ đọc)
python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py status-all --root .
python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py status-all --root . --include-legacy

# Tạo 00_visual_truth_XX.md (chặn cứng bản chính thức khi Checkpoint 1 chưa duyệt; --draft tạo bản nháp bị gate Phase 2 chặn)
python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py init-visual-truth --ep-dir EP_41
python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py init-visual-truth --ep-dir EP_41 --draft

# Kiểm định toàn bộ hồ sơ của tập (Phase 1, 2, 3, qc hoặc all)
python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py gate-check --ep-dir EP_41 --phase 1 --no-state-write

# Studio QA 4 Tầng & 3 Hook Tự Động (học từ E:\motion\studio-core)
python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py verify-lock
python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py ledger-stats
python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py premortem --ep-dir EP_41
python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py harvest-defect --json '{"episode":"EP_41","clip_or_scene":"M01","category":"...","severity":"P0","description":"...","should_catch_layer":"T2_AUTO_QC","miss_reason":"no_test","fix":"..."}'
python .agents/skills/fins-wonder-world-studio/scripts/calibrate_critic.py check-verdict --report EP_41/qc_reports/blind_critic_41.json
```

## 3. Quy Tắc Phase 1 Readiness, Hàng Đợi WIP, Visual Truth & 3 Hook Kiểm Duyệt
- **Phase 1 Readiness (`disk_facts.phase1_readiness`):** Đối chiếu `tag_registry_XX.md` với `refs/` (không sử dụng `refs_single/`), contact sheet (cảnh báo `contact_sheet_stale` nếu cũ hơn ref mới nhất) và `00_visual_truth_XX.md`.
- **Chủ sở hữu (`owner`):** Thiếu asset Phase 1 → `agent`; đủ asset và chưa duyệt Checkpoint 1 → `user` (`Awaiting Checkpoint 1 approval`); script không bao giờ tự bật bất kỳ `human_checkpoints.*_approved` nào.
- **Cổng Visual Truth:** Không tạo `00_visual_truth_XX.md` chính thức trước khi `human_checkpoints.idea_and_refs_approved = true`. Bản `DRAFT — NOT APPROVED` hoặc file chưa có duyệt Checkpoint 1 sẽ bị `audit_gate.py` chặn ở Phase 2 (`kb_XX.md`).
- **3 Hook Kiểm Duyệt Tự Động (`qa/DEFECT_LEDGER.json`, `qa/BLIND_CRITIC_RUBRIC_FWW.md`, `qa/qa_manifest.json`):**
  1. **Pre-Flight:** Chạy `verify-lock` (chặn sửa lén QA) + `premortem --ep-dir EP_XX` (Top-5 rủi ro lặp từ sổ lỗi) trước Bước 3/4.
  2. **Auto-Audit:** Chạy `audit_gate.py` / `Auto-QC` (Tầng 1–2) → subagent **Blind Critic** chỉ đọc (mặc định `FAIL`, cấm điểm 1–10, bắt buộc `>= 3` điểm yếu nhất, so cặp `qa/anchors/PASS` & `FAIL`, kiểm qua `calibrate_critic.py`) → tự sửa tối đa 2 vòng; nếu còn `P0` báo trung thực toàn bộ lỗi, cấm giả xanh.
  3. **Harvest:** Mọi lỗi mới ghi ngay vào `DEFECT_LEDGER.json` qua `harvest-defect`; mọi sửa đổi file QA bắt buộc hiệu chuẩn `false_pass_rate == 0%` và khóa lại bằng `lock-qa --approved-by-user "..."`.
