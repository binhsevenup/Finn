---
name: fins-wonder-world-studio
description: End-to-end multi-episode AI animation production pipeline skill (v7.8-FWW) for FIN'S WONDER WORLD (@FinsWonderWorld8888), a 3D Stylized Family Physical Comedy + Beginner Slow English (A1–A2) YouTube series starring toddler Fin (@char_fin, 85 cm) and his family (@char_ben 180 cm, @char_emma 167 cm, @char_ruby 115 cm, @char_alex 130 cm). Combines 100% v7.8 studio governance (fww_canon.json + project_lock.md + deterministic audit_gate.py + fww_autopilot.py, 1:1 @code_name lock, inherit-refs, 3x3 TRUE RECIPROCAL rooms + Reverse Visual Truth Sync, Pre-Prompt Continuity & Bridge Gate, continuity_ledger_XX.md, edit_plan.json, 4-tier Audio+Visual QC via verify-render & make_review_sheet.py) with Default Step 4 Single-Frame 16:9 Production Images (image_XX.md -> EP_XX/image/001.jpg..NNN.jpg, <2400 chars, anti-daisy-chain depth <=2) + Synchronized 1080p Production Videos (video_XX.md + video_prompts_seedance_XX.md -> EP_XX/video/001.mp4..NNN.mp4 or merged 002-003.mp4) + YouTube & Live-Teacher Slide Packaging (youtube_pack_XX.md).
---
# Fin's Wonder World Studio (`v7.8-FWW`)

> **MANDATORY SESSION BOOTSTRAP (`ZERO-IMPROVISATION PROTOCOL`, `E:\Finn\AGENTS.md` §0):** Classify the task first (A = Q&A/utility, B = create/edit production files, C = render QC). For B/C, BEFORE writing any deliverable: load Tier 1 (`SKILL.md` + `project_lock.md` in full; only the relevant parts of `fww_canon.json` / `output_formats.md`), the Tier 2 docs for the current step only, and the Tier 3 `EP_XX` state files; run `fww_autopilot.py status` + `gate-check`; state 3–7 concrete constraints with source citations. Precedence: Episode (`decisions_XX.md` > Series Canon > approved `refs/` + `00_visual_truth_XX.md` + `tag_registry_XX.md` > `idea` > `kb`+`ledger` > `edit_plan` > prompts); Governance (`audit_gate.py`/`fww_canon.json` > `project_lock.md` > `AGENTS.md` > `SKILL.md` > step agents). Never hand off without `0 errors`.

## Summary

This skill orchestrates the complete **multi-episode** production pipeline for **`FIN'S WONDER WORLD` (`FWW`)**, modeled on and upgrading the commercial channel **`https://www.youtube.com/@FinsWonderWorld8888`**:
- **Genre & Pedagogy:** Bright ~5500K **3D Stylized Family Physical Comedy Animation** + **Beginner Slow English (A1–A2)** storytelling, governed by `cinema-critic-studio/05_short_and_animation_branch.md` (static lovable archetypes, causal cartoon-physics escalation, kid-safe household props, warm teamwork resolution).
- **Official Episode Scopes (`fww_canon.json → series_structure.delivery_profiles`):**
  1. **`HYBRID_54` / `REAL_CONTINUOUS_54` (Default — matches `@FinsWonderWorld8888`):** `50–56` AI scenes (`001..054`, ~5.2–5.8 min of 3D animation — either with 2 Inline `[TEACH]` + `[QUIZ_BOARD]` + `[SCEN_A]` breaks, or 100% `[REAL]` continuous narrative per `EP_32–40` decisions), paired with `youtube_pack_XX.md` containing the **Live Human ESL Teacher Slide Script** for a ~7:15–8:00 final video.
  2. **`FULL_AI_60`:** `58–65` AI scenes (`001..060`), adding 5 AI `[VOCAB_CARD]` 10s flashcards (`055..059`) + `[CTA]` family wave outro (`060`).
- **Default Step 4 Production Deliverables (Upgrading Handover `Tập 22–25` on 100% `v7.8` File Architecture):**
  1. **`EP_XX/image_XX.md` → `EP_XX/image/001.jpg`..`NNN.jpg` (or `.png`):** One uninterrupted **16:9 full-screen 3D production image** per scene (`001 |` .. `NNN |`, single-line `< 2,400` chars, inline `KB re-read` trace, re-anchored directly on root `@char_`/`@env_`/`@veh_`/`@props_epXX_grid` tags with `max_chain_depth <= 2` — **eliminating the legacy 54-step `@using_` daisy chain**).
  2. **`EP_XX/video_XX.md` (+ `EP_XX/video_prompts_seedance_XX.md`) → `EP_XX/video/001.mp4`..`NNN.mp4` (and `002-003.mp4` mapped 1:1 in `edit_plan.json`):** 1080p 16:9 animated clips (`8s` single-shot preferred matching Omni Flash 1.2 ~`8.04s` 720p output, or `6s/10s/12s/15s`), `<= 7` total refs in `video_XX.md` (`<= 6` root refs in `non_storyboard`), complete uncut JSON/prose (**hard-blocking truncated strings**), `<= 2.5 words/s` A1–A2 dialogue, `3-Force Voice Trigger`, and `lip_sync` (`t=X.Xs` + `>= 1.2s` min / `1.5s` recommended tail margin).

