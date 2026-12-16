# EP_32 — QC notes (human & Showrunner-v2 review)

| QC # | Clip / Proof ID | Time | Frame file | Area | Problem | Expected result | Root cause | Fixed in | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| QC-01 | `001` & `003` (Pre-Hook) | 2026-12-09 | `archive/001_pre_hook_upgrade.jpg`, `archive/003_pre_hook_upgrade.jpg` | Camera / Hook | Old `001` & `003` shared identical Eye-Level Wide framing (and `001` showed whole whale shadow instead of nose tip). | Dynamic Low-Angle OTS (`cell 4`), High-Angle 45° Tabletop (`cell 7`), Low-Angle Reverse (`cell 3`). | Pre-upgrade `image_32.md` hook prompts. | `kb_32.md`, `image_32.md`, `video_32.md`, `video_prompts_seedance_32.md`, `batches/*` | Archived; queued for re-render (`001–003`) |
| QC-02 | `004–011`, `016–018` | 2026-12-09 | `EP_32/image/004.jpg..011.jpg`, `016.jpg..018.jpg` (`1376x768`) | Character, Props & Shadow Physics | Audited via `archive/rendered_001_018_contact.jpg`: clean Fin/Emma identity, lamp-cutout-shadow order (`009`), and continuous 90° corner spanning shadow (`017`). | Consistent `85 cm / 167 cm` scale, single dark shadow, clear stick handle. | — | — | `USABLE_CLEAN` (`11/54` locked on disk) |


## Opening Hook Camera Upgrade (2026-12-09)
- Upgraded scenes `001`, `002`, `003` in `kb_32.md`, `image_32.md`, `video_32.md`, and `video_prompts_seedance_32.md` from 3 identical Eye-Level Wide shots to dynamic hook angles (Dramatic Low-Angle OTS Beam Shot `cell 4`, Dynamic High-Angle 45-Degree Tabletop Shot `cell 7`, Dramatic Low-Angle Reverse Close-Up `cell 3`).
- Archived prior `001.jpg` and `003.jpg` into `EP_32/archive/`.
- **Action needed:** Re-render `EP_32/image/001.jpg`, `002.jpg`, `003.jpg` on Google Flow (`0 credits`) along with remaining missing scenes `012–015` and `019–054` (`43` frames total remaining).
