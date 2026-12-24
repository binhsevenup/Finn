# Auto-QC EP_40

- Total: 16 · Verdicts: {'AUTO_PASS': 12, 'FLAGGED_WARN': 1, 'FLAGGED_ERROR': 3}
- Flag codes: {'AUDIO_TAIL_TIGHT': 4, 'AUDIO_EXTRA_SPEECH': 3, 'AUDIO_CUTOFF': 3, 'GHOST_SMEAR': 2, 'AUDIO_LINE_MISMATCH': 1, 'AUDIO_STUTTER': 1, 'AUDIO_REPEAT_PHRASE': 1}

Human review only the rows below (AUTO_PASS items are skipped).

| ID | Kind | Verdict | Flags |
| --- | --- | --- | --- |
| M01a | video | FLAGGED_WARN | `AUDIO_LINE_MISMATCH` only 67% of the planned words heard (missing ['one', 'quick', 'nap', 'whoa']) |
| M10 | video | FLAGGED_ERROR | `AUDIO_EXTRA_SPEECH` 9 unplanned words (model invented a line): 'ent likes to wiggle. all. Thanks for watching. I'll see you next time.'<br>`AUDIO_CUTOFF` invented speech still running at t=21.98s of 22.00s (word cut at the end) |
| M11 | video | FLAGGED_ERROR | `AUDIO_STUTTER` repeated word(s) ['ho', 'ho', 'ho', 'ho']<br>`AUDIO_REPEAT_PHRASE` phrase spoken twice: ['ho ho ho']<br>`AUDIO_EXTRA_SPEECH` 7 unplanned words (model invented a line): 'rise! Merry Christmas, everyone! I was awake. Here is Mom's real gift.' |
| M14b | video | FLAGGED_ERROR | `AUDIO_CUTOFF` speech runs to t=9.86s of 10.00s and the planned final word 'time' is missing<br>`AUDIO_EXTRA_SPEECH` 8 unplanned words (model invented a line): 'hehehehehehehehehehehehehehehehehehehehehehehehehehehehehehehehehehehe'<br>`AUDIO_CUTOFF` invented speech still running at t=9.86s of 10.00s (word cut at the end)<br>`GHOST_SMEAR` sharpness drop for 3.7s near t=4.3s |