---

## Core Cast & Height Ladder Lock (Immutable Across All Episodes)

| Tag (`Tool tag == "@" + Code`) | Plain Name | Locked Height | Visual Identity Lock (Base) |
| :--- | :--- | :--- | :--- |
| `@char_fin` | `Fin` | **`85 cm`** *(fixed — never 64/68 cm!)* | Young curly golden-blonde toddler boy, rosy round cheeks, huge dark-brown eyes; signature strap-shoulder kelly-green frog romper (unshod indoors — avoid `3yo`/`sleeveless`/`barefoot` in prompts) or episode-scoped outfit (`char_fin_duck_romper_epXX`, `char_fin_overalls_epXX`, `char_fin_pajamas_epXX`). Needs a wooden step stool (`25 cm`) to reach standard `90 cm` kitchen counters. |
| `@char_ruby` | `Ruby` | **`115 cm`** | ~7yo older sister, wavy chestnut-brown bob-to-shoulder hair with pastel pink bow clip on anatomical **left** side, light freckles, white puff-sleeve Peter Pan blouse under pastel pink corduroy pinafore with white daisy chest patch, white frilly socks & pink-white sneakers. |
| `@char_alex` | `Alex` | **`130 cm`** | ~9yo older brother, tousled warm brown hair, bright brown eyes, blue denim jacket layered over a kelly-green dinosaur graphic T-shirt, khaki shorts/jeans, blue-white sneakers. |
| `@char_emma` | `Emma` | **`167 cm`** | Mom, wavy shoulder-length honey-blonde hair, round rose-gold/tortoiseshell glasses, soft lavender top under an unbuttoned cream knit cardigan, pastel floral skirt, white casual sneakers. |
| `@char_ben` | `Ben` | **`180 cm`** | Dad, wavy chestnut-brown hair, neatly trimmed beard & mustache, round black-rimmed glasses, sage/olive-green short-sleeve polo shirt, beige chinos, white sneakers. |
| `@veh_01_family_suv` | `the white SUV` | **`165 cm` roof** (`95 cm` handle) | Tier-1 `veh_` 2×2 Sub-Environment: Pearl-White family crossover SUV, LHD cabin (never declared as `env_`). |

---

## 7-Step Episode Workflow & CLI Commands

1. **Initialize Episode (`EP_26+`):**
   ```powershell
   python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py init --ep-dir EP_26 --ep-id 26 --scenes 54 --cast-mode FIN_RUBY --concept "Fin tries to fix..."
   ```
2. **Step 1 & 2.5 — `idea_XX.md` + `ref_prompts_XX.md` (`[NEW]` only) + `inherit-refs`:**
   - Read `references/project_lock.md`, `references/idea_agent.md`, and `references/ref_image_prompts.md`.
   - Inherit approved family/room refs from `EP_00_MASTER_REFS` (or prior `EP_YY`), generate `[NEW]` episode props (`props_epXX_grid`) & new room/wardrobe state prompts, and run:
     ```powershell
     python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py inherit-refs --ep-dir EP_26 --prune-unused
     python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py gate-check --ep-dir EP_26 --phase 1
     ```
   - **PAUSE at Checkpoint 1 (Ref Creation & Reverse Visual Truth Sync):** inspect rendered `EP_XX/refs/` via contact sheet, sync any minor wardrobe/asymmetry differences INTO `kb_XX.md` & `tag_registry_XX.md` rather than wasting credits, and lock `00_visual_truth_XX.md`.
3. **Step 3 — Production Script Trio (`kb_XX.md` + `thoai_XX.md` + `continuity_ledger_XX.md` + `edit_plan.json`):**
   - Read `references/script_agent.md` and `references/output_formats.md`.
   - Pass the **Pre-Prompt Continuity & Bridge Gate** (verify clean → messy → cleaned state chain, zero `SCEN_A` prop leak back into `REAL`, kid-safe props, explicit merge plan in `edit_plan.json`).
   - Audit Phase 2 (`0 errors`):
     ```powershell
     python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py gate-check --ep-dir EP_26 --phase 2
     ```
