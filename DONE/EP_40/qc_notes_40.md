# EP_40 — BÁO CÁO AUTO-QC & CHUỖI BẰNG CHỨNG (`2026-12-23` · CHỜ NGƯỜI DÙNG DUYỆT)

> **Chuỗi bằng chứng đã kiểm chứng trên đĩa (khớp `sha256` 100%):**
> - Manifest + SHA-256: `render_manifest.json`
> - Auto-QC JSON: `qc_reports/auto_qc_40.json`
> - Auto-QC Markdown: `qc_reports/auto_qc_40.md`
> - Contact Sheet ca FLAGGED: `qc_reports/auto_qc_flagged_40.jpg`
> - **Tóm tắt Auto-QC (chỉ tính clip chính trong manifest):** `12/16 AUTO_PASS`, `4/16 FLAGGED` (`0` lỗi giả `AUDIO_UNPLANNED_SPEECH`).
> - **Duyệt người dùng (`human_checkpoints.qc_approved`):** `PENDING` — chưa gắn `APPROVED` cho tới khi người dùng duyệt các ca `FLAGGED` + mẫu `AUTO_PASS` và ghi `reviewed_ids`, `qc_approved_by`, `qc_approved_at`.

| STT | Clip ID | File Video (`video/`) | Cảnh | Thời lượng | WER | SHA-256 (16) | Auto-QC Verdict | Flags | Duyệt người dùng |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| 1 | `M01a` | `M01a_001-002_12s.mp4` | `001-002` | `12.00s` | `0.417` | `a2c245dd49b34abb` | `FLAGGED_WARN` | AUDIO_LINE_MISMATCH | `PENDING` |
| 2 | `M01b` | `M01b_003-004_12s.mp4` | `003-004` | `12.02s` | `0.077` | `3edda714471b9396` | `AUTO_PASS` | - | `PENDING` |
| 3 | `M02` | `M02_005-008_22s.mp4` | `005-008` | `22.00s` | `0.103` | `de6192547a874909` | `AUTO_PASS` | AUDIO_TAIL_TIGHT | `PENDING` |
| 4 | `M03` | `M03_009-013_26s.mp4` | `009-013` | `26.00s` | `0.033` | `40733082fcee133c` | `AUTO_PASS` | AUDIO_TAIL_TIGHT, GHOST_SMEAR | `PENDING` |
| 5 | `M04` | `M04_014-018_24s.mp4` | `014-018` | `24.00s` | `0.133` | `020f4b540ad731fc` | `AUTO_PASS` | AUDIO_TAIL_TIGHT | `PENDING` |
| 6 | `M05` | `M05_019-022_22s.mp4` | `019-022` | `22.00s` | `0.036` | `7301f6948a6707c6` | `AUTO_PASS` | - | `PENDING` |
| 7 | `M06` | `EP40_023-026_wrapped_dad_present.mp4` | `023-026` | `24.00s` | `0.033` | `e19ac2de410c847a` | `AUTO_PASS` | - | `PENDING` |
| 8 | `M07` | `M07_027-030_22s (2).mp4` | `027-030` | `22.00s` | `0.138` | `e463634cb88d7ba1` | `AUTO_PASS` | - | `PENDING` |
| 9 | `M08` | `M08_031-034_26s_phuong_an_sai.mp4` | `031-034` | `26.00s` | `0.030` | `a34e0c51a2506ae4` | `AUTO_PASS` | - | `PENDING` |
| 10 | `M09` | `M09_035-039_24s.mp4` | `035-039` | `24.00s` | `0.030` | `189124aefc73077d` | `AUTO_PASS` | AUDIO_TAIL_TIGHT | `PENDING` |
| 11 | `M10` | `M10_040-043_22s.mp4` | `040-043` | `22.00s` | `0.310` | `3853eb40f8586121` | `FLAGGED_ERROR` | AUDIO_EXTRA_SPEECH, AUDIO_CUTOFF | `PENDING` |
| 12 | `M11` | `M11_044-047_24s.mp4` | `044-047` | `24.04s` | `0.304` | `945d411012b294b5` | `FLAGGED_ERROR` | AUDIO_STUTTER, AUDIO_REPEAT_PHRASE, AUDIO_EXTRA_SPEECH | `PENDING` |
| 13 | `M12` | `M12_048-050_20s.mp4` | `048-050` | `20.04s` | `0.150` | `8588baaa32555a80` | `AUTO_PASS` | - | `PENDING` |
| 14 | `M13` | `M13_051-054_24s.mp4` | `051-054` | `24.00s` | `0.120` | `3d6a467be0848aec` | `AUTO_PASS` | - | `PENDING` |
| 15 | `M14a` | `M14a_055-056_11s.mp4` | `055-056` | `11.00s` | `0.000` | `35e39fef8ee0d40e` | `AUTO_PASS` | - | `PENDING` |
| 16 | `M14b` | `M14b_057-058_10s.mp4` | `057-058` | `10.00s` | `1.000` | `b448e9767acf3637` | `FLAGGED_ERROR` | AUDIO_CUTOFF, AUDIO_EXTRA_SPEECH, AUDIO_CUTOFF, GHOST_SMEAR | `PENDING` |
