#!/usr/bin/env python3
"""
Deterministic Quality Gate Validator (Gate 1 / Gate 2 / Gate 3) for:
FIN'S WONDER WORLD (FWW) v7.8 Skill Package.

Checks (v6.1 — EP_02 and later):
1. 1:1 tag lock (all outputs):
   - TAG FORMAT: every @tag must be "@" + canonical code (lowercase, prefix char_/env_/veh_/props_/unit_/creature_/
     group_ or @using_NNN). Runs even without --registry. Plain @props is forbidden (use @props_epXX_grid).
   - REGISTRY TAG FORMAT / REGISTRY PLAIN NAME (--mode registry or --registry): Tool tag == "@" + Code, no (TODO).
   - UNREGISTERED TAG (--registry): every canonical tag must exist in tag_registry_XX.md.
   - @Code_Name Hygiene Rule A (one @tag per prompt unit) and Rule B (space before every @).
2. Vehicle staging: VEHICLE AS ENV (env_ code naming a vehicle), ENV FORMAT (veh without host env or without sub_M),
   VEH MISSING (kb declares a veh sub-env but the prompt omits it).
3. Episode scoping (--ep-id, auto-detected): ENV STATE, CHAR VARIANT (state used outside its episode/scene window),
   RACCORD (@using_NNN must point to an earlier scene).
4. Gate 3 Image Prompts: < 2,400 chars, 3-Point Optical Axis, LHD sync, Anti-Daisy-Chain, KB TRACE (line 1 or 2).
5. Gate 3 Video / Direct Video: JSON keys incl. merged ranges (scene_054-056_video), lighting_lock, no @using_xxx,
   Decoupled Cut, survival-dialogue length (exempt for merged units), COVERAGE GAP (--kb), VOICE REPLAY.
6. KB Location Fidelity (--kb): env_xx + sub_N (+ veh_xx + sub_M) per scene; merged units accept any covered scene.
7. Policy-Safe & Brand-IP lexicon (from fww_canon.json; v6.2 stem patterns catch variants: violently, panicked, choked).
8. v6.2 craft checks — Lessons from EP_01 (always on for EP_02+, opt-in with --craft for frozen EP_01):
   JSON PARSE, DURATION SUM, CUT DENSITY, STORYBOARD SUGGESTED, FAKE TRANSITION, CAMERA GEAR, COUNTDOWN,
   LIP SYNC, DIALOGUE LENGTH, REF SYNC (entity in a cut must have its @tag in "references").
9. v6.3 compact Direct Video JSON checks:
   PER-CUT SPLIT (no "Cut 1... Cut 2..." at block level outside multi_shot_sequence/lip_sync),
   DEPRECATED FIELD (forbids v6.1/v6.2 redundant fields in Mode 4B), MISSING V63 FIELD, MULTI_SHOT FORMAT.
10. v7.0 Storyboard-Playbook checks (EP >= canon v7_from_episode, or any file with `ID |` headers / timed_beats JSON):
    `ID |` units (001a | keyframe, 007 | image, 001 | video JSON, char_x | ref), USING TAG (@using_NNN removed;
    use @006 / @001a), RACCORD for scene/keyframe refs, CHAIN DEPTH (<= 2 steps from the root anchor),
    STORYBOARD 2-FRAME / STORYBOARD BUDGET (avg 2.5-3.0, <= 10% heavy 5-7 frame clips), @REF LIMIT (<= 7),
    REF SLOT (3+ frames -> storyboard tags only, except late_entrants), KEYFRAME ANCHOR, REFERENCE USE, PIXEL LOCK,
    MISSING V7 FIELD, SHOT FORMAT, SHOT LENGTH (>= 2.0s), TRANSITION OUT ("Straight cut." / "end of clip"),
    READABLE LIMIT (<= 2 readable characters per shot), TIMED BEATS (contiguous 0..duration), BEAT LENGTH,
    BEAT FILLER, DUPLICATE BEAT, BOILERPLATE (identical field text across clips), LINEUP RISK, GRID LOCK / GRID CELL /
    GRID MISMATCH (3x3 cell 1-9 vs 2x2 sub_1-4), EDIT PLAN (--mode edit_plan). Gate PASS = text structure only;
    production status stays "render review pending" until a human checks the rendered frames/videos.
11. v7.1 Remake-Film checks: --mode ledger (continuity_ledger_XX.md: LEDGER FORMAT / CELL / COVERAGE / COUNT,
    warnings LEDGER HAND / SIDE / OCCLUSION) and --mode sync --against <other export> (SYNC MISSING / MISMATCH /
    PARSE / DUPLICATE) so the .md and .json copies of a prompt file never drift apart.
12. v7.2 storyboard sheets (EP_05 lesson): `001sb |` = ONE multi-panel storyboard image per clip — SHEET PANELS (3-6),
    SHEET CAPTIONS (contiguous 0 -> duration), SHEET FRESH, SHEET REFS ROLE, SHEET SHOTS (<= 3), SHEET TEXT, SHEET LENGTH;
    video JSON: SHEET REF, PANEL ANCHOR (storyboard_panel 1..storyboard_panels), PIXEL LOCK; INDEPENDENT FRAMES for
    `NNNa |` keyframe images (error from EP_06). @NNNend = true last frame of clip NNN (RACCORD: earlier clip only).
13. v7.4 Credit-Guard, Anti-Fatigue & Cross-Stage Critique (EP_03 lesson):
    FAKE SPLIT BEAT (ERROR: fake panel-split prefixes like 'Opening movement of panel' / 'Follow-through transition'
    or >72% consecutive beat lexical overlap), META LEAK (ERROR: storyboard/process meta-instructions or negative-only
    clauses leaked into panel text, shots[].action, or timed_beats[].action), THIN BEAT (WARNING: <24 chars / <4 words),
    DURATION MONOCULTURE (WARNING: >=85% clips fixed at 15s), LATE-ACT FATIGUE (WARNING: Q4 action density <65% of Q1
    across kb / storyboard sheets / v7 video), CREDIT WASTE MERGE (WARNING: >=2 consecutive thin silent 15s clips in
    the same @env_xx inside edit_plan.json + kb).
14. v7.5 Visual Control, Audition & Prompt Hygiene (Krea 2 / Miro / SD2 lesson):
    TEMPLATE LEAK (ERROR: unfilled [UPPERCASE_PLACEHOLDER] tokens leaked into rendered prompts),
    LEGACY TOKEN (WARNING: obsolete --ar / --v / --style raw / 8k photorealistic / masterpiece tokens),
    SQUARE SHEET RISK (WARNING: 1:1 / square aspect ratio requested on multi-panel storyboard or turnaround sheets),
    FRAMING CONFLICT (WARNING: wide/establishing shot mixed with macro facial cues like focus on eye / visible skin pores),
    FLAT VOICE EMOTION (WARNING: non-silent v7 video dialogue using a lone flat 1-word emotion instead of 3-Force Voice Trigger).
15. v7.8-P0 Gate Hardening (EP_32 / EP_39 / EP_40 / KS EP_02 post-mortem):
    - non_storyboard supports merged headers `001-002 |`, enforces words/sec (`english_dialogue_words_per_sec`: 2.5 w/s)
      on BOTH single & merged clips, and checks `flow_child_filter_avoid_words` across all prompt modes.
    - DIALOGUE TAIL MARGIN checks explicit end timestamps and estimated duration from word count (>= 1.2s min).
    - Cross-file sync: `video_XX` / `seedance` <-> `edit_plan.json` (ID & duration), `video_XX` <-> `thoai_XX.md`,
      `export-flow` ref overflow (`<= 7` effective refs), Kid-song `edit_plan.json` <-> `song_sheet_XX.md`
      (total duration, section boundary straddling, ASL pacing), and `--json-out` machine-readable report.

Frozen episodes (canon "frozen_episodes", e.g. EP_01) or --legacy-v53 run the unchanged v5.3 rule set only.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fww_common import (  # noqa: E402
    SKILL_VERSION, TAG_RE, Registry, iter_json_strings, json_blocks, parse_seconds, parse_song_sheet, parse_time_span,
    all_state_declarations, detect_ep_id, ep_label, idea_row_location,
    is_banned_vehicle_env, is_canonical_tag, is_frozen_episode, load_canon, parse_kb_cards, parse_registry_rows,
    scan_banned_words as _scan_banned_words, scan_flow_avoid_words, scan_secret_leaks, split_units, _ep_matches, _parse_location, _scene_in_window,
    SCENE_REF_RE, KEYFRAME_REF_RE, ID_HEADER_RE, CELL_RE, ep_num, norm_panel, panel_in, SHEET_REF_RE, END_REF_RE,
)

CANON: dict = {}
POLICY_LEGACY = False  # True only for frozen/legacy runs without --craft (keeps v5.3 baselines byte-stable)


def scan_banned_words(text: str, context_label: str) -> list[str]:
    return _scan_banned_words(text, context_label, CANON, legacy=POLICY_LEGACY)


def scan_flow_filter(text: str, context_label: str) -> list[str]:
    if POLICY_LEGACY:
        return []
    return scan_flow_avoid_words(text, context_label, CANON)


def _audit_dialogue_pacing(
    label: str,
    speech_text: str,
    lip_sync_text: str,
    dur: float | None,
) -> tuple[list[str], list[str]]:
    """Enforce canon `english_dialogue_words_per_sec` (2.5 w/s) and end-time tail margin on single & merged clips."""
    errors: list[str] = []
    warnings: list[str] = []
    sp = (speech_text or "").strip()
    if not sp or sp.lower().startswith(("no spoken", "none", "—", "-", "n/a")):
        return errors, warnings

    gf = CANON.get("google_flow_and_studio_director_v515", {})
    vg = gf.get("video_generation", {})
    max_wps = float(vg.get("english_dialogue_words_per_sec", 2.5))
    margin = float(CANON.get("video_render_qc_v76", {}).get("dialogue_tail_min_margin_sec", 1.2))

    # 1. Timed utterances: Speaker (optional note)? (0.4s–3.6s): "Utterance"
    timed_rx = re.compile(
        r'(?:[A-Za-z_ ]+?(?:\([^)]+\))?\s*)?\((\d+(?:\.\d+)?)s?\s*[–\-—]\s*(\d+(?:\.\d+)?)s?\)\s*:\s*["“]([^"”]+)["”]'
    )
    timed_hits = list(timed_rx.finditer(sp))
    for m in timed_hits:
        t_start, t_end, line = float(m.group(1)), float(m.group(2)), m.group(3).strip()
        wc = len(line.split())
        dt = t_end - t_start
        if wc >= 5 and dt > 0 and (wc / dt) > max_wps + 1e-6:
            errors.append(
                f"{label} DIALOGUE RATE: utterance has {wc} words in {dt:.1f}s "
                f"({wc / dt:.2f} w/s > {max_wps:.1f} w/s canon limit) — trim line or widen speaking window."
            )
        est_end = t_start + (wc / max_wps)
        if dur is not None and t_start < dur - 0.05:
            if (dur - t_end) < margin - 1e-6:
                errors.append(
                    f"{label} DIALOGUE TAIL MARGIN: speech ends at t={t_end:.1f}s on a {dur:.0f}s clip "
                    f"(margin {dur - t_end:.2f}s < {margin:.1f}s min — risks audio cutoff)."
                )
            elif wc >= 5 and (dur - est_end) < margin - 1e-6:
                warnings.append(
                    f"{label} DIALOGUE TAIL MARGIN: {wc} words from t={t_start:.1f}s need ~{wc / max_wps:.1f}s "
                    f"(est. end t={est_end:.1f}s on {dur:.0f}s clip < {margin:.1f}s margin)."
                )

    # 2. Total spoken words vs total clip duration (catches multi-utterance & untimed bloat on single/merged clips)
    quoted = re.findall(r'["“]([^"”]+)["”]', sp)
    if not quoted:
        cleaned = re.sub(r"^(?:[A-Za-z_ ]+(?:\([^)]*\))?:\s*)", "", sp).strip()
        quoted = [cleaned] if cleaned else []
    total_wc = sum(len(q.split()) for q in quoted)
    if dur is not None and dur > 0 and total_wc >= 6 and (total_wc / dur) > max_wps + 1e-6:
        errors.append(
            f"{label} DIALOGUE RATE: {total_wc} spoken words across {dur:.0f}s clip "
            f"({total_wc / dur:.2f} w/s > {max_wps:.1f} w/s canon limit)."
        )

    # 3. Explicit speaking end times inside lip_sync (fixes Q65: check END time, not just START time)
    lip = (lip_sync_text or "").strip()
    if dur is not None and lip:
        span_ends = [
            float(m.group(2))
            for m in re.finditer(
                r"(?:t\s*=\s*)?(\d+(?:\.\d+)?)s?\s*(?:to|[–\-—])\s*(?:t\s*=\s*)?(\d+(?:\.\d+)?)s?",
                lip,
                flags=re.IGNORECASE,
            )
        ]
        cleaned_lip = re.sub(r">=\s*\d+(?:\.\d+)?\s*s?", "", lip)
        late_starts = [
            float(x)
            for x in re.findall(r"(?<![\-–—])\bt\s*=\s*(\d+(?:\.\d+)?)s?", cleaned_lip, flags=re.IGNORECASE)
            if (dur - float(x)) < margin - 1e-6 and float(x) < dur - 0.05
        ]
        bad_ends = [t for t in span_ends if (dur - t) < margin - 1e-6 and t <= dur + 0.5]
        if bad_ends:
            errors.append(
                f"{label} DIALOGUE TAIL MARGIN: lip_sync span ends at t={max(bad_ends):.1f}s on a {dur:.0f}s clip "
                f"(margin {dur - max(bad_ends):.2f}s < {margin:.1f}s min)."
            )
        elif late_starts and not timed_hits:
            warnings.append(
                f"{label} DIALOGUE TAIL MARGIN: lip_sync starts speech at t={max(late_starts):.1f}s on a {dur:.0f}s clip "
                f"(< {margin:.1f}s before end — move earlier or trim line)."
            )

    return errors, warnings


# ===========================================================================
# Shared Gate 3 audits (unchanged v5.3 semantics, used by both rule sets)
# ===========================================================================
def audit_image_prompts(content: str, hard_cap: int = 2400) -> tuple[int, list[str], list[str]]:
    """Parse [Scene NNN - Image Prompt] blocks and audit character counts, optical axis, LHD sync, and raccord."""
    pattern = re.compile(r"(\*\*\[Scene\s+(\d{3})\s*-\s*Image Prompt\]\*\*|\[Scene\s+(\d{3})\s*-\s*Image Prompt\])")
    matches = list(pattern.finditer(content))
    errors = []
    warnings = []

    if not matches:
        errors.append("No '[Scene NNN - Image Prompt]' headers found in file.")
        return 0, errors, warnings

    using_map: dict[str, str] = {}
    max_len_seen = 0
    max_len_scene = ""

    for idx, match in enumerate(matches):
        scene_id = match.group(2) or match.group(3)
        start = match.start()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(content)
        block = content[start:end].strip()
        char_len = len(block)

        if char_len > max_len_seen:
            max_len_seen = char_len
            max_len_scene = scene_id

        # 1. Hard Cap < 2,400 chars check
        if char_len >= 4000:
            errors.append(f"[Scene {scene_id}] CRITICAL OVERFLOW: {char_len} chars (>= 4,000 Flow hard limit)!")
        elif char_len > hard_cap:
            errors.append(f"[Scene {scene_id}] EXCEEDS COMPACT CAP: {char_len} chars (limit < {hard_cap} chars). Use COMPACT_ANCHOR.")
        elif char_len > 2200:
            warnings.append(f"[Scene {scene_id}] Near cap: {char_len} chars (safe < {hard_cap}).")

        # 2. Check optical axis contradiction on Front Windshield / Hood-Mount views
        lower_block = block.lower()
        is_front_windshield = any(
            k in lower_block for k in ["sub_2", "front windshield", "hood-mount", "from the hood looking"]
        )
        if is_front_windshield:
            if "driver" in lower_block and "screen-left" in lower_block and "driver seat appearing on screen-right" not in lower_block:
                warnings.append(
                    f"[Scene {scene_id}] LHD Screen Axis Warning: Front-windshield view (sub_2) detected; verify LHD Driver is on SCREEN-RIGHT and Passenger is on SCREEN-LEFT."
                )
            bg_match = re.search(r"background:\s*([^\.\n]+)", block, flags=re.IGNORECASE)
            if bg_match:
                bg_text = bg_match.group(1).lower()
                if any(w in bg_text for w in ["ahead", "approaching", "in front of the car", "destination ahead"]):
                    errors.append(
                        f"[Scene {scene_id}] 3-POINT OPTICAL AXIS VIOLATION: Front-windshield view cannot have forward destination ('{bg_match.group(1).strip()}') in Background!"
                    )

        # 3. Track @using_xxx for Anti-Daisy-Chain check
        using_match = re.search(r"@using_(\d{3})", block)
        if using_match:
            using_map[scene_id] = using_match.group(1)

        # 4. Scan banned policy, IP & Flow child filter avoid words
        errors.extend(scan_banned_words(block, f"Scene {scene_id} Image"))
        errors.extend(scan_flow_filter(block, f"Scene {scene_id} Image"))

    for sc, target in using_map.items():
        depth = 1
        curr = target
        chain = [sc, curr]
        while curr in using_map and depth <= 5:
            curr = using_map[curr]
            chain.append(curr)
            depth += 1
        if depth > 2:
            errors.append(
                f"[Scene {sc}] ANTI-DAISY-CHAIN VIOLATION (depth {depth} > 2): {' -> '.join(chain)}. Point directly to Master Anchor Scene!"
            )

    print(f"Audited {len(matches)} Image Prompts. Max length: Scene {max_len_scene} ({max_len_seen} chars).")
    return len(matches), errors, warnings


def audit_video_prompts(content: str, merged_aware: bool = False) -> tuple[int, list[str], list[str]]:
    """Audit JSON Video Prompts for valid JSON, lighting_lock, no @using_xxx, and reflex dialogue."""
    errors = []
    warnings = []

    if "@using_" in content:
        errors.append("[Video Prompts] FORBIDDEN @using_xxx tag found in Video JSON! (@using_xxx belongs ONLY in Image Prompts).")

    errors.extend(scan_banned_words(content, "Video Prompts"))
    errors.extend(scan_flow_filter(content, "Video Prompts"))

    key_re = r'"(scene_\d{3}(?:-\d{3})?_video)"' if merged_aware else r'"(scene_\d{3}_video)"'
    scene_keys = re.findall(key_re, content)
    if not scene_keys:
        errors.append("No '\"scene_NNN_video\"' keys found in Video file.")
        return 0, errors, warnings

    lighting_locks = re.findall(r'"lighting_lock"\s*:', content)
    if len(lighting_locks) < len(scene_keys):
        warnings.append(
            f"Found {len(lighting_locks)} 'lighting_lock' fields for {len(scene_keys)} video scenes. Every scene JSON should lock lighting to match Ref Image."
        )

    if merged_aware:
        units = [u for u in split_units(content) if u.kind == "VideoJSON"]
        speech_sources = [(u.uid, sp) for u in units for sp in re.findall(r'"speech"\s*:\s*"([^"]+)"', u.text)]
    else:
        speech_sources = [(str(i), sp) for i, sp in enumerate(re.findall(r'"speech"\s*:\s*"([^"]+)"', content), 1)]
    for label, sp in speech_sources:
        if "no spoken words" in sp.lower():
            continue
        spoken_text = re.sub(r"^\([^)]+\):\s*", "", sp).strip(' "\\')
        word_count = len(spoken_text.split())
        if word_count > 12:
            warnings.append(
                f"[Video Dialogue #{label}] Dialogue has {word_count} words ({spoken_text[:45]}...). Consider trimming to 2-6 word survival reflex if this is an action/crisis scene."
            )

    print(f"Audited {len(scene_keys)} Video JSON scene blocks.")
    return len(scene_keys), errors, warnings


def audit_direct_video_prompts(content: str, merged_aware: bool = False) -> tuple[int, list[str], list[str]]:
    """Audit Direct Cinematic Video Mode prompts (uncompressed, no char limit, Decoupled Cut rule, no @using_xxx)."""
    errors = []
    warnings = []

    if "@using_" in content:
        errors.append(
            "[Direct Video] FORBIDDEN @using_xxx tag found! Direct Video Mode has no intermediate scene images; lock directly to sub_1..sub_4 of @env_xx."
        )

    errors.extend(scan_banned_words(content, "Direct Video Prompts"))
    errors.extend(scan_flow_filter(content, "Direct Video Prompts"))

    rng = r"\d{3}[A-Z]?(?:-\d{3}[A-Z]?)?" if merged_aware else r"\d{3}"
    json_keys = re.findall(r'"(scene_' + rng + r'_video)"', content)
    prose_keys = re.findall(r"\[Scene\s+(" + rng + r")\s*-\s*Direct Cinematic Video Prompt", content)
    total_scenes = len(json_keys) or len(prose_keys)

    if total_scenes == 0:
        errors.append("No Direct Cinematic Video blocks ('\"scene_NNN_video\"' or '[Scene NNN - Direct Cinematic Video Prompt') found.")
        return 0, errors, warnings

    if "End pose N == Start pose N+1" in content or "identical to previous scene's end frame" in content.lower():
        errors.append("[Direct Video] VIOLATION: Found match-frame instruction. End Frame N must NOT match Start Frame N+1!")

    if json_keys:
        decoupled_fields = re.findall(r'"(end_frame|decoupled_end_frame|editorial_cut_contrast)"\s*:', content)
        if len(decoupled_fields) < len(json_keys):
            warnings.append(
                f"Found {len(decoupled_fields)} decoupled cut fields across {len(json_keys)} scenes. Ensure every scene enforces End Frame N != Start Frame N+1."
            )

    print(f"Audited {total_scenes} Direct Cinematic Video Prompts (Character limit bypassed; Decoupled Cut rule verified).")
    return total_scenes, errors, warnings


# ===========================================================================
# LEGACY v5.3 rule set (frozen episodes, e.g. EP_01) — kept byte-for-byte in behaviour
# ===========================================================================
def legacy_split_prompt_units(content: str) -> list[tuple[str, str, str]]:
    return [(u.kind, u.uid, u.text) for u in split_units(content)]


def legacy_audit_tag_hygiene(content: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    for line_no, line in enumerate(content.splitlines(), 1):
        for m in re.finditer(r"@", line):
            i = m.start()
            if i > 0 and not line[i - 1].isspace():
                snippet = line[max(0, i - 12): i + 24]
                errors.append(f"[Line {line_no}] @-SPACING VIOLATION (Rule B): '@' glued to {line[i-1]!r} -> ...{snippet}...")
    for kind, sid, block in legacy_split_prompt_units(content):
        seen: dict[str, int] = {}
        for m in TAG_RE.finditer(block):
            seen[m.group(1)] = seen.get(m.group(1), 0) + 1
        dups = {k: v for k, v in seen.items() if v > 1}
        if dups:
            listing = ", ".join(f"@{k} x{v}" for k, v in sorted(dups.items()))
            errors.append(f"[{kind} {sid}] DUPLICATE @TAG (Rule A): {listing} — keep the first @, write plain names afterwards.")
    return errors, []


def legacy_load_registry(path: Path) -> tuple[set[str], dict[str, str]]:
    allowed: set[str] = set()
    alias: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = [c.strip().strip("`").strip() for c in line.strip().strip("|").split("|")]
        if line.strip().startswith("|") and len(cells) >= 3:
            kb_tag, tool_tag = cells[1].lstrip("@"), cells[2].lstrip("@")
            tool_tag = re.split(r"[\s(*]", tool_tag)[0] if tool_tag else ""
            if re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", tool_tag or ""):
                allowed.add(tool_tag)
                if re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", kb_tag or ""):
                    alias[kb_tag.lower()] = tool_tag
        else:
            for m in TAG_RE.finditer(line):
                allowed.add(m.group(1))
    return allowed, alias


def legacy_parse_kb_locations(kb_text: str) -> dict[str, tuple[str, str]]:
    locs: dict[str, tuple[str, str]] = {}
    for kind, sid, block in legacy_split_prompt_units(kb_text):
        if kind != "KBCard":
            continue
        for line in block.splitlines():
            if "B\u1ed1i c\u1ea3nh" in line:
                env = re.search(r"@?(env_[A-Za-z0-9_]+)", line)
                sub = re.search(r"sub_(\d)", line)
                if env:
                    locs[sid] = (env.group(1), f"sub_{sub.group(1)}" if sub else "")
                break
    return locs


def legacy_audit_kb_location(content: str, kb_locs: dict[str, tuple[str, str]], alias: dict[str, str]) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    for kind, sid, block in legacy_split_prompt_units(content):
        if sid not in kb_locs:
            continue
        env, sub = kb_locs[sid]
        names = {env.lower()}
        if env.lower() in alias:
            names.add(alias[env.lower()].lower())
        low = block.lower()
        trace = re.search(r"kb location:\s*@?([a-z0-9_]+)\s+(sub_\d)", low)
        if trace:
            if trace.group(1) not in names or (sub and trace.group(2) != sub):
                errors.append(f"[{kind} {sid}] KB LOCATION MISMATCH: kb_trace says {trace.group(1)} {trace.group(2)}, kb says {env} {sub}.")
        if not any(n in low for n in names):
            errors.append(f"[{kind} {sid}] KB LOCATION MISSING: kb places this scene in {env} {sub}, but the prompt never references it.")
            continue
        if sub and sub not in low:
            errors.append(f"[{kind} {sid}] KB SUB-SHOT MISSING: kb requires {env} {sub}; '{sub}' not found in prompt.")
        others = sorted({m for m in re.findall(r"env_\d+_[a-z_]+", low) if m not in names and not m.startswith("env_01_mustang")})
        if others:
            warnings.append(f"[{kind} {sid}] Extra environment(s) {others} besides kb location {env} {sub} — verify the primary location still matches kb.")
    if "kb re-read:" not in content.lower():
        warnings.append("No 'KB re-read: kb_XX.md lines AAAA–BBBB' trace found — v5.3 requires re-reading kb from file before each batch.")
    return errors, warnings


def run_legacy_v53(args: argparse.Namespace, content: str, path: Path) -> tuple[list[str], list[str]]:
    all_errors: list[str] = []
    all_warnings: list[str] = []
    if args.mode == "direct_video" or "Direct Cinematic Video Prompt" in content or '"decoupled_end_frame"' in content:
        # v6.2: legacy also recognises merged (030-033) and supplementary (104A) keys; old files have none
        _, errs, warns = audit_direct_video_prompts(content, merged_aware=True)
        all_errors.extend(errs)
        all_warnings.extend(warns)
    else:
        if args.mode in ("image", "all") and "[Scene " in content and "Image Prompt]" in content:
            _, errs, warns = audit_image_prompts(content, hard_cap=args.cap)
            all_errors.extend(errs)
            all_warnings.extend(warns)
        if args.mode in ("video", "all") and '"scene_' in content and '_video"' in content:
            _, errs, warns = audit_video_prompts(content)
            all_errors.extend(errs)
            all_warnings.extend(warns)
    if not args.no_hygiene:
        errs, warns = legacy_audit_tag_hygiene(content)
        all_errors.extend(errs)
        all_warnings.extend(warns)
    alias: dict[str, str] = {}
    if args.registry:
        allowed, alias = legacy_load_registry(Path(args.registry))
        unknown = sorted({m.group(1) for m in TAG_RE.finditer(content)} - allowed)
        all_errors.extend(f"[Tag Registry] UNREGISTERED TAG @{t} — not in the user-confirmed tool tag list." for t in unknown)
    if args.kb:
        kb_locs = legacy_parse_kb_locations(Path(args.kb).read_text(encoding="utf-8"))
        print(f"Loaded {len(kb_locs)} kb scene locations from {args.kb}.")
        errs, warns = legacy_audit_kb_location(content, kb_locs, alias)
        all_errors.extend(errs)
        all_warnings.extend(warns)
    if not all_errors and not all_warnings and "[Scene " not in content and '"scene_' not in content:
        all_errors.extend(scan_banned_words(content, path.name))
        print(f"Completed Policy-Safe & Brand IP scan on {path.name}.")
    return all_errors, all_warnings


# ===========================================================================
# v6.1 rule set
# ===========================================================================
def check_tag_hygiene(content: str, units, registry: Registry) -> list[str]:
    errors: list[str] = []
    for line_no, line in enumerate(content.splitlines(), 1):
        for m in re.finditer(r"@", line):
            i = m.start()
            if i > 0 and not line[i - 1].isspace():
                snippet = line[max(0, i - 12): i + 24]
                errors.append(f"[Line {line_no}] @-SPACING VIOLATION (Rule B): '@' glued to {line[i-1]!r} -> ...{snippet}...")
    for u in units:
        seen: dict[str, int] = {}
        for m in TAG_RE.finditer(u.text):
            key = registry.code_of(m.group(1), allow_legacy=True)
            seen[key] = seen.get(key, 0) + 1
        for m in SCENE_REF_RE.finditer(u.text):  # v7.0 @006 / @001a
            seen[m.group(1)] = seen.get(m.group(1), 0) + 1
        dups = {k: v for k, v in seen.items() if v > 1}
        if dups:
            listing = ", ".join(f"@{k} x{v}" for k, v in sorted(dups.items()))
            errors.append(f"[{u.kind} {u.uid}] DUPLICATE @TAG (Rule A): {listing} — keep the first @, write plain names afterwards.")
    return errors


def check_tag_format(content: str, registry: Registry) -> list[str]:
    counts: dict[str, int] = {}
    for m in TAG_RE.finditer(content):
        t = m.group(1)
        if not is_canonical_tag(t) or t != t.lower():
            counts[t] = counts.get(t, 0) + 1
    return [f"TAG FORMAT: @{t} is not a canonical @code_name — use {registry.suggest(t)} (x{n})"
            for t, n in sorted(counts.items())]


def check_vehicle_as_env(content: str) -> list[str]:
    errors = []
    codes = sorted({m.group(1).lower() for m in re.finditer(r"(?<![A-Za-z0-9])(env_[A-Za-z0-9_]*[A-Za-z0-9])", content)})
    for code in codes:
        kw = is_banned_vehicle_env(CANON, code)
        if kw:
            num = re.match(r"env_(\d{2})_", code)
            fix = ("veh_" + code[len("env_"):]) if num else "a veh_XX_<name> code"
            errors.append(f"VEHICLE AS ENV: '{code}' names a vehicle/closed compartment (keyword '{kw}') — use {fix} "
                          f"with dual staging 'env_xx sub_N + veh_xx sub_M' (canon 3-tier vehicle staging).")
    return errors


def check_registry_rows(rows) -> list[str]:
    errors = []
    for r in rows:
        if not is_canonical_tag(r.code) or r.code != r.code.lower():
            errors.append(f"[Registry line {r.line_no}] CODE FORMAT: '{r.code}' is not a canonical code.")
        kw = is_banned_vehicle_env(CANON, r.code)
        if kw:
            errors.append(f"[Registry line {r.line_no}] VEHICLE AS ENV: '{r.code}' (keyword '{kw}') — use veh_XX_<name>.")
        if not r.pending and r.tool_tag != "@" + r.code:
            errors.append(f"[Registry line {r.line_no}] REGISTRY TAG FORMAT: Tool tag '{r.tool_tag}' != '@{r.code}' (1:1 lock).")
    return errors


def check_registry_file(text: str) -> list[str]:
    rows, _ = parse_registry_rows(text)
    if not rows:
        return ["[Registry] No registry rows found."]
    errors = check_registry_rows(rows)
    for r in rows:
        if "(TODO)" in r.plain or not r.plain.strip():
            errors.append(f"[Registry line {r.line_no}] REGISTRY PLAIN NAME: '{r.code}' has no natural English plain name "
                          f"(TODO) — confirm one at Checkpoint 1 and remove [CONFIRM].")
    print(f"Audited {len(rows)} registry rows.")
    return errors


def check_registry_lock(content: str, registry: Registry) -> list[str]:
    errors = check_registry_rows(registry.rows)
    unknown = sorted({m.group(1).lower() for m in TAG_RE.finditer(content)
                      if is_canonical_tag(m.group(1)) and not m.group(1).lower().startswith("using_")} - registry.codes)
    errors.extend(f"[Tag Registry] UNREGISTERED TAG @{t} — not in tag_registry (Tool tag == '@' + Code)." for t in unknown)
    return errors


def check_env_format(units) -> list[str]:
    errors = []
    for u in units:
        if u.kind == "KBCard":
            loc = next((ln for ln in u.text.splitlines() if "B\u1ed1i c\u1ea3nh" in ln), "")
        elif u.kind == "IdeaRow":
            loc = idea_row_location(u.text)
        else:
            continue
        env, sub, veh, vsub = _parse_location(loc)
        if not veh:
            continue
        if not env:
            errors.append(f"[{u.kind} {u.uid}] ENV FORMAT: vehicle sub-env {veh} has no host exterior env — write "
                          f"'env_xx sub_N + {veh} sub_M'.")
        elif not sub:
            errors.append(f"[{u.kind} {u.uid}] ENV FORMAT: host env {env} is missing its panel sub_N.")
        if not vsub:
            errors.append(f"[{u.kind} {u.uid}] ENV FORMAT: vehicle sub-env {veh} is missing its panel sub_M.")
    return errors


def check_episode_states(units, ep_id: str) -> list[str]:
    errors = []
    decl = all_state_declarations(CANON)
    if not decl:
        return errors
    for u in units:
        found = {c.lower() for c in re.findall(r"(?<![A-Za-z0-9])((?:env|veh|char)_[a-z0-9_]*[a-z0-9])", u.text.lower())}
        for code in sorted(found & set(decl)):
            kind, d = decl[code]
            if not _ep_matches(d, ep_id):
                errors.append(f"[{u.kind} {u.uid}] {kind}: '{code}' is scoped to episodes {d.get('episodes')} — not valid in "
                              f"{ep_label(ep_id)}. Declare a new state for this episode in fww_canon.json.")
            elif u.scenes_covered and not any(_scene_in_window(d, s) for s in u.scenes_covered):
                errors.append(f"[{u.kind} {u.uid}] {kind}: '{code}' is only valid in scenes {d.get('scenes')}.")
    return errors


def check_raccord(units, kb_cards: dict | None) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    for u in units:
        first = u.first_scene
        if first is None:
            continue
        for tgt in re.findall(r"@?using_(\d{3})", u.text):
            t = int(tgt)
            if t >= first:
                errors.append(f"[{u.kind} {u.uid}] RACCORD: using_{tgt} points to the same/a later scene — raccord must "
                              f"reference an earlier Master Anchor scene.")
            elif kb_cards and tgt in kb_cards and f"{first:03d}" in kb_cards:
                a, b = kb_cards[tgt], kb_cards[f"{first:03d}"]
                if a.env and b.env and a.env != b.env and a.veh != b.veh:
                    warnings.append(f"[{u.kind} {u.uid}] RACCORD: using_{tgt} is in {a.env}, this scene is in {b.env}.")
        # v7.0: direct scene / keyframe references (@006, @001a) replace @using_NNN
        for tgt in SCENE_REF_RE.findall(u.text):
            base = int(tgt[:3])
            if SHEET_REF_RE.match(tgt):
                if base not in u.scenes_covered:
                    warnings.append(f"[{u.kind} {u.uid}] RACCORD: @{tgt} is another clip's storyboard sheet — use it only for its own clip.")
                continue
            if END_REF_RE.match(tgt):
                if base >= first:
                    errors.append(f"[{u.kind} {u.uid}] RACCORD: @{tgt} must be the last frame of an EARLIER clip.")
                continue
            is_frame = bool(KEYFRAME_REF_RE.match(tgt))
            if u.kind == "Keyframe" and is_frame and base == first:
                if tgt[-1] >= u.uid[-1]:
                    errors.append(f"[{u.kind} {u.uid}] RACCORD: @{tgt} points to the same/a later keyframe — continuity must "
                                  f"come from an earlier frame of this clip or an earlier scene.")
                continue
            if u.kind == "VideoJSON" and base in u.scenes_covered:
                continue  # a clip's own production stills or storyboard frames
            if base > first or (base == first and u.kind in ("Image", "Keyframe")):
                errors.append(f"[{u.kind} {u.uid}] RACCORD: @{tgt} points to the same/a later scene — continuity must "
                              f"reference an earlier scene or keyframe.")
    return errors, warnings


def _env_field(block: str) -> str:
    m = re.search(r"\*\*Environment:\*\*\s*(.*?)(?=\*\*[A-Z][A-Za-z ]+:\*\*|$)", block, flags=re.DOTALL)
    return m.group(1) if m else block


def check_kb_location(content: str, units, kb_cards: dict, registry: Registry, mode: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    covered: set[int] = set()
    for u in units:
        if u.kind not in ("Image", "Keyframe", "Sheet", "DirectProse", "VideoJSON"):
            continue
        scenes = [f"{s:03d}" for s in u.scenes_covered]
        covered.update(u.scenes_covered)
        cards = [kb_cards[s] for s in scenes if s in kb_cards]
        if not cards:
            continue
        low = u.text.lower()
        env_names = {c.env for c in cards if c.env}
        subs = {c.sub for c in cards if c.sub}
        trace = re.search(r"kb location:\s*@?([a-z0-9_]+)\s+(sub_\d|cell[\s_]*\d|single)", low)
        if trace and env_names and (trace.group(1) not in env_names or (subs and norm_panel(trace.group(2)) not in subs)):
            c = cards[0]
            errors.append(f"[{u.kind} {u.uid}] KB LOCATION MISMATCH: kb_trace says {trace.group(1)} {trace.group(2)}, kb says {c.env} {c.sub}.")
        if env_names and not any(n in low for n in env_names):
            c = cards[0]
            errors.append(f"[{u.kind} {u.uid}] KB LOCATION MISSING: kb places this scene in {c.env} {c.sub}, but the prompt never references it.")
            continue
        if subs and not any(panel_in(s, low) for s in subs):
            c = cards[0]
            errors.append(f"[{u.kind} {u.uid}] KB SUB-SHOT MISSING: kb requires {c.env} {c.sub}; '{c.sub}' not found in prompt.")
        vehs = {c.veh for c in cards if c.veh}
        if vehs:
            area = _env_field(u.text).lower() if u.kind in ("Image", "Keyframe", "Sheet") else low
            plain = {registry.plain(v).lower() for v in vehs}
            if not any(v in area for v in vehs) and not any(p in area for p in plain):
                errors.append(f"[{u.kind} {u.uid}] VEH MISSING: kb stages this scene inside/through {sorted(vehs)} but the "
                              f"prompt's environment never references it.")
        others = sorted({m for m in re.findall(r"env_\d+_[a-z0-9_]+", low) if m not in env_names})
        if others:
            warnings.append(f"[{u.kind} {u.uid}] Extra environment(s) {others} besides kb location — verify the primary location still matches kb.")
        if u.kind in ("Image", "Keyframe", "Sheet"):
            head = "\n".join(u.text.strip().splitlines()[:2]).lower()
            if "kb re-read:" not in head:
                warnings.append(f"[{u.kind} {u.uid}] KB TRACE: '(KB re-read: kb_XX.md lines AAAA–BBBB | kb location: ...)' "
                                f"not found on line 1 or 2 of the prompt.")
    if mode in ("video", "direct_video") and covered:
        lo, hi = min(covered), max(covered)
        gaps = [s for s in range(lo, hi + 1) if f"{s:03d}" in kb_cards and s not in covered]
        if gaps:
            errors.append(f"COVERAGE GAP: kb scenes {', '.join(f'{g:03d}' for g in gaps)} are not covered by any unit "
                          f"(merged units count via scenes_covered).")
    if "kb re-read:" not in content.lower():
        warnings.append("No 'KB re-read: kb_XX.md lines AAAA–BBBB' trace found — re-read kb from file before each batch.")
    return errors, warnings


VOICE_REPLAY_RE = re.compile(r'(?:VOICE REPLAY:\s*["“]([^"”]+)["”]|"voice_replay"\s*:\s*"([^"]+)")', re.IGNORECASE)


def _norm_line(s: str) -> str:
    return re.sub(r"[^a-z0-9 ]", "", s.lower()).strip()


def check_voice_replay(content: str) -> list[str]:
    errors = []
    prior = {_norm_line(x) for x in CANON.get("prior_episode_voice_replays", [])}
    for m in VOICE_REPLAY_RE.finditer(content):
        line = m.group(1) or m.group(2)
        n = _norm_line(line)
        earlier = _norm_line(content[: m.start()])
        if n and n not in prior and n not in earlier:
            errors.append(f"VOICE REPLAY: \"{line[:60]}\" was never spoken earlier in this file and is not in canon "
                          f"prior_episode_voice_replays.")
    return errors


def check_ref_prompts_reused(units, registry: Registry) -> list[str]:
    errors = []
    for u in units:
        if u.kind != "RefPrompt":
            continue
        row = registry.by_code.get(u.uid.lower())
        if row and "REUSED" in row.source.upper():
            errors.append(f"[RefPrompt {u.uid}] REF REUSED: '{u.uid}' is {row.source} — EP_02+ ref_prompts must contain "
                          f"only [NEW] assets (reused images come from inherit-refs).")
    return errors


# ===========================================================================
# v6.2 craft checks — "Lessons from EP_01" (project_lock §4.14–4.15, direct_video_agent §1.8–1.9)
# ===========================================================================
SPEECH_FIELDS = ("speech", "lip_sync", "voice", "voice_replay", "dialogue")


def _term_re(term: str) -> re.Pattern:
    body = re.escape(term).replace(r"\ ", r"[\s\-]+").replace(r"\-", r"[\s\-]?")
    if term == "wipe":  # 'she wipes her forehead' is an action, not a transition
        return re.compile(r"\bwip(?:e|es|ed|ing)\b(?!\s+(?:her|his|their|its|my|away|off|the\s+(?:sweat|dust|tears)))", re.I)
    if term == "crane":  # 'he cranes his neck' is a physical neck verb, not camera gear
        return re.compile(
            r"\bcran(?:e|es)\b(?!\s+(?:her|his|their|my|its|the\s+neck|forward|up|down|over|around|to\s+(?:see|look|peek|peer)))",
            re.I,
        )
    return re.compile(r"\b" + body + r"\w*", re.I)


def _exempt(path: str, exempt_fields) -> bool:
    return any(seg in exempt_fields for seg in re.split(r"[.\[\]]", path))


def _scene_objects(parsed) -> list[tuple[str, dict]]:
    if isinstance(parsed, dict):
        hits = [(k, v) for k, v in parsed.items() if isinstance(v, dict) and re.match(r"scene_.*_video$", k)]
        return hits or [("block", parsed)]
    if isinstance(parsed, list):
        return [(f"item{i}", v) for i, v in enumerate(parsed) if isinstance(v, dict)]
    return []


def _cut_spans(obj: dict) -> list[tuple[str, tuple[float, float] | None]]:
    seq = obj.get("multi_shot_sequence")
    if isinstance(seq, list):
        return [(str(c.get("cut", f"cut_{i+1}")), parse_time_span(str(c.get("time", c.get("duration", "")))))
                for i, c in enumerate(seq) if isinstance(c, dict)]
    if isinstance(seq, dict):
        return [(k, parse_time_span(str(v.get("time", v.get("duration", ""))))) for k, v in seq.items() if isinstance(v, dict)]
    return [("single", None)]


def _ref_codes(obj: dict, registry: Registry) -> set[str]:
    refs = str(obj.get("references", ""))
    return {registry.code_of(t, allow_legacy=True) for t in TAG_RE.findall(refs)}


def _entity_keywords(registry: Registry) -> dict[str, list[str]]:
    kw = {k: list(v) for k, v in CANON.get("entity_keywords", {}).items()}
    for r in registry.rows:
        if r.code.split("_")[0] in ("char", "unit", "creature", "veh", "group") and r.plain and "(TODO)" not in r.plain:
            kw.setdefault(r.code, []).append(re.sub(r"^the\s+", "", r.plain, flags=re.I))
    return kw


def _iter_json_keys(obj, path: str = ""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            p = f"{path}.{k}" if path else str(k)
            yield p, str(k)
            yield from _iter_json_keys(v, p)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from _iter_json_keys(v, f"{path}[{i}]")


def _cinema_pacing_cfg() -> dict:
    return CANON.get("cinema_pacing_v79", {})


def _v79_applies(ep_id: str | None) -> bool:
    cfg = _cinema_pacing_cfg()
    if not cfg:
        return False
    return ep_num(ep_id or "01") >= int(cfg.get("applies_from_episode", 999))


def _warm_reaction_hit(text: str) -> bool:
    """Return True when positive text declares a WARM_PAYOFF or matches warm-smile reaction phrasing."""
    if not text:
        return False
    if re.search(r"\bWARM_PAYOFF\b", text):
        return True
    for pat in _cinema_pacing_cfg().get("warm_reaction_patterns", []):
        if re.search(pat, text, re.I):
            return True
    return False


def _enforce_warm_reaction_cap(warm_ids: list[str], ep_id: str | None, scope: str) -> list[str]:
    if not _v79_applies(ep_id):
        return []
    max_w = int(_cinema_pacing_cfg().get("max_warm_reaction_scenes_per_episode", 8))
    if len(warm_ids) > max_w:
        return [
            f"WARM REACTION CAP ({scope}): {len(warm_ids)} warm/smiling reaction unit(s) exceed canon max {max_w} "
            f"(target 4–8 per episode; hits: {', '.join(warm_ids[:12])}) — vary with consequence inserts, craft close-ups, "
            f"comic freezes, or momentum/eyeline transitions."
        ]
    return []


def check_craft_json(content: str, registry: Registry, legacy: bool = False, v7_file: bool = False) -> tuple[list[str], list[str]]:
    vc = CANON.get("video_craft", {})
    exempt = vc.get("exempt_fields", ["negative_prompt"])
    gear = [(t, _term_re(t)) for t in vc.get("camera_gear_terms", [])]
    trans = [(t, _term_re(t)) for t in vc.get("fake_transition_terms", [])]
    countdown = [re.compile(p, re.I) for p in vc.get("countdown_patterns", [])]
    depr_set = set(vc.get("deprecated_v63_fields", []))
    req_v63 = vc.get("required_v63_fields", [])
    errors: list[str] = []
    warnings: list[str] = []
    kw_map = _entity_keywords(registry)
    word_codes: dict[str, set[str]] = {}
    for code, words in kw_map.items():
        for w in words:
            word_codes.setdefault(w.lower(), set()).add(code)
    v7c = CANON.get("v7_video", {})
    boiler: dict[tuple[str, str], list[str]] = {}
    v7_durs: list[tuple[str, float]] = []
    v7_action_scores: list[tuple[str, float]] = []
    warm_v7_ids: list[str] = []

    for line_no, raw, id_label in json_blocks(content):
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError as e:
            where = f"{id_label} |" if id_label else "JSON block"
            errors.append(f"[{where} @line {line_no}] JSON PARSE: {e.msg} (line {e.lineno + line_no - 1}, col {e.colno}).")
            continue
        objects = [(id_label, parsed)] if id_label and isinstance(parsed, dict) else _scene_objects(parsed)
        for key, obj in objects:
            label = f"[{key}]"
            strings = list(iter_json_strings(obj))
            visible = [(p, s) for p, s in strings if not _exempt(p, exempt)]
            for p_tr, s_tr in strings:
                leaf_tr = p_tr.split(".")[-1].split("[")[0]
                if leaf_tr not in ("kb_trace",):
                    errors.extend(_fww_check_truncation_and_viet(label, s_tr, p_tr))
            is_v7 = "timed_beats" in obj or isinstance(obj.get("shots"), list) or (
                v7_file and "multi_shot_sequence" not in obj and "decoupled_end_frame" not in obj)
            if not legacy:
                bx = set(v7c.get("boilerplate_exempt_fields", []))
                for p_, s_ in strings:
                    leaf_ = p_.split(".")[-1].split("[")[0]
                    if leaf_ in bx or len(s_.strip()) < v7c.get("boilerplate_min_chars", 40):
                        continue
                    lst = boiler.setdefault((re.sub(r"\[\d+\]", "[]", p_), s_.strip()), [])
                    if key not in lst:
                        lst.append(key)
            is_direct_video = not is_v7 and any(
                k in obj for k in (
                    "multi_shot_sequence", "environment_lock", "space_and_screen_direction",
                    "end_frame", "decoupled_end_frame", "cinematography_and_rig", "editorial_cut_contrast",
                )
            )
            is_legacy_v62_obj = legacy and "decoupled_end_frame" in obj and "end_frame" not in obj and "environment_lock" not in obj
            schema_sink = warnings if is_legacy_v62_obj else errors

            # v6.3: PER-CUT SPLIT at block level
            for p, s in strings:
                leaf = p.split(".")[-1].split("[")[0]
                if not p.startswith(("multi_shot_sequence", "shots", "timed_beats")) and leaf not in ("lip_sync", "kb_trace", "negative_prompt"):
                    if re.search(r"\bCut\s*1\b[\s\S]*?\bCut\s*2\b", s, re.I):
                        schema_sink.append(
                            f"{label} PER-CUT SPLIT: '{p}' splits per-cut details ('Cut 1... Cut 2...') at block level — "
                            f"move per-cut framing/action/expression/sound into multi_shot_sequence[]."
                        )
            # v6.3: DEPRECATED FIELD / MISSING V63 FIELD / MULTI_SHOT FORMAT (Mode 4B Direct Video)
            if is_direct_video:
                found_depr = list(dict.fromkeys(k for _, k in _iter_json_keys(obj) if k in depr_set))
                if found_depr:
                    schema_sink.append(
                        f"{label} DEPRECATED FIELD: {', '.join(found_depr[:6])} — removed in v6.3 compact Direct Video schema "
                        f"(use subjects, space_and_screen_direction, environment_lock, lighting_lock, multi_shot_sequence[], dialogue, end_frame, negative_prompt)."
                    )
                missing_v63 = [f for f in req_v63 if f not in obj]
                if missing_v63 and not found_depr:
                    schema_sink.append(
                        f"{label} MISSING V63 FIELD: missing {', '.join(missing_v63)} in v6.3 compact Direct Video schema."
                    )
                seq_val = obj.get("multi_shot_sequence")
                if "multi_shot_sequence" in obj and not is_legacy_v62_obj:
                    if not isinstance(seq_val, list) or not seq_val:
                        errors.append(f"{label} MULTI_SHOT FORMAT: 'multi_shot_sequence' must be a non-empty list of cut objects (even for 1-shot scenes).")
                    else:
                        for idx_c, c_item in enumerate(seq_val):
                            if isinstance(c_item, dict):
                                miss_ck = [ck for ck in ("cut", "time", "shot", "action") if not c_item.get(ck)]
                                if miss_ck:
                                    errors.append(f"{label} MULTI_SHOT FORMAT: cut #{idx_c + 1} missing required keys {', '.join(miss_ck)}.")
            # FLOW CHILD FILTER AVOID WORDS (JSON video prompts)
            full_json_txt = " ".join(s for _, s in strings)
            errors.extend(scan_flow_filter(full_json_txt, key))
            # FAKE TRANSITION / CAMERA GEAR
            for code, terms in (("FAKE TRANSITION", trans), ("CAMERA GEAR", gear)):
                found: dict[str, str] = {}
                for p, s in visible:
                    for t, rx in terms:
                        m = rx.search(s)
                        if m and t not in found:
                            found[t] = f"{m.group(0)!r} in {p}"
                if found:
                    hint = "straight cuts only; put negated terms in negative_prompt" if code == "FAKE TRANSITION" \
                        else "describe camera position/movement instead (low ground-level tracking, slow push-in); gear words only in negative_prompt"
                    errors.append(f"{label} {code}: {'; '.join(list(found.values())[:4])} — {hint}.")
            # COUNTDOWN
            for p, s in strings:
                if p.split(".")[-1].split("[")[0] in SPEECH_FIELDS and not _exempt(p, exempt):
                    if any(rx.search(s) for rx in countdown):
                        errors.append(f"{label} COUNTDOWN: countdown dialogue in {p} ('{s[:50]}') — use a 2–4 word exclamation.")
                        break
            # LIP SYNC / DIALOGUE LENGTH
            dlg = obj.get("dialogue_and_audio") or obj.get("dialogue") or {}
            speech = str(dlg.get("speech", "")) if isinstance(dlg, dict) else ""
            if speech and not speech.lower().startswith("no spoken"):
                lip = str(dlg.get("lip_sync", ""))
                no_mouth = re.search(r"no (?:human )?mouth visible", lip, re.I) and not re.search(r"\bt\s*=\s*\d", lip)
                if not no_mouth and (not re.search(r"\bt\s*=\s*\d", lip)
                                     or not re.search(r"clos|lock|no lip|seal|still|only at|silent|shut|quiet|unmoving|no (?:human )?mouth visible", lip, re.I)):
                    errors.append(f"{label} LIP SYNC: speech present but lip_sync must give the mouth timing (t=X.Xs) "
                                  f"and lock the mouth in the other cuts.")
                windows = re.findall(r"from\s+t\s*=\s*\d+(?:\.\d+)?s?\s+to\s+t\s*=\s*\d+(?:\.\d+)?", lip, re.I)
                n_utt = len(re.findall(r"[\"“]([^\"”]+)[\"”]", speech)) or 1
                if len(windows) > n_utt:
                    errors.append(f"{label} LIP SYNC/SPEECH MISMATCH: lip_sync declares {len(windows)} speaking windows but "
                                  f"speech has {n_utt} line(s) — the model invents the missing line (EP_33 015-016 lesson).")
                quoted = re.findall(r"[\"“']([^\"”']+)[\"”']", speech) or [re.sub(r"^[^:]{1,30}:\s*", "", speech)]
                st_tag = str(obj.get("scene_type", "")).upper()
                max_w_dlg = 28 if st_tag in ("TEACH", "QUIZ_BOARD", "VOCAB_CARD", "CTA") or "(vo)" in speech.lower() else vc.get("dialogue_preferred_max_words", 18)
                for q in quoted:
                    n = len(q.split())
                    if n > max_w_dlg:
                        warnings.append(f"{label} DIALOGUE LENGTH: '{q[:40]}' has {n} words (prefer <= {max_w_dlg} clear A1–A2 words).")
            if is_v7:
                e7, w7 = check_v7_object(label, obj, registry)
                errors += e7
                warnings += w7
                dur7 = parse_seconds(str(obj.get("duration", "")))
                if dur7 is not None:
                    v7_durs.append((str(key), dur7))
                sh_list = obj.get("shots") if isinstance(obj.get("shots"), list) else []
                clean_len = sum(len(_strip_beat_prefix(str(s.get("action", "")))) for s in sh_list if isinstance(s, dict))
                v7_action_scores.append((str(key), float(clean_len)))
                vis_warm = " ".join(
                    s for p, s in visible
                    if p.startswith(("pacing_type", "shots", "timed_beats", "end_frame", "subjects_and_staging", "dialogue.lip_sync"))
                )
                if _warm_reaction_hit(vis_warm):
                    warm_v7_ids.append(str(key))
            # DURATION SUM / CUT DENSITY (v6.x multi_shot_sequence; v7 shots are checked in check_v7_object)
            spans = _cut_spans(obj) if not is_v7 else [("single", None)]
            dur = parse_seconds(str(obj.get("duration", "")))
            timed = [s for _, s in spans if s]
            if spans and spans[0][0] != "single":
                if len(timed) != len(spans):
                    errors.append(f"{label} DURATION SUM: every cut needs a 'time' span like \"0.0s–4.0s\".")
                elif dur is not None:
                    cursor = 0.0
                    for (cname, (a, b)) in spans:
                        if abs(a - cursor) > 0.05 or b <= a:
                            errors.append(f"{label} DURATION SUM: {cname} spans {a}–{b}s but should start at {cursor}s (cuts must be contiguous).")
                            break
                        cursor = b
                    else:
                        if abs(cursor - dur) > 0.05:
                            errors.append(f"{label} DURATION SUM: cuts end at {cursor}s but duration is {dur}s.")
            n_cuts = len(spans) if spans[0][0] != "single" else 1
            if dur and not is_v7:
                blocks15 = max(1, math.ceil(dur / 15.0 - 1e-9))
                soft = vc.get("max_cuts_per_15s", 3) * blocks15
                hard = vc.get("hard_max_cuts_per_15s", 4)
                if dur <= 15:
                    if n_cuts > hard:
                        errors.append(f"{label} CUT DENSITY: {n_cuts} cuts in {dur}s (max {hard}; 3 recommended).")
                    elif n_cuts > soft:
                        warnings.append(f"{label} CUT DENSITY: {n_cuts} cuts in {dur}s — allowed only if every shot is simple (else 3).")
                elif n_cuts > soft:
                    errors.append(f"{label} CUT DENSITY: {n_cuts} cuts in {dur}s (max {soft} = 3 per 15s).")
            refs = _ref_codes(obj, registry)
            entities = {c for c in refs if not c.startswith(("env_", "using_"))}
            if not is_v7 and len(entities) >= vc.get("storyboard_entity_threshold", 4) and n_cuts >= 3:
                warnings.append(f"{label} STORYBOARD SUGGESTED: {len(entities)} interacting entities across {n_cuts} cuts — "
                                f"prefer Storyboard / 2-Phase (keyframe → I2V) over Direct Video.")
            # REF SYNC
            if is_v7:
                seq = {k: obj.get(k) for k in ("shots", "timed_beats", "subjects_and_staging") if k in obj}
            else:
                seq = obj.get("multi_shot_sequence")
            cut_text = " ".join(s for p, s in iter_json_strings(seq if seq is not None else obj) if not _exempt(p, exempt)).lower()
            missing = []
            offscreen = {registry.code_of(x, allow_legacy=True) for x in obj.get("offscreen_entities", []) if isinstance(x, str)}
            if legacy:
                for code, words in kw_map.items():
                    if code in offscreen:  # named but deliberately out of frame (true POV, voice off-screen)
                        continue
                    if any(re.search(r"\b" + re.escape(w.lower()) + r"s?\b", cut_text) for w in words):
                        if not any(r == code or r.startswith(code + "_") for r in refs):
                            missing.append("@" + code)
            else:
                # v7.0: variants sharing one plain name (Ben / Ben in suit / Ben helmet off) form a family —
                # any family member in "references" satisfies the mention.
                for w, codes in sorted(word_codes.items()):
                    if codes & offscreen:
                        continue
                    if re.search(r"\b" + re.escape(w) + r"s?\b", cut_text):
                        if not any(r == c or r.startswith(c + "_") for c in codes for r in refs):
                            missing.append("@" + " | @".join(sorted(codes)))
                missing = list(dict.fromkeys(missing))
            if missing:
                errors.append(f"{label} REF SYNC: {', '.join(sorted(missing))} appear in the cuts but not in \"references\".")
    if not legacy:
        warnings += _boilerplate_report(boiler)
        warnings += _check_duration_monoculture(v7_durs, "Video JSON")
        warnings += _check_late_act_fatigue(v7_action_scores, "Video JSON")
        errors += _enforce_warm_reaction_cap(warm_v7_ids, getattr(registry, "ep_id", "01"), "Video JSON")
    return errors, warnings


def check_craft_text_units(units) -> list[str]:
    """Prose / image units: gear and fake-transition words outside the negative part, countdown in Speech."""
    vc = CANON.get("video_craft", {})
    errors = []
    for u in units:
        if u.kind not in ("Image", "Keyframe", "Sheet", "DirectProse"):
            continue
        body = re.split(r"\*\*Negative Prompt:\*\*|Style & Negative Lock:|Negative Prompt:", u.text)[0]
        for code, terms in (("FAKE TRANSITION", vc.get("fake_transition_terms", [])), ("CAMERA GEAR", vc.get("camera_gear_terms", []))):
            hits = sorted({m.group(0) for t in terms for m in [_term_re(t).search(body)] if m})
            if hits:
                errors.append(f"[{u.kind} {u.uid}] {code}: {', '.join(hits[:4])} outside the negative prompt.")
        sp = re.search(r"Speech:\s*([^|\]]+)", body)
        if sp and any(re.search(p, sp.group(1), re.I) for p in vc.get("countdown_patterns", [])):
            errors.append(f"[{u.kind} {u.uid}] COUNTDOWN: countdown dialogue in Speech.")
    return errors


def run_craft_checks(content: str, registry: Registry, legacy: bool = False, v7_file: bool = False) -> tuple[list[str], list[str]]:
    errors, warnings = check_craft_json(content, registry, legacy=legacy, v7_file=v7_file)
    errors += check_craft_text_units(split_units(content))
    return errors, warnings


# ===========================================================================
# v7.0 — Storyboard Playbook checks (project_lock §4.17–4.22, storyboard_video_agent.md)
# ===========================================================================
def _num(v) -> float | None:
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return float(v)
    return parse_seconds(str(v)) if v not in (None, "") else None


def _lineup_hits(text: str) -> list[str]:
    low = text.lower()
    allowed_markers = [m.lower() for m in CANON.get("anti_lineup", {}).get("direct_camera_allowed_markers", [])]
    if any(m in low for m in allowed_markers):
        return []
    return [ph for ph in CANON.get("anti_lineup", {}).get("lineup_risk_phrases", [])
            if re.search(r"(?<![a-z])" + re.escape(ph) + r"(?![a-z])", low)]


def _norm_action(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", s.lower())).strip()


_BEAT_LABEL_RE = re.compile(r"^\s*(?:\[[^\]]+\]\s*)+")
_SHOT_TAG_RE = re.compile(r"^\s*(?:same\s+)?(?:shot\s*\d+|view|angle|panel\s*\d+)\s*[:\-–—]\s*", re.I)
_STOP_TOKENS = frozenset({
    "with", "from", "into", "onto", "that", "this", "same", "shot", "view", "panel", "frame",
    "over", "under", "then", "while", "through", "across", "along", "toward", "towards", "near",
    "only", "still", "their", "there", "where", "when", "after", "before", "behind", "beside",
    "around", "between", "within", "against", "about", "above", "below", "down", "left", "right",
})


def _strip_beat_prefix(s: str) -> str:
    t = _BEAT_LABEL_RE.sub("", s or "").strip()
    t = _SHOT_TAG_RE.sub("", t).strip()
    return t


def _content_tokens(s: str) -> set[str]:
    t = _strip_beat_prefix(s)
    ce = CANON.get("credit_efficiency_v74", {})
    for pat in ce.get("fake_split_patterns", []):
        t = re.sub(pat + r"\s*[:\-–—]?\s*", " ", t, flags=re.I)
    t = _SHOT_TAG_RE.sub("", t.strip())
    return {w for w in re.findall(r"[a-z]{4,}", t.lower()) if w not in _STOP_TOKENS}


def _v74_fake_split_hit(text: str) -> str | None:
    ce = CANON.get("credit_efficiency_v74", {})
    for pat in ce.get("fake_split_patterns", []):
        m = re.search(pat, text, re.I)
        if m:
            return m.group(0)
    return None


def _v74_meta_hit(text: str) -> str | None:
    ce = CANON.get("credit_efficiency_v74", {})
    for pat in ce.get("meta_leak_patterns", []):
        m = re.search(pat, text, re.I)
        if m:
            return m.group(0)
    return None


def _check_duration_monoculture(durs: list[tuple[str, float]], scope: str) -> list[str]:
    ce = CANON.get("credit_efficiency_v74", {})
    min_clips = ce.get("duration_monoculture_min_clips", 10)
    max_ratio = ce.get("duration_monoculture_15s_ratio", 0.90)
    if len(durs) < min_clips:
        return []
    n15 = sum(1 for _, d in durs if d >= 14.9)
    ratio = n15 / len(durs)
    if ratio >= max_ratio:
        return [
            f"DURATION MONOCULTURE ({scope}): {n15}/{len(durs)} clips ({ratio * 100:.0f}%) are locked at 15s — "
            f"apply the v7.4 15-Second Worthiness Test (downgrade 1-2 beat scenes to 10s or merge thin clips to save AI credits)."
        ]
    return []


def _check_late_act_fatigue(scores: list[tuple[str, float]], scope: str) -> list[str]:
    ce = CANON.get("credit_efficiency_v74", {})
    min_units = ce.get("late_act_fatigue_min_units", 16)
    min_ratio = ce.get("late_act_fatigue_q4_vs_q1_min_ratio", 0.70)
    if len(scores) < min_units:
        return []
    q = max(4, len(scores) // 4)
    q1 = sum(v for _, v in scores[:q]) / q
    if q1 <= 0:
        return []
    out: list[str] = []
    # Check Q3 and Q4 (second half) against Q1
    for q_idx, q_slice in ((3, scores[2 * q : 3 * q]), (4, scores[-q:])):
        if not q_slice:
            continue
        q_avg = sum(v for _, v in q_slice) / len(q_slice)
        if (q_avg / q1) < min_ratio:
            drop = (1.0 - q_avg / q1) * 100.0
            out.append(
                f"LATE-ACT FATIGUE ({scope}): Q{q_idx} avg={q_avg:.1f} drops {drop:.0f}% vs Q1 avg={q1:.1f} "
                f"({q_slice[0][0]}..{q_slice[-1][0]} vs {scores[0][0]}..{scores[q - 1][0]}) — "
                f"late-act thinning detected; merge thin scenes or enrich causal action before spending render credits."
            )
    # Also check ending tail (final 12 units vs opening 12 units) for long episodes (>= 40 units)
    if len(scores) >= 40 and not out:
        head12 = sum(v for _, v in scores[:12]) / 12
        tail12 = sum(v for _, v in scores[-12:]) / 12
        if head12 > 0 and (tail12 / head12) < (min_ratio - 0.05):
            drop = (1.0 - tail12 / head12) * 100.0
            out.append(
                f"LATE-ACT FATIGUE ({scope}): final 12 units avg={tail12:.1f} drops {drop:.0f}% vs opening 12 avg={head12:.1f} "
                f"({scores[-12][0]}..{scores[-1][0]} vs {scores[0][0]}..{scores[11][0]}) — ending loses density; tighten/merge closing clips."
            )
    return out


# ---------------------------------------------------------------------------
# v7.5 Visual Control, Prompt Hygiene & Audition Voice-Trigger checks
# ---------------------------------------------------------------------------

_VIET_DIACRITIC_RE = re.compile(r"[àáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđÀÁẢÃẠĂẰẮẲẴẶÂẦẤẨẪẬÈÉẺẼẸÊỀẾỂỄỆÌÍỈĨỊÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢÙÚỦŨỤƯỪỨỬỮỰỲÝỶỸỴĐ]")
_TRUNC_TAIL_RE = re.compile(r"(?:\s+(?:a|an|the|to|of|in|on|at|for|with|from|into|onto|toward|towards|as|and|or|but|while|his|her|their|its|Ru|Fi|Be|Em|silen|though)|[a-zA-Z]-)$")

def _fww_check_truncation_and_viet(label: str, text: str, field_name: str = "prompt", allow_viet: bool = False) -> list[str]:
    errs: list[str] = []
    s = (text or "").strip()
    if len(s) >= 35 and _TRUNC_TAIL_RE.search(s):
        errs.append(f"{label} TRUNCATED STRING: '{field_name}' appears chopped off mid-phrase ('...{s[-28:]}') — write complete sentences.")
    if not allow_viet and _VIET_DIACRITIC_RE.search(s):
        m = _VIET_DIACRITIC_RE.search(s)
        idx = m.start()
        snippet = s[max(0, idx - 12):min(len(s), idx + 18)]
        errs.append(f"{label} VIETNAMESE LEAK: Vietnamese diacritics detected in English '{field_name}' ('{snippet}') — English only in prompts.")
    return errs

def _v75_template_leaks(text: str) -> list[str]:
    vc = CANON.get("visual_control_v75", {})
    rx = re.compile(vc.get("template_leak_regex", r"\[([A-Z][A-Z0-9_]{3,})\]"))
    allow = set(vc.get("template_leak_allowlist", ["CONFIRM", "NEW", "REUSED", "TODO", "LOCKED", "PASS", "FAIL", "VETO", "APPROVED", "PENDING"]))
    hits: list[str] = []
    for m in rx.finditer(text or ""):
        tok = m.group(1)
        if tok not in allow and m.group(0) not in hits:
            hits.append(m.group(0))
    return hits


def _v75_legacy_tokens(text: str) -> list[str]:
    vc = CANON.get("visual_control_v75", {})
    hits: list[str] = []
    for pat in vc.get("legacy_token_patterns", []):
        m = re.search(pat, text or "", re.I)
        if m and m.group(0) not in hits:
            hits.append(m.group(0))
    return hits


def _v75_square_sheet_hit(text: str) -> str | None:
    vc = CANON.get("visual_control_v75", {})
    for pat in vc.get("square_aspect_patterns", []):
        m = re.search(pat, text or "", re.I)
        if m:
            return m.group(0)
    return None


def _v75_framing_conflict_hit(text: str) -> tuple[str, str] | None:
    vc = CANON.get("visual_control_v75", {})
    w_hit = None
    for pat in vc.get("wide_shot_patterns", []):
        m = re.search(pat, text or "", re.I)
        if m:
            w_hit = m.group(0)
            break
    if not w_hit:
        return None
    for pat in vc.get("macro_face_patterns", []):
        m = re.search(pat, text or "", re.I)
        if m:
            return w_hit, m.group(0)
    return None


def _v75_split_sheet_panels(pos_body: str) -> list[str]:
    """Split a storyboard sheet positive prompt into per-panel slices so Wide Panel 1 + Close-Up Panel 4 never false-positives."""
    chunks = re.split(r"(?=(?:Panel\s*0?[1-9]\b|[\"“]0[1-9]\s*[·\-:|]))", pos_body or "", flags=re.I)
    panel_chunks = [c for c in chunks if re.match(r"^(?:Panel\s*0?[1-9]\b|[\"“]0[1-9]\s*[·\-:|])", c.strip(), re.I)]
    return panel_chunks if panel_chunks else [pos_body or ""]


def _v75_check_flat_voice(label: str, obj: dict) -> list[str]:
    """Warn if non-silent dialogue specifies only a single flat 1-word emotion instead of a 2-3 force Voice Trigger."""
    vc = CANON.get("visual_control_v75", {})
    flat_set = {w.lower() for w in vc.get("flat_voice_emotions", [])}
    if not flat_set:
        return []
    dlg = obj.get("dialogue")
    warnings: list[str] = []
    candidates: list[tuple[str, str]] = []
    if isinstance(dlg, dict):
        line_txt = str(dlg.get("line") or dlg.get("text") or dlg.get("spoken") or "").strip().lower()
        if line_txt and not any(k in line_txt for k in ("no spoken", "none", "silent")):
            for key in ("voice_trigger", "delivery", "tone", "emotion", "vocal_direction"):
                val = dlg.get(key)
                if isinstance(val, str) and val.strip():
                    candidates.append((f"dialogue.{key}", val.strip()))
    elif isinstance(dlg, list):
        for idx, item in enumerate(dlg, 1):
            if isinstance(item, dict):
                line_txt = str(item.get("line") or item.get("text") or "").strip().lower()
                if line_txt and not any(k in line_txt for k in ("no spoken", "none", "silent")):
                    for key in ("voice_trigger", "delivery", "tone", "emotion", "vocal_direction"):
                        val = item.get(key)
                        if isinstance(val, str) and val.strip():
                            candidates.append((f"dialogue[{idx}].{key}", val.strip()))
    for key in ("voice_trigger", "vocal_direction"):
        val = obj.get(key)
        if isinstance(val, str) and val.strip():
            candidates.append((key, val.strip()))
    for field_name, val in candidates:
        words = re.findall(r"[a-z]+", val.lower())
        if len(words) == 1 and words[0] in flat_set:
            warnings.append(
                f"{label} FLAT VOICE EMOTION: {field_name}='{val}' uses a lone flat emotion — "
                f"use a v7.5 3-Force Voice Trigger (2-3 mixed qualities, e.g. 'exhausted, guarded, controlled') plus a vocal/physical micro-acting cue."
            )
    return warnings


def _boilerplate_report(boiler: dict) -> list[str]:
    v7c = CANON.get("v7_video", {})
    min_clips = v7c.get("boilerplate_min_clips", 3)
    hits = sorted(((len(k), path, val, k) for (path, val), k in boiler.items() if len(k) >= min_clips), reverse=True)
    out = []
    for n, path, val, keys in hits[: v7c.get("boilerplate_max_report", 15)]:
        out.append(f"BOILERPLATE: '{path}' is identical in {n} clips ({', '.join(map(str, keys[:4]))}{'…' if n > 4 else ''}): "
                   f"'{val[:70]}' — write scene-specific text (only negative_prompt/render_lock may repeat).")
    if len(hits) > len(out):
        out.append(f"BOILERPLATE: {len(hits) - len(out)} more repeated field values not listed.")
    return out


VIDEO_FRAME_FILE_RE = re.compile(r"^(\d{3})(e?)\.(?:jpe?g|png)$", re.I)


def video_mode_of(obj: dict) -> str:
    cfg = CANON.get("video_production_modes", {})
    return str(obj.get("video_mode") or cfg.get("default_mode", "start_frame")).strip().lower()


def frames_of(cid: str, obj: dict) -> tuple[str, str]:
    """Return (start_frame_file, end_frame_file) for a clip; end is '' when not declared."""
    shots = obj.get("shots") if isinstance(obj.get("shots"), list) else []
    first_anchor = shots[0].get("image_anchor", "") if shots and isinstance(shots[0], dict) else ""
    ids = [p for p in cid.split("-") if re.fullmatch(r"\d{3}", p)]
    start = str(obj.get("start_frame_image") or first_anchor or (f"{ids[0]}.jpg" if ids else "")).strip()
    return start, str(obj.get("end_frame_image", "")).strip()


def _check_video_production_mode(label: str, obj: dict) -> tuple[list[str], list[str]]:
    """Two production tracks: `start_frame` (I2V + refs) vs `start_end_frame` (Flow MODE: frames, START+END, no refs)."""
    cfg = CANON.get("video_production_modes", {})
    allowed = cfg.get("allowed_modes", ["start_frame", "start_end_frame"])
    se_cfg = (cfg.get("modes") or {}).get("start_end_frame", {})
    errors: list[str] = []
    warnings: list[str] = []
    mode = video_mode_of(obj)
    cid = label.strip("[]")
    shots = obj.get("shots") if isinstance(obj.get("shots"), list) else []
    if mode not in allowed:
        errors.append(f"{label} VIDEO MODE: '{mode}' is not one of {allowed}.")
        return errors, warnings
    if mode == "start_frame":
        if len(shots) >= 2:
            warnings.append(
                f"{label} MULTI-CUT CLONE RISK: {len(shots)} shots with a hard cut inside one generation — "
                f"split into separate start_frame clips, or (if shot 2 is a continuous evolution of shot 1 in the same "
                f"set/axis) convert to video_mode 'start_end_frame' with ONE continuous shot."
            )
        return errors, warnings

    start_f, end_f = frames_of(cid, obj)
    ms, me = VIDEO_FRAME_FILE_RE.match(start_f), VIDEO_FRAME_FILE_RE.match(end_f)
    if not ms:
        errors.append(f"{label} FRAMES START: start frame '{start_f}' must be an approved production image 'NNN.jpg'.")
    elif ms.group(2):
        errors.append(f"{label} FRAMES START: start frame '{start_f}' cannot be an end keyframe (NNNe).")
    if not end_f:
        errors.append(f"{label} FRAMES END MISSING: video_mode 'start_end_frame' needs end_frame_image ('MMM.jpg' of the "
                      f"next scene inside this clip, or an edited end keyframe 'NNNe.jpg').")
    elif not me:
        errors.append(f"{label} FRAMES END: end_frame_image '{end_f}' must be 'MMM.jpg' or 'NNNe.jpg'.")
    elif ms:
        s_id, e_id, is_key = ms.group(1), me.group(1), bool(me.group(2))
        ids = [p for p in cid.split("-") if re.fullmatch(r"\d{3}", p)]
        if int(e_id) < int(s_id):
            errors.append(f"{label} FRAMES ORDER: end frame {end_f} comes before start frame {start_f}.")
        elif e_id == s_id and not is_key:
            errors.append(f"{label} FRAMES END: end frame equals start frame ({end_f}) — use an edited end keyframe '{s_id}e.jpg'.")
        elif is_key and e_id != s_id:
            errors.append(f"{label} FRAMES END: end keyframe {end_f} must belong to the start scene ({s_id}e.jpg).")
        elif not is_key and ids and e_id not in ids and not (len(ids) == 2 and int(ids[0]) <= int(e_id) <= int(ids[1])):
            warnings.append(f"{label} FRAMES END: end frame {end_f} is outside clip range {cid}.")
    if len(shots) > 1:
        errors.append(f"{label} FRAMES HARD CUT: start_end_frame clips interpolate ONE continuous shot — {len(shots)} shots "
                      f"would render as a crossfade/morph. Merge into 1 continuous shot or use start_frame clips.")
    max_rc = int(se_cfg.get("max_readable_characters", 2))
    for i, sh in enumerate(shots, 1):
        rc = sh.get("readable_characters", []) if isinstance(sh, dict) else []
        if isinstance(rc, list) and len(rc) > max_rc:
            warnings.append(f"{label} FRAMES MORPH RISK: shot #{i} has {len(rc)} readable characters (start/end interpolation "
                            f"is safest with <= {max_rc}).")
    dur = parse_seconds(str(obj.get("duration", "")))
    mx = se_cfg.get("max_seconds")
    if dur is not None and mx and dur > float(mx) + 0.05:
        warnings.append(f"{label} FRAMES DURATION: {dur:g}s > {mx}s — long interpolations stretch or warp the middle.")
    return errors, warnings


def check_v7_object(label: str, obj: dict, registry: Registry) -> tuple[list[str], list[str]]:
    """v7.0 Storyboard-to-Video / Direct 10s-15s JSON (`001 |`): schema, ref slots, shots, timed_beats."""
    sb = CANON.get("storyboard", {})
    sr = CANON.get("shot_rules", {})
    tb = CANON.get("timed_beats", {})
    v7c = CANON.get("v7_video", {})
    errors: list[str] = []
    warnings: list[str] = []
    refs_raw = str(obj.get("references", ""))
    root_tags = [t.lower() for t in TAG_RE.findall(refs_raw)]
    scene_refs = SCENE_REF_RE.findall(refs_raw)
    frames = [t for t in scene_refs if KEYFRAME_REF_RE.match(t)]
    sheets = [t for t in scene_refs if SHEET_REF_RE.match(t)]
    sheet_cfg = CANON.get("storyboard_sheet", {})
    if frames and sheets:
        errors.append(f"{label} MIXED SHEET & KEYFRAMES: cannot mix @NNNsb with separate keyframes ({', '.join(frames)}).")
    storyboard = bool(sheets)
    nf = len(frames)
    n_panels = obj.get("storyboard_panels") if isinstance(obj.get("storyboard_panels"), int) else None

    missing = [f for f in v7c.get("required_fields", []) if f not in obj]
    if storyboard:
        missing += [f for f in v7c.get("storyboard_required_fields", []) if f not in obj]
    if missing:
        errors.append(f"{label} MISSING V7 FIELD: {', '.join(missing)} (v7.0 schema: output_formats.md §11).")

    cid_clean = label.strip("[]")
    scale_tags = [t for t in root_tags if t.startswith(("group_scale_", "props_scale_"))]
    if scale_tags:
        errors.append(f"{label} REVIEW SHEET IN VIDEO: {', '.join('@' + t for t in scale_tags)} is review-only and must never be attached to video prompts.")
    clean_root_tags = [t for t in root_tags if not t.startswith(("group_scale_", "props_scale_", "using_"))]
    n_refs = len(clean_root_tags) + len(scene_refs)
    max_refs = sb.get("max_refs_per_generation", 7)
    effective_anchors = scene_refs if scene_refs else [p for p in cid_clean.split("-") if re.fullmatch(r"\d{3}[A-Z]?", p)]
    effective_total = len(effective_anchors) + len(clean_root_tags)
    frames_mode = video_mode_of(obj) == "start_end_frame"
    if n_refs > max_refs and not frames_mode:
        errors.append(f"{label} @REF LIMIT: {n_refs} reference images in \"references\" (video tool max {max_refs}).")
    elif effective_total > max_refs and not frames_mode:
        errors.append(
            f"{label} @REF LIMIT (EXPORT OVERFLOW): {effective_total} effective refs "
            f"({len(effective_anchors)} scene anchors {effective_anchors} + {len(clean_root_tags)} root tags > {max_refs} max) "
            f"— export-flow would drop {effective_total - max_refs} ref(s)."
        )
    if len(sheets) > 1:
        errors.append(f"{label} SHEET REF: {len(sheets)} storyboard sheets in references — one sheet per clip.")
    if storyboard:
        ru = str(obj.get("reference_use", ""))
        if not re.search(re.escape(sheets[0]) + r"(?:_v\d+)?\.(?:png|jpe?g|webp)", ru, re.I):
            warnings.append(f"{label} REFERENCE USE: reference_use should name the rendered sheet file ({sheets[0]}.png).")
        if not re.search(r"panel border|caption|grid|split screen", ru + " " + str(obj.get("negative_prompt", "")), re.I):
            warnings.append(f"{label} SHEET REF: say the sheet guides composition and timing only — no panel borders, "
                            f"captions or grid in the video (reference_use / negative_prompt).")
        lo, hi = sheet_cfg.get("min_panels", 3), sheet_cfg.get("max_panels", 6)
        if n_panels is not None and not lo <= n_panels <= hi:
            errors.append(f"{label} PANEL ANCHOR: storyboard_panels = {n_panels} (allowed {lo}–{hi}).")
        sas = obj.get("subjects_and_staging")
        opening = str(sas.get("opening_frame", "")) if isinstance(sas, dict) else str(obj.get("opening_frame", ""))
        if not re.search(r"matching\s+(?:panel\s*0?1\b|\d{3}[A-Z]?end)", opening, re.I):
            warnings.append(f"{label} PIXEL LOCK: opening_frame should match panel 01 of the sheet (or the previous clip's "
                            f"true last frame NNNend.png).")
        if not re.search(r"matching\s+panel\s*\d", str(obj.get("end_frame", "")), re.I):
            warnings.append(f"{label} PIXEL LOCK: end_frame should match the last panel of the sheet.")

    dur = parse_seconds(str(obj.get("duration", "")))
    allowed = tb.get("clip_seconds_allowed", [10, 15])
    if dur is not None and all(abs(dur - a) > 0.05 for a in allowed):
        warnings.append(f"{label} CLIP LENGTH: {dur}s — v7.0 clips are {' or '.join(str(a) + 's' for a in allowed)}.")

    vm_e, vm_w = _check_video_production_mode(label, obj)
    errors += vm_e
    warnings += vm_w

    # shots ------------------------------------------------------------------
    shots = obj.get("shots")
    if not isinstance(shots, list) or not shots:
        errors.append(f"{label} SHOT FORMAT: 'shots' must be a non-empty list (1–{sr.get('max_shots', 3)} shots).")
    else:
        if len(shots) > sr.get("max_shots", 3):
            errors.append(f"{label} CUT DENSITY: {len(shots)} shots (v7.0 max {sr.get('max_shots', 3)} per clip).")
        cursor, contiguous = 0.0, True
        for i, sh in enumerate(shots, 1):
            if not isinstance(sh, dict):
                errors.append(f"{label} SHOT FORMAT: shot #{i} is not an object.")
                contiguous = False
                continue
            miss = [k for k in sr.get("shot_required_keys", []) if k not in sh]
            if not any(k in sh for k in sr.get("shot_reference_keys", [])):
                miss.append(" | ".join(sr.get("shot_reference_keys", [])))
            if miss:
                errors.append(f"{label} SHOT FORMAT: shot #{i} missing {', '.join(miss)}.")
            a, b = _num(sh.get("start")), _num(sh.get("end"))
            if a is None or b is None:
                errors.append(f"{label} DURATION SUM: shot #{i} needs numeric start/end seconds.")
                contiguous = False
            else:
                if contiguous and (abs(a - cursor) > 0.05 or b <= a):
                    errors.append(f"{label} DURATION SUM: shot #{i} spans {a}–{b}s but should start at {cursor}s "
                                  f"(shots must be contiguous from 0).")
                    contiguous = False
                if b - a < sr.get("min_shot_seconds", 2.0) - 1e-6:
                    errors.append(f"{label} SHOT LENGTH: shot #{i} lasts {round(b - a, 2)}s (min {sr.get('min_shot_seconds', 2.0)}s).")
                cursor = b
            tr = str(sh.get("transition_out", "")).strip()
            if i == len(shots):
                ok = tr.lower().rstrip(".") == sr.get("transition_last_shot", "end of clip").lower().rstrip(".")
                want = sr.get("transition_last_shot", "end of clip")
            else:
                ok = tr.lower() == sr.get("transition_between_shots", "Straight cut.").lower()
                want = sr.get("transition_between_shots", "Straight cut.")
            if not ok:
                errors.append(f"{label} TRANSITION OUT: shot #{i} transition_out is '{tr[:40]}' — must be \"{want}\".")
            rc = sh.get("readable_characters", [])
            rec_rc = sr.get("recommended_max_readable_characters", 2)
            hard_rc = sr.get("max_readable_characters", 3)
            if isinstance(rc, list) and len(rc) > hard_rc:
                errors.append(f"{label} READABLE LIMIT: shot #{i} has {len(rc)} readable characters {rc} (max "
                              f"{hard_rc}; move the rest to background_only / offscreen_entities).")
            elif isinstance(rc, list) and len(rc) > rec_rc:
                warnings.append(
                    f"{label} CLONE RISK (READABLE LIMIT): shot #{i} has {len(rc)} readable characters {rc} "
                    f"(recommended <= {rec_rc} to prevent AI cloning)."
                )
            bo = sh.get("background_only", [])
            if isinstance(rc, list) and isinstance(bo, list) and set(map(str, rc)) & set(map(str, bo)):
                warnings.append(f"{label} READABLE LIMIT: shot #{i} lists {sorted(set(map(str, rc)) & set(map(str, bo)))} "
                                f"as both readable and background_only.")
        if _v79_applies(getattr(registry, "ep_id", "01")) and _cinema_pacing_cfg().get("require_background_lip_lock", True):
            bg_names = [
                str(x).strip()
                for sh in shots if isinstance(sh, dict)
                for x in (sh.get("background_only") or [])
                if str(x).strip()
            ]
            if bg_names:
                dlg_obj = obj.get("dialogue") if isinstance(obj.get("dialogue"), dict) else {}
                sp_txt = str(dlg_obj.get("speech", "")).strip()
                lip_txt = str(dlg_obj.get("lip_sync", "")).strip()
                has_speech = bool(sp_txt and not sp_txt.lower().startswith(("no spoken", "none", "—", "-", "n/a")))
                if has_speech:
                    closed_ok = bool(re.search(r"clos|shut|silent|unmoving|no lip|still|quiet", lip_txt, re.I))
                    bg_named = "background" in lip_txt.lower() or all(n.lower() in lip_txt.lower() for n in set(bg_names))
                    if not (closed_ok and bg_named):
                        errors.append(
                            f"{label} BACKGROUND LIP LOCK: background_only={sorted(set(bg_names))} visible during speech "
                            f"but dialogue.lip_sync omits explicit closed-mouth lock referencing background character(s)."
                        )
            if storyboard:
                pv = sh.get("storyboard_panel")
                pl = pv if isinstance(pv, list) else [pv]
                if pv is None or not all(isinstance(x, int) for x in pl):
                    errors.append(f"{label} PANEL ANCHOR: shot #{i} needs storyboard_panel (panel number or list of numbers).")
                elif n_panels and any(not 1 <= x <= n_panels for x in pl):
                    errors.append(f"{label} PANEL ANCHOR: shot #{i} storyboard_panel {pv} outside 1–{n_panels}.")
            sh_act = str(sh.get("action", "")).strip()
            if sh_act:
                mh = _v74_meta_hit(sh_act)
                if mh:
                    errors.append(f"{label} META LEAK: shot #{i} action contains meta-instruction '{mh}' — "
                                  f"replace with concrete visible action or veto/merge this thin clip.")
            sh_combo = f"{sh.get('camera', '')} {sh_act}"
            fc = _v75_framing_conflict_hit(sh_combo)
            if fc:
                warnings.append(f"{label} FRAMING CONFLICT: shot #{i} mixes '{fc[0]}' with macro facial cue '{fc[1]}' — "
                                f"keep eye/pore macro detail for close-ups to avoid unwanted auto-zoom.")
        if contiguous and dur is not None and abs(cursor - dur) > 0.05:
            errors.append(f"{label} DURATION SUM: shots end at {cursor}s but duration is {dur}s.")

    # timed_beats ------------------------------------------------------------
    beats = obj.get("timed_beats")
    if not isinstance(beats, list) or not beats:
        errors.append(f"{label} TIMED BEATS: 'timed_beats' must be a list covering 0–{dur or 'duration'}s with no gap.")
    else:
        cursor, ok_chain = 0.0, True
        fillers = [re.compile(p, re.I) for p in tb.get("beat_filler_patterns", [])]
        ce = CANON.get("credit_efficiency_v74", {})
        neg_only_rx = re.compile(ce.get("negative_only_beat_pattern", r"^(?:no|never|without)\s+[a-z][a-z ,\-]{4,}$"), re.I)
        seen_actions: dict[str, int] = {}
        prev_tokens: set[str] | None = None
        last_panel = 0
        for i, bt in enumerate(beats, 1):
            if not isinstance(bt, dict):
                errors.append(f"{label} TIMED BEATS: beat #{i} is not an object.")
                ok_chain = False
                continue
            a, b = _num(bt.get("start")), _num(bt.get("end"))
            if a is None or b is None:
                errors.append(f"{label} TIMED BEATS: beat #{i} needs numeric start/end.")
                ok_chain = False
                continue
            if ok_chain and (abs(a - cursor) > 0.05 or b <= a):
                errors.append(f"{label} TIMED BEATS: beat #{i} spans {a}–{b}s but should start at {cursor}s "
                              f"(no gap, no overlap).")
                ok_chain = False
            ln = b - a
            if ln < tb.get("min_beat_seconds", 1.5) - 1e-6 or ln > tb.get("max_beat_seconds", 3.0) + 1e-6:
                warnings.append(f"{label} BEAT LENGTH: beat #{i} lasts {round(ln, 2)}s (keep "
                                f"{tb.get('min_beat_seconds', 1.5)}–{tb.get('max_beat_seconds', 3.0)}s so no beat pads time).")
            act = str(bt.get("action", "")).strip()
            if not act:
                errors.append(f"{label} TIMED BEATS: beat #{i} has no action (visible verb + target + path + state change).")
                prev_tokens = None
            else:
                # v7.4: FAKE SPLIT BEAT, META LEAK, THIN BEAT (EP_03 Credit-Guard)
                fs_hit = _v74_fake_split_hit(act)
                if fs_hit:
                    errors.append(f"{label} FAKE SPLIT BEAT: beat #{i} uses fake panel-split prefix '{fs_hit}' — "
                                  f"write distinct physical progression or downgrade/merge this clip (never pad 15s).")
                m_hit = _v74_meta_hit(act)
                stripped_act = _strip_beat_prefix(act)
                if m_hit:
                    errors.append(f"{label} META LEAK: beat #{i} leaks meta-instruction '{m_hit}' into action — "
                                  f"veto the thin storyboard/KB instead of pasting rule text.")
                elif neg_only_rx.match(stripped_act):
                    errors.append(f"{label} META LEAK: beat #{i} is a negative-only constraint ('{stripped_act[:50]}') "
                                  f"with no physical action — replace or downgrade/merge this clip.")
                else:
                    if len(stripped_act) < ce.get("thin_beat_min_chars", 32) or len(stripped_act.split()) < ce.get("thin_beat_min_words", 5):
                        warnings.append(f"{label} THIN BEAT: beat #{i} ('{stripped_act[:45]}') is too thin for {round(ln, 2)}s — "
                                        f"add visible verb + target + state change or shorten/merge the clip.")
                cur_tokens = _content_tokens(act)
                min_tok = ce.get("near_duplicate_min_tokens", 5)
                ov_thr = ce.get("near_duplicate_beat_overlap", 0.72)
                if not fs_hit and prev_tokens is not None and len(cur_tokens) >= min_tok and len(prev_tokens) >= min_tok:
                    ov = len(cur_tokens & prev_tokens) / min(len(cur_tokens), len(prev_tokens))
                    if ov >= ov_thr:
                        errors.append(f"{label} FAKE SPLIT BEAT: beat #{i} duplicates beat #{i - 1} ({ov * 100:.0f}% lexical overlap) — "
                                      f"do not re-describe the same panel twice; downgrade to 10s or merge clips.")
                prev_tokens = cur_tokens
                f_hit = next((rx.search(act).group(0) for rx in fillers if rx.search(act)), None)
                if f_hit:
                    warnings.append(f"{label} BEAT FILLER: beat #{i} '{f_hit}' — every beat needs a visible verb, target, "
                                    f"path and state change (no waiting/holding).")
                na = _norm_action(act)
                if na in seen_actions:
                    warnings.append(f"{label} DUPLICATE BEAT: beat #{i} repeats beat #{seen_actions[na]} word for word.")
                else:
                    seen_actions[na] = i
            if storyboard:
                pv = bt.get("storyboard_panel")
                if not isinstance(pv, int):
                    errors.append(f"{label} PANEL ANCHOR: beat #{i} needs an integer storyboard_panel.")
                else:
                    if n_panels and not 1 <= pv <= n_panels:
                        errors.append(f"{label} PANEL ANCHOR: beat #{i} storyboard_panel {pv} outside 1–{n_panels}.")
                    if pv < last_panel:
                        errors.append(f"{label} PANEL ANCHOR: beat #{i} goes back to panel {pv} after panel {last_panel} "
                                      f"(panels are sequential).")
                    last_panel = max(last_panel, pv)
            cursor = b
        if ok_chain and dur is not None and abs(cursor - dur) > 0.05:
            errors.append(f"{label} TIMED BEATS: beats end at {cursor}s but duration is {dur}s.")
        req_beats = 3 if (dur is not None and dur <= 8.5) else (4 if (dur is not None and dur <= 12.5) else max(5, tb.get("min_beats", 3)))
        if len(beats) < req_beats:
            warnings.append(f"{label} TIMED BEATS: only {len(beats)} beats for {dur}s clip (use >= {req_beats} beats).")

    vis = " ".join(s for p, s in iter_json_strings(obj) if not _exempt(p, CANON.get("video_craft", {}).get("exempt_fields", ["negative_prompt"])))
    lh = _lineup_hits(vis)
    if lh:
        warnings.append(f"{label} LINEUP RISK: {', '.join(lh[:4])} — stage with viewpoint, task, target, unequal "
                        f"depth/height, useful occlusion and a motion path instead.")
    tleaks = _v75_template_leaks(vis)
    if tleaks:
        errors.append(f"{label} TEMPLATE LEAK: unfilled placeholder(s) {', '.join(tleaks[:4])} — replace with real scene content before rendering.")
    ltoks = _v75_legacy_tokens(vis)
    if ltoks:
        warnings.append(f"{label} LEGACY TOKEN: obsolete token(s) {', '.join(ltoks[:4])} — remove legacy SD/MJ syntax on modern video models.")
    warnings.extend(_v75_check_flat_voice(label, obj))
    e_risk, w_risk = _v76_check_video_render_risks(label, obj, vis, dur)
    errors.extend(e_risk)
    warnings.extend(w_risk)
    return errors, warnings


def _v76_check_map_and_eye(label: str, positive_text: str, full_text: str) -> list[str]:
    """v7.6 EP_07 render post-mortem guards: real-world Earth map & glowing demon-red human eyes."""
    cfg = CANON.get("video_render_qc_v76", {})
    warnings: list[str] = []
    pos = positive_text or ""
    low_full = (full_text or "").lower()
    map_hit = None
    for pat in cfg.get("map_risk_patterns", []):
        m = re.search(pat, pos, re.I)
        if m:
            map_hit = m.group(0)
            break
    if map_hit:
        quals = cfg.get("map_safe_qualifiers", [])
        if not any(q.lower() in low_full for q in quals):
            warnings.append(
                f"{label} REAL-EARTH MAP RISK: mentions '{map_hit}' without fictional/non-Earth qualifier — "
                f"add 'abstract fictional geometric sector grid, no real-world Earth continents' to prevent Africa/Europe satellite maps (EP_07/068)."
            )
    for pat in cfg.get("glowing_eye_patterns", []):
        m = re.search(pat, pos, re.I)
        if m:
            warnings.append(
                f"{label} GLOWING EYE RISK: '{m.group(0)}' can turn human irises into glowing demon/cyborg LEDs (EP_07/045, 068) — "
                f"describe light reflected across the cheek/brow and keep human irises natural matte."
            )
            break
    return warnings


def _v76_check_video_render_risks(label: str, obj: dict, vis: str, dur: float | None) -> tuple[list[str], list[str]]:
    """v7.6/v7.8 render post-mortem guards for v7 video JSON: dialogue rate, tail margin, real-Earth map, glowing eyes."""
    full_txt = vis + " " + str(obj.get("negative_prompt", ""))
    warnings = _v76_check_map_and_eye(label, vis, full_txt)
    errors: list[str] = []
    dlg = obj.get("dialogue")
    if isinstance(dlg, dict):
        speech = str(dlg.get("speech", "")).strip()
        lip = str(dlg.get("lip_sync", "")).strip()
        e_dlg, w_dlg = _audit_dialogue_pacing(label, speech, lip, dur)
        errors.extend(e_dlg)
        warnings.extend(w_dlg)
    return errors, warnings


def _id_body(u) -> str:
    nl = u.text.find("\n")
    return u.text[nl + 1:] if nl != -1 else ""


def check_id_image_units(units, hard_cap: int = 2400) -> tuple[list[str], list[str]]:
    """v7.0 `ID |` image prompts: Mode 4A (`007 |`) and Storyboard Pha I keyframes (`001a |`)."""
    errors: list[str] = []
    warnings: list[str] = []
    imgs = [u for u in units if u.kind in ("Image", "Keyframe") and ID_HEADER_RE.match(u.text)]
    if not imgs:
        return errors, warnings
    lock_phrase = CANON.get("grids", {}).get("cell_lock_phrase", "Single full frame from this cell, no 3x3 grid.")
    longest = (0, "")
    refs: dict[str, list[str]] = {}
    rooted: set[str] = set()  # keyframes that re-anchor on root @char_/@env_/@veh_ tags restart the chain
    for u in imgs:
        body = _id_body(u).strip()
        lab = f"[{u.kind} {u.uid}]"
        n = len(body)
        longest = max(longest, (n, u.uid))
        if n >= 4000:
            errors.append(f"{lab} CRITICAL OVERFLOW: {n} chars (>= 4,000 Flow hard limit)!")
        elif n > hard_cap:
            errors.append(f"{lab} EXCEEDS COMPACT CAP: {n} chars (limit < {hard_cap} chars). Use COMPACT_ANCHOR.")
        elif n > 2200:
            warnings.append(f"{lab} Near cap: {n} chars (safe < {hard_cap}).")
        low = body.lower()
        if any(k in low for k in ["sub_2", "front windshield", "hood-mount", "from the hood looking"]):
            bg = re.search(r"background:\s*([^\.\n]+)", body, flags=re.IGNORECASE)
            if bg and any(w in bg.group(1).lower() for w in ["ahead", "approaching", "in front of the car", "destination ahead"]):
                errors.append(f"{lab} 3-POINT OPTICAL AXIS VIOLATION: Front-windshield view cannot have forward destination "
                              f"('{bg.group(1).strip()}') in Background!")
        errors.extend(scan_banned_words(body, f"{u.uid} Image"))
        errors.extend(scan_flow_filter(body, f"{u.uid} Image"))
        m_props = re.search(r"\*\*Props:\*\*\s*(.*?)(?=\*\*[A-Z][A-Za-z ]+:\*\*|$)", body)
        if m_props:
            prop_nums = list(dict.fromkeys(re.findall(r"#(\d+)\b", m_props.group(1))))
            if len(prop_nums) >= 5:
                warnings.append(
                    f"{lab} PROP GRID LEAK RISK: Props field lists {len(prop_nums)} items (#{', #'.join(prop_nums)}) "
                    f"— confirm every listed prop is actually visible in this exact frame (never copy act-wide prop lists)."
                )
        positive = re.split(r"\*\*Negative Prompt:\*\*|Negative Prompt:", body)[0]
        lh = _lineup_hits(positive)
        if lh:
            warnings.append(f"{lab} LINEUP RISK: {', '.join(lh[:4])} outside the negative prompt — build the shot from "
                            f"viewpoint, task, target, unequal depth/height, useful occlusion and motion path.")
        no_trace_body = re.sub(r"^\(KB re-read:[^)]*\)\s*", "", body)
        errors.extend(_fww_check_truncation_and_viet(lab, no_trace_body, "Image Prompt"))
        tleaks = _v75_template_leaks(positive)
        if tleaks:
            errors.append(f"{lab} TEMPLATE LEAK: unfilled placeholder(s) {', '.join(tleaks[:4])} — fill all template slots before rendering.")
        ltoks = _v75_legacy_tokens(positive)
        if ltoks:
            warnings.append(f"{lab} LEGACY TOKEN: obsolete token(s) {', '.join(ltoks[:4])} — remove legacy SD/MJ tags.")
        fc = _v75_framing_conflict_hit(positive)
        if fc:
            warnings.append(f"{lab} FRAMING CONFLICT: mixes '{fc[0]}' with macro facial cue '{fc[1]}' — remove eye/pore macro cues in wide shots.")
        cells = [int(c) for c in CELL_RE.findall(body)]
        if cells:
            bad = sorted({c for c in cells if not 1 <= c <= 9})
            if bad:
                errors.append(f"{lab} GRID CELL: cell {bad} out of range (3x3 grid cells are 1–9, row-major).")
            if "single full frame" not in low and "single full-frame" not in low:
                warnings.append(f"{lab} GRID LOCK: a 3x3 cell is referenced — add \"{lock_phrase}\"")
        refs[u.uid] = [t for t in SCENE_REF_RE.findall(body)]
        if u.kind == "Keyframe" and any(t.lower().startswith(("char_", "env_", "veh_", "creature_", "unit_")) for t in TAG_RE.findall(body)):
            rooted.add(u.uid)
    # chain depth: steps from the root anchor (frames/scenes not in this file count as roots)
    memo: dict[str, int] = {}

    def depth(uid: str, stack: tuple = ()) -> int:
        if uid in memo:
            return memo[uid]
        if uid in stack or uid not in refs or uid in rooted:
            return 0
        ds = [depth(t, stack + (uid,)) + 1 for t in refs[uid]]
        memo[uid] = max(ds) if ds else 0
        return memo[uid]

    max_d = CANON.get("storyboard", {}).get("max_chain_depth", 2)
    for u in imgs:
        d = depth(u.uid)
        if d > max_d:
            msg = (f"[{u.kind} {u.uid}] {{code}} (depth {d} > {max_d}): continuity chain {u.uid} -> "
                   f"{', '.join('@' + t for t in refs[u.uid])}. Re-anchor on the root @char_/@env_ tags plus the clip's first frame.")
            if u.kind == "Keyframe":
                warnings.append(msg.format(code="CHAIN DEPTH"))
            else:
                errors.append(msg.format(code="ANTI-DAISY-CHAIN VIOLATION"))
    print(f"Audited {len(imgs)} v7 `ID |` image prompts. Max length: {longest[1]} ({longest[0]} chars).")
    return errors, warnings


def check_storyboard_budget(units) -> tuple[list[str], list[str]]:
    """Pha I frame budget per clip: no 2-frame clips, avg 2.5–3.0, <= 10% heavy (5–7) clips, max 7."""
    sb = CANON.get("storyboard", {})
    per: dict[str, list[str]] = {}
    for u in units:
        if u.kind == "Keyframe":
            per.setdefault(u.uid[:-1], []).append(u.uid)
    if not per:
        return [], []
    errors: list[str] = []
    warnings: list[str] = []
    mx = sb.get("max_refs_per_generation", 7)
    for clip, fr in sorted(per.items()):
        if len(fr) in sb.get("banned_frame_counts", [2]):
            errors.append(f"[Clip {clip}] STORYBOARD 2-FRAME: {', '.join(fr)} — use 3+ frames (or 1 for a single continuous shot).")
        if len(fr) > mx:
            errors.append(f"[Clip {clip}] @REF LIMIT: {len(fr)} storyboard frames (video tool max {mx}).")
    counts = [len(v) for v in per.values()]
    avg = sum(counts) / len(counts)
    lo, hi = sb.get("target_avg_frames_per_clip", [2.5, 3.0])
    h_lo, h_hi = sb.get("heavy_frames", [5, 7])
    heavy = [c for c, v in per.items() if h_lo <= len(v) <= h_hi]
    singles = [c for c, v in per.items() if len(v) == 1]
    if not lo - 1e-9 <= avg <= hi + 1e-9:
        warnings.append(f"STORYBOARD BUDGET: average {avg:.2f} frames/clip over {len(per)} clips (target {lo}–{hi}).")
    if len(heavy) > sb.get("heavy_max_ratio", 0.10) * len(per) + 1e-9:
        warnings.append(f"STORYBOARD BUDGET: {len(heavy)} heavy clips with {h_lo}–{h_hi} frames "
                        f"({len(heavy) / len(per):.0%} > {sb.get('heavy_max_ratio', 0.10):.0%}): {', '.join(heavy[:8])}.")
    if singles:
        warnings.append(f"STORYBOARD BUDGET: {len(singles)} single-frame clips ({', '.join(singles[:8])}) — allowed only for "
                        f"one continuous shot.")
    print(f"Storyboard budget: {sum(counts)} frames / {len(per)} clips = {avg:.2f} avg; heavy {len(heavy)}; singles {len(singles)}.")
    return errors, warnings


def check_using_v7(content: str) -> list[str]:
    n = len(re.findall(r"@using_\d{3}", content))
    return [f"USING TAG: {n} x @using_NNN — removed in v7.0; reference the earlier scene/keyframe directly "
            f"(@006, @046, @001a). `fww_autopilot.py heal` converts them."] if n else []


GRID_TOKEN_RE = re.compile(r"\b((?:env|veh)_[a-z0-9_]*[a-z0-9])\b[^\w\n]{0,6}(?:panel\s*)?(sub_(\d)|cell[\s_]*(\d+))", re.I)


def check_grid(content: str, registry: Registry) -> list[str]:
    """Registry 'Grid' column (v7.0): 3x3 assets use cell 1–9, 2x2 assets use sub_1..sub_4."""
    errors: list[str] = []
    seen: set[tuple[str, str]] = set()
    for m in GRID_TOKEN_RE.finditer(content):
        code = m.group(1).lower()
        row = registry.by_code.get(code)
        if not row or not row.grid:
            continue
        tok = norm_panel(m.group(2))
        if (code, tok) in seen:
            continue
        seen.add((code, tok))
        if row.grid == "3x3" and tok.startswith("sub_"):
            errors.append(f"GRID MISMATCH: {code} is a 3x3 sheet — write 'cell 1–9', not '{tok}'.")
        elif row.grid == "2x2" and tok.startswith("cell"):
            errors.append(f"GRID MISMATCH: {code} is a 2x2 sheet — write 'sub_1..sub_4', not '{tok}'.")
        elif row.grid == "2x2" and m.group(3) and not 1 <= int(m.group(3)) <= 4:
            errors.append(f"GRID CELL: {code} {tok} out of range (2x2 = sub_1..sub_4).")
        elif row.grid == "3x3" and m.group(4) and not 1 <= int(m.group(4)) <= 9:
            errors.append(f"GRID CELL: {code} {tok} out of range (3x3 = cell 1–9).")
    return errors


def _kb_action_words_and_silent(card_text: str) -> tuple[int, bool]:
    """Extract word count of the narrative/action line(s) and whether the KB card has no spoken dialogue."""
    action_lines = []
    silent = False
    for line in card_text.splitlines():
        low = line.lower()
        if any(k in low for k in ("hành động", "diễn biến", "action", "nội dung")):
            cleaned = re.sub(r"^\s*[-*]\s*\*\*[^*]+\*\*\s*", "", line).strip()
            action_lines.append(cleaned)
        if any(k in low for k in ("thoại", "dialogue", "speech")):
            if any(k in low for k in ("không thoại", "no spoken", "silent", "tiếng còi", "tiếng nổ")):
                silent = True
    if not action_lines:
        # fallback: use non-header lines excluding location/dialogue headers
        body = [l for l in card_text.splitlines()[1:] if not any(k in l.lower() for k in ("bối cảnh", "thoại", "timecode"))]
        action_lines = body
    words = len(" ".join(action_lines).split())
    return words, silent


def audit_edit_plan(
    content: str,
    kb_cards: dict | None,
    song_sheet_text: str | None = None,
    beat_map_data: dict | None = None,
) -> tuple[list[str], list[str]]:
    """edit_plan.json: clips mapped onto source script IDs (+ Kid-song song_sheet/beat_map sync)."""
    errors: list[str] = []
    warnings: list[str] = []
    try:
        data = json.loads(content)
    except json.JSONDecodeError as e:
        return [f"EDIT PLAN: JSON PARSE {e.msg} (line {e.lineno}, col {e.colno})."], []
    clips = data.get("clips") if isinstance(data, dict) else None
    if not isinstance(clips, list) or not clips:
        return ["EDIT PLAN: top-level 'clips' list is missing or empty."], []
    req = CANON.get("edit_plan", {}).get("clip_required_keys", [])
    allowed = CANON.get("timed_beats", {}).get("clip_seconds_allowed", [10, 15])
    used: dict[str, list[str]] = {}
    clip_durs: list[tuple[str, float]] = []
    total = 0.0
    for i, c in enumerate(clips, 1):
        if not isinstance(c, dict):
            errors.append(f"EDIT PLAN: clip #{i} is not an object.")
            continue
        cid = str(c.get("clip_id", f"#{i}"))
        miss = [k for k in req if k not in c]
        if miss:
            errors.append(f"EDIT PLAN: clip {cid} missing {', '.join(miss)}.")
        d, sd, dl = _num(c.get("duration_seconds")), _num(c.get("source_duration_seconds")), c.get("delta_seconds")
        if d is not None:
            total += d
            clip_durs.append((cid, d))
            if all(abs(d - a) > 0.05 for a in allowed):
                warnings.append(f"EDIT PLAN: clip {cid} lasts {d}s (allowed {allowed}).")
        if d is not None and sd is not None and isinstance(dl, (int, float)) and abs((d - sd) - dl) > 0.05:
            errors.append(f"EDIT PLAN: clip {cid} delta_seconds {dl} != duration {d} - source {sd}.")
        for sc in c.get("source_scenes", []) or []:
            used.setdefault(str(sc), []).append(cid)
    for sc, cl in sorted(used.items()):
        if len(cl) > 1:
            warnings.append(f"EDIT PLAN: source scene {sc} is split across clips {cl} — confirm intentional.")
    if kb_cards:
        missing = [s for s in sorted(kb_cards) if s not in used]
        if missing:
            errors.append(f"EDIT PLAN: source scenes not mapped to any clip: {', '.join(missing[:20])}"
                          f"{'…' if len(missing) > 20 else ''} (never drop source data silently).")
        unknown = [s for s in used if s not in kb_cards]
        if unknown:
            errors.append(f"EDIT PLAN: unknown source scene ids {unknown[:10]} (keep the original script IDs).")
    # v7.4: Credit-Guard checks on edit_plan
    warnings += _check_duration_monoculture(clip_durs, "edit_plan.json")
    if kb_cards:
        ce = CANON.get("credit_efficiency_v74", {})
        max_w = ce.get("merge_candidate_max_kb_action_words", 30)
        min_streak = ce.get("merge_candidate_min_streak", 2)
        streak: list[tuple[str, str]] = []
        def _flush_streak():
            if len(streak) >= min_streak:
                ids = ", ".join(x[0] for x in streak)
                env_name = streak[0][1]
                warnings.append(
                    f"CREDIT WASTE MERGE: consecutive thin silent 15s clips [{ids}] share @{env_name} "
                    f"(<{max_w} KB action words each) — merge into one 10s/15s clip or downgrade to 10s to save AI credits."
                )
        for c in clips:
            if not isinstance(c, dict):
                _flush_streak(); streak = []; continue
            cid = str(c.get("clip_id", ""))
            d = _num(c.get("duration_seconds"))
            srcs = [str(x) for x in (c.get("source_scenes") or [])]
            if d is not None and d >= 14.9 and len(srcs) == 1 and srcs[0] in kb_cards:
                card = kb_cards[srcs[0]]
                w_cnt, is_silent = _kb_action_words_and_silent(card.text)
                if card.env and is_silent and w_cnt < max_w:
                    if streak and streak[-1][1] != card.env:
                        _flush_streak()
                        streak = []
                    streak.append((cid, card.env))
                    continue
            _flush_streak()
            streak = []
        _flush_streak()

    # Kid-song Music-First checks (song_sheet_XX.md & beat_map_XX.json)
    if song_sheet_text:
        ss = parse_song_sheet(song_sheet_text)
        dec_dur = ss.get("declared_total_seconds")
        sec_dur = ss.get("section_duration_sum")
        if dec_dur is not None and abs(total - dec_dur) > 1.0:
            errors.append(
                f"KS SONG DURATION SYNC: edit_plan.json total is {total:.1f}s != song_sheet declared duration {dec_dur:.1f}s "
                f"(delta {total - dec_dur:+.1f}s)."
            )
        if sec_dur and abs(total - sec_dur) > 1.0 and (dec_dur is None or abs(sec_dur - dec_dur) <= 1.0):
            errors.append(
                f"KS SONG DURATION SYNC: edit_plan.json total is {total:.1f}s != sum of song_sheet sections {sec_dur:.1f}s "
                f"(delta {total - sec_dur:+.1f}s)."
            )
        sc_map = ss.get("scene_to_section") or {}
        if sc_map:
            for c in clips:
                if not isinstance(c, dict):
                    continue
                cid = str(c.get("clip_id", ""))
                srcs = [str(x) for x in (c.get("source_scenes") or [])]
                if len(srcs) > 1:
                    spanned = []
                    for sc in srcs:
                        sec_lbl = sc_map.get(sc)
                        if sec_lbl and sec_lbl not in spanned:
                            spanned.append(sec_lbl)
                    if len(spanned) > 1:
                        errors.append(
                            f"KS SECTION BOUNDARY: clip {cid} (scenes {srcs}) straddles multiple musical sections "
                            f"{spanned} — split clip at the section boundary."
                        )
    if isinstance(beat_map_data, dict):
        bm_dur = _num(beat_map_data.get("duration_seconds"))
        if bm_dur is not None and abs(total - bm_dur) > 1.0:
            errors.append(
                f"KS BEAT-MAP SYNC: edit_plan.json total is {total:.1f}s != beat_map audio duration {bm_dur:.1f}s "
                f"(delta {total - bm_dur:+.1f}s)."
            )
        # v7.9 beat lock: every cut (clip boundary) should land on a downbeat (or at least a beat)
        grid = [float(x) for x in (beat_map_data.get("downbeats") or beat_map_data.get("beats") or [])]
        tol = float((CANON.get("music_first") or {}).get("beat_lock_tolerance_sec", 0.12))
        if grid:
            t_acc, off = 0.0, []
            for c in clips[:-1]:
                if not isinstance(c, dict):
                    continue
                t_acc += _num(c.get("duration_seconds")) or 0.0
                near = min(grid, key=lambda g: abs(g - t_acc))
                if abs(near - t_acc) > tol:
                    off.append(f"{c.get('clip_id')}@{t_acc:.2f}s(Δ{t_acc - near:+.2f})")
            if off:
                warnings.append(f"KS BEAT LOCK: {len(off)} cut(s) miss the downbeat grid by > {tol}s: {', '.join(off[:8])} "
                                f"— run `python -m audio_tools retime` (studio_core) to snap clips to bars.")
    for c in clips:
        if isinstance(c, dict) and c.get("render_seconds") is not None:
            rs, ds_ = _num(c.get("render_seconds")), _num(c.get("duration_seconds"))
            if rs is not None and ds_ is not None and rs + 1e-6 < ds_:
                errors.append(f"EDIT PLAN RENDER: clip {c.get('clip_id')} render_seconds {rs}s < timeline duration {ds_}s "
                              f"(a clip can be trimmed, never stretched).")
    if CANON.get("project_code") == "KS" and used:
        asl_rng = (CANON.get("cinematography_and_storytelling_v2") or {}).get("asl_pacing_seconds", {}).get("kids_song_16x9")
        if isinstance(asl_rng, list) and len(asl_rng) == 2 and len(used) > 0:
            asl = total / len(used)
            if asl < float(asl_rng[0]) - 1e-6 or asl > float(asl_rng[1]) + 1e-6:
                warnings.append(
                    f"KS ASL PACING: average scene duration is {asl:.2f}s ({total:.0f}s / {len(used)} scenes), "
                    f"outside canon target {asl_rng[0]}–{asl_rng[1]}s."
                )

    print(f"Audited edit plan: {len(clips)} clips, {total:.0f}s total, {len(used)} source scenes mapped.")
    return errors, warnings


# ===========================================================================
# v7.1 — Remake Film lessons: continuity ledger & MD/JSON sync (project_lock §4.25, output_formats §12)
# ===========================================================================
def _norm_header(h: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", h.lower()).strip()


def audit_ledger(content: str, kb_cards: dict | None) -> tuple[list[str], list[str]]:
    """continuity_ledger_XX.md: one row per scene/clip; props+hand, body marks+side, count real/visible."""
    cl = CANON.get("continuity_ledger", {})
    cols = cl.get("columns", [])
    want = [_norm_header(c["header"]) for c in cols]
    keys = [c["key"] for c in cols]
    empty = {e.lower() for e in cl.get("empty_tokens", ["—", "-", "none", "n/a"])}
    hand_rx = re.compile(cl.get("hand_pattern", r"\b(left|right|both)\b"), re.I)
    side_rx = re.compile(cl.get("side_pattern", r"\b(left|right)\b"), re.I)
    occ_rx = re.compile(cl.get("occlusion_pattern", r"\b(hidden|occluded)\b"), re.I)
    errors: list[str] = []
    warnings: list[str] = []
    header_idx = None
    rows: list[tuple[int, list[str]]] = []
    for ln_no, line in enumerate(content.splitlines(), 1):
        st = line.strip()
        if not st.startswith("|"):
            continue
        cells = [c.strip() for c in st.strip("|").split("|")]
        if header_idx is None:
            normed = [_norm_header(c) for c in cells]
            if all(w in normed for w in want):
                header_idx = [normed.index(w) for w in want]
            continue
        if set("".join(cells)) <= set(":- "):
            continue
        rows.append((ln_no, cells))
    if header_idx is None:
        return [f"LEDGER FORMAT: table header must contain the columns {[c['header'] for c in cols]}."], []
    seen: dict[str, int] = {}
    for ln_no, cells in rows:
        rec = {k: (cells[i] if i < len(cells) else "") for k, i in zip(keys, header_idx)}
        rid = rec["id"].strip("*` ")
        lab = f"[Ledger {rid or '?'} @line {ln_no}]"
        if not re.fullmatch(r"\d{3}[A-Z]?(?:-\d{3}[A-Z]?)?", rid):
            errors.append(f"{lab} LEDGER FORMAT: ID must be a scene/clip id like 001, 104A or 054-056.")
            continue
        if rid in seen:
            errors.append(f"{lab} LEDGER FORMAT: duplicate row (first at line {seen[rid]}).")
        seen[rid] = ln_no
        for k in keys[1:]:
            if not rec[k].strip():
                errors.append(f"{lab} LEDGER CELL: '{k}' is empty — write '—' when nothing applies.")
        props, body, count, change = rec["props"], rec["body"], rec["count"], rec["change"]
        if props.strip().lower() not in empty and props.strip() and not hand_rx.search(props):
            warnings.append(f"{lab} LEDGER HAND: props '{props[:40]}' do not say which hand holds them (left/right/both/stowed).")
        if body.strip().lower() not in empty and body.strip() and not side_rx.search(body):
            warnings.append(f"{lab} LEDGER SIDE: body marks '{body[:40]}' do not say which side (left/right/centre).")
        if count.strip().lower() not in empty and count.strip():
            nums = re.findall(r"(\d+)\s*/\s*(\d+)", count)
            if not nums:
                errors.append(f"{lab} LEDGER COUNT: '{count[:30]}' must be 'real/visible' pairs, e.g. 'eggs 5/3'.")
            for real, vis in nums:
                if int(vis) > int(real):
                    errors.append(f"{lab} LEDGER COUNT: visible {vis} > real {real}.")
                elif int(vis) < int(real) and not occ_rx.search(change + " " + count):
                    warnings.append(f"{lab} LEDGER OCCLUSION: only {vis}/{real} visible — say why (hidden, occluded, off-frame).")
        errors.extend(scan_banned_words(" ".join(rec.values()), f"Ledger {rid}"))
    if kb_cards:
        covered: set[str] = set()
        for rid in seen:
            m = re.fullmatch(r"(\d{3})(?:[A-Z]?)(?:-(\d{3})[A-Z]?)?", rid)
            if m:
                a, b = int(m.group(1)), int(m.group(2) or m.group(1))
                covered.update(f"{x:03d}" for x in range(a, b + 1))
        missing = [s for s in sorted(kb_cards) if s not in covered]
        if missing:
            errors.append(f"LEDGER COVERAGE: kb scenes without a ledger row: {', '.join(missing[:20])}{'…' if len(missing) > 20 else ''}.")
    print(f"Audited continuity ledger: {len(seen)} rows.")
    return errors, warnings


def _objects_by_id(content: str) -> tuple[dict[str, object], list[str]]:
    """Map scene/clip id -> JSON object from a .md (fenced or `ID |` blocks, several objects per fence allowed) or .json."""
    out: dict[str, object] = {}
    problems: list[str] = []
    dec = json.JSONDecoder()

    def add(key: str, obj) -> None:
        m = re.match(r"scene_(.+)_video$", key)
        k = m.group(1) if m else key
        if k in out:
            problems.append(f"SYNC DUPLICATE: id {k} appears twice in one file.")
        out[k] = obj

    def take(parsed, label) -> None:
        if label and isinstance(parsed, dict):
            add(label, parsed)
        elif isinstance(parsed, dict) and any(re.match(r"scene_.*_video$", k) for k in parsed):
            for k, v in parsed.items():
                if re.match(r"scene_.*_video$", k):
                    add(k, v)
        elif isinstance(parsed, list):
            for i, v in enumerate(parsed):
                if isinstance(v, dict) and len(v) == 1 and re.match(r"scene_.*_video$", next(iter(v))):
                    k = next(iter(v))
                    add(k, v[k])
                else:
                    add(f"item{i}", v)
        elif isinstance(parsed, dict):
            add("block", parsed)

    for line_no, raw, label in json_blocks(content):
        pos, raw_s = 0, raw
        while True:
            while pos < len(raw_s) and raw_s[pos].isspace():
                pos += 1
            if pos >= len(raw_s):
                break
            try:
                parsed, end = dec.raw_decode(raw_s, pos)
            except json.JSONDecodeError as e:
                problems.append(f"SYNC PARSE: block @line {line_no}: {e.msg}.")
                break
            take(parsed, label)
            pos = end
            if label:
                break
    return out, problems


def _first_diff(a, b, path: str = "") -> str | None:
    if type(a) is not type(b):
        return path or "(root)"
    if isinstance(a, dict):
        for k in list(a) + [k for k in b if k not in a]:
            if k not in a or k not in b:
                return f"{path}.{k}" if path else k
            d = _first_diff(a[k], b[k], f"{path}.{k}" if path else k)
            if d:
                return d
        return None
    if isinstance(a, list):
        if len(a) != len(b):
            return f"{path} (length {len(a)} vs {len(b)})"
        for i, (x, y) in enumerate(zip(a, b)):
            d = _first_diff(x, y, f"{path}[{i}]")
            if d:
                return d
        return None
    return None if a == b else (path or "(root)")


def audit_sync(content: str, other_path: Path) -> tuple[list[str], list[str]]:
    """Two exports of the same prompts (e.g. direct_video_XX.md vs .json) must hold identical objects per id."""
    a, pa = _objects_by_id(content)
    b, pb = _objects_by_id(other_path.read_text(encoding="utf-8"))
    errors = pa + [p.replace("SYNC", "SYNC (against)") for p in pb]
    only_a = sorted(set(a) - set(b))
    only_b = sorted(set(b) - set(a))
    if only_a:
        errors.append(f"SYNC MISSING: ids only in --file: {', '.join(only_a[:20])}")
    if only_b:
        errors.append(f"SYNC MISSING: ids only in --against: {', '.join(only_b[:20])}")
    mx = CANON.get("sync", {}).get("max_report", 20)
    diffs = [(k, _first_diff(a[k], b[k])) for k in sorted(set(a) & set(b))]
    diffs = [(k, d) for k, d in diffs if d]
    for k, d in diffs[:mx]:
        errors.append(f"[{k}] SYNC MISMATCH: first difference at '{d}'.")
    if len(diffs) > mx:
        errors.append(f"SYNC MISMATCH: {len(diffs) - mx} more differing ids.")
    print(f"Sync check: {len(a)} ids in file, {len(b)} ids in {other_path.name}, {len(set(a) & set(b)) - len(diffs)} identical.")
    return errors, []


# ===========================================================================
# v7.2 — Storyboard sheet: one multi-panel image per clip (project_lock §4.28, storyboard_video_agent §2)
# ===========================================================================
_NUM_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9}


def _word_num(w: str) -> int | None:
    w = w.lower()
    return int(w) if w.isdigit() else _NUM_WORDS.get(w)


CAPTION_RE = re.compile(r"[\"“]?(\d{2})\s*[·\-:|]?\s*[\"“]?(\d+(?:\.\d+)?)\s*[–\-—]\s*(\d+(?:\.\d+)?)\s*s\b")


def check_sheet_units(units, ep_id: str) -> tuple[list[str], list[str]]:
    """`001sb |` storyboard-sheet prompts: panel count, contiguous captions, fresh generation, reference roles."""
    cfg = CANON.get("storyboard_sheet", {})
    req = cfg.get("required_phrases", {})
    errors: list[str] = []
    warnings: list[str] = []
    sheets = [u for u in units if u.kind == "Sheet"]
    for u in sheets:
        body = _id_body(u).strip()
        lab = f"[Sheet {u.uid}]"
        if len(body) > cfg.get("soft_cap_chars", 6000):
            warnings.append(f"{lab} SHEET LENGTH: {len(body)} chars — keep the sheet prompt focused (< {cfg.get('soft_cap_chars', 6000)}).")
        m = re.search(req.get("panels", r"exactly\s+(\w+)\s+panels"), body, re.I)
        n = _word_num(m.group(1)) if m else None
        lo, hi = cfg.get("min_panels", 3), cfg.get("max_panels", 6)
        if n is None:
            errors.append(f"{lab} SHEET PANELS: state 'ONE storyboard sheet with EXACTLY N panels' (N = {lo}–{hi}).")
        elif not lo <= n <= hi:
            errors.append(f"{lab} SHEET PANELS: {n} panels (allowed {lo}–{hi}).")
        caps = [(int(a), float(b), float(c)) for a, b, c in CAPTION_RE.findall(body)]
        seen, uniq = set(), []
        for cp in caps:
            if cp[0] not in seen:
                seen.add(cp[0])
                uniq.append(cp)
        if not uniq:
            errors.append(f"{lab} SHEET CAPTIONS: no panel captions like '01 · 00–03s' (outside each frame, contiguous 0 → duration).")
        else:
            if n is not None and len(uniq) != n:
                errors.append(f"{lab} SHEET CAPTIONS: {len(uniq)} captions for {n} panels.")
            cursor = 0.0
            for i, (num, a, b) in enumerate(uniq, 1):
                if num != i:
                    errors.append(f"{lab} SHEET CAPTIONS: caption {num:02d} out of order (expected {i:02d}).")
                    break
                if abs(a - cursor) > 0.05 or b <= a:
                    errors.append(f"{lab} SHEET CAPTIONS: panel {num:02d} spans {a}–{b}s but should start at {cursor}s.")
                    break
                cursor = b
            else:
                allowed = CANON.get("timed_beats", {}).get("clip_seconds_allowed", [10, 15])
                if all(abs(cursor - x) > 0.05 for x in allowed):
                    warnings.append(f"{lab} CLIP LENGTH: captions end at {cursor}s — clips are {' or '.join(str(x) + 's' for x in allowed)}.")
        if not re.search(req.get("fresh", r"brand[\s-]+new"), body, re.I):
            errors.append(f"{lab} SHEET FRESH: say it is a brand-new image from the references only — never edit or trace an earlier storyboard.")
        if not re.search(req.get("refs_role", r"image\s*1"), body, re.I):
            errors.append(f"{lab} SHEET REFS ROLE: name the role of each input image (image1 = Ben identity, image2 = set …).")
        sm = re.search(req.get("shots", r"key moments within (\w+) shots?"), body, re.I)
        k = _word_num(sm.group(1)) if sm else None
        if k is None:
            errors.append(f"{lab} SHEET SHOTS: state 'N key moments within K shots' (panels are not cuts; K <= {cfg.get('max_shots', 3)}).")
        elif k > cfg.get("max_shots", 3):
            errors.append(f"{lab} SHEET SHOTS: {k} shots (max {cfg.get('max_shots', 3)} per clip).")
        if not re.search(req.get("no_text", "no text"), body, re.I):
            warnings.append(f"{lab} SHEET TEXT: keep captions outside the frames and forbid text inside the picture area.")
        pos_body = re.split(r"Negative Prompt:", body)[0]
        lh = _lineup_hits(pos_body)
        if lh:
            warnings.append(f"{lab} LINEUP RISK: {', '.join(lh[:4])} — stage each panel with viewpoint, task, target, unequal depth, occlusion and motion.")
        mh = _v74_meta_hit(pos_body)
        if mh:
            errors.append(f"{lab} META LEAK: storyboard sheet uses placeholder meta-instruction '{mh}' — "
                          f"describe a concrete distinct physical action per panel, or veto/downgrade this thin clip to 10s.")
        errors.extend(_fww_check_truncation_and_viet(lab, body, "Sheet"))
        errors.extend(scan_flow_filter(body, f"{u.uid} Sheet"))
        tleaks = _v75_template_leaks(pos_body)
        if tleaks:
            errors.append(f"{lab} TEMPLATE LEAK: unfilled placeholder(s) {', '.join(tleaks[:4])} inside storyboard sheet.")
        ltoks = _v75_legacy_tokens(pos_body)
        if ltoks:
            warnings.append(f"{lab} LEGACY TOKEN: obsolete token(s) {', '.join(ltoks[:4])} inside storyboard sheet.")
        sq = _v75_square_sheet_hit(pos_body)
        if sq:
            warnings.append(f"{lab} SQUARE SHEET RISK: '{sq}' on a multi-panel storyboard sheet cramps panels and distorts anatomy — use landscape (16:9 / 21:9).")
        for p_idx, p_txt in enumerate(_v75_split_sheet_panels(pos_body), 1):
            fc = _v75_framing_conflict_hit(p_txt)
            if fc:
                warnings.append(f"{lab} FRAMING CONFLICT: panel block #{p_idx} mixes '{fc[0]}' with macro facial cue '{fc[1]}' — keep eye/pore detail for close-up panels.")
        warnings.extend(_v76_check_map_and_eye(lab, pos_body, body))
        errors.extend(scan_banned_words(body, f"{u.uid} Sheet"))
    if sheets:
        warnings += _check_late_act_fatigue([(u.uid, float(len(_id_body(u).strip()))) for u in sheets], "Storyboard Sheets")
        print(f"Audited {len(sheets)} storyboard sheet prompts.")
    return errors, warnings


def check_independent_frames(units, ep_id: str) -> tuple[list[str], list[str]]:
    # Mode 4A Tri-Keyframe (NNNa |, NNNb |, NNNc |) is restored and permitted alongside Mode 4C sheets.
    return [], []


def check_video_vs_edit_plan(
    video_items: list[tuple[str, float | None]],
    edit_plan_data: dict | None,
    kind_label: str = "Video",
) -> tuple[list[str], list[str]]:
    """Cross-check clip IDs, order, and durations between `video_XX`/`seedance` and `edit_plan.json`."""
    if not isinstance(edit_plan_data, dict) or not isinstance(edit_plan_data.get("clips"), list):
        return [], []
    errors: list[str] = []
    warnings: list[str] = []
    ep_clips = [c for c in edit_plan_data["clips"] if isinstance(c, dict) and c.get("clip_id")]
    ep_order = [str(c["clip_id"]) for c in ep_clips]
    ep_map = {str(c["clip_id"]): _num(c.get("render_seconds") if c.get("render_seconds") is not None
                                       else c.get("duration_seconds")) for c in ep_clips}
    vid_order = [cid for cid, _ in video_items]
    vid_map = {cid: d for cid, d in video_items}

    missing = [cid for cid in ep_order if cid not in vid_map]
    extra = [cid for cid in vid_order if cid not in ep_map]
    if missing:
        errors.append(
            f"EDIT PLAN SYNC ({kind_label}): clip_id(s) in edit_plan.json missing from {kind_label}: "
            f"{', '.join(missing[:15])}{'…' if len(missing) > 15 else ''}."
        )
    if extra:
        errors.append(
            f"EDIT PLAN SYNC ({kind_label}): clip_id(s) in {kind_label} not found in edit_plan.json: "
            f"{', '.join(extra[:15])}{'…' if len(extra) > 15 else ''}."
        )
    for cid in ep_order:
        if cid in vid_map and ep_map[cid] is not None and vid_map[cid] is not None:
            if abs(vid_map[cid] - ep_map[cid]) > 0.05:
                errors.append(
                    f"EDIT PLAN SYNC ({kind_label}): [{cid}] duration {vid_map[cid]}s != edit_plan {ep_map[cid]}s."
                )
    if not missing and not extra and vid_order != ep_order:
        warnings.append(f"EDIT PLAN SYNC ({kind_label}): clip order differs from edit_plan.json.")
    return errors, warnings


def _norm_spoken_words(txt: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (txt or "").lower()).strip()


def check_video_vs_thoai(
    video_objs: list[tuple[str, dict]],
    edit_plan_data: dict | None,
    thoai_text: str | None,
) -> list[str]:
    """Cross-check `video_XX.md` dialogue.speech against canonical `thoai_XX.md`."""
    if not thoai_text:
        return []
    t_map: dict[str, str] = {}
    for m in re.finditer(r"^(\d{3})\s*\|\s*(.+)$", thoai_text, re.M):
        t_map[m.group(1)] = m.group(2).strip()
    if not t_map:
        return []
    ep_src: dict[str, list[str]] = {}
    if isinstance(edit_plan_data, dict):
        for c in edit_plan_data.get("clips") or []:
            if isinstance(c, dict) and c.get("clip_id"):
                ep_src[str(c["clip_id"])] = [str(s) for s in (c.get("source_scenes") or [])]

    errors: list[str] = []
    for cid, obj in video_objs:
        dlg = obj.get("dialogue")
        if not isinstance(dlg, dict):
            continue
        sp = str(dlg.get("speech", "")).strip()
        if not sp and "lyric_cue" in dlg:
            continue  # Kid-song uses lyric_cue without thoai_XX.md
        vq = " ".join(re.findall(r'["“]([^"”]+)["”]', sp))
        if not vq and sp and not sp.lower().startswith(("no spoken", "none", "—", "-")):
            vq = re.sub(r"^(?:[A-Za-z_ ]+(?:\([^)]*\))?:\s*)", "", sp)
        srcs = ep_src.get(cid)
        if not srcs:
            parts = cid.split("-")
            if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
                srcs = [f"{n:03d}" for n in range(int(parts[0]), int(parts[1]) + 1)]
            else:
                srcs = [cid]
        t_parts: list[str] = []
        for sc in srcs:
            tl = t_map.get(sc, "")
            if not tl:
                continue
            spoken_part = re.sub(r"^[^:]+:\s*", "", tl).strip()
            if spoken_part and not re.match(r"^(?:none\b|no\s+spoken\b|\(silent\)|silent\b|—|-+)", spoken_part, re.I):
                t_parts.append(spoken_part)
        tq = " ".join(t_parts)
        nv, nt = _norm_spoken_words(vq), _norm_spoken_words(tq)
        if nv != nt:
            errors.append(
                f"[{cid}] THOAI SYNC: dialogue.speech ({nv[:45]!r}) != thoai_XX.md ({nt[:45]!r})."
            )
    return errors


def check_frames_mode_continuity(
    video_objs: list[tuple[str, dict]],
    image_ids: set[str] | None,
    kb_cards: dict | None,
    edit_plan_data: dict | None = None,
) -> tuple[list[str], list[str]]:
    """start_end_frame clips: both frames must exist as image units; same env/cell; edit_plan video_mode consistency."""
    errors: list[str] = []
    warnings: list[str] = []
    ep_modes: dict[str, str] = {}
    if isinstance(edit_plan_data, dict):
        for c in edit_plan_data.get("clips") or []:
            if isinstance(c, dict) and c.get("clip_id") and c.get("video_mode"):
                ep_modes[str(c["clip_id"])] = str(c["video_mode"]).lower()
    for cid, obj in video_objs:
        mode = video_mode_of(obj)
        if cid in ep_modes and ep_modes[cid] != mode:
            errors.append(f"[{cid}] VIDEO MODE SYNC: video_XX says '{mode}' but edit_plan.json says '{ep_modes[cid]}'.")
        if mode != "start_end_frame":
            continue
        start_f, end_f = frames_of(cid, obj)
        for f in (start_f, end_f):
            m = VIDEO_FRAME_FILE_RE.match(f)
            if not m:
                continue
            uid = m.group(1) + m.group(2)
            if image_ids is not None and uid not in image_ids:
                errors.append(f"[{cid}] FRAMES IMAGE MISSING: {f} has no `{uid} |` prompt in image_XX.md "
                              f"(end keyframes NNNe must be generated as edits of NNN.jpg before video export).")
        ms, me = VIDEO_FRAME_FILE_RE.match(start_f), VIDEO_FRAME_FILE_RE.match(end_f)
        if kb_cards and ms and me and not me.group(2):
            a, b = kb_cards.get(ms.group(1)), kb_cards.get(me.group(1))
            if a is not None and b is not None:
                env_a, env_b = getattr(a, "env", None), getattr(b, "env", None)
                if env_a and env_b and env_a != env_b:
                    errors.append(f"[{cid}] FRAMES ENV JUMP: start {start_f} is in @{env_a} but end {end_f} is in @{env_b} "
                                  f"— interpolation would morph the set; split into start_frame clips.")
                cell_a, cell_b = getattr(a, "sub", None), getattr(b, "sub", None)
                if cell_a and cell_b and cell_a != cell_b:
                    warnings.append(f"[{cid}] FRAMES CAMERA JUMP: start uses cell {cell_a}, end uses cell {cell_b} — "
                                    f"only keep start_end_frame if the camera physically travels between them.")
    return errors, warnings


def check_registry_vs_kb(registry: Registry, kb_cards: dict | None) -> list[str]:
    """Warn when tag_registry descriptions declare 'Scenes NNN–MMM' inconsistent with kb_XX.md usage."""
    if not kb_cards or not registry.rows:
        return []
    warnings: list[str] = []
    for r in registry.rows:
        m = re.search(r"\bScenes?\s+(\d{3})\s*[–\-]\s*(\d{3})\b", r.desc, flags=re.I)
        if not m:
            continue
        lo, hi = int(m.group(1)), int(m.group(2))
        used_outside = [
            sid for sid, card in sorted(kb_cards.items())
            if sid.isdigit() and not (lo <= int(sid) <= hi) and (
                r.code in card.tags or r.code == card.env or r.code == card.veh
            )
        ]
        if used_outside:
            warnings.append(
                f"[Registry {r.code}] REGISTRY SCENE RANGE STALE: desc says 'Scenes {m.group(1)}–{m.group(2)}' "
                f"but kb uses @{r.code} in scene(s) {', '.join(used_outside[:6])}."
            )
    return warnings


def audit_non_storyboard_seedance(
    content: str,
    path: Path,
    registry: Registry,
    ep_id: str,
    edit_plan_data: dict | None = None,
) -> tuple[list[str], list[str]]:
    """v7.8 Direct-from-Refs Non-Storyboard Seedance 2.0 auditor (supports single `001 |` and merged `001-002 |`)."""
    errors: list[str] = []
    warnings: list[str] = []
    blocks = re.findall(r"```text\s*\n(\d{3}(?:-\d{3})?\s*\|.*?)```", content, flags=re.S)
    if not blocks:
        blocks = [
            m.group(0).strip()
            for m in re.finditer(r"(?ms)^\d{3}(?:-\d{3})?\s*\|[ \t]*\n.*?(?=^\d{3}(?:-\d{3})?\s*\|[ \t]*(?:\n|\Z)|\Z)", content)
        ]
    if not blocks:
        return [f"NON-SB PARSE: zero `NNN |` / `NNN-NNN |` Reference2Video prompt blocks found in {path.name}."], []

    REQUIRED_SECTIONS = [
        "[Subject & Reference Locks]",
        "[Opening Frame]",
        "[Action]",
        "[Beat Timeline",
        "[Camera]",
        "[Style & Audio]",
        "[Constraints]",
    ]
    allowed_durs = CANON.get("timed_beats", {}).get("clip_seconds_allowed", [4, 6, 8, 10, 12, 15])
    max_root_refs = int(CANON.get("v7_video", {}).get("non_storyboard_max_root_refs", 6))
    action_scores: list[tuple[str, float]] = []
    parsed_items: list[tuple[str, float | None]] = []
    warm_sb_ids: list[str] = []

    for blk in blocks:
        m_id = re.match(r"^(\d{3}(?:-\d{3})?)\s*\|", blk.strip())
        cid = m_id.group(1) if m_id else "???"
        lab = f"[Non-SB {cid}]"
        m_dur = re.search(r"\b(\d+(?:\.\d+)?)-second\b", blk)
        dur = float(m_dur.group(1)) if m_dur else None
        if dur is None:
            warnings.append(f"{lab} CLIP LENGTH: missing 'N-second' duration declaration; assuming 10s for margin checks.")
            eff_dur = 10.0
        else:
            eff_dur = dur
            if all(abs(dur - a) > 0.05 for a in allowed_durs):
                warnings.append(f"{lab} CLIP LENGTH: {dur:g}s not in canon allowed {allowed_durs}.")
        parsed_items.append((cid, dur))

        for sec in REQUIRED_SECTIONS:
            if sec not in blk:
                errors.append(f"{lab} MISSING NON-SB SECTION: '{sec}' missing.")

        pos_body = re.split(r"Negative Prompt:|Avoid:", blk, maxsplit=1)[0]
        # 1. Zero storyboard/panel/grid dependency inside positive body
        if re.search(r"@\d{3}sb\b|\bmatching panel\b|\bpanel\s+0?\d\b|\bblack gutter\b|\b2x2\b", pos_body, flags=re.I):
            errors.append(f"{lab} NON-SB STORYBOARD LEAK: @NNNsb or panel/gutter/2x2 reference leaked into Direct-from-Refs video prompt.")

        # 2. Tag hygiene & registry lock inside positive body
        bad_spacing = re.findall(r"[^\s]@[a-zA-Z0-9_]+", pos_body)
        if bad_spacing:
            errors.append(f"{lab} @-SPACING VIOLATION: {', '.join(bad_spacing[:3])}")
        tags = re.findall(r"(?<=\s)@([a-zA-Z0-9_]+)", " " + pos_body)
        seen_tags: list[str] = []
        dups: list[str] = []
        for t in tags:
            full_t = "@" + t
            if full_t.lower().startswith(("@group_scale_", "@props_scale_")):
                errors.append(f"{lab} REVIEW SHEET IN VIDEO: {full_t} is review-only and must never be attached to video prompts.")
            if full_t in seen_tags and full_t not in dups:
                dups.append(full_t)
            seen_tags.append(full_t)
            if registry.codes and t not in registry.codes:
                errors.append(f"{lab} UNREGISTERED TAG: {full_t} is not in tag_registry.")
        if dups:
            errors.append(f"{lab} DUPLICATE @TAG (Rule A): {', '.join(dups)} — declare each @tag once in [Subject & Reference Locks].")
        if len(set(seen_tags)) > max_root_refs:
            errors.append(f"{lab} @REF LIMIT: {len(set(seen_tags))} root references (> {max_root_refs} Direct-from-Refs slot budget).")

        # 3. Dialogue rate (2.5 w/s) + tail margin (>= 1.2s) + 3-Force Voice
        dlg_slice = ""
        m_dlg = re.search(
            r"(?:English\s+dialogue|Dialogue|Lyric\s+cue):\s*(.*?)(?=Voice direction|Lip-sync:|\[Constraints\]|\Z)",
            pos_body,
            flags=re.I | re.S,
        )
        if m_dlg:
            dlg_slice = m_dlg.group(1).strip()
            if (
                re.match(r"^(?:none|no spoken|n/a|break|breakdown|outro|intro|instrumental)\b", dlg_slice, re.I)
                and '"' not in dlg_slice
                and "“" not in dlg_slice
            ):
                dlg_slice = ""
        lip_slice = ""
        m_lip = re.search(r"Lip-sync:\s*(.*?)(?=\[Constraints\]|\Z)", pos_body, flags=re.I | re.S)
        if m_lip:
            lip_slice = m_lip.group(1).strip()
        e_dlg, w_dlg = _audit_dialogue_pacing(lab, dlg_slice, lip_slice, eff_dur)
        errors.extend(e_dlg)
        warnings.extend(w_dlg)
        if 'English dialogue: No spoken words.' not in pos_body and "Voice direction (3-Force):" not in pos_body:
            warnings.append(f"{lab} FLAT VOICE EMOTION: add 'Voice direction (3-Force):' for spoken clips.")

        # 4. v7.5–v7.8 safety & visual locks (incl. flow_child_filter_avoid_words)
        errors.extend(_fww_check_truncation_and_viet(lab, blk, "Non-SB Block"))
        tleaks = _v75_template_leaks(pos_body)
        if tleaks:
            errors.append(f"{lab} TEMPLATE LEAK: unfilled placeholder(s) {', '.join(tleaks[:4])}.")
        warnings.extend(_v76_check_map_and_eye(lab, pos_body, blk))
        errors.extend(scan_banned_words(blk, f"Non-SB {cid}"))
        errors.extend(scan_flow_filter(blk, f"Non-SB {cid}"))
        if _warm_reaction_hit(pos_body):
            warm_sb_ids.append(cid)
        action_scores.append((cid, float(len(pos_body.split()))))

    if edit_plan_data is not None:
        ep_err, ep_warn = check_video_vs_edit_plan(parsed_items, edit_plan_data, kind_label="Non-SB Seedance")
        errors.extend(ep_err)
        warnings.extend(ep_warn)

    errors += _enforce_warm_reaction_cap(warm_sb_ids, ep_id, "Non-SB Seedance")
    warnings += _check_late_act_fatigue(action_scores, "Non-Storyboard Video Prompts")
    print(f"Audited {len(blocks)} v7.8 Non-Storyboard Direct-from-Refs Seedance 2.0 video prompts.")
    return errors, warnings


def audit_muse2_macro(content: str, registry: Registry, ep_id: str) -> tuple[list[str], list[str]]:
    """Audit Meta Muse Video 2 (`muse-video-2.0`) 20-22s multi-shot macro pack (`batches/muse2_full_20_30s_XX.md`)."""
    errors: list[str] = []
    warnings: list[str] = []
    sec_rx = re.compile(r"^##\s+(M\d{2}[a-z]?)\b[^\n]*\n(.*?)(?=^##\s+M\d{2}|\Z)", re.M | re.S)
    sections = list(sec_rx.finditer(content))
    if not sections:
        return ["MUSE2 PARSE: no `## M01` macro clip sections found."], []

    warm_shots: list[str] = []
    for m in sections:
        mid, sec_body = m.group(1), m.group(2)
        lab = f"[Muse2 {mid}]"
        ref_lines = re.findall(r"-\s*`?@([a-zA-Z0-9_]+)`?\s*→", sec_body)
        if len(ref_lines) > 9:
            errors.append(f"{lab} MUSE2 REF LIMIT: {len(ref_lines)} refs > 9 max on local muse2api.")
        bad_scale = [r for r in ref_lines if r.startswith(("props_scale_", "group_scale_"))]
        if bad_scale:
            errors.append(f"{lab} REVIEW SHEET IN VIDEO: {', '.join('@' + s for s in bad_scale)} forbidden in video prompt.")
        m_fence = re.search(r"```text\s*\n(.*?)```", sec_body, re.S)
        if not m_fence:
            errors.append(f"{lab} MUSE2 PROMPT MISSING: no fenced ```text``` block found.")
            continue
        prompt = m_fence.group(1).strip()
        if "STOP." not in prompt:
            errors.append(f"{lab} MUSE2 STOP LOCK: missing hard end-stop token 'STOP.'.")
        if re.search(r"50mm\s+reaction\s+punch-in", prompt, re.I):
            errors.append(f"{lab} REPETITIVE REACTION PUNCH-IN: mechanical '50mm reaction punch-in' boilerplate detected.")
        errors.extend(_fww_check_truncation_and_viet(lab, prompt, "Muse2 Prompt"))
        errors.extend(scan_banned_words(prompt, f"Muse2 {mid}"))
        errors.extend(scan_flow_filter(prompt, f"Muse2 {mid}"))
        # Check closed-lip lock when >= 3 human characters appear in the clip
        human_refs = [r for r in ref_lines if r.startswith("char_")]
        if len(human_refs) >= 3 and _cinema_pacing_cfg().get("require_background_lip_lock", True):
            if not re.search(r"background[^\n.]*(?:closed\s+lips?|lips?\s+(?:firmly\s+)?closed|silent)", prompt, re.I):
                errors.append(
                    f"{lab} BACKGROUND LIP LOCK: {len(human_refs)} characters referenced in room but prompt lacks explicit "
                    f"closed-lip lock for background characters."
                )
        for sh_m in re.finditer(r"^(Shot\s+\d+\s*\([^)]+\).*)$", prompt, re.M):
            sh_line = sh_m.group(1)
            if _warm_reaction_hit(sh_line):
                warm_shots.append(f"{mid}:{sh_line[:16]}")
    errors += _enforce_warm_reaction_cap(warm_shots, ep_id, "Muse2 Macro")
    print(f"Audited {len(sections)} Muse Video 2 macro clips (warm shots={len(warm_shots)}).")
    return errors, warnings


def _resolve_sibling(path: Path, explicit: str | None, candidates: list[str], disabled: bool) -> Path | None:
    if explicit:
        return Path(explicit)
    if disabled:
        return None
    for name in candidates:
        p = path.parent / name
        if p.exists():
            return p
    return None


_QC_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
_QC_CODE_FILE_RE = re.compile(r"`([^`\n]+\.(?:json|md|jpg|jpeg|png))`", re.IGNORECASE)
_QC_RANGE_RE = re.compile(r"^(.*?)(\d+)\.\.(\d+)(\.[a-z0-9]+)$", re.IGNORECASE)


def _sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _resolve_qc_evidence_path(ep_dir: Path, ref: str) -> Path | None:
    raw = ref.strip().strip("<>")
    if raw.lower().startswith("file:///"):
        cand = Path(raw[8:])
        return cand if cand.exists() else None
    if re.match(r"^https?://", raw, re.I):
        return Path(".")  # external URL, skip local check
    for base in (ep_dir, ep_dir / "qc_reports", ep_dir / "batches"):
        cand = base / raw
        if cand.exists():
            return cand
    return None


def _extract_qc_evidence_refs(content: str) -> list[str]:
    """Extract local evidence file references from qc_notes_XX.md (ignoring template placeholders & prose history)."""
    refs: list[str] = []
    # Skip historical disclaimer lines explicitly explaining old missing files
    active_lines = [
        ln for ln in content.splitlines()
        if not re.search(r"không tồn tại|did not exist|bản ghi cũ|từng tuyên bố", ln, re.IGNORECASE)
    ]
    scan_txt = "\n".join(active_lines)
    raw_hits = list(_QC_LINK_RE.findall(scan_txt)) + list(_QC_CODE_FILE_RE.findall(scan_txt))
    seen: set[str] = set()
    for item in raw_hits:
        ref = item.strip()
        if not ref or ref in seen:
            continue
        if re.search(r"(?:_XX|_NN|NNN|\*|\[|\])", ref):
            continue
        # Ignore episode script/prompt files that aren't QC evidence (unless linked explicitly)
        low = ref.lower()
        if low.startswith(("http://", "https://")):
            continue
        # Expand compact sheet range like ep40_vid_qc_1..3.jpg
        rm = _QC_RANGE_RE.match(ref)
        if rm:
            pre, a, b, ext = rm.group(1), int(rm.group(2)), int(rm.group(3)), rm.group(4)
            if 0 <= b - a <= 20:
                for idx in range(a, b + 1):
                    exp = f"{pre}{idx}{ext}"
                    if exp not in seen:
                        seen.add(exp)
                        refs.append(exp)
                continue
        seen.add(ref)
        refs.append(ref)
    return refs


def audit_qc_notes(content: str, path: Path, ep_id: str) -> tuple[list[str], list[str]]:
    """Verify QC evidence chain: referenced files exist, clip sha256 matches auto_qc JSON, human approval is complete."""
    errors: list[str] = []
    warnings: list[str] = []
    ep_dir = path.parent

    # 1. Every referenced evidence file must exist on disk
    refs = _extract_qc_evidence_refs(content)
    auto_qc_paths: list[Path] = []
    for ref in refs:
        resolved = _resolve_qc_evidence_path(ep_dir, ref)
        if resolved is None:
            errors.append(f"QC EVIDENCE MISSING: '{ref}' referenced in {path.name} does not exist on disk.")
        elif resolved.suffix.lower() == ".json" and "auto_qc" in resolved.name.lower():
            if resolved not in auto_qc_paths:
                auto_qc_paths.append(resolved)

    default_aqc = ep_dir / "qc_reports" / f"auto_qc_{ep_id}.json"
    if default_aqc.exists() and default_aqc not in auto_qc_paths:
        auto_qc_paths.append(default_aqc)

    # 2. Check sha256 hash binding between current video clips and auto_qc JSON
    claims_clean_or_approved = bool(re.search(r"USABLE_CLEAN|SIGN-OFF|100%|FINAL.*APPROVED", content, re.IGNORECASE))
    aqc_hashes_by_name: dict[str, str] = {}
    aqc_flagged_ids: set[str] = set()
    for aqc_p in auto_qc_paths:
        try:
            data = json.loads(aqc_p.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError) as exc:
            errors.append(f"QC EVIDENCE PARSE: failed to parse {aqc_p.name}: {exc}")
            continue
        for it in data.get("items") or []:
            if not isinstance(it, dict):
                continue
            fn = Path(str(it.get("file") or "")).name
            sha = str(it.get("sha256") or "").strip().lower()
            if fn and sha:
                aqc_hashes_by_name[fn] = sha
            if str(it.get("verdict") or "").startswith("FLAGGED"):
                aqc_flagged_ids.add(str(it.get("id") or fn))

    # Determine current clips from render_manifest.json or video/
    current_clips: list[tuple[str, Path]] = []
    rm_p = ep_dir / "render_manifest.json"
    if rm_p.exists():
        try:
            rm = json.loads(rm_p.read_text(encoding="utf-8"))
            for c in rm.get("clips") or []:
                fn = str(c.get("filename") or "")
                vp = ep_dir / "video" / fn
                if fn and vp.exists():
                    current_clips.append((fn, vp))
        except (json.JSONDecodeError, OSError):
            pass
    elif (ep_dir / "video").is_dir():
        for vp in sorted((ep_dir / "video").glob("*.mp4")):
            current_clips.append((vp.name, vp))

    if current_clips and auto_qc_paths:
        for fn, vp in current_clips:
            cur_sha = _sha256_file(vp)
            rec_sha = aqc_hashes_by_name.get(fn)
            if rec_sha and rec_sha != cur_sha:
                errors.append(
                    f"QC EVIDENCE HASH MISMATCH: '{fn}' on disk ({cur_sha[:12]}) != auto_qc hash ({rec_sha[:12]}). Re-run Auto-QC."
                )
            elif claims_clean_or_approved and not rec_sha:
                errors.append(
                    f"QC EVIDENCE UNVERIFIED: '{fn}' is claimed clean/approved in {path.name} but has no matching sha256 in auto_qc JSON."
                )
    elif claims_clean_or_approved and current_clips and not auto_qc_paths:
        errors.append(f"QC EVIDENCE MISSING: {path.name} claims clean/approved clips but no auto_qc_{ep_id}.json exists.")

    # 3. Validate human approval metadata if pipeline_state.json marks qc_approved=True
    st_p = ep_dir / "pipeline_state.json"
    if st_p.exists():
        try:
            st = json.loads(st_p.read_text(encoding="utf-8"))
            hc = st.get("human_checkpoints") or {}
            if hc.get("qc_approved") is True:
                rev_by = str(hc.get("qc_approved_by") or "").strip()
                rev_at = str(hc.get("qc_approved_at") or "").strip()
                reviewed = {str(x) for x in (hc.get("reviewed_ids") or [])}
                if not rev_by or not rev_at:
                    errors.append("QC APPROVAL INCOMPLETE: human_checkpoints.qc_approved=true requires qc_approved_by and qc_approved_at.")
                missing_flagged = sorted(aqc_flagged_ids - reviewed)
                if missing_flagged:
                    errors.append(
                        f"QC APPROVAL INCOMPLETE: FLAGGED item(s) not recorded in human_checkpoints.reviewed_ids: {missing_flagged[:10]}"
                    )
        except (json.JSONDecodeError, OSError):
            pass

    return errors, warnings


def check_visual_truth_phase2_gate(ep_dir: Path, ep_id: str) -> list[str]:
    """Block Phase 2 (KB) if 00_visual_truth_XX.md is a DRAFT or Checkpoint 1 is not approved."""
    errs: list[str] = []
    vt_p = ep_dir / f"00_visual_truth_{ep_id}.md"
    if vt_p.exists():
        vt_txt = vt_p.read_text(encoding="utf-8", errors="replace")
        if re.search(r"DRAFT\s*[—\-]+\s*NOT\s+APPROVED", vt_txt, re.IGNORECASE):
            errs.append(
                f"VISUAL TRUTH DRAFT: {vt_p.name} is marked DRAFT — NOT APPROVED; Checkpoint 1 approval required before Phase 2."
            )
    st_p = ep_dir / "pipeline_state.json"
    if st_p.exists():
        try:
            st = json.loads(st_p.read_text(encoding="utf-8"))
            hc = st.get("human_checkpoints")
            if isinstance(hc, dict) and hc.get("idea_and_refs_approved") is False and vt_p.exists():
                if not errs:
                    errs.append(
                        f"VISUAL TRUTH UNAPPROVED: official {vt_p.name} cannot be used while human_checkpoints.idea_and_refs_approved is false."
                    )
        except (json.JSONDecodeError, OSError):
            pass
    return errs


def run_v61(args: argparse.Namespace, content: str, path: Path, ep_id: str) -> tuple[list[str], list[str]]:
    secret_errs = scan_secret_leaks(content, path.name, CANON, legacy=POLICY_LEGACY)
    errors: list[str] = list(secret_errs)
    warnings: list[str] = []
    registry = Registry.from_file(args.registry, CANON, ep_id)
    is_registry_file = args.mode == "registry" or path.name.startswith("tag_registry")
    no_cross = bool(getattr(args, "no_cross_check", False))
    ep_plan_path = _resolve_sibling(path, getattr(args, "edit_plan", None), ["edit_plan.json"], no_cross)
    edit_plan_data = None
    if ep_plan_path and ep_plan_path.exists():
        try:
            edit_plan_data = json.loads(ep_plan_path.read_text(encoding="utf-8"))
        except Exception:
            edit_plan_data = None

    if is_registry_file:
        errors.extend(check_registry_file(content))
        kb_p = _resolve_sibling(path, args.kb, [f"kb_{ep_id}.md"], no_cross)
        if kb_p and kb_p.exists():
            reg_self = Registry.from_file(path, CANON, ep_id)
            warnings.extend(check_registry_vs_kb(reg_self, parse_kb_cards(kb_p.read_text(encoding="utf-8"))))
        return errors, warnings
    if args.mode == "sync":
        if not args.against:
            return secret_errs + ["SYNC: --mode sync needs --against <other export of the same prompts>."], []
        e_sub, w_sub = audit_sync(content, Path(args.against))
        return secret_errs + e_sub, w_sub
    if args.mode == "qc_notes" or path.name.startswith("qc_notes"):
        e_sub, w_sub = audit_qc_notes(content, path, ep_id)
        return secret_errs + e_sub, w_sub
    if args.mode == "ledger" or path.name.startswith("continuity_ledger"):
        kb_cards = parse_kb_cards(Path(args.kb).read_text(encoding="utf-8")) if args.kb else None
        e_sub, w_sub = audit_ledger(content, kb_cards)
        return secret_errs + e_sub, w_sub
    if args.mode == "edit_plan" or path.name.startswith("edit_plan"):
        kb_cards = parse_kb_cards(Path(args.kb).read_text(encoding="utf-8")) if args.kb else None
        ss_path = _resolve_sibling(path, getattr(args, "song_sheet", None), [f"song_sheet_{ep_id}.md"], no_cross)
        ss_text = ss_path.read_text(encoding="utf-8") if ss_path and ss_path.exists() else None
        bm_path = _resolve_sibling(path, None, [f"beat_map_{ep_id}.json"], no_cross)
        bm_data = json.loads(bm_path.read_text(encoding="utf-8")) if bm_path and bm_path.exists() else None
        e_sub, w_sub = audit_edit_plan(content, kb_cards, song_sheet_text=ss_text, beat_map_data=bm_data)
        return secret_errs + e_sub, w_sub
    if (
        args.mode == "muse2"
        or "META MUSE VIDEO 2 (`muse-video-2.0`)" in content[:300]
    ):
        e_sub, w_sub = audit_muse2_macro(content, registry, ep_id)
        return secret_errs + e_sub, w_sub
    if (
        args.mode == "non_storyboard"
        or "no_storyboard" in path.name
        or "Reference2Video cinema sequence generated directly from locked design references" in content
    ):
        e_sub, w_sub = audit_non_storyboard_seedance(content, path, registry, ep_id, edit_plan_data=edit_plan_data)
        return secret_errs + e_sub, w_sub

    units = split_units(content)
    kind = units[0].kind if units else "File"
    has_id = bool(ID_HEADER_RE.search(content))
    is_v7 = has_id or '"timed_beats"' in content or ep_num(ep_id) >= ep_num(CANON.get("v7_from_episode", "99"))
    id_video = (has_id and any(u.kind == "VideoJSON" for u in units)) or '"timed_beats"' in content
    id_image = has_id and any(u.kind in ("Image", "Keyframe", "Sheet") for u in units)

    if id_video:
        n_v = len([u for u in units if u.kind == "VideoJSON"])
        errors += scan_banned_words(content, "Video Prompts")
        parsed_v_items: list[tuple[str, float | None]] = []
        parsed_v_objs: list[tuple[str, dict]] = []
        for _, raw_b, id_lbl in json_blocks(content):
            if not id_lbl:
                continue
            try:
                v_obj = json.loads(raw_b)
            except json.JSONDecodeError:
                continue
            if isinstance(v_obj, dict):
                parsed_v_items.append((id_lbl, parse_seconds(str(v_obj.get("duration", "")))))
                parsed_v_objs.append((id_lbl, v_obj))
        if edit_plan_data is not None and parsed_v_items:
            ep_err, ep_warn = check_video_vs_edit_plan(parsed_v_items, edit_plan_data, kind_label="Video JSON")
            errors += ep_err
            warnings += ep_warn
        thoai_p = _resolve_sibling(path, getattr(args, "thoai", None), [f"thoai_{ep_id}.md"], no_cross)
        if thoai_p and thoai_p.exists() and parsed_v_objs:
            errors += check_video_vs_thoai(parsed_v_objs, edit_plan_data, thoai_p.read_text(encoding="utf-8"))
        if parsed_v_objs:
            img_p = _resolve_sibling(path, None, [f"image_{ep_id}.md"], no_cross)
            img_ids = (
                {m.group(1) for m in ID_HEADER_RE.finditer(img_p.read_text(encoding="utf-8"))}
                if img_p and img_p.exists() else None
            )
            kb_fc = parse_kb_cards(Path(args.kb).read_text(encoding="utf-8")) if args.kb else None
            fm_e, fm_w = check_frames_mode_continuity(parsed_v_objs, img_ids, kb_fc, edit_plan_data)
            errors += fm_e
            warnings += fm_w
        print(f"Audited {n_v} v7 `ID |` video JSON prompts (Storyboard-to-Video / Direct 10s-15s).")
        out_mode = "direct_video" if args.mode in ("direct_video", "all") else "video"
    elif id_image:
        e, w = check_id_image_units(units, hard_cap=args.cap)
        errors += e
        warnings += w
        e, w = check_sheet_units(units, ep_id)
        errors += e
        warnings += w
        e, w = check_independent_frames(units, ep_id)
        errors += e
        warnings += w
        out_mode = "image"
    elif (
        args.mode == "direct_video"
        or "Direct Cinematic Video Prompt" in content
        or '"decoupled_end_frame"' in content
        or '"environment_lock"' in content
    ):
        _, e, w = audit_direct_video_prompts(content, merged_aware=True)
        errors += e
        warnings += w
        out_mode = "direct_video"
    else:
        out_mode = args.mode
        if args.mode in ("image", "all") and "[Scene " in content and "Image Prompt]" in content:
            _, e, w = audit_image_prompts(content, hard_cap=args.cap)
            errors += e
            warnings += w
            out_mode = "image"
        if args.mode in ("video", "all") and '"scene_' in content and '_video"' in content:
            _, e, w = audit_video_prompts(content, merged_aware=True)
            errors += e
            warnings += w
            out_mode = "video"

    if not args.no_hygiene:
        errors += check_tag_hygiene(content, units, registry)
    errors += check_tag_format(content, registry)
    errors += check_vehicle_as_env(content)
    if args.registry:
        errors += check_registry_lock(content, registry)
        errors += check_ref_prompts_reused(units, registry)
    errors += check_env_format(units)
    errors += check_episode_states(units, ep_id)
    kb_cards = parse_kb_cards(Path(args.kb).read_text(encoding="utf-8")) if args.kb else None
    if kb_cards is None and kind == "KBCard":
        kb_cards = parse_kb_cards(content)
    if args.registry and kb_cards:
        warnings += check_registry_vs_kb(registry, kb_cards)
    e, w = check_raccord(units, kb_cards)
    errors += e
    warnings += w
    if args.kb:
        print(f"Loaded {len(kb_cards)} kb scene cards from {args.kb}.")
        e, w = check_kb_location(content, units, kb_cards, registry, out_mode)
        errors += e
        warnings += w
    errors += check_voice_replay(content)
    if is_v7:
        errors += check_using_v7(content)
    errors += check_grid(content, registry)
    e, w = run_craft_checks(content, registry, v7_file=is_v7)
    errors += e
    warnings += w
    if kind in ("KBCard", "IdeaRow", "RefPrompt", "File"):
        errors += scan_banned_words(content, path.name)
        if kind == "RefPrompt":
            errors += scan_flow_filter(content, path.name)
        else:
            warnings += scan_flow_filter(content, path.name)
        if kind == "RefPrompt":
            for u in units:
                if u.kind != "RefPrompt":
                    continue
                r_body = _id_body(u).strip()
                r_pos = re.split(r"\*\*Negative Prompt:\*\*|Negative Prompt:", r_body)[0]
                rlab = f"[Ref {u.uid}]"
                tleaks = _v75_template_leaks(r_pos)
                if tleaks:
                    errors.append(f"{rlab} TEMPLATE LEAK: unfilled placeholder(s) {', '.join(tleaks[:4])} in ref prompt.")
                ltoks = _v75_legacy_tokens(r_pos)
                if ltoks:
                    warnings.append(f"{rlab} LEGACY TOKEN: obsolete token(s) {', '.join(ltoks[:4])} in ref prompt.")
                if u.uid.lower().startswith(("char_", "unit_", "creature_")):
                    sq = _v75_square_sheet_hit(r_pos)
                    if sq:
                        warnings.append(f"{rlab} SQUARE SHEET RISK: '{sq}' on turnaround sheet causes anatomy distortion — use landscape (16:9 / 21:9).")
        if kind == "KBCard":
            errors += check_visual_truth_phase2_gate(path.parent, ep_id)
            kb_scores = [(u.uid, float(_kb_action_words_and_silent(u.text)[0])) for u in units if u.kind == "KBCard"]
            warnings += _check_late_act_fatigue(kb_scores, "KB Script Action Density")
            warm_kb = [u.uid for u in units if u.kind == "KBCard" and _warm_reaction_hit(u.text)]
            errors += _enforce_warm_reaction_cap(warm_kb, ep_id, "KB Script")
        print(f"Completed Policy-Safe & Brand IP scan on {path.name} ({len(units)} {kind} units).")
    return errors, warnings


def main() -> int:
    global CANON
    parser = argparse.ArgumentParser(description=f"FWW v7.8 Deterministic Quality Gate Auditor ({SKILL_VERSION})")
    parser.add_argument("--mode", choices=["image", "video", "direct_video", "non_storyboard", "muse2", "registry", "edit_plan", "ledger", "sync", "qc_notes", "all"], default="all",
                        help="Audit mode ('direct_video' = Mode 4B/4C video JSON; 'non_storyboard' = Direct-from-Refs Seedance 2.0 video prompts; "
                             "'image' = Mode 4A / Storyboard Pha I; 'registry' = tag_registry_XX.md; 'edit_plan' = edit_plan.json; "
                             "'ledger' = continuity_ledger_XX.md; 'sync' = compare --file with --against)")
    parser.add_argument("--against", help="--mode sync: the other export of the same prompts (e.g. direct_video_XX.json)")
    parser.add_argument("--file", required=True, help="Path to the markdown/json file to audit")
    parser.add_argument("--cap", type=int, default=2400, help="Hard character cap per Image Prompt (default: 2400)")
    parser.add_argument("--kb", help="Path to kb_XX.md for KB Location Fidelity / coverage / raccord checks")
    parser.add_argument("--registry", help="Path to tag_registry_XX.md (1:1 Tool tag == '@' + Code)")
    parser.add_argument("--ep-id", help="2-digit episode id (auto-detected from paths when omitted)")
    parser.add_argument("--canon", help="Path to fww_canon.json (default: <skill>/fww_canon.json)")
    parser.add_argument("--edit-plan", help="Path to edit_plan.json for video/seedance ID & duration cross-check (auto-detected if present)")
    parser.add_argument("--thoai", help="Path to thoai_XX.md for dialogue sync check (auto-detected if present)")
    parser.add_argument("--song-sheet", help="Path to song_sheet_XX.md for Kid-song edit_plan duration & section boundary checks")
    parser.add_argument("--no-cross-check", action="store_true", help="Disable sibling auto-discovery for edit_plan/thoai/song_sheet")
    parser.add_argument("--json-out", help="Write machine-readable JSON audit report to this path")
    parser.add_argument("--legacy-v53", action="store_true", help="Run the frozen v5.3 rule set (auto for frozen episodes)")
    parser.add_argument("--craft", action="store_true",
                        help="v6.2/v6.3: add craft checks to a frozen/legacy run; always on for EP_02+")
    parser.add_argument("--no-hygiene", action="store_true", help="Skip @Code_Name Hygiene checks (not recommended)")
    args = parser.parse_args()

    global POLICY_LEGACY
    CANON = load_canon(args.canon)
    path = Path(args.file)
    if not path.exists():
        print(f"Error: File not found: {path}", file=sys.stderr)
        return 1
    content = path.read_text(encoding="utf-8")
    ep_id = f"{int(args.ep_id):02d}" if args.ep_id and args.ep_id.isdigit() else detect_ep_id(path, args.kb, args.registry, default="02")
    legacy = args.legacy_v53 or is_frozen_episode(CANON, ep_id)
    POLICY_LEGACY = legacy and not args.craft

    if legacy:
        print(f"[{ep_label(ep_id)}] FROZEN / LEGACY v5.3 rule set (v6.1 checks skipped — episode is a read-only archive)"
              + (" + v6.2/v6.3 craft checks." if args.craft else "."))
        all_errors, all_warnings = run_legacy_v53(args, content, path)
        if args.craft:
            e, w = run_craft_checks(content, Registry.from_file(args.registry, CANON, ep_id), legacy=True)
            all_errors += e
            all_warnings += w
    else:
        v7_ep = ep_num(ep_id) >= ep_num(CANON.get("v7_from_episode", "99"))
        print(f"[{ep_label(ep_id)}] " + ("v7.8 storyboard + credit-guard + visual-control + render-QC + dual-track rule set" if v7_ep else "v6.3 rule set (v7.8 checks for `ID |` / timed_beats files)")
              + " (v6.1 gates + v6.2/v6.3 craft checks).")
        all_errors, all_warnings = run_v61(args, content, path, ep_id)

    if all_warnings:
        print(f"\n⚠️ WARNINGS ({len(all_warnings)}):")
        for w in all_warnings:
            print(f"  - {w}")
    if all_errors:
        print(f"\n❌ GATE AUDIT FAILED ({len(all_errors)} errors):")
        for e in all_errors:
            print(f"  - {e}")
    if getattr(args, "json_out", None):
        report = {
            "episode": ep_label(ep_id),
            "file": str(path),
            "mode": args.mode,
            "passed": len(all_errors) == 0,
            "error_count": len(all_errors),
            "warning_count": len(all_warnings),
            "errors": all_errors,
            "warnings": all_warnings,
        }
        out_p = Path(args.json_out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if all_errors:
        return 1
    tail = "v5.3 legacy" if legacy else "v6.1 tag lock, vehicle staging, episode scope, location & v6.2-v7.8 craft"
    print(f"\n✅ GATE AUDIT PASSED: 0 errors found (Flow <2,400-char, Optical Axis, Lighting Lock, Policy-Safe & {tail} compliant).")
    if not legacy:
        print("   Text structure only — production status stays 'render review pending' until a human checks every rendered frame/video.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
