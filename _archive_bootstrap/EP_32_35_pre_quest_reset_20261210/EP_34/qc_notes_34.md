# EP_34 — QC notes (human & Showrunner-v2 review)

| QC # | Clip / Proof ID | Time | Frame file | Area | Problem | Expected result | Root cause | Fixed in | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| QC-01 | `002`, `007–015`, `019–027`, `031–033`, `037`, `039–045`, `049–051` | Pre-4B | `video_34.md` & `flow_studio_director_videos_34.json` | Off-screen VO & `SCEN_A` Refs/Lip-Sync | Clips with off-screen/hands-only stills (`002`, `045`, etc.) or `SCEN_A` (`031–033`) still include `@char_fin`/`@char_emma` refs or visible `lip_sync` notes, and `031–033` say `No spoken dialogue` instead of VO lines from `thoai_34.md`. | Keep `031–033` strictly paper-cut only with VO audio (`Emma VO` / `Fin VO`, zero characters) and mark off-screen/hands-only clips as VO (`zero visible faces`) before spending video credits. | Auto-generated video JSON inherited cast tags uniformly per clip. | Pre-4B Review | Open (Check before Video Run) |