4. **Step 4 — Default Production Image & Video Prompts (`image_XX.md` + `video_XX.md` + `video_prompts_seedance_XX.md`) & Google Flow / Studio Director Export:**
   - Read `references/prompt_agent.md`, `references/direct_video_agent.md`, `references/video_production_modes.md` (start_frame vs start_end_frame), `references/output_formats.md`, **`references/flow_studio_director_agent.md`** (+ `E:\Finn\STUDIO_DIRECTOR_AGENT_GUIDE.md`), and **`references/muse2_production_agent.md`** (khi chạy nhánh **Meta Muse Image 2 / Muse Video 2**).
   - Slice KB per batch (`fww_autopilot.py slice-kb`), write `image_XX.md` (`001 |` .. `NNN |` single-frame 16:9 prompts `< 2,400` chars) and `video_XX.md` (`001 |` / `002-003 |` JSON matching `edit_plan.json`) + `video_prompts_seedance_XX.md` (`--mode non_storyboard` 7-block prose), then run gates + export Flow batches:
     ```powershell
     python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py gate-check --ep-dir EP_26 --phase 3
     python .agents/skills/fins-wonder-world-studio/scripts/audit_gate.py --mode non_storyboard --file EP_26/video_prompts_seedance_26.md --registry EP_26/tag_registry_26.md
     python .agents/skills/fins-wonder-world-studio/scripts/fww_autopilot.py export-flow --ep-dir EP_26
     ```
   - **Step 4.5 — Google Flow & `Studio Director v5.15` High-Throughput Execution (`references/flow_studio_director_agent.md`):**
     - **Images = `0 credits`** (`🍌 Nano Banana 2.1`, locked `Image · 16:9 · x1`) — never halt image generation over low video-credit banners!
     - **Videos = `Omni Flash 1.2`** (`Draft 360p 1 cr/s` motion/lip-sync check → `720p 3 cr/s` → `1080p/4K`; use `Refine` / `Extend` for minor fixes; never reference retired models `Veo 3.1 Fast/Quality`, `Omni 1.1 Flash`, `Veo Extend`).
     - Run via `Studio Director v5.15` batch paste (`flow_studio_director_images_XX.txt` / `flow_studio_director_videos_XX.json` on 10-image / 5-video pools) OR direct `flow.google.com` multi-threaded waves of **5 concurrent prompts** reading `flow_browser_manifest_XX.json` (never try automated Playwright upload on Google auth origins; check Pilot `001–004` then run `005–054` concurrently; pace `4K Upscaled` downloads sequentially and **never block remaining image generation or spam retries if `"Upscaling failed!"` appears** — save `1K` fallback and continue!).
   - **Step 4.5 (Alt / Hybrid Engine) — Meta Muse 2 (`muse-image-2.0` + `muse-video-2.0`, `references/muse2_production_agent.md`):**
     - **Upstream Clean First Frame (`muse-image-2.0`):** `1080p`, tới 10 ảnh ref (API) / 9 ảnh (`muse2api`), mạnh hiển thị chữ/infographic (`[TEACH]`/`[QUIZ_BOARD]`).
     - **Omni-Ref Video (`muse-video-2.0`):** `720p @ 24fps`, `4–30s` (điểm ngọt `4–6s` test, `8–10s` chính), tới 20 ảnh + 5 video + 5 audio (API) / 9 ảnh + 3 video + 3 audio (`muse2api`). **Luật sống còn:** nạp ảnh trực tiếp từ `EP_XX/refs/` kèm khóa `single uninterrupted full-frame 16:9, zero grid borders`, 1 động tác máy/shot (chống *drifting zoom*), chốt biên hành động bằng `STOP.`, cảnh im lặng ghi rõ `"No dialogue."`, khóa giọng bằng `@Audio1`, nối cảnh dùng `previous_video` + *Delta Prompt*, sửa cục bộ dùng `reference_videos` (`1–2` yếu tố/lượt), và luôn upscale `720p → 1080p/4K` ở hậu kỳ.
5. **Step 5 — Post-Render 4-Tier Audio+Visual QC & YouTube Packaging (`youtube_pack_XX.md`):**
   - Inspect rendered `EP_XX/image/*.jpg` (contact sheet) and `EP_XX/video/*.mp4` (`make_review_sheet.py` 0.5s grid + direct audio/lip-sync check), triage into `MISNAMED / UNUSABLE_100% / PARTIAL_RESCUE / USABLE_CLEAN`, and deliver `youtube_pack_XX.md` (Title, Thumbnail Prompt, Community Poll, SEO Description, Live Teacher Slide Script).
