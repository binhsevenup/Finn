# Auto-QC EP_39

- Total: 16 · Verdicts: {'FLAGGED_ERROR': 4, 'AUTO_PASS': 9, 'FLAGGED_WARN': 3}
- Flag codes: {'GHOST_SMEAR': 12, 'AUDIO_TAIL_TIGHT': 5, 'AUDIO_LINE_MISMATCH': 4, 'AUDIO_EXTRA_SPEECH': 4, 'AUDIO_CUTOFF': 4, 'AUDIO_STUTTER': 2, 'TEXT_ON_SCREEN': 2, 'TAIL_ACTION': 1}

Human review only the rows below (AUTO_PASS items are skipped).

| ID | Kind | Verdict | Flags |
| --- | --- | --- | --- |
| 001 | video | FLAGGED_ERROR | `AUDIO_STUTTER` repeated word(s) ['hee', 'hee']<br>`AUDIO_LINE_MISMATCH` only 25% of the planned words heard (missing ['a', 'a', 'a'])<br>`AUDIO_EXTRA_SPEECH` 18 unplanned words (model invented a line): ' Wait! Stop rolling downhill! Whoa! It is getting bigger! Hee hee hee!'<br>`GHOST_SMEAR` sharpness drop for 3.0s near t=17.7s |
| 002 | video | FLAGGED_ERROR | `AUDIO_CUTOFF` speech runs to t=21.98s of 22.04s and the planned final word 'it' is missing<br>`AUDIO_EXTRA_SPEECH` 19 unplanned words (model invented a line): 'n! It is getting bigger and heavier! Uh oh! Straight toward our house!'<br>`AUDIO_CUTOFF` invented speech still running at t=21.98s of 22.04s (word cut at the end)<br>`GHOST_SMEAR` sharpness drop for 2.3s near t=5.7s<br>`TEXT_ON_SCREEN` OCR: ['Toy Shop', 'Bakery _', 'Bakery'] |
| M02 | video | FLAGGED_WARN | `AUDIO_TAIL_TIGHT` last word ends 0.22s before clip end<br>`GHOST_SMEAR` sharpness drop for 1.7s near t=5.0s<br>`TEXT_ON_SCREEN` OCR: ['Toy', 'Bakery', "'Shop"]<br>`TAIL_ACTION` motion after t=21.04s is 3.37x the body (likely invented tail action) |
| M08 | video | FLAGGED_ERROR | `AUDIO_CUTOFF` speech runs to t=25.98s of 26.04s and the planned final word 'together' is missing<br>`AUDIO_TAIL_TIGHT` last word ends 0.06s before clip end<br>`GHOST_SMEAR` sharpness drop for 3.0s near t=12.7s |
| M09 | video | FLAGGED_WARN | `AUDIO_LINE_MISMATCH` only 31% of the planned words heard (missing ['surprise', 'porch', 'taste', 'test', 'first'])<br>`AUDIO_EXTRA_SPEECH` 13 unplanned words (model invented a line): 'ittens? Carrot nose goes right here. Pine arms and striped scarf next.' |
| M10 | video | FLAGGED_ERROR | `AUDIO_STUTTER` repeated word(s) ['ha']<br>`AUDIO_LINE_MISMATCH` only 20% of the planned words heard (missing ["let's", 'decorate', 'fast', 'red', 'blue'])<br>`AUDIO_EXTRA_SPEECH` 24 unplanned words (model invented a line): 'n! The golden star! more. Thanks for watching. I'll see you next time.'<br>`AUDIO_CUTOFF` invented speech still running at t=21.98s of 22.00s (word cut at the end)<br>`GHOST_SMEAR` sharpness drop for 3.3s near t=12.3s |
| M14 | video | FLAGGED_WARN | `AUDIO_LINE_MISMATCH` only 73% of the planned words heard (missing ['hee', 'hee', 'uh', 'oh', 'a'])<br>`AUDIO_TAIL_TIGHT` last word ends 0.07s before clip end<br>`GHOST_SMEAR` sharpness drop for 1.7s near t=19.0s |
