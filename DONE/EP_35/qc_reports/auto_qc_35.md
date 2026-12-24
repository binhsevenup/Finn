# Auto-QC EP_35

- Total: 90 · Verdicts: {'AUTO_PASS': 80, 'FLAGGED_WARN': 8, 'FLAGGED_ERROR': 2}
- Flag codes: {'AUDIO_TAIL_TIGHT': 8, 'TEXT_ON_SCREEN': 6, 'CLONE_COUNT': 2, 'GHOST_SMEAR': 2, 'EXTRA_PERSON': 1, 'VIGNETTE': 1, 'TAIL_ACTION': 1, 'AUDIO_EXTRA_SPEECH': 1}

Human review only the rows below (AUTO_PASS items are skipped).

| ID | Kind | Verdict | Flags |
| --- | --- | --- | --- |
| 020 | image | FLAGGED_WARN | `EXTRA_PERSON` 2 persons detected vs 1 planned characters |
| 020 | video | FLAGGED_ERROR | `CLONE_COUNT` 2 persons for 2 samples (planned <= 1) near t=0.3s |
| 021-022 | video | FLAGGED_ERROR | `CLONE_COUNT` 2 persons for 2 samples (planned <= 1) near t=2.7s |
| 045 | video | FLAGGED_WARN | `AUDIO_EXTRA_SPEECH` 4 unplanned words (model invented a line): 'Wait for it, wait for it, and off you go!' |
| 049-050 | video | FLAGGED_WARN | `TEXT_ON_SCREEN` OCR: ['CAPTAIN', 'FIN', 'CAPTAIN'] |
| 050 | image | FLAGGED_WARN | `TEXT_ON_SCREEN` OCR: ['FIN', 'CAPTAIN'] |
| 052 | image | FLAGGED_WARN | `TEXT_ON_SCREEN` OCR: ['CAPTAIN', 'FIN'] |
| 052-053 | video | FLAGGED_WARN | `TEXT_ON_SCREEN` OCR: ['FIN', 'CAPTAIN'] |
| 054 | image | FLAGGED_WARN | `TEXT_ON_SCREEN` OCR: ['CAPTAIN', 'FIN'] |
| 054 | video | FLAGGED_WARN | `TEXT_ON_SCREEN` OCR: ['CAPTAIN', 'FIN', 'CAPTAIN'] |
