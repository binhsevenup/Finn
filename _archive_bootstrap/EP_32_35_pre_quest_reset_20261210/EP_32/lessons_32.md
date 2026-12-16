# EP_32 — Lessons log

| Date | Problem (where) | Root cause | Fix (source files) | Rule / detection added | Scope |
| --- | --- | --- | --- | --- | --- |
| 2026-12-09 | `EP_32` opening scenes `001–003` duplicated Wide Eye-Level framing (`cell 1`) across all 3 beats. | Initial prompt mapping reused `cell 1` for consecutive Act I setup beats. | Upgraded `001–003` across `kb_32.md`, `image_32.md`, `video_32.md`, `video_prompts_seedance_32.md`, and `batches/*` to `cell 4` (55 cm Low-Angle OTS), `cell 7` (45° High-Angle Tabletop), `cell 3` (65 cm Reverse Close-Up); archived old `001.jpg`/`003.jpg`. | Vary hook angles across consecutive opening scenes rather than repeating master wide `cell 1` 3x. | episode |
