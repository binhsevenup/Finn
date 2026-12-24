# EP_39 — BÁO CÁO AUTO-QC & CHUỖI BẰNG CHỨNG (`2026-12-23` · CHỜ NGƯỜI DÙNG DUYỆT)

> **Chuỗi bằng chứng đã kiểm chứng trên đĩa (khớp `sha256` 100%):**
> - Manifest + SHA-256: `render_manifest.json`
> - Auto-QC JSON: `qc_reports/auto_qc_39.json`
> - Auto-QC Markdown: `qc_reports/auto_qc_39.md`
> - Contact Sheet ca FLAGGED: `qc_reports/auto_qc_flagged_39.jpg`
> - **Tóm tắt Auto-QC (chỉ tính clip chính trong manifest):** `9/14 AUTO_PASS`, `5/14 FLAGGED` (`0` lỗi giả `AUDIO_UNPLANNED_SPEECH`).
> - **Duyệt người dùng (`human_checkpoints.qc_approved`):** `PENDING` — chưa gắn `APPROVED` cho tới khi người dùng duyệt các ca `FLAGGED` + mẫu `AUTO_PASS` và ghi `reviewed_ids`, `qc_approved_by`, `qc_approved_at`.

| STT | Clip ID | File Video (`video/`) | Cảnh | Thời lượng | WER | SHA-256 (16) | Auto-QC Verdict | Flags | Duyệt người dùng |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| 1 | `M01` | `M01_001-004_24s.mp4` | `001-004` | `24.00s` | `0.211` | `101901cee17010b5` | `AUTO_PASS` | GHOST_SMEAR | `PENDING` |
| 2 | `M02` | `M02_005-008_22s.mp4` | `005-008` | `22.04s` | `0.000` | `557075b4a1608a89` | `FLAGGED_WARN` | AUDIO_TAIL_TIGHT, GHOST_SMEAR, TEXT_ON_SCREEN, TAIL_ACTION | `PENDING` |
| 3 | `M03` | `M03_009-012_22s.mp4` | `009-012` | `22.00s` | `0.000` | `035d3a5dba1db920` | `AUTO_PASS` | AUDIO_TAIL_TIGHT, GHOST_SMEAR | `PENDING` |
| 4 | `M04` | `M04_013-016_24s.mp4` | `013-016` | `24.04s` | `0.000` | `870c47a0ca8ed34b` | `AUTO_PASS` | - | `PENDING` |
| 5 | `M05` | `M05_017-020_22s.mp4` | `017-020` | `22.00s` | `0.115` | `04c4ca8a55eb9671` | `AUTO_PASS` | - | `PENDING` |
| 6 | `M06` | `M06_021-025_26s.mp4` | `021-025` | `26.00s` | `0.032` | `461940e83a35d429` | `AUTO_PASS` | GHOST_SMEAR | `PENDING` |
| 7 | `M07` | `M07_026-030_24s.mp4` | `026-030` | `24.00s` | `0.206` | `d7d80c2a26dc9b69` | `AUTO_PASS` | GHOST_SMEAR | `PENDING` |
| 8 | `M08` | `M08_031-034_26s.mp4` | `031-034` | `26.04s` | `0.800` | `c0fe449adab9f206` | `FLAGGED_ERROR` | AUDIO_CUTOFF, AUDIO_TAIL_TIGHT, GHOST_SMEAR | `PENDING` |
| 9 | `M09` | `M09_035-038_22s.mp4` | `035-038` | `22.04s` | `0.808` | `f34bc2c86ce1d063` | `FLAGGED_WARN` | AUDIO_LINE_MISMATCH, AUDIO_EXTRA_SPEECH | `PENDING` |
| 10 | `M10` | `M10_039-042_22s.mp4` | `039-042` | `22.00s` | `1.160` | `90e47368bfb9509d` | `FLAGGED_ERROR` | AUDIO_STUTTER, AUDIO_LINE_MISMATCH, AUDIO_EXTRA_SPEECH, AUDIO_CUTOFF, GHOST_SMEAR | `PENDING` |
| 11 | `M11` | `M11_043-045_20s.mp4` | `043-045` | `20.08s` | `0.100` | `a93a2f089b8e5443` | `AUTO_PASS` | GHOST_SMEAR | `PENDING` |
| 12 | `M12` | `M12_046-048_20s.mp4` | `046-048` | `20.00s` | `0.105` | `a347c4d85062b74f` | `AUTO_PASS` | GHOST_SMEAR | `PENDING` |
| 13 | `M13` | `M13_049-053_26s.mp4` | `049-053` | `22.96s` | `0.062` | `47d29a0ead5dc9b4` | `AUTO_PASS` | AUDIO_TAIL_TIGHT | `PENDING` |
| 14 | `M14` | `M14_054-058_26s.mp4` | `054-058` | `22.89s` | `0.267` | `65a3c0856ac31f41` | `FLAGGED_WARN` | AUDIO_LINE_MISMATCH, AUDIO_TAIL_TIGHT, GHOST_SMEAR | `PENDING` |
