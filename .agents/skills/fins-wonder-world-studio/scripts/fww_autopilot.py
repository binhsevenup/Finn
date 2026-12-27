#!/usr/bin/env python3
"""
FWW v7.8 Episode Autopilot & State-Machine CLI (fww_autopilot.py)
Orchestrates the end-to-end production pipeline for FIN'S WONDER WORLD (FWW)
with 3 Human-in-the-Loop Checkpoints, Fresh-Context Subagent batch slices, multi-episode reference
inheritance, the 1:1 `@code_name` lock (Tool tag == "@" + Code) and self-healing gate verification.

Commands:
  1. init          --ep-dir <dir> --ep-id <02> [--scenes 54] [--cast-mode FIN_RUBY] [--concept "..."]
  2. status        --ep-dir <dir>
  3. inherit-refs  --ep-dir <dir> [--prune-unused] [--exclude code ...] [--dry-run]
  4. slice-kb      --ep-dir <dir> --start <001> --end <020> [--out <file>]
  5. heal          --file <path> --registry <tag_registry_XX.md> [--ep-id 02] [--in-place | --out <file>]
  6. gate-check    --ep-dir <dir> --phase <1|2|3a|3b|all>
  7. export-flow   --ep-dir <dir> [--out-dir <dir>] [--allow-ref-trim]
  8. verify-render --ep-dir <dir> [--json-out <file>] [--strict]
  9. ingest-render --ep-dir <dir> --src-dir <dir> [--kind image|video] [--apply] [--overwrite]

Maintenance rule: production sessions never edit this script, audit_gate.py, fww_common.py, fww_canon.json or
references/. Report gate/script bugs to the skill maintenance session instead.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fww_common import (  # noqa: E402
    BARE_CODE_RE, SKILL_VERSION, TAG_RE, Registry, RegistryRow, character_states_for_ep, detect_ep_id, ep_label,
    ep_num, env_state_by_code, all_state_declarations, is_banned_vehicle_env, is_canonical_tag, is_closed_legacy_episode,
    is_frozen_episode, is_placeholder_code, load_canon, parse_kb_cards, parse_registry_rows, suggested_tool_tag, _ep_matches,
    ID_HEADER_RE, dhash_hamming, dhash_image, extract_video_first_frame, ffprobe_media_info, sanitize_ascii_name,
)

SCRIPT_DIR = Path(__file__).resolve().parent
AUDIT_GATE_SCRIPT = SCRIPT_DIR / "audit_gate.py"
IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".webp")
REF_DIR_NAMES = ("refs", "ref")

SPLIT_PATTERNS = [
    ("IdPrompt", ID_HEADER_RE),  # v7.0 `001 |` / `001a |` / `007 |`
    ("Image", re.compile(r"(?:\*\*)?\[Scene\s+(\d{3})\s*-\s*Image Prompt\]")),
    ("DirectProse", re.compile(r"\[Scene\s+(\d{3}(?:-\d{3})?)\s*-\s*Direct Cinematic Video Prompt")),
    ("VideoJSON", re.compile(r'"scene_(\d{3}(?:-\d{3})?)_video"\s*:')),
    ("KBCard", re.compile(r"^#{3,6}\s*Cảnh\s+(\d{3})\b", re.MULTILINE)),
    ("RefPrompt", re.compile(r"^((?:char|unit|creature|env|veh|props|group)[A-Za-z0-9_]*)[ \t]*(?:\|[ \t]*)?$", re.MULTILINE)),
    ("IdeaRow", re.compile(r"^\|\s*[*`]*(\d{3})[*`]*\s*\|", re.MULTILINE)),
]

CANON: dict = load_canon()


def now_iso() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def get_ep_id_from_dir(ep_dir: Path) -> str:
    return detect_ep_id(ep_dir)


def default_state(ep_dir: Path, ep_id: str, scenes: int, cast_mode: str, concept: str) -> dict:
    ts = now_iso()
    return {
        "project": CANON.get("project", "FWW"),
        "skill_version": SKILL_VERSION,
        "episode_id": f"EP_{ep_id}",
        "episode_dir": str(ep_dir.resolve()),
        "scene_count": scenes,
        "cast_mode": cast_mode,
        "raw_concept": concept,
        "delivery_mode": "flow_clips",
        "current_phase": "PHASE_1_IDEA_AND_REF_PROMPTS",
        "phase_entered_at": ts,
        "owner": "agent",
        "blocker": None,
        "next_action": "Complete idea/refs and pass Phase 1 gate",
        "expected_units": {
            "source": "init",
            "scenes": scenes,
            "clips": 0,
            "clip_ids": [],
        },
        "checkpoints": {
            "checkpoint_1_idea_and_refs_approved": False,
            "checkpoint_2_kb_approved": False,
            "checkpoint_3_final_prompts_completed": False,
        },
        "human_checkpoints": {
            "idea_and_refs_approved": False,
            "kb_approved": False,
            "prompts_approved": False,
            "qc_approved": False,
            "master_approved": False,
            "publish_approved": False,
            "qc_approved_by": None,
            "qc_approved_at": None,
            "reviewed_ids": [],
        },
        "master": {
            "ready": False,
            "path": None,
            "resolution": None,
            "duration_seconds": None,
            "sha256": None,
            "updated_at": None,
        },
        "publish": {
            "published": False,
            "platform": "youtube",
            "url": None,
            "published_at": None,
        },
        "files": {
            "tag_registry": f"tag_registry_{ep_id}.md",
            "refs_dir": "refs",
            "visual_truth": f"00_visual_truth_{ep_id}.md",
            "idea": f"idea_{ep_id}.md",
            "ref_prompts": f"ref_prompts_{ep_id}.md",
            "kb": f"kb_{ep_id}.md",
            "image": f"image_{ep_id}.md",
            "video": f"video_{ep_id}.md",
            "thoai": f"thoai_{ep_id}.md",
            "direct_video": f"direct_video_{ep_id}.md",
            "edit_plan": "edit_plan.json",
            "storyboard_sheet": f"storyboard_sheet_{ep_id}.md",
            "storyboard_video": f"storyboard_video_{ep_id}.md",
            "continuity_ledger": f"continuity_ledger_{ep_id}.md",
            "decisions": f"decisions_{ep_id}.md",
            "lessons": f"lessons_{ep_id}.md",
            "qc_notes": f"qc_notes_{ep_id}.md",
            "overview_report": f"overview_{ep_id}.html",
            "video_seedance": f"video_prompts_seedance_{ep_id}.md",
            "youtube_pack": f"youtube_pack_{ep_id}.md",
        },
        "batches": {
            "kb_batches_done": [],
            "mode_4a_image_batches_done": [],
            "mode_4a_video_batches_done": [],
            "mode_4b_direct_video_batches_done": [],
            "mode_4c_storyboard_sheet_done": False,
            "mode_4c_storyboard_video_done": False,
        },
        "render_review": {
            "status": CANON.get("production_status", {}).get("default_render_status", "render review pending"),
            "note": "Gate 0 errors = text structure only. Only a human check of every rendered frame/video changes this.",
            "reviewed_ids": [],
        },
        "reference_inheritance": {},
        "last_audit": {},
        "updated_at": ts,
    }


def state_ep_id(state: dict, ep_dir: Path) -> str:
    m = re.search(r"(\d+)", str(state.get("episode_id", "")))
    return f"{int(m.group(1)):02d}" if m else get_ep_id_from_dir(ep_dir)


def default_cast_mode() -> str:
    ss = CANON.get("series_structure", {})
    modes = ss.get("cast_modes") or ["FIN_RUBY"]
    return str(ss.get("default_cast_mode") or modes[0])


def load_or_init_state(ep_dir: Path, ep_id: str | None = None) -> dict:
    state_file = ep_dir / "pipeline_state.json"
    if state_file.exists():
        return json.loads(state_file.read_text(encoding="utf-8"))
    ep_id = ep_id or get_ep_id_from_dir(ep_dir)
    return default_state(ep_dir, ep_id, CANON["series_structure"]["default_scene_count"], default_cast_mode(), "")


def save_state(ep_dir: Path, state: dict) -> None:
    state["updated_at"] = now_iso()
    (ep_dir / "pipeline_state.json").write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def guard_not_frozen(ep_id: str, action: str) -> bool:
    if is_frozen_episode(CANON, ep_id):
        print(f"Refusing to {action}: {ep_label(ep_id)} is FROZEN (canon 'frozen_episodes'). It is a read-only archive "
              f"and only serves as an inherit-refs source.", file=sys.stderr)
        return False
    return True


# ---------------------------------------------------------------------------
# Registry rendering
# ---------------------------------------------------------------------------
REGISTRY_HEADER = [
    "# TAG REGISTRY LOCK (`{ep}` — v6.1 HARD GATE · Tool tag == \"@\" + Code)",
    "",
    "> **Hướng dẫn cho Người dùng (Trạm dừng 1):**",
    "> - Cột **Tool tag** luôn bằng `@` + **Code** (khóa 1:1, viết thường). Khi đặt tên ảnh Reference trên Flow / Veo, dùng đúng tag này.",
    "> - `[REUSED: EP_YY]` = ảnh đã kế thừa vào `refs/` bằng `inherit-refs` (không viết lại prompt). `[NEW: {ep}]` = cần tạo ảnh từ `ref_prompts`.",
    "> - Dòng có **Plain name `(TODO)` + `[CONFIRM]`**: hãy điền tên tiếng Anh tự nhiên (dùng cho các lần nhắc sau theo Luật A) rồi xóa `[CONFIRM]`.",
    "",
    "| Asset Description | Code | Tool tag | Plain name | Source | Grid |",
    "| :--- | :--- | :--- | :--- | :--- | :--- |",
]


def render_registry(ep_id: str, rows: list[RegistryRow]) -> str:
    ep = ep_label(ep_id)
    md = [h.format(ep=ep) for h in REGISTRY_HEADER]
    for r in rows:
        md.append(f"| {r.desc} | `{r.code}` | `{r.tool_tag}` | {r.plain} | {r.source} | {r.grid or '—'} |")
    md.append("")
    return "\n".join(md)


def _source_label(source: str, plain: str) -> str:
    src = source.replace("[CONFIRM]", "").strip()
    if "(TODO)" in plain:
        src = f"{src} [CONFIRM]".strip()
    return src


def _canon_registry_entry(code: str) -> dict | None:
    return next((r for r in CANON.get("default_registry", []) if r["code"] == code), None)


def ref_prompt_codes(path: Path, registry: Registry) -> list[str]:
    if not path.exists():
        return []
    codes = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if re.fullmatch(r"(char|unit|creature|env|veh|props|group)[A-Za-z0-9_]*", s):
            code = registry.resolve(s, allow_legacy=True) or s.lower()
            if not is_placeholder_code(code) and code not in codes:
                codes.append(code)
    return codes


def generate_tag_registry_template(ep_id: str, existing_ref_prompts: Path | None = None) -> str:
    reg = Registry([], None, CANON, ep_id)
    rows: list[RegistryRow] = []
    seen: set[str] = set()
    for r in CANON.get("default_registry", []):
        decl = all_state_declarations(CANON).get(r["code"])
        if not r.get("reusable", True) and (not decl or not _ep_matches(decl[1], ep_id)):
            continue
        rows.append(RegistryRow(r["desc"], r["code"], suggested_tool_tag(r["code"]), r.get("plain", "(TODO)"),
                                f"[NEW: {ep_label(ep_id)}]" if ep_num(ep_id) == 0 else "[REUSED: pending inherit-refs]", 0, r.get("grid", "—")))
        seen.add(r["code"])
    grid = f"props_ep{int(ep_id):02d}_grid"
    rows.append(RegistryRow("Episode Props 5x2 Grid (#1–#10)", grid, suggested_tool_tag(grid), "prop #N", f"[NEW: {ep_label(ep_id)}]"))
    seen.add(grid)
    for code in ref_prompt_codes(existing_ref_prompts, reg) if existing_ref_prompts else []:
        if code not in seen:
            seen.add(code)
            rows.append(RegistryRow(f"Asset ({code})", code, suggested_tool_tag(code), "(TODO)",
                                    _source_label(f"[NEW: {ep_label(ep_id)}]", "(TODO)")))
    return render_registry(ep_id, rows)


EPISODE_RECORD_TEMPLATES = {
    "decisions": """# {ep} — Decisions log (source of truth #1)

Ghi mọi quyết định sáng tạo / kỹ thuật của người dùng. Khi tài liệu lệch nhau, sửa theo thứ tự ưu tiên trong
`project_lock.md` Mục 0 (quyết định ở đây → canon → registry + ref đã duyệt → idea → kb + ledger → edit_plan → prompt).

| Date | Decision | Scope (episode / series) | Affected files | Status |
| --- | --- | --- | --- | --- |
""",
    "lessons": """# {ep} — Lessons log

Vòng lặp: làm → kiểm → tìm nguyên nhân → sửa → rút quy tắc → lưu → kiểm ở lần sau.
Chỉ đề xuất nâng lên canon series khi bài học lặp lại hoặc được người dùng duyệt (phiên bảo trì skill).

| Date | Problem (where) | Root cause | Fix (source files) | Rule / detection added | Scope |
| --- | --- | --- | --- | --- | --- |
""",
    "qc_notes": """# {ep} — QC notes (human review)

Khoanh đỏ / mũi tên trên ảnh chụp là ký hiệu của người duyệt, không phải chi tiết trong phim.

| QC # | Clip ID | Time | Frame file | Area | Problem | Expected result | Root cause | Fixed in | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
""",
    "continuity_ledger": """# {ep} — Continuity ledger

Một dòng cho mỗi cảnh kb (hoặc clip trong edit_plan). Dùng '—' khi không có gì. Count = real/visible.

| ID | Cast, position & direction | Props + hand | Wardrobe state | Body marks + side | Count real/visible | Change + cause |
| --- | --- | --- | --- | --- | --- | --- |
""",
}


def scaffold_episode_records(ep_dir: Path, ep_id: str) -> list[str]:
    """v7.1: create decisions / lessons / qc_notes / continuity_ledger templates when missing."""
    made = []
    names = {"decisions": f"decisions_{ep_id}.md", "lessons": f"lessons_{ep_id}.md",
             "qc_notes": f"qc_notes_{ep_id}.md", "continuity_ledger": f"continuity_ledger_{ep_id}.md"}
    for key, name in names.items():
        f = ep_dir / name
        if not f.exists():
            f.write_text(EPISODE_RECORD_TEMPLATES[key].format(ep=ep_label(ep_id)), encoding="utf-8", newline="\n")
            made.append(name)
    return made


# ---------------------------------------------------------------------------
# init / status
# ---------------------------------------------------------------------------
def cmd_init(args: argparse.Namespace) -> int:
    ep_dir = Path(args.ep_dir).resolve()
    ep_id = f"{int(args.ep_id):02d}" if args.ep_id and args.ep_id.isdigit() else get_ep_id_from_dir(ep_dir)
    if not guard_not_frozen(ep_id, "init"):
        return 1
    ep_dir.mkdir(parents=True, exist_ok=True)
    (ep_dir / "refs").mkdir(exist_ok=True)
    (ep_dir / "batches").mkdir(exist_ok=True)

    state = load_or_init_state(ep_dir, ep_id)
    fresh = default_state(ep_dir, ep_id, args.scenes, args.cast_mode, args.concept)
    old_version = state.get("skill_version")
    for k, v in fresh.items():
        state.setdefault(k, v)
    for k, v in fresh["files"].items():
        state["files"].setdefault(k, v)
    state["skill_version"] = SKILL_VERSION
    state["episode_id"] = f"EP_{ep_id}"
    state["episode_dir"] = str(ep_dir)
    state["scene_count"] = args.scenes
    state["cast_mode"] = args.cast_mode
    dm_arg = getattr(args, "delivery_mode", "auto")
    if dm_arg and dm_arg != "auto":
        state["delivery_mode"] = dm_arg
    else:
        state["delivery_mode"] = _detect_delivery_mode_from_decisions(ep_dir, ep_id) or state.get("delivery_mode") or "flow_clips"
    if args.concept:
        state["raw_concept"] = args.concept
    if old_version and old_version != SKILL_VERSION:
        state.setdefault("migrations", []).append({"from": old_version, "to": SKILL_VERSION, "at": now_iso()})
        print(f"Upgraded pipeline_state.json: {old_version} -> {SKILL_VERSION}")

    for name in scaffold_episode_records(ep_dir, ep_id):
        print(f"Created episode record template: {ep_dir / name}")
    reg_path = ep_dir / state["files"]["tag_registry"]
    if not reg_path.exists():
        reg_path.write_text(generate_tag_registry_template(ep_id, ep_dir / state["files"]["ref_prompts"]), encoding="utf-8")
        print(f"Created Tag Registry template: {reg_path}")

    save_state(ep_dir, state)
    print(f"Initialized FWW {SKILL_VERSION} workspace at: {ep_dir}")
    if any(ch == " " or ord(ch) > 127 for ch in ep_dir.name):
        print(f"Warning (v7.5 Path Hygiene): folder '{ep_dir.name}' contains spaces or non-ASCII characters — "
              f"prefer ASCII + underscores (_) to prevent Python/FFmpeg/ComfyUI/CLI Agent path issues.")
    if ep_num(ep_id) > 1:
        print(f"Next: python3 scripts/fww_autopilot.py inherit-refs --ep-dir {ep_dir} --prune-unused  (after idea/ref_prompts exist)")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    ep_dir = Path(args.ep_dir).resolve()
    if not ep_dir.exists():
        print(f"Episode directory does not exist yet: {ep_dir}", file=sys.stderr)
        return 1
    state = load_or_init_state(ep_dir)
    ep_id = state_ep_id(state, ep_dir)
    print(f"=== FWW {SKILL_VERSION} AUTOPILOT STATUS: {state['episode_id']} ({ep_dir}) ===")
    if is_frozen_episode(CANON, ep_id):
        print("Episode is FROZEN (read-only archive; inherit-refs source only).")
    if state.get("skill_version") != SKILL_VERSION:
        print(f"⚠️ State was created by {state.get('skill_version')} — run `init` to upgrade to {SKILL_VERSION}.")
    print(f"Current Phase : {state['current_phase']}")
    print(f"Scene Scale   : {state['scene_count']} scenes | Cast Mode: {state['cast_mode']}")
    print("Files present :")
    for k, rel in state["files"].items():
        p = ep_dir / rel
        if p.is_dir():
            print(f"  - {k:14s}: {rel}/ ({len(list(p.glob('*')))} items)")
        elif p.exists():
            print(f"  - {k:14s}: {rel} ({p.stat().st_size / 1024.0:.1f} KB)")
        else:
            print(f"  - {k:14s}: {rel} [MISSING]")
    inh = state.get("reference_inheritance") or {}
    if inh:
        print(f"Inheritance   : {len(inh.get('reused', {}))} reused, {len(inh.get('new', []))} new (at {inh.get('ran_at')})")
    return 0


# ---------------------------------------------------------------------------
# inherit-refs
# ---------------------------------------------------------------------------
def _discover_source_eps(ep_dir: Path, ep_id: str | None = None) -> list[tuple[str, Path]]:
    """Earlier episode folders (EP_01, EP_02 ... with a lower number than the current one), ascending."""
    cur = ep_num(ep_id or get_ep_id_from_dir(ep_dir))
    out = []
    for d in sorted(ep_dir.parent.iterdir()):
        m = re.match(r"EP[_\-]?(\d{1,2})(?:_|\b)", d.name, flags=re.IGNORECASE)
        if d.is_dir() and d != ep_dir and m and int(m.group(1)) < cur:
            out.append((f"{int(m.group(1)):02d}", d))
    return out


def _find_ref_files(src_dir: Path, code: str) -> list[Path]:
    names = [code] + CANON.get("legacy_ref_filenames", {}).get(code, [])
    hits = []
    for rd in REF_DIR_NAMES:
        d = src_dir / rd
        if not d.is_dir():
            continue
        for n in names:
            for ext in IMAGE_EXTS:
                for f in d.iterdir():
                    if f.is_file() and f.name.lower() == f"{n}{ext}":
                        hits.append(f)
    return hits


def _used_codes_in_ep(ep_dir: Path, state: dict, registry: Registry) -> set[str]:
    """Codes actually used in idea / ref_prompts / kb of this episode (placeholders removed, legacy aliases resolved)."""
    used: set[str] = set()
    for key in ("idea", "ref_prompts", "kb"):
        p = ep_dir / state["files"][key]
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8")
        tokens = [m.group(1) for m in TAG_RE.finditer(text)] + [m.group(1) for m in BARE_CODE_RE.finditer(text)]
        if key == "ref_prompts":
            tokens += [ln.strip() for ln in text.splitlines() if ln.strip() == "props"]
        for t in tokens:
            if t.lower().startswith("using_"):
                continue
            code = registry.resolve(t, allow_legacy=True)
            if not code or is_placeholder_code(code) or not is_canonical_tag(code):
                continue
            m = re.fullmatch(r"props_ep(\d{2})_grid", code)
            if m and m.group(1) != registry.ep_id:
                continue
            used.add(code)
    return used


def cmd_inherit_refs(args: argparse.Namespace) -> int:
    ep_dir = Path(args.ep_dir).resolve()
    state = load_or_init_state(ep_dir)
    ep_id = f"{int(args.ep_id):02d}" if getattr(args, "ep_id", None) else state_ep_id(state, ep_dir)
    if not guard_not_frozen(ep_id, "inherit refs into"):
        return 1
    reg_path = ep_dir / state["files"]["tag_registry"]
    registry = Registry.from_file(reg_path, CANON, ep_id)
    ref_dir = ep_dir / state["files"].get("refs_dir", "refs")

    excluded = {c.lower() for c in CANON.get("excluded_inheritance_from_ep01", [])} | {c.lower() for c in (args.exclude or [])}
    min_ep = {r["code"]: r.get("inherit_from_min_ep") for r in CANON.get("default_registry", []) if r.get("inherit_from_min_ep")}
    swap = {c["code"]: c.get("inherit_from_min_ep", "02") for c in CANON.get("costume_swap_characters", []) if isinstance(c, dict)}
    min_ep.update(swap)

    used = _used_codes_in_ep(ep_dir, state, registry)
    new_prompt_codes = set(ref_prompt_codes(ep_dir / state["files"]["ref_prompts"], registry))
    sources = _discover_source_eps(ep_dir, ep_id)

    skipped_banned, skipped_excluded, skipped_scope = [], [], []
    candidates = set()
    for code in sorted(used | new_prompt_codes):
        if is_banned_vehicle_env(CANON, code):
            skipped_banned.append(code)
            continue
        if code in excluded:
            skipped_excluded.append(code)
            continue
        decl = all_state_declarations(CANON).get(code)
        if decl and not _ep_matches(decl[1], ep_id):
            skipped_scope.append(code)
            continue
        candidates.add(code)

    reused: dict[str, dict] = {}
    new: list[str] = []
    for code in sorted(candidates):
        found = None
        for src_id, src_dir in reversed(sources):  # most recent earlier episode wins
            if src_id == "01" and code in excluded:
                continue
            if code in min_ep and int(src_id) < int(min_ep[code]):
                continue
            files = _find_ref_files(src_dir, code)
            if files:
                found = (src_id, files)
                break
        if found:
            src_id, files = found
            copied = []
            for f in files[:1]:
                dest = ref_dir / f"{code}{f.suffix.lower()}"
                if not args.dry_run:
                    ref_dir.mkdir(parents=True, exist_ok=True)
                    if not dest.exists():
                        shutil.copy2(f, dest)
                copied.append({"from": str(f), "to": str(dest)})
            reused[code] = {"source_ep": f"EP_{src_id}", "files": copied}
        else:
            new.append(code)

    # --- rebuild registry rows -------------------------------------------
    old_rows = {r.code.lower(): r for r in registry.rows}
    old_rows_canon: dict[str, RegistryRow] = {}
    for r in registry.rows:
        c = registry.resolve(r.code, allow_legacy=True) or r.code.lower()
        old_rows_canon.setdefault(c, r)
    keep = sorted(candidates) if args.prune_unused else sorted(candidates | {c for c in old_rows_canon if c not in skipped_banned and c not in skipped_excluded})
    order = {r["code"]: i for i, r in enumerate(CANON.get("default_registry", []))}
    prefix_rank = {"char": 0, "veh": 1, "unit": 2, "creature": 3, "group": 4, "env": 5, "props": 6}
    keep.sort(key=lambda c: (order.get(c, 99), prefix_rank.get(c.split("_")[0], 9), c))

    rows: list[RegistryRow] = []
    for code in keep:
        old = old_rows_canon.get(code) or old_rows.get(code)
        canon_e = _canon_registry_entry(code)
        desc = (old.desc if old else None) or (canon_e["desc"] if canon_e else f"Asset ({code})")
        plain = old.plain if old and old.plain and "(TODO)" not in old.plain else None
        if not plain and canon_e and canon_e.get("plain"):
            plain = canon_e["plain"]
        if not plain and code in CANON.get("plain_names", {}):
            plain = CANON["plain_names"][code]
        if not plain and code.startswith("props_"):
            plain = "prop #N"
        plain = plain or "(TODO)"  # never auto-invent: Gate 1 must catch it
        if code in reused:
            source = f"[REUSED: {reused[code]['source_ep']}]"
        elif code in candidates:
            source = f"[NEW: {ep_label(ep_id)}]"
        else:
            source = (old.source if old else "") or "[UNUSED]"
        rows.append(RegistryRow(desc, code, suggested_tool_tag(code), plain, _source_label(source, plain)))

    if not args.dry_run:
        reg_path.write_text(render_registry(ep_id, rows), encoding="utf-8")
        state["reference_inheritance"] = {
            "ran_at": now_iso(),
            "skill_version": SKILL_VERSION,
            "source_episodes": [f"EP_{s}" for s, _ in sources],
            "prune_unused": bool(args.prune_unused),
            "reused": reused,
            "new": new,
            "excluded": sorted(set(skipped_excluded)),
            "skipped_banned_vehicle_env": sorted(set(skipped_banned)),
            "skipped_out_of_episode_scope": sorted(set(skipped_scope)),
        }
        save_state(ep_dir, state)

    print(f"=== inherit-refs {ep_label(ep_id)} ({'DRY RUN' if args.dry_run else 'applied'}) ===")
    print(f"Sources  : {', '.join('EP_' + s for s, _ in sources) or '(none)'}")
    for code, info in reused.items():
        print(f"  [REUSED: {info['source_ep']}] {code}")
    for code in new:
        print(f"  [NEW: {ep_label(ep_id)}] {code}")
    if skipped_excluded:
        print(f"Excluded (canon/--exclude): {', '.join(sorted(set(skipped_excluded)))}")
    if skipped_banned:
        print(f"Skipped VEHICLE AS ENV codes (fix them to veh_XX_*): {', '.join(sorted(set(skipped_banned)))}")
    if skipped_scope:
        print(f"Skipped out-of-episode states: {', '.join(sorted(set(skipped_scope)))}")
    reused_in_prompts = sorted(set(reused) & new_prompt_codes)
    if reused_in_prompts:
        print(f"⚠️ ref_prompts still contains prompts for REUSED assets (remove them; only [NEW] allowed): {', '.join(reused_in_prompts)}")
    todo = [r.code for r in rows if "(TODO)" in r.plain]
    if todo:
        print(f"⚠️ Plain name (TODO) [CONFIRM] kept for: {', '.join(todo)} — Gate 1 will block until confirmed.")
    return 0


# ---------------------------------------------------------------------------
# slice-kb
# ---------------------------------------------------------------------------
def _lock_row(card, ep_id: str, registry: Registry) -> str:
    entities = []
    for t in dict.fromkeys(card.tags):
        if t.startswith("using_"):
            continue
        code = registry.resolve(t, allow_legacy=True) or t
        flag = ""
        decl = all_state_declarations(CANON).get(code)
        if decl and not _ep_matches(decl[1], ep_id):
            flag = " ⚠️out-of-episode"
        elif code not in registry.codes:
            flag = " 🆕"
        entities.append(f"`{code}`{flag}")
    veh = f"`{card.veh}` `{card.veh_sub or '?'}`" if card.veh else "—"
    return f"| `{card.scene}` | `{card.env or 'N/A'}` | `{card.sub or 'N/A'}` | {veh} | {', '.join(entities) or '—'} |"


def build_slice(kb_path: Path, start_num: int, end_num: int, ep_id: str, registry: Registry) -> tuple[str, str] | None:
    text = kb_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    cards = parse_kb_cards(text)
    if not cards:
        print("Error: No '###### Cảnh NNN' headers found in KB.", file=sys.stderr)
        return None
    s_key, e_key = f"{start_num:03d}", f"{end_num:03d}"
    if s_key not in cards:
        print(f"Error: Start scene {s_key} not found in {kb_path.name}", file=sys.stderr)
        return None
    line_start = cards[s_key].line_start
    line_end = cards[e_key].line_end if e_key in cards else len(lines)
    prev_key, next_key = f"{max(1, start_num - 1):03d}", f"{end_num + 1:03d}"
    ctx_start = cards[prev_key].line_start if prev_key in cards else line_start
    ctx_end = cards[next_key].line_end if next_key in cards else line_end

    header_trace = f"KB re-read: {kb_path.name} lines {line_start:04d}–{line_end:04d} (Cảnh {s_key}–{e_key})"
    out = [
        f"# SUBAGENT KB SLICE ({ep_label(ep_id)}, {SKILL_VERSION}) — {header_trace}",
        f"- **Mandatory Batch Header Line:** `{header_trace}`",
        f"- **Target Scenes to Generate:** `{s_key}` to `{e_key}` (context `{prev_key}` and `{next_key}` for Decoupled Cut verification).",
        "- **Tag lock:** every @tag = `@` + Code from the table / registry (one @tag per prompt, then plain names).",
        "",
        "## SCENE LOCATION LOCK TABLE (FROM KB — dual staging `env_xx sub_N + veh_xx sub_M`):",
        "| Scene | Host Location (`env_xx`) | Sub-Shot (`sub_N`) | Vehicle Sub-Env (`veh_xx` `sub_M`) | Entities declared in card |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for n in range(start_num, end_num + 1):
        c = cards.get(f"{n:03d}")
        if c:
            out.append(_lock_row(c, ep_id, registry))
    out += ["", "## VERBATIM KB CARDS (WITH LINE NUMBERS):", "```markdown"]
    for i in range(ctx_start, min(ctx_end, len(lines)) + 1):
        out.append(f"{i:04d}: {lines[i - 1]}")
    out.append("```\n")
    return "\n".join(out), header_trace


def cmd_slice_kb(args: argparse.Namespace) -> int:
    ep_dir = Path(args.ep_dir).resolve()
    state = load_or_init_state(ep_dir)
    ep_id = state_ep_id(state, ep_dir)
    kb_path = ep_dir / state["files"]["kb"]
    if not kb_path.exists():
        print(f"Error: KB file not found at {kb_path}", file=sys.stderr)
        return 1
    registry = Registry.from_file(ep_dir / state["files"]["tag_registry"], CANON, ep_id)
    res = build_slice(kb_path, int(args.start), int(args.end), ep_id, registry)
    if not res:
        return 1
    result, header_trace = res
    if args.out:
        out_p = Path(args.out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(result, encoding="utf-8")
        print(f"Wrote KB slice ({header_trace}) to {args.out}")
    else:
        print(result)
    return 0


# ---------------------------------------------------------------------------
# heal
# ---------------------------------------------------------------------------
def heal_prompt_unit(unit_text: str, registry: Registry, dedup: bool = True, v7: bool = False) -> str:
    """
    Auto-heal one prompt unit for v6.1 compliance:
    1. '@NNN' in scene_id -> 'NNN'.
    2. Strip @using_xxx inside Video JSON / Direct Video units.
    3. Rule 3 (1:1 lock): every legacy/alias tag -> canonical '@' + code (allow_legacy=True), incl. @props -> @props_epXX_grid.
    4. Rule A (dedup=True): keep only the first occurrence of each code; later ones -> registry plain name.
    5. Rule B: whitespace before every remaining '@'.
    v7.0 (v7=True): '@using_NNN' -> '@NNN' everywhere (direct scene/keyframe references replace @using_).
    """
    unit_text = re.sub(r'("scene_id"\s*:\s*")@(\d{3}(?:-\d{3})?)(")', r"\1\2\3", unit_text)
    if v7:
        unit_text = re.sub(r"@using_(\d{3})", r"@\1", unit_text, flags=re.IGNORECASE)
    elif '"scene_' in unit_text or "Direct Cinematic Video Prompt" in unit_text:
        unit_text = re.sub(r"@using_(\d{3})", r"scene \1", unit_text, flags=re.IGNORECASE)

    def to_canonical(m: re.Match) -> str:
        canon_tag = registry.canonical(m.group(1), allow_legacy=True)
        return canon_tag or m.group(0)

    unit_text = TAG_RE.sub(to_canonical, unit_text)

    seen: set[str] = set()

    def dedup_tag(m: re.Match) -> str:
        code = registry.code_of(m.group(1), allow_legacy=True)
        if code not in seen:
            seen.add(code)
            return "@" + m.group(1)
        return registry.plain(code)

    if dedup:
        unit_text = TAG_RE.sub(dedup_tag, unit_text)
    unit_text = re.sub(r"([^\s])(@[A-Za-z][A-Za-z0-9_]*)", r"\1 \2", unit_text)
    if v7:
        unit_text = re.sub(r"([^\s])(@\d{3}[A-Z]?[a-g]?)(?![A-Za-z0-9_])", r"\1 \2", unit_text)
    return unit_text


def heal_bare_codes(text: str, registry: Registry) -> str:
    """Rename legacy bare codes (no '@'), e.g. env_01_mustang -> veh_01_mustang, and a Line-1 'props' ref code."""
    renames = {k: v for k, v in registry.legacy_aliases.items() if is_canonical_tag(k) and k != v}

    def rep(m: re.Match) -> str:
        return renames.get(m.group(1).lower(), m.group(1))

    text = re.sub(r"(?<![A-Za-z0-9_@])((?:char|env|veh|props|unit|creature|group)_[a-z0-9_]*[a-z0-9])(?![A-Za-z0-9_])", rep, text)
    text = re.sub(r"(?m)^props[ \t]*$", f"props_ep{registry.ep_id}_grid", text)
    return text


def cmd_heal(args: argparse.Namespace) -> int:
    target = Path(args.file).resolve()
    if not target.exists():
        print(f"Error: File not found: {target}", file=sys.stderr)
        return 1
    ep_id = f"{int(args.ep_id):02d}" if args.ep_id else detect_ep_id(target, args.registry)
    if not guard_not_frozen(ep_id, "heal files of"):
        return 1
    if not args.registry:
        print("Warning: heal without --registry only uses canon legacy aliases (v6.1 requires --registry).", file=sys.stderr)
    registry = Registry.from_file(args.registry, CANON, ep_id)
    content = target.read_text(encoding="utf-8")
    content = heal_bare_codes(content, registry)
    v7 = ep_num(ep_id) >= ep_num(CANON.get("v7_from_episode", "99")) or bool(ID_HEADER_RE.search(content))

    matched = None
    matched_kind = ""
    for kind, pat in SPLIT_PATTERNS:
        ms = list(pat.finditer(content))
        if ms:
            matched, matched_kind = ms, kind
            break
    if not matched:
        healed = heal_prompt_unit(content, registry, v7=v7)
    else:
        # text outside prompt units (preamble, headings, tables): canonical tags + Rule B only, no Rule A
        chunks = [heal_prompt_unit(content[: matched[0].start()], registry, dedup=False, v7=v7)]
        for i, m in enumerate(matched):
            end = matched[i + 1].start() if i + 1 < len(matched) else len(content)
            if matched_kind in ("IdeaRow", "RefPrompt"):
                stop = content.find("\n", m.start()) if matched_kind == "IdeaRow" else content.find("\n\n", m.start())
                stop = end if stop == -1 or stop > end else stop
                chunks.append(heal_prompt_unit(content[m.start():stop], registry, v7=v7))
                chunks.append(heal_prompt_unit(content[stop:end], registry, dedup=False, v7=v7))
            else:
                chunks.append(heal_prompt_unit(content[m.start():end], registry, v7=v7))
        healed = "".join(chunks)

    out_path = target if args.in_place else Path(args.out or str(target) + ".healed.md")
    out_path.write_text(healed, encoding="utf-8")
    print(f"Auto-healed {ep_label(ep_id)} (1:1 code tags + Rule A + Rule B + legacy aliases"
          + (" + v7.0 @using_NNN -> @NNN" if v7 else "") + f") -> {out_path}")
    return 0


# ---------------------------------------------------------------------------
# gate-check
# ---------------------------------------------------------------------------
def cmd_gate_check(args: argparse.Namespace) -> int:
    ep_dir = Path(args.ep_dir).resolve()
    state = load_or_init_state(ep_dir)
    ep_id = state_ep_id(state, ep_dir)
    kb_path = ep_dir / state["files"]["kb"]
    reg_path = ep_dir / state["files"]["tag_registry"]

    targets = []
    if args.phase in ("1", "all"):
        targets.append(("tag_registry", reg_path, "registry"))
        targets.append(("idea", ep_dir / state["files"]["idea"], "all"))
        targets.append(("ref_prompts", ep_dir / state["files"]["ref_prompts"], "all"))
    if args.phase in ("2", "all"):
        targets.append(("kb", kb_path, "all"))
        targets.append(("edit_plan", ep_dir / state["files"].get("edit_plan", "edit_plan.json"), "edit_plan"))
        targets.append(("continuity_ledger", ep_dir / state["files"].get("continuity_ledger", f"continuity_ledger_{ep_id}.md"), "ledger"))
    if args.phase in ("3", "3a", "all"):
        targets.append(("image", ep_dir / state["files"]["image"], "image"))
        targets.append(("video", ep_dir / state["files"]["video"], "direct_video"))
        vs_name = state["files"].get("video_seedance", f"video_prompts_seedance_{ep_id}.md")
        if (ep_dir / vs_name).exists():
            targets.append(("video_seedance", ep_dir / vs_name, "non_storyboard"))
    if args.phase in ("3b", "all"):
        targets.append(("direct_video", ep_dir / state["files"]["direct_video"], "direct_video"))
    if args.phase in ("3c", "all"):
        targets.append(("storyboard_sheet", ep_dir / state["files"].get("storyboard_sheet", f"storyboard_sheet_{ep_id}.md"), "image"))
        targets.append(("storyboard_video", ep_dir / state["files"].get("storyboard_video", f"storyboard_video_{ep_id}.md"), "direct_video"))
    if args.phase in ("qc", "all"):
        qc_p = ep_dir / state["files"].get("qc_notes", f"qc_notes_{ep_id}.md")
        if qc_p.exists():
            targets.append(("qc_notes", qc_p, "qc_notes"))

    overall_rc = 0
    for label, fpath, mode in targets:
        if not fpath.exists():
            print(f"[SKIP] {label}: {fpath.name} not generated yet.")
            continue
        cmd = [sys.executable, str(AUDIT_GATE_SCRIPT), "--mode", mode, "--file", str(fpath), "--ep-id", ep_id]
        if mode != "registry" and reg_path.exists():
            cmd.extend(["--registry", str(reg_path)])
        if mode in ("image", "video", "direct_video", "edit_plan", "ledger") and kb_path.exists():
            cmd.extend(["--kb", str(kb_path)])
        print(f"\n>>> Running Gate Audit on {label} ({fpath.name})...")
        proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        print(proc.stdout.strip())
        if proc.stderr:
            print(proc.stderr.strip(), file=sys.stderr)
        state["last_audit"][label] = {"passed": proc.returncode == 0, "checked_at": now_iso(), "skill_version": SKILL_VERSION}
        if proc.returncode != 0:
            overall_rc = 1

    if not is_frozen_episode(CANON, ep_id) and not getattr(args, "no_state_write", False):
        state.setdefault("render_review", {"status": CANON.get("production_status", {}).get(
            "default_render_status", "render review pending"), "reviewed_ids": []})
        save_state(ep_dir, state)
    print("\nNote: gate results cover text structure only — render review stays pending until a human checks the outputs.")
    return overall_rc


# ---------------------------------------------------------------------------
# export-flow (Studio Director v5.15 + Direct Google Flow Browser Manifest)
# ---------------------------------------------------------------------------
EXCLUDED_FLOW_SCALE_RE = re.compile(r"@?(?:group_scale|props_scale)_[A-Za-z0-9_]+", re.IGNORECASE)
SCENE_REF_TAG_RE = re.compile(r"(?<!\w)@(\d{3})(?::(start|end))?(?![A-Za-z0-9_])")
FRAME_FILE_RE = re.compile(r"^(\d{3})(e?)\.(?:jpe?g|png)$", re.I)


def _parse_id_units(md_text: str) -> list[tuple[str, str]]:
    """Parse `001 |` or `002-003 |` blocks from image_XX.md / video_XX.md."""
    header_re = re.compile(r"^(\d{3}e?(?:-\d{3})?)\s*\|\s*(.*)$", re.MULTILINE)  # NNNe = end keyframe
    matches = list(header_re.finditer(md_text))
    units: list[tuple[str, str]] = []
    for idx, m in enumerate(matches):
        uid = m.group(1)
        inline = m.group(2).strip()
        body_start = m.end()
        body_end = matches[idx + 1].start() if idx + 1 < len(matches) else len(md_text)
        rest = md_text[body_start:body_end].strip()
        full_body = f"{inline}\n{rest}".strip() if (inline and rest) else (inline or rest)
        units.append((uid, full_body))
    return units


def _strip_kb_reread_and_scale_tags(prompt: str) -> tuple[str, list[str], list[str]]:
    """
    Clean a single-frame image prompt for Google Flow & Studio Director v5.15:
    - Strip leading `(KB re-read: ...)` or `KB re-read: ...` trace metadata.
    - Convert any legacy `@using_NNN` to `@NNN`.
    - Strip `@group_scale_*` / `@props_scale_*` from active `@tag` attachments so ruler charts
      are never attached as scene rendering ingredients (preserving numeric cm dimensions in prose).
    Returns: (cleaned_single_line_prompt, asset_codes, prior_scene_refs)
    """
    s = " ".join(ln.strip() for ln in prompt.splitlines() if ln.strip())
    s = re.sub(r"^\(?\s*KB re-read:[^)\n]*\)?\s*", "", s, flags=re.IGNORECASE)
    s = re.sub(r"@using_(\d{3})\b", r"@\1", s, flags=re.IGNORECASE)
    s = re.sub(r"@(?:group_scale|props_scale)_[A-Za-z0-9_]+", "the locked cm scale ratio", s, flags=re.IGNORECASE)
    s = re.sub(r"\s{2,}", " ", s).strip()

    asset_codes: list[str] = []
    for m in TAG_RE.finditer(s):
        code = m.group(1).lower()
        if code.startswith(("group_scale_", "props_scale_", "using_")):
            continue
        if code not in asset_codes:
            asset_codes.append(code)

    scene_refs: list[str] = []
    for m in SCENE_REF_TAG_RE.finditer(s):
        sid = m.group(1)
        if sid not in scene_refs:
            scene_refs.append(sid)

    return s, asset_codes, scene_refs


def _extract_clean_spoken_english(speech_raw: str) -> str:
    """Extract pure spoken English lines from `dialogue.speech` for Studio Director ~2.5 w/s pacing."""
    if not speech_raw or speech_raw.strip().lower() in ("none", "—", "-", "n/a", "none (silent comedy beat)"):
        return ""
    quoted = re.findall(r'"([^"]+)"', speech_raw)
    if quoted:
        return " ".join(q.strip() for q in quoted if q.strip())
    cleaned = re.sub(r"\b[A-Za-z_]+\s*\([^)]*\)\s*:\s*", "", speech_raw)
    cleaned = cleaned.replace("`", "").replace("|", " ").strip()
    return "" if cleaned.lower().startswith("none") else cleaned


def _format_sec_token(val: float | int | str) -> str:
    if isinstance(val, str):
        m = re.search(r"(\d+(?:\.\d+)?)", val)
        num = float(m.group(1)) if m else 6.0
    else:
        num = float(val)
    return f"{int(num)}s" if abs(num - round(num)) < 1e-6 else f"{num:.1f}s"


def _frames_asset_name(ep_id: str, frame_file: str) -> str:
    """Flow asset name used on START:/END:/REF: lines (canon video_production_modes.frames_reference_naming)."""
    naming = str((CANON.get("video_production_modes") or {}).get("frames_reference_naming", "job_name")).lower()
    if naming == "file":
        return frame_file
    return f"ep{ep_id}_img_{Path(frame_file).stem}"


def _plain_prompt_text(txt: str) -> str:
    txt = EXCLUDED_FLOW_SCALE_RE.sub("the locked cm scale", txt or "")
    txt = SCENE_REF_TAG_RE.sub(lambda m: f"frame {m.group(1)}", txt)
    return TAG_RE.sub(lambda m: m.group(1).replace("_", " "), txt)


def _build_frames_video_item(clip_id: str, obj: dict, ep_id: str, dur_token: str) -> tuple[dict | None, str | None]:
    """Track B — start_end_frame: Flow `MODE: frames` with START + END images, ONE continuous shot, no REF/@tags."""
    vpm = CANON.get("video_production_modes") or {}
    se = (vpm.get("modes") or {}).get("start_end_frame", {})
    shots = obj.get("shots") or []
    first_anchor = shots[0].get("image_anchor", "") if shots and isinstance(shots[0], dict) else ""
    ids = [p for p in clip_id.split("-") if re.fullmatch(r"\d{3}", p)]
    start_f = str(obj.get("start_frame_image") or first_anchor or (f"{ids[0]}.jpg" if ids else "")).strip()
    end_f = str(obj.get("end_frame_image", "")).strip()
    if not FRAME_FILE_RE.match(start_f) or not FRAME_FILE_RE.match(end_f):
        return None, (f"[{clip_id}] FRAMES EXPORT: start '{start_f}' / end '{end_f}' must be 'NNN.jpg' / "
                      f"'MMM.jpg' or 'NNNe.jpg'.")
    if len(shots) > 1:
        return None, f"[{clip_id}] FRAMES EXPORT: {len(shots)} shots — start_end_frame needs ONE continuous shot."

    cam = obj.get("camera") or {}
    subj = obj.get("subjects_and_staging") or {}
    dlg = obj.get("dialogue") or {}
    aud = obj.get("audio") or {}
    action = str(shots[0].get("action", "")) if shots else str(subj.get("opening_frame", ""))
    beats = obj.get("timed_beats") if isinstance(obj.get("timed_beats"), list) else []
    beat_txt = " ".join(
        f"{_format_sec_token(b.get('start', 0))}-{_format_sec_token(b.get('end', 0))}: {str(b.get('action', '')).strip()}"
        for b in beats if isinstance(b, dict) and b.get("action")
    )
    speech_raw = str(dlg.get("speech") or dlg.get("lyric_cue") or "").strip()
    lip_sync = str(dlg.get("lip_sync") or dlg.get("voice_direction") or "").strip()
    spoken_clean = _extract_clean_spoken_english(speech_raw)
    sfx = str(aud.get("on_set_sound") or aud.get("sfx") or "").strip()
    lighting = str(obj.get("lighting_lock", "Crisp ~5500K neutral daylight, zero yellow cast.")).strip()

    parts = [
        "16:9. One continuous 3D stylized animated shot that begins exactly on the start frame and arrives exactly on "
        "the end frame: same set, same lighting, same character designs and outfits.",
        f"Camera: {cam.get('framing', '')}. {cam.get('movement', '')}".strip(),
        f"Motion between the frames: {action}",
        f"Timing: {beat_txt}" if beat_txt else "",
        f"Lighting: {lighting}",
        f"Dialogue & Lip-Sync: {speech_raw} ({lip_sync})" if spoken_clean else
        f"Silent: {lip_sync or 'all visible characters keep lips naturally closed.'}",
        f"Audio: {sfx}" if sfx else "",
        se.get("prompt_guard", "No cuts, no crossfade, no dissolve, no morphing, no extra or duplicated characters, "
                                "zero on-screen text."),
    ]
    prompt = re.sub(r"\s{2,}", " ", _plain_prompt_text(" ".join(p for p in parts if p))).strip()
    dur_num = float(dur_token[:-1])
    model = se.get("flow_model", "Omni 1.2 Flash")
    job = f"ep{ep_id}_vid_{clip_id}"
    dt_block = (
        f"{job} |\nMODE: frames\nSTART: {_frames_asset_name(ep_id, start_f)}\nEND: {_frames_asset_name(ep_id, end_f)}\n"
        f"MODEL: {model}\nDURATION: {int(round(dur_num))}\nX: 1\n{prompt}"
    )
    item = {
        "scene_id": clip_id,
        "job_name": job,
        "expected_filename": f"{clip_id}.mp4",
        "video_mode": "start_end_frame",
        "flow_mode": "frames",
        "flow_model": model,
        "start_frame_file": start_f,
        "end_frame_file": end_f,
        "kb_trace": str(obj.get("kb_trace", "")),
        "prompt": prompt,
        "duration": dur_token,
        "prompt_sha256": hashlib.sha256(dt_block.encode("utf-8")).hexdigest()[:16],
        "dt_block": dt_block,
    }
    if spoken_clean:
        item["dialogue"] = spoken_clean
    return item, None


def _build_studio_director_video_item(
    clip_id: str,
    obj: dict,
    ep_id: str = "01",
    allow_ref_trim: bool = False,
) -> tuple[dict | None, str | None]:
    """Convert one `video_XX.md` v7 JSON object into Studio Director v5.15 Mẫu B JSON item.
    Raises an error (returns `(None, err)`) instead of silently dropping the 8th+ ref unless `allow_ref_trim=True`.
    """
    dur_token = _format_sec_token(obj.get("duration", "6s"))
    dur_num = float(dur_token[:-1])
    vpm = CANON.get("video_production_modes") or {}
    if str(obj.get("video_mode") or vpm.get("default_mode", "start_frame")).lower() == "start_end_frame":
        return _build_frames_video_item(clip_id, obj, ep_id, dur_token)

    raw_refs = str(obj.get("references", ""))
    scene_anchors = [m.group(1) for m in SCENE_REF_TAG_RE.finditer(raw_refs)]
    if not scene_anchors:
        scene_anchors = clip_id.split("-")

    scale_tags = [
        m.group(1).lower()
        for m in TAG_RE.finditer(raw_refs)
        if m.group(1).lower().startswith(("group_scale_", "props_scale_"))
    ]
    if scale_tags:
        return None, (
            f"[{clip_id}] REVIEW SHEET IN VIDEO: scale ref(s) {scale_tags} must never be attached to export-flow video jobs."
        )

    root_tags: list[str] = []
    for m in TAG_RE.finditer(raw_refs):
        code = m.group(1).lower()
        if code.startswith(("group_scale_", "props_scale_", "using_")):
            continue
        if code not in root_tags:
            root_tags.append(code)

    max_refs = int(CANON.get("storyboard", {}).get("max_refs_per_generation", 7))
    max_root = max(0, max_refs - len(scene_anchors))
    if len(root_tags) > max_root:
        dropped = root_tags[max_root:]
        msg = (
            f"[{clip_id}] EXPORT REF OVERFLOW: {len(scene_anchors)} scene anchor(s) {scene_anchors} + "
            f"{len(root_tags)} root ref(s) = {len(scene_anchors) + len(root_tags)} > {max_refs} max; "
            f"would drop {dropped}."
        )
        if not allow_ref_trim:
            return None, msg
        print(f"Warning (--allow-ref-trim): {msg}", file=sys.stderr)
        root_tags = root_tags[:max_root]

    first_anchor = f"@{scene_anchors[0]}:start"
    extra_scene_anchors = [f"@{sid}" for sid in scene_anchors[1:]]
    all_ref_tokens = [first_anchor] + extra_scene_anchors + [f"@{c}" for c in root_tags]

    cam = obj.get("camera") or {}
    subj = obj.get("subjects_and_staging") or {}
    shots = obj.get("shots") or []
    dlg = obj.get("dialogue") or {}
    aud = obj.get("audio") or {}
    scene_type = str(obj.get("scene_type", "REAL")).upper()

    shot_clauses = []
    multi_seq = []
    for idx, sh in enumerate(shots, 1):
        st = float(sh.get("start", 0))
        en = float(sh.get("end", dur_num))
        sh_dur = max(0.5, en - st)
        framing = str(sh.get("framing", "")).strip()
        act = str(sh.get("action", "")).strip()
        act = EXCLUDED_FLOW_SCALE_RE.sub("the locked cm scale", act)
        act_clean = TAG_RE.sub(lambda m: m.group(1), act)
        desc = f"{framing}: {act_clean}" if framing else act_clean
        multi_seq.append({"duration": _format_sec_token(sh_dur), "description": desc})
        anchor_hint = f" (matching @{scene_anchors[min(idx - 1, len(scene_anchors) - 1)]})" if len(scene_anchors) > 1 else ""
        shot_clauses.append(f"Shot {idx} ({_format_sec_token(st)}-{_format_sec_token(en)}){anchor_hint}: {desc}")

    if not multi_seq:
        multi_seq.append({"duration": dur_token, "description": str(subj.get("opening_frame", "Animated 3D scene action."))})

    speech_raw = str(dlg.get("speech") or dlg.get("lyric_cue") or "").strip()
    lip_sync = str(dlg.get("lip_sync") or dlg.get("voice_direction") or "").strip()
    spoken_clean = _extract_clean_spoken_english(speech_raw)
    sfx = str(aud.get("on_set_sound") or aud.get("sfx") or "").strip()
    lighting = str(obj.get("lighting_lock", "Crisp ~5500K neutral daylight, zero yellow cast.")).strip()
    end_frame = TAG_RE.sub(lambda m: m.group(1), str(obj.get("end_frame", "")).strip())

    text_policy = (
        "Keep exact English educational text spelling from the start frame; zero Vietnamese text."
        if scene_type in ("TEACH", "QUIZ_BOARD", "VOCAB_CARD", "CTA")
        else "Strictly zero on-screen text, subtitles, captions, or watermarks."
    )

    prompt_parts = [
        f"3D stylized animated scene [{scene_type}] anchored from {' '.join(all_ref_tokens)}; keep exact character faces, proportions, outfits, and room geometry.",
        f"Camera: {cam.get('framing', '')}. {cam.get('movement', '')}".strip(),
        " ".join(shot_clauses),
        f"Lighting: {lighting}",
    ]
    if spoken_clean:
        prompt_parts.append(f"Dialogue & Lip-Sync: {speech_raw} ({lip_sync})")
    else:
        prompt_parts.append(f"Silent / Non-Dialogue Lip Lock: {lip_sync or 'All visible characters keep lips naturally closed or expressive without speaking.'}")
    if sfx:
        prompt_parts.append(f"Audio & Voice: {sfx}")
    if end_frame:
        prompt_parts.append(f"End Frame: {end_frame}")
    prompt_parts.append(text_policy)

    full_prompt = re.sub(r"\s{2,}", " ", " ".join(p for p in prompt_parts if p)).strip()

    model_sf = ((vpm.get("modes") or {}).get("start_frame") or {}).get("flow_model", "Omni 1.2 Flash")
    ref_names = [_frames_asset_name(ep_id, f"{sid}.jpg") for sid in scene_anchors] + root_tags
    dt_block = (
        f"ep{ep_id}_vid_{clip_id} |\nMODE: video\nREF: {', '.join(ref_names)}\nMODEL: {model_sf}\n"
        f"DURATION: {int(round(dur_num))}\nX: 1\n16:9. Image 1 is the exact start frame. "
        f"{_plain_prompt_text(full_prompt)}"
    )

    item = {
        "scene_id": clip_id,
        "job_name": f"ep{ep_id}_vid_{clip_id}",
        "expected_filename": f"{clip_id}.mp4",
        "video_mode": "start_frame",
        "flow_mode": "video",
        "flow_model": model_sf,
        "start_frame_file": f"{scene_anchors[0]}.jpg",
        "kb_trace": str(obj.get("kb_trace", "")),
        "prompt": full_prompt,
        "duration": dur_token,
        "prompt_sha256": hashlib.sha256(full_prompt.encode("utf-8")).hexdigest()[:16],
        "dt_block": dt_block,
    }
    if spoken_clean:
        item["dialogue"] = spoken_clean
    item["multi_shot_sequence"] = multi_seq
    return item, None


def _chunk_list(items: list[str], size: int) -> list[list[str]]:
    return [items[i:i + size] for i in range(0, len(items), size)]


def cmd_export_flow(args: argparse.Namespace) -> int:
    ep_dir = Path(args.ep_dir).resolve()
    if not ep_dir.exists():
        print(f"Error: Episode directory not found: {ep_dir}", file=sys.stderr)
        return 1
    state = load_or_init_state(ep_dir)
    ep_id = f"{int(args.ep_id):02d}" if getattr(args, "ep_id", None) else state_ep_id(state, ep_dir)
    out_dir = Path(args.out_dir).resolve() if args.out_dir else (ep_dir / "batches")
    out_dir.mkdir(parents=True, exist_ok=True)

    reg_path = ep_dir / state["files"]["tag_registry"]
    registry = Registry.from_file(reg_path, CANON, ep_id) if reg_path.exists() else Registry([], None, CANON, ep_id)
    reg_rows = {r.code.lower(): r for r in registry.rows}
    ref_dir = ep_dir / state["files"].get("refs_dir", "refs")

    img_path = ep_dir / state["files"]["image"]
    vid_path = ep_dir / state["files"]["video"]

    exported_files: list[str] = []
    render_manifest: dict = {
        "episode_id": f"EP_{ep_id}",
        "generated_at": now_iso(),
        "source_mtimes": {},
        "images": {},
        "videos": {},
    }

    # 1. Parse image_XX.md -> Studio Director Batch Image (.txt) + Direct Flow Browser Manifest (.json)
    if img_path.exists():
        render_manifest["source_mtimes"]["image"] = round(img_path.stat().st_mtime, 3)
        raw_img_units = _parse_id_units(img_path.read_text(encoding="utf-8"))
        sd_img_blocks: list[str] = []
        dt_img_blocks: list[str] = []
        manifest_scenes: list[dict] = []
        used_asset_codes: list[str] = []

        for sid, body in raw_img_units:
            clean_p, asset_codes, scene_refs = _strip_kb_reread_and_scale_tags(body)
            job_name = f"ep{ep_id}_img_{sid}"
            p_hash = hashlib.sha256(clean_p.encode("utf-8")).hexdigest()[:16]
            sd_img_blocks.append(f"{sid} | {clean_p}")
            if re.fullmatch(r"\d{3}e", sid):
                # End keyframe for start_end_frame clips: an EDIT of the approved start image (same canvas/camera/light)
                dt_img_blocks.append(f"{job_name} |\nREF: {_frames_asset_name(ep_id, sid[:3] + '.jpg')}\n{clean_p}")
            else:
                dt_img_blocks.append(f"{job_name} |\n{clean_p}")
            for c in asset_codes:
                if c not in used_asset_codes:
                    used_asset_codes.append(c)
            manifest_scenes.append({
                "scene_id": sid,
                "job_name": job_name,
                "output_filename": f"{sid}.jpg",
                "ingredient_codes": asset_codes,
                "prior_scene_refs": scene_refs,
                "char_length": len(clean_p),
                "prompt_sha256": p_hash,
                "prompt": clean_p,
            })
            render_manifest["images"][sid] = {
                "job_name": job_name,
                "expected_filename": f"{sid}.jpg",
                "prompt_sha256": p_hash,
                "expected_aspect": "16:9",
            }

        sd_img_out = out_dir / f"flow_studio_director_images_{ep_id}.txt"
        sd_img_out.write_text("\n\n".join(sd_img_blocks) + "\n", encoding="utf-8", newline="\n")
        exported_files.append(str(sd_img_out))
        dt_img_out = out_dir / f"dt_flow_auto_images_{ep_id}.txt"
        dt_img_out.write_text("\n\n".join(dt_img_blocks) + "\n", encoding="utf-8", newline="\n")
        exported_files.append(str(dt_img_out))

        # Build ingredient inventory (reused master assets vs [NEW] episode assets needing user drag-and-drop)
        reused_assets, new_assets = [], []
        for code in used_asset_codes:
            row = reg_rows.get(code)
            src = row.source if row else ""
            cand_files = [ref_dir / f"{code}{ext}" for ext in IMAGE_EXTS if (ref_dir / f"{code}{ext}").exists()]
            file_str = str(cand_files[0]) if cand_files else str(ref_dir / f"{code}.png")
            auto_fixed = code.startswith(("char_", "env_", "props_", "group_", "unit_", "creature_"))
            entry = {
                "code": code,
                "tool_tag": f"@{code}",
                "plain_name": row.plain if row else code,
                "source": src or "unknown",
                "local_ref_path": file_str,
                "studio_director_group": "fixed (auto)" if auto_fixed else "fixed (SET MANUALLY — veh_ prefix)",
            }
            if "[NEW" in src.upper():
                new_assets.append(entry)
            else:
                reused_assets.append(entry)

        all_ids = [sc["scene_id"] for sc in manifest_scenes]
        pilot_ids = all_ids[:4]
        rem_scenes = manifest_scenes[4:]

        seq_waves = [
            {"wave_index": idx + 1, "scene_ids": chunk, "mode": "sequential_5_concurrent"}
            for idx, chunk in enumerate(_chunk_list([s["scene_id"] for s in rem_scenes], 5))
        ]

        # Group remaining scenes without prior_scene_refs by identical ingredient_codes tuple to minimize UI clicks
        buckets: dict[tuple[str, ...], list[str]] = {}
        dependent_ids: list[str] = []
        for sc in rem_scenes:
            if sc["prior_scene_refs"]:
                dependent_ids.append(sc["scene_id"])
            else:
                key = tuple(sorted(sc["ingredient_codes"]))
                buckets.setdefault(key, []).append(sc["scene_id"])

        grouped_waves = []
        w_idx = 1
        for ing_tuple, sids in sorted(buckets.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            for chunk in _chunk_list(sids, 5):
                grouped_waves.append({
                    "wave_index": w_idx,
                    "shared_ingredients": list(ing_tuple),
                    "scene_ids": chunk,
                })
                w_idx += 1
        for chunk in _chunk_list(dependent_ids, 5):
            grouped_waves.append({
                "wave_index": w_idx,
                "shared_ingredients": ["(attach scene_id ingredients + completed prior_scene_refs)"],
                "scene_ids": chunk,
            })
            w_idx += 1

        manifest = {
            "episode_id": f"EP_{ep_id}",
            "generated_at": now_iso(),
            "flow_hard_rules": {
                "image_model": "Nano Banana 2.1",
                "image_credit_cost": 0,
                "aspect_ratio": "16:9",
                "outputs_per_prompt": 1,
                "ignore_low_credit_banner_for_images": True,
                "never_use_playwright_filechooser_on_flow": True,
                "never_attach_scale_charts": ["group_scale_*", "props_scale_*"],
                "clear_prompt_box_after_wave_submit": True,
                "flow_grid_order_warning": "Newest tiles appear TOP-LEFT first (e.g. 014 -> 010); verify prompt text before saving NNN.jpg.",
                "non_blocking_4k_policy": "Download 4K Upscaled (5504x3072) strictly 1-at-a-time with 3-4s pause. On 'Upscaling failed!' toast: NEVER spam retry and NEVER pause remaining image waves — save 1K Original size immediately, log scene in pending_4k, and continue generating through the final scene.",
            },
            "ingredients": {
                "reused_master_assets_check_flow_library_first": reused_assets,
                "new_episode_assets_ask_user_drag_drop_once": new_assets,
            },
            "pilot_wave_4": pilot_ids,
            "sequential_waves_of_5": seq_waves,
            "ingredient_grouped_waves_of_5": grouped_waves,
            "scenes": manifest_scenes,
        }
        manifest_out = out_dir / f"flow_browser_manifest_{ep_id}.json"
        manifest_out.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        exported_files.append(str(manifest_out))
    else:
        print(f"[SKIP] Image file not found yet: {img_path}")

    # 2. Parse video_XX.md -> Studio Director Batch Video (.json)
    export_errors: list[str] = []
    allow_trim = bool(getattr(args, "allow_ref_trim", False))
    plan_p = ep_dir / state["files"].get("edit_plan", "edit_plan.json")
    provisional = False
    if plan_p.exists() and CANON.get("music_first"):
        try:
            provisional = bool(json.loads(plan_p.read_text(encoding="utf-8")).get("provisional_timeline"))
        except json.JSONDecodeError:
            provisional = False
    if provisional and not getattr(args, "allow_provisional", False):
        print("⚠️ VIDEO EXPORT SKIPPED: edit_plan.json has provisional_timeline=true (no master audio locked). "
              "Images are exported; run audio_tools build+retime first, or pass --allow-provisional.")
        render_manifest["video_export_skipped"] = "provisional_timeline"
    elif vid_path.exists():
        render_manifest["source_mtimes"]["video"] = round(vid_path.stat().st_mtime, 3)
        raw_vid_units = _parse_id_units(vid_path.read_text(encoding="utf-8"))
        sd_vid_items: list[dict] = []
        dt_start_blocks: list[str] = []
        dt_frames_blocks: list[str] = []
        for cid, body in raw_vid_units:
            brace_start = body.find("{")
            brace_end = body.rfind("}")
            if brace_start == -1 or brace_end == -1:
                print(f"Warning: Clip {cid} in {vid_path.name} has no JSON object; skipping.", file=sys.stderr)
                continue
            obj = json.loads(body[brace_start:brace_end + 1])
            item, err = _build_studio_director_video_item(cid, obj, ep_id=ep_id, allow_ref_trim=allow_trim)
            if err:
                export_errors.append(err)
                continue
            assert item is not None
            dt_block = item.pop("dt_block", "")
            if item.get("video_mode") == "start_end_frame":
                dt_frames_blocks.append(dt_block)
            else:
                sd_vid_items.append(item)
                dt_start_blocks.append(dt_block)
            render_manifest["videos"][cid] = {
                "job_name": item["job_name"],
                "expected_filename": item["expected_filename"],
                "video_mode": item.get("video_mode", "start_frame"),
                "flow_mode": item.get("flow_mode", "video"),
                "flow_model": item.get("flow_model", ""),
                "start_frame_file": item.get("start_frame_file", ""),
                "end_frame_file": item.get("end_frame_file", ""),
                "planned_duration_seconds": float(item["duration"][:-1]),
                "prompt_sha256": item["prompt_sha256"],
                "requires_audio": bool(item.get("dialogue") or (obj.get("audio") or {})),
                "expected_aspect": "16:9",
            }

        if export_errors:
            print(f"❌ export-flow FAILED ({len(export_errors)} ref overflow/policy errors):", file=sys.stderr)
            for e in export_errors:
                print(f"  - {e}", file=sys.stderr)
            return 1

        sd_vid_out = out_dir / f"flow_studio_director_videos_{ep_id}.json"
        sd_vid_out.write_text(json.dumps(sd_vid_items, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        exported_files.append(str(sd_vid_out))
        # Two clearly separated production tracks (canon video_production_modes)
        for track, blocks in (("start_frame", dt_start_blocks), ("start_end", dt_frames_blocks)):
            track_out = out_dir / f"dt_flow_auto_videos_{track}_{ep_id}.txt"
            if blocks:
                track_out.write_text("\n\n".join(blocks) + "\n", encoding="utf-8", newline="\n")
                exported_files.append(str(track_out))
            elif track_out.exists() and not args.out_dir:
                track_out.unlink()
        render_manifest["video_mode_summary"] = {
            "start_frame": len(dt_start_blocks),
            "start_end_frame": len(dt_frames_blocks),
            "render_order": "images (incl. NNNe end keyframes) -> start_frame track -> start_end track",
        }
        print(f"Video tracks: {len(dt_start_blocks)} start_frame + {len(dt_frames_blocks)} start_end_frame clips.")
    else:
        print(f"[SKIP] Video file not found yet: {vid_path}")

    rm_out = out_dir / f"render_manifest_{ep_id}.json"
    rm_out.write_text(json.dumps(render_manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    exported_files.append(str(rm_out))

    print(f"=== export-flow {ep_label(ep_id)} completed ({len(exported_files)} files) ===")
    for fp in exported_files:
        print(f"  -> {fp}")
    return 0


# ---------------------------------------------------------------------------
# verify-render & ingest-render (P0 ffprobe spec check + deterministic naming)
# ---------------------------------------------------------------------------
def _scan_path_hygiene(ep_dir: Path) -> list[str]:
    issues: list[str] = []
    for p in sorted(ep_dir.iterdir()):
        if p.name.startswith(".") or p.name.startswith("_backup_"):
            continue
        if any(ch == " " or ord(ch) > 127 for ch in p.name):
            issues.append(f"PATH HYGIENE: '{p.name}' contains spaces/non-ASCII — normalize to '{sanitize_ascii_name(p.name)}'.")
    return issues


def cmd_verify_render(args: argparse.Namespace) -> int:
    ep_dir = Path(args.ep_dir).resolve()
    if not ep_dir.exists():
        print(f"Error: Episode directory not found: {ep_dir}", file=sys.stderr)
        return 1
    state = load_or_init_state(ep_dir)
    ep_id = state_ep_id(state, ep_dir)
    img_dir = ep_dir / "image"
    vid_dir = ep_dir / "video"
    ep_plan_p = ep_dir / state["files"].get("edit_plan", "edit_plan.json")
    img_prompt_p = ep_dir / state["files"].get("image", f"image_{ep_id}.md")
    vid_prompt_p = ep_dir / state["files"].get("video", f"video_{ep_id}.md")
    qc_p = ep_dir / state["files"].get("qc_notes", f"qc_notes_{ep_id}.md")

    errors: list[str] = []
    warnings: list[str] = []
    warnings.extend(_scan_path_hygiene(ep_dir))

    # Expected scenes & clips
    expected_scenes: list[str] = []
    if img_prompt_p.exists():
        expected_scenes = [sid for sid, _ in _parse_id_units(img_prompt_p.read_text(encoding="utf-8"))]
    edit_clips: dict[str, dict] = {}
    if ep_plan_p.exists():
        try:
            ep_data = json.loads(ep_plan_p.read_text(encoding="utf-8"))
            for c in ep_data.get("clips") or []:
                if isinstance(c, dict) and c.get("clip_id"):
                    edit_clips[str(c["clip_id"])] = c
        except Exception as exc:
            errors.append(f"EDIT PLAN PARSE: {exc}")

    # Images ffprobe & naming check
    img_files = sorted([f for f in img_dir.iterdir() if f.is_file() and f.suffix.lower() in IMAGE_EXTS]) if img_dir.is_dir() else []
    img_res_counts: dict[str, int] = {}
    img_map: dict[str, Path] = {}
    img_dims: dict[str, str] = {}
    img_stale: list[str] = []
    img_prompt_mtime = img_prompt_p.stat().st_mtime if img_prompt_p.exists() else None
    for f in img_files:
        if not re.fullmatch(r"\d{3}e?", f.stem):
            errors.append(f"[image/{f.name}] MISNAMED: expected canonical 'NNN.jpg/.png' (or 'NNNe.jpg' end keyframe).")
        else:
            img_map[f.stem] = f
        info = ffprobe_media_info(f)
        if info["error"] or not info["width"] or not info["height"]:
            errors.append(f"[image/{f.name}] FFPROBE ERROR: {info['error'] or 'missing dimensions'}")
            continue
        res = f"{info['width']}x{info['height']}"
        img_dims[f.stem] = res
        img_res_counts[res] = img_res_counts.get(res, 0) + 1
        ar = info["aspect_ratio"] or 0.0
        if abs(ar - (16.0 / 9.0)) > 0.03:
            errors.append(f"[image/{f.name}] ASPECT ERROR: {res} (AR={ar:.3f} != 16:9).")
        if img_prompt_mtime and f.stat().st_mtime + 1.0 < img_prompt_mtime:
            img_stale.append(f.name)

    if len(img_res_counts) > 1:
        warnings.append(f"IMAGE RESOLUTION MIXED: {img_res_counts} — normalize to one consistent resolution before video generation.")
    if img_stale:
        warnings.append(f"STALE IMAGE RENDER: {len(img_stale)} file(s) older than {img_prompt_p.name} ({img_stale[:5]}).")
    if expected_scenes and img_files:
        miss_img = [s for s in expected_scenes if s not in img_map]
        if miss_img:
            errors.append(f"MISSING IMAGES ({len(miss_img)}): {miss_img[:10]}")

    # start_end_frame clips: START and END images must exist with identical pixel size (else Flow crossfades)
    if vid_prompt_p.exists() and img_dims:
        for cid, body in _parse_id_units(vid_prompt_p.read_text(encoding="utf-8")):
            b0, b1 = body.find("{"), body.rfind("}")
            if b0 == -1 or b1 == -1:
                continue
            try:
                vobj = json.loads(body[b0:b1 + 1])
            except json.JSONDecodeError:
                continue
            if str(vobj.get("video_mode", "")).lower() != "start_end_frame":
                continue
            shots_v = vobj.get("shots") if isinstance(vobj.get("shots"), list) else []
            anchor = shots_v[0].get("image_anchor", "") if shots_v and isinstance(shots_v[0], dict) else ""
            s_stem = Path(str(vobj.get("start_frame_image") or anchor or f"{cid.split('-')[0]}.jpg")).stem
            e_stem = Path(str(vobj.get("end_frame_image", ""))).stem
            missing_fr = [s for s in (s_stem, e_stem) if s and s not in img_dims]
            if missing_fr:
                errors.append(f"[{cid}] FRAMES NOT READY: start/end image(s) {missing_fr} not on disk — render them before the start_end track.")
            elif img_dims[s_stem] != img_dims[e_stem]:
                errors.append(f"[{cid}] FRAMES SIZE MISMATCH: {s_stem} is {img_dims[s_stem]} but {e_stem} is {img_dims[e_stem]} — normalize both frames to one size.")

    # Videos ffprobe & naming check
    vid_exts = (".mp4", ".mov", ".mkv", ".webm")
    vid_files = sorted([f for f in vid_dir.iterdir() if f.is_file() and f.suffix.lower() in vid_exts]) if vid_dir.is_dir() else []
    vid_res_counts: dict[str, int] = {}
    vid_map: dict[str, Path] = {}
    vid_stale: list[str] = []
    vid_dur_drift: list[str] = []
    vid_silent: list[str] = []
    vid_prompt_mtime = vid_prompt_p.stat().st_mtime if vid_prompt_p.exists() else None
    for f in vid_files:
        if not re.fullmatch(r"\d{3}(?:-\d{3})?", f.stem):
            errors.append(f"[video/{f.name}] MISNAMED: expected canonical 'NNN.mp4' or 'NNN-NNN.mp4'.")
        else:
            vid_map[f.stem] = f
        info = ffprobe_media_info(f)
        if info["error"] or not info["width"] or not info["height"]:
            errors.append(f"[video/{f.name}] FFPROBE ERROR: {info['error'] or 'missing video stream'}")
            continue
        res = f"{info['width']}x{info['height']}"
        vid_res_counts[res] = vid_res_counts.get(res, 0) + 1
        ar = info["aspect_ratio"] or 0.0
        if abs(ar - (16.0 / 9.0)) > 0.03:
            errors.append(f"[video/{f.name}] ASPECT ERROR: {res} (AR={ar:.3f} != 16:9).")
        if not info["has_audio"]:
            vid_silent.append(f.name)
        if f.stem in edit_clips and info["duration"] is not None:
            planned = float(edit_clips[f.stem]["duration_seconds"])
            if abs(info["duration"] - planned) > 0.5:
                vid_dur_drift.append(f"{f.name} ({info['duration']:.2f}s vs planned {planned:.0f}s)")
        if vid_prompt_mtime and f.stat().st_mtime + 1.0 < vid_prompt_mtime:
            vid_stale.append(f.name)

    if len(vid_res_counts) > 1:
        warnings.append(f"VIDEO RESOLUTION MIXED: {vid_res_counts}.")
    elif vid_res_counts and "1920x1080" not in vid_res_counts:
        warnings.append(f"VIDEO SPEC DRIFT: rendered at {vid_res_counts} instead of final 1920x1080 target (upscale needed).")
    if vid_dur_drift:
        warnings.append(f"VIDEO DURATION DRIFT ({len(vid_dur_drift)}): {', '.join(vid_dur_drift[:6])}{'…' if len(vid_dur_drift) > 6 else ''}.")
    if vid_silent:
        warnings.append(f"VIDEO NO AUDIO STREAM ({len(vid_silent)}): {vid_silent[:6]}.")
    if vid_stale:
        warnings.append(f"STALE VIDEO RENDER: {len(vid_stale)} file(s) older than {vid_prompt_p.name} ({vid_stale[:5]}).")
    if edit_clips and vid_files:
        miss_vid = [cid for cid in edit_clips if cid not in vid_map]
        extra_vid = [cid for cid in vid_map if cid not in edit_clips]
        if miss_vid:
            errors.append(f"MISSING VIDEOS ({len(miss_vid)}): {miss_vid[:10]}")
        if extra_vid:
            warnings.append(f"EXTRA VIDEOS ({len(extra_vid)}): {extra_vid[:10]}")

    # pipeline_state & qc_notes disk integrity check
    rr_status = str((state.get("render_review") or {}).get("status", "")).lower()
    if "approved" in rr_status and (len(img_files) == 0 or len(vid_files) == 0):
        errors.append(f"STATE INTEGRITY: pipeline_state render_review='{rr_status}' but disk has {len(img_files)} images, {len(vid_files)} videos.")
    if qc_p.exists():
        qc_txt = qc_p.read_text(encoding="utf-8", errors="replace")
        if re.search(r"54\s*/\s*54.*USABLE|VERIFIED_CLEAN", qc_txt) and len(img_files) == 0:
            errors.append(f"QC/DISK MISMATCH: {qc_p.name} claims 54/54 verified images but {img_dir} has 0 images on disk.")
        if len(vid_files) > 0 and len([ln for ln in qc_txt.splitlines() if ln.strip().startswith("|")]) <= 2:
            warnings.append(f"UNREVIEWED RENDERS: {len(vid_files)} videos on disk but {qc_p.name} has 0 QC rows.")

    # Optional Auto-QC integration (0-Token Gatekeeper L-03)
    if getattr(args, "run_auto_qc", False):
        sc_dir = Path(os.environ.get("FWW_STUDIO_CORE_DIR", r"E:\studio_core"))
        venv_py = sc_dir / ".venv_qc" / "Scripts" / "python.exe"
        py_exe = str(venv_py) if venv_py.exists() else sys.executable
        env_qc = dict(os.environ)
        prev_pp = env_qc.get("PYTHONPATH", "")
        env_qc["PYTHONPATH"] = f"{sc_dir}{os.pathsep}{prev_pp}".strip(os.pathsep)
        proc = subprocess.run(
            [py_exe, "-m", "auto_qc", "episode", "--ep-dir", str(ep_dir)],
            capture_output=True, text=True, encoding="utf-8", errors="replace", env=env_qc,
        )
        if proc.returncode != 0:
            print(f"Error running auto_qc (exit {proc.returncode}): {proc.stderr or proc.stdout}", file=sys.stderr)
            return 1

    explicit_aqc = getattr(args, "auto_qc_json", None)
    aqc_path = Path(explicit_aqc) if explicit_aqc else (ep_dir / "qc_reports" / f"auto_qc_{ep_id}.json")
    auto_qc_summary: dict = {
        "present": False,
        "total": 0,
        "auto_pass": 0,
        "flagged_warn": 0,
        "flagged_error": 0,
        "flagged_items": [],
    }
    if explicit_aqc and not aqc_path.exists():
        errors.append(f"AUTO-QC REPORT MISSING: {aqc_path}")
    elif aqc_path.exists():
        try:
            aqc_data = json.loads(aqc_path.read_text(encoding="utf-8"))
            items = aqc_data.get("items") or []
            ap = fw = fe = 0
            flagged_items: list[dict] = []
            for it in items:
                if not isinstance(it, dict):
                    continue
                verdict = str(it.get("verdict", "AUTO_PASS"))
                if verdict == "AUTO_PASS":
                    ap += 1
                    continue
                if verdict == "FLAGGED_ERROR":
                    fe += 1
                else:
                    fw += 1
                flag_strs = []
                for fl in it.get("flags") or []:
                    if isinstance(fl, dict):
                        flag_strs.append(f"{fl.get('code', 'FLAG')}: {fl.get('detail', '')}".strip(": "))
                    else:
                        flag_strs.append(str(fl))
                flagged_items.append({
                    "id": str(it.get("id", "?")),
                    "kind": str(it.get("kind", "?")),
                    "verdict": verdict,
                    "flags": flag_strs,
                })
            auto_qc_summary = {
                "present": True,
                "total": len(items),
                "auto_pass": ap,
                "flagged_warn": fw,
                "flagged_error": fe,
                "flagged_items": flagged_items,
            }
        except Exception as exc:
            errors.append(f"AUTO-QC PARSE ERROR ({aqc_path.name}): {exc}")

    report = {
        "episode": ep_label(ep_id),
        "images_count": len(img_files),
        "images_resolutions": img_res_counts,
        "videos_count": len(vid_files),
        "videos_resolutions": vid_res_counts,
        "errors": errors,
        "warnings": warnings,
        "auto_qc_summary": auto_qc_summary,
    }
    if getattr(args, "json_out", None):
        out_p = Path(args.json_out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    strict = bool(getattr(args, "strict", False))
    if getattr(args, "gatekeeper", False):
        has_fatal = bool(errors) or auto_qc_summary["flagged_error"] > 0 or (
            strict and (bool(warnings) or auto_qc_summary["flagged_warn"] > 0)
        )
        has_nonfatal = bool(warnings) or auto_qc_summary["flagged_warn"] > 0
        if not has_fatal and not has_nonfatal:
            print(
                f"0-TOKEN GATEKEEPER [{ep_label(ep_id)}]: PASS "
                f"(images={len(img_files)}, videos={len(vid_files)}, "
                f"auto_pass={auto_qc_summary['auto_pass']}, flagged=0) — 0 action required."
            )
            return 0
        status_lbl = "BLOCKED" if has_fatal else "WARN"
        print(
            f"0-TOKEN GATEKEEPER [{ep_label(ep_id)}]: {status_lbl} "
            f"(images={len(img_files)}, videos={len(vid_files)}, "
            f"auto_pass={auto_qc_summary['auto_pass']}, "
            f"flagged_warn={auto_qc_summary['flagged_warn']}, flagged_error={auto_qc_summary['flagged_error']})"
        )
        for w in warnings:
            print(f"  ⚠️ {w}")
        for e in errors:
            print(f"  ❌ {e}")
        for fi in auto_qc_summary["flagged_items"]:
            icon = "❌" if fi["verdict"] == "FLAGGED_ERROR" else "⚠️"
            print(f"  {icon} [{fi['kind']}:{fi['id']}] {fi['verdict']} — {'; '.join(fi['flags'])}")
        return 1 if has_fatal else 0

    print(f"=== verify-render {ep_label(ep_id)}: {len(img_files)} images {img_res_counts}, {len(vid_files)} videos {vid_res_counts} ===")
    if auto_qc_summary["present"]:
        print(
            f"  Auto-QC: {auto_qc_summary['auto_pass']} AUTO_PASS, "
            f"{auto_qc_summary['flagged_warn']} FLAGGED_WARN, {auto_qc_summary['flagged_error']} FLAGGED_ERROR"
        )
    for w in warnings:
        print(f"  ⚠️ {w}")
    for e in errors:
        print(f"  ❌ {e}")
    if errors or (strict and warnings):
        return 1
    return 0


def cmd_ingest_render(args: argparse.Namespace) -> int:
    ep_dir = Path(args.ep_dir).resolve()
    src_dir = Path(args.src_dir).resolve()
    if not ep_dir.exists() or not src_dir.exists():
        print("Error: --ep-dir and --src-dir must both exist.", file=sys.stderr)
        return 1
    state = load_or_init_state(ep_dir)
    ep_id = state_ep_id(state, ep_dir)
    kind = args.kind
    exts = IMAGE_EXTS if kind == "image" else (".mp4", ".mov", ".mkv", ".webm")
    dest_dir = ep_dir / ("image" if kind == "image" else "video")

    # Build clip & reference hash lookup for deterministic + perceptual matching
    ep_plan_p = ep_dir / state["files"].get("edit_plan", "edit_plan.json")
    scene_to_clip: dict[str, str] = {}
    if ep_plan_p.exists():
        ep_data = json.loads(ep_plan_p.read_text(encoding="utf-8"))
        for c in ep_data.get("clips") or []:
            cid = str(c.get("clip_id", ""))
            for sc in c.get("source_scenes") or []:
                scene_to_clip[str(sc)] = cid

    ref_hashes: dict[str, int] = {}
    img_dir = ep_dir / "image"
    if img_dir.is_dir():
        for im in sorted(img_dir.iterdir()):
            if im.is_file() and re.fullmatch(r"\d{3}", im.stem) and im.suffix.lower() in IMAGE_EXTS:
                try:
                    ref_hashes[im.stem] = dhash_image(im)
                except Exception:
                    pass

    candidates = sorted(p for p in src_dir.rglob("*") if p.is_file() and p.suffix.lower() in exts)
    if not candidates:
        print(f"No {kind} files found in {src_dir}")
        return 0

    planned: list[dict] = []
    unmatched: list[str] = []
    threshold = int(args.dhash_threshold)
    with tempfile.TemporaryDirectory(prefix="ingest_dhash_") as tmp_dir:
        tmp_p = Path(tmp_dir)
        for src in candidates:
            info = ffprobe_media_info(src)
            target_id = None
            method = ""

            # 1. Explicit job tag: ep40_img_001 / ep40_vid_001-002
            m_job = re.search(rf"ep{ep_id}_(?:img|vid)_(\d{{3}}(?:-\d{{3}})?)", src.stem, re.I)
            if m_job:
                target_id = m_job.group(1)
                method = "job_name"
            # 2. Leading canonical ID: 001_hash.mp4 or 002-003_v1.mp4
            if not target_id:
                m_lead = re.match(r"^(\d{3}(?:-\d{3})?)(?:[_\s.-]|$)", src.stem)
                if m_lead:
                    target_id = m_lead.group(1)
                    method = "leading_id"
            # 3. Perceptual dHash fallback against EP_XX/image/001..NNN
            if not target_id and ref_hashes:
                probe_img = src
                if kind == "video":
                    probe_img = tmp_p / f"{sanitize_ascii_name(src.stem)}.png"
                    if not extract_video_first_frame(src, probe_img):
                        probe_img = None
                if probe_img and probe_img.exists():
                    try:
                        h = dhash_image(probe_img)
                        best_sid, best_dist = min(
                            ((sid, dhash_hamming(h, rh)) for sid, rh in ref_hashes.items()),
                            key=lambda kv: kv[1],
                        )
                        if best_dist <= threshold:
                            target_id = best_sid if kind == "image" else scene_to_clip.get(best_sid, best_sid)
                            method = f"dhash(dist={best_dist})"
                    except Exception:
                        pass

            if not target_id:
                unmatched.append(f"{src.name} (sanitized={sanitize_ascii_name(src.name, preserve_ext=True)})")
                continue

            ext = src.suffix.lower() if kind == "image" else ".mp4"
            dst = dest_dir / f"{target_id}{ext}"
            planned.append({"src": src, "dst": dst, "method": method, "info": info})

    print(f"=== ingest-render ({'APPLY' if args.apply else 'DRY-RUN'}) {ep_label(ep_id)} [{kind}] ===")
    for item in planned:
        info = item["info"]
        res = f"{info['width']}x{info['height']}" if info.get("width") else "unknown"
        dur_s = f" {info['duration']:.2f}s" if info.get("duration") is not None else ""
        print(f"  [{item['method']}] {item['src'].name} -> {item['dst'].name} ({res}{dur_s})")
        if args.apply:
            dest_dir.mkdir(parents=True, exist_ok=True)
            if item["dst"].exists() and not args.overwrite:
                print(f"    [SKIP EXISTS] {item['dst']} (pass --overwrite to replace)", file=sys.stderr)
                continue
            tmp_dst = item["dst"].with_name(f".{item['dst'].stem}.partial{item['dst'].suffix}")
            shutil.copy2(item["src"], tmp_dst)
            tmp_dst.replace(item["dst"])
    for u in unmatched:
        print(f"  [UNMATCHED] {u}")
    return 0


# ---------------------------------------------------------------------------
# v7.9 — video track planner + deterministic Seedance 7-block compiler
# ---------------------------------------------------------------------------
def _load_video_objs(vid_path: Path) -> list[tuple[str, dict]]:
    out: list[tuple[str, dict]] = []
    for cid, body in _parse_id_units(vid_path.read_text(encoding="utf-8")):
        b0, b1 = body.find("{"), body.rfind("}")
        if b0 == -1 or b1 == -1:
            continue
        try:
            out.append((cid, json.loads(body[b0:b1 + 1])))
        except json.JSONDecodeError:
            continue
    return out


def suggest_video_mode(cid: str, obj: dict) -> tuple[str, str]:
    """Rule-based track suggestion (canon video_production_modes). Returns (mode, reason)."""
    se = ((CANON.get("video_production_modes") or {}).get("modes") or {}).get("start_end_frame", {})
    max_rc = int(se.get("max_readable_characters", 2))
    max_s = float(se.get("max_seconds", 8))
    shots = [s for s in (obj.get("shots") or []) if isinstance(s, dict)]
    ids = [p for p in cid.split("-") if re.fullmatch(r"\d{3}", p)]
    dur = float(_format_sec_token(obj.get("duration", "6s"))[:-1])
    if len(ids) < 2:
        return "start_frame", "single scene: keep I2V from NNN.jpg (add NNNe end keyframe only if the settle pose must be locked)"
    envs = {str(s.get("environment_reference", "")).strip().lower() for s in shots}
    rc = max((len(s.get("readable_characters") or []) for s in shots), default=0)
    if len(envs) > 1:
        return "start_frame", f"camera/env changes between shots {sorted(envs)} -> split or keep start_frame"
    if rc > max_rc:
        return "start_frame", f"{rc} readable characters (> {max_rc}) -> frames interpolation would morph"
    if dur > max_s + 0.05:
        return "start_frame", f"{dur:g}s > {max_s:g}s interpolation limit"
    return "start_end_frame", f"same set/camera ({next(iter(envs)) or 'n/a'}), <= {max_rc} characters -> START {ids[0]}.jpg / END {ids[-1]}.jpg as ONE continuous shot"


def cmd_suggest_video_modes(args: argparse.Namespace) -> int:
    ep_dir = Path(args.ep_dir).resolve()
    state = load_or_init_state(ep_dir)
    ep_id = state_ep_id(state, ep_dir)
    vid_path = ep_dir / state["files"]["video"]
    if not vid_path.exists():
        print(f"Error: {vid_path} not found", file=sys.stderr)
        return 1
    rows = []
    for cid, obj in _load_video_objs(vid_path):
        mode, why = suggest_video_mode(cid, obj)
        cur = str(obj.get("video_mode") or "start_frame")
        rows.append({"clip_id": cid, "current": cur, "suggested": mode, "reason": why,
                     "shots": len(obj.get("shots") or [])})
    n_se = sum(r["suggested"] == "start_end_frame" for r in rows)
    print(f"=== suggest-video-modes {ep_label(ep_id)}: {len(rows)} clips -> {len(rows) - n_se} start_frame + {n_se} start_end_frame ===")
    for r in rows:
        mark = "  " if r["current"] == r["suggested"] else "->"
        print(f" {mark} {r['clip_id']:9} {r['suggested']:16} (shots={r['shots']}) {r['reason']}")
    if args.json_out:
        Path(args.json_out).write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


TAG_DESC_RE = re.compile(r"@([a-z0-9_]+) anchors (.+?)(?=; @[a-z0-9_]+ anchors |\.\s*$)", re.M)


def _harvest_tag_descriptions(seedance_text: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for line in seedance_text.splitlines():
        if line.startswith("[Subject & Reference Locks]"):
            for m in TAG_DESC_RE.finditer(line.replace("[Subject & Reference Locks] ", "")):
                out.setdefault(m.group(1).lower(), m.group(2).strip())
    return out


def compile_seedance_block(cid: str, obj: dict, tag_desc: dict[str, str], reg_rows: dict) -> str:
    sc = CANON.get("seedance_compiler") or {}
    dur = _format_sec_token(obj.get("duration", "8s"))
    d = dur[:-1]
    shots = [s for s in (obj.get("shots") or []) if isinstance(s, dict)]
    cam = obj.get("camera") or {}
    subj = obj.get("subjects_and_staging") or {}
    dlg = obj.get("dialogue") or {}
    mode = str(obj.get("video_mode") or "start_frame").lower()
    tags = []
    for m in TAG_RE.finditer(str(obj.get("references", ""))):
        c = m.group(1).lower()
        if c not in tags and not c.startswith(("group_scale_", "props_scale_", "using_")):
            tags.append(c)
    locks = []
    for c in tags:
        desc = tag_desc.get(c) or (reg_rows[c].desc if c in reg_rows else c.replace("_", " "))
        locks.append(f"@{c} anchors {desc}")

    def fmt(x) -> str:
        return _format_sec_token(x)[:-1]

    s0 = shots[0] if shots else {}
    lines = [
        f"{cid} |",
        f"{d}-second {sc.get('style_prefix', 'high-end')} 3D stylized 16:9 {sc.get('genre', 'animated')} sequence "
        f"(clip {cid}, single full-screen cinema image, zero grid borders).",
        "[Subject & Reference Locks] " + "; ".join(locks) + ".",
    ]
    opening = f"[Opening Frame] At 0s ({s0.get('framing', cam.get('framing', ''))}): {subj.get('cast_positions', '')} {s0.get('action', '')}".strip()
    if mode == "start_end_frame":
        opening += (f" Start frame {obj.get('start_frame_image', '')} -> end frame {obj.get('end_frame_image', '')}: "
                    f"ONE continuous shot, no cuts.")
    lines.append(re.sub(r"\s{2,}", " ", opening))
    lines.append("[Action]")
    for i, s in enumerate(shots, 1):
        cut = "Whip-fast straight cut, " if i > 1 else ""
        lines.append(f"- {fmt(s.get('start', 0))}-{fmt(s.get('end', d))}s (Shot {i} — {cut}{s.get('framing', '')}): {s.get('action', '')}")
    beats = [b for b in (obj.get("timed_beats") or []) if isinstance(b, dict)]
    lines.append(f"[Beat Timeline ({len(beats)} beats)]")
    for b in beats:
        lines.append(f"  * {float(b.get('start', 0)):.1f}-{float(b.get('end', 0)):.1f}s: {b.get('action', '')}")
    cam_parts = [f"Shot {i} ({fmt(s.get('start', 0))}-{fmt(s.get('end', d))}s): {s.get('framing', '')}." for i, s in enumerate(shots, 1)]
    lines.append("[Camera] " + " ".join(cam_parts) + f" {cam.get('movement', '')}" +
                 (" Straight hard cuts only." if len(shots) > 1 else " One continuous camera move."))
    if dlg.get("lyric_cue"):
        voice = f"Lyric cue: {dlg.get('lyric_cue')}. Voice direction (3-Force): {dlg.get('voice_direction') or sc.get('voice_default', '')}"
    elif dlg.get("speech") and not str(dlg.get("speech")).lower().startswith("no spoken"):
        voice = (f"English dialogue: {dlg.get('speech')} Voice direction (3-Force): {sc.get('voice_default', '')} "
                 f"Lip-sync: {dlg.get('lip_sync', '')}")
    else:
        voice = "English dialogue: No spoken words."
    lines.append(f"[Style & Audio] {obj.get('lighting_lock', '')} {sc.get('style_suffix', '')} {voice}".strip())
    endl = (obj.get("constraints") or {}).get("end_frame_lock") or obj.get("end_frame", "")
    neg = obj.get("negative_prompt") or sc.get("negative_default", "")
    lines.append(f"[Constraints] End frame lock: {endl} Negative Prompt: {neg}.")
    return "\n".join(re.sub(r"[ \t]{2,}", " ", ln) for ln in lines)


def cmd_compile_seedance(args: argparse.Namespace) -> int:
    ep_dir = Path(args.ep_dir).resolve()
    state = load_or_init_state(ep_dir)
    ep_id = state_ep_id(state, ep_dir)
    vid_path = ep_dir / state["files"]["video"]
    sd_path = ep_dir / f"video_prompts_seedance_{ep_id}.md"
    reg_path = ep_dir / state["files"]["tag_registry"]
    registry = Registry.from_file(reg_path, CANON, ep_id) if reg_path.exists() else Registry([], None, CANON, ep_id)
    reg_rows = {r.code.lower(): r for r in registry.rows}
    tag_desc = _harvest_tag_descriptions(sd_path.read_text(encoding="utf-8")) if sd_path.exists() else {}
    objs = _load_video_objs(vid_path)
    title = f"# {ep_label(ep_id)} — NON-STORYBOARD 7-BLOCK VIDEO PROMPTS (compiled from {vid_path.name} · {len(objs)} clips)"
    text = title + "\n\n" + "\n\n".join(compile_seedance_block(cid, o, tag_desc, reg_rows) for cid, o in objs) + "\n"
    out = sd_path if args.write else (ep_dir / "batches" / f"video_prompts_seedance_{ep_id}.compiled.md")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8", newline="\n")
    print(f"=== compile-seedance {ep_label(ep_id)}: {len(objs)} blocks ({len(tag_desc)} harvested tag descriptions) -> {out}")
    return 0



PHASE_ORDER = [
    "PHASE_1_IDEA_AND_REF_PROMPTS",
    "PHASE_2_KB_LEDGER_EDITPLAN",
    "PHASE_3_PROMPTS_READY",
    "PHASE_4_IMAGES_RENDERED",
    "PHASE_5_VIDEOS_RENDERED",
    "PHASE_6_QC_APPROVED",
    "PHASE_7_MASTER_READY",
    "PHASE_8_PUBLISHED",
    "CLOSED",
]

MACRO_CLIP_RE = re.compile(r"^(M\d{2}[a-z]?)_(\d{3}-\d{3})_(\d+s)(.*)$", re.IGNORECASE)
VERSION_SUFFIX_RE = re.compile(r"(?:\s*\(\d+\)|_v\d+|_\d{8}-\d{4}_v\d+)$", re.IGNORECASE)
EP_RANGE_CLIP_RE = re.compile(r"^EP\d{2}_(\d{3}-\d{3})(?:_.*)?$", re.IGNORECASE)
STALE_SYNC_HOURS_THRESHOLD = 48.0


def _phase_rank(phase: str) -> int:
    ph = str(phase or "").strip()
    if ph.startswith("CLOSED"):
        return 9
    m = re.match(r"PHASE_(\d+)", ph)
    return int(m.group(1)) if m else 0


def _parse_iso_ts(val: str | None) -> float | None:
    if not val:
        return None
    try:
        return datetime.fromisoformat(str(val).replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None


def _ensure_human_checkpoints(state: dict) -> dict:
    """Return normalized human_checkpoints without ever auto-approving from disk."""
    hc = dict(state.get("human_checkpoints") or {})
    defaults = {
        "idea_and_refs_approved": False,
        "kb_approved": False,
        "prompts_approved": False,
        "qc_approved": False,
        "master_approved": False,
        "publish_approved": False,
        "qc_approved_by": None,
        "qc_approved_at": None,
        "reviewed_ids": list((state.get("render_review") or {}).get("reviewed_ids") or []),
    }
    for k, v in defaults.items():
        hc.setdefault(k, v)
    return hc


def _ensure_master(state: dict) -> dict:
    m = dict(state.get("master") or {})
    for k, v in (("ready", False), ("path", None), ("resolution", None), ("duration_seconds", None), ("sha256", None), ("updated_at", None)):
        m.setdefault(k, v)
    return m


def _ensure_publish(state: dict) -> dict:
    p = dict(state.get("publish") or {})
    for k, v in (("published", False), ("platform", "youtube"), ("url", None), ("published_at", None)):
        p.setdefault(k, v)
    return p


def _load_macro_plan_clips(ep_dir: Path, ep_id: str) -> tuple[list[dict], str | None]:
    """Load macro clip definitions from batches/muse2_full_20_30s_XX.json if present."""
    p = ep_dir / "batches" / f"muse2_full_20_30s_{ep_id}.json"
    if not p.exists():
        return [], None
    try:
        raw = json.loads(p.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return [], None
    items = raw if isinstance(raw, list) else (raw.get("clips") if isinstance(raw, dict) else [])
    out = []
    for it in items or []:
        if not isinstance(it, dict):
            continue
        mid = str(it.get("macro_id") or "").strip()
        sc = it.get("scenes") or []
        if mid:
            srange = f"{sc[0]}-{sc[-1]}" if len(sc) >= 2 else (str(sc[0]) if sc else "")
            out.append({"clip_id": mid, "scene_range": srange, "scenes": [str(x) for x in sc]})
    return out, f"batches/{p.name}"


def _newest_media_mtime(ep_dir: Path, ep_id: str) -> tuple[float | None, str | None]:
    newest: float | None = None
    newest_rel: str | None = None
    for sub in ("image", "video", "refs", f"refs_{ep_id}"):
        d = ep_dir / sub
        if not d.is_dir():
            continue
        for p in d.iterdir():
            if not p.is_file():
                continue
            if p.suffix.lower() not in IMAGE_EXTS + (".mp4", ".mov", ".webm"):
                continue
            mt = p.stat().st_mtime
            if newest is None or mt > newest:
                newest = mt
                newest_rel = f"{sub}/{p.name}"
    return newest, newest_rel


def _match_video_files(
    vid_files: list[Path],
    expected_clips: list[str],
    delivery_mode: str,
    manifest_map: dict[str, dict] | None = None,
    macro_ranges: dict[str, str] | None = None,
) -> dict:
    """Match .mp4 files on disk against expected clip IDs (single, merged, macro, and versioned).

    Versioned files (e.g. '001 (2).mp4', 'M07_027-030_22s (2).mp4', '001_v2.mp4') are ALWAYS
    reported explicitly in `versioned_videos` and NEVER silently counted as clean canonical clips
    unless explicitly declared in `render_manifest.json` (and even then still flagged).
    """
    expected_set = set(expected_clips)
    canonical_matched: dict[str, str] = {}
    manifest_present: dict[str, str] = {}
    versioned_videos: list[dict] = []
    unmatched_videos: list[str] = []

    fname_to_path = {p.name: p for p in vid_files}
    claimed_files: set[str] = set()

    # 1. If render_manifest.json explicitly maps clip_id -> filename, check those exact files first.
    if manifest_map:
        for cid, entry in manifest_map.items():
            fn = str(entry.get("filename") or "")
            if fn and fn in fname_to_path:
                claimed_files.add(fn)
                manifest_present[cid] = fn
                stem = Path(fn).stem
                is_ver = bool(VERSION_SUFFIX_RE.search(stem)) or bool(entry.get("is_versioned_filename"))
                is_nonstd = bool(EP_RANGE_CLIP_RE.match(stem)) or bool(entry.get("naming_note"))
                if is_ver or is_nonstd:
                    versioned_videos.append({
                        "filename": fn,
                        "clip_id": cid,
                        "reason": entry.get("naming_note") or "versioned_or_non_canonical_filename",
                        "in_render_manifest": True,
                    })
                else:
                    canonical_matched[cid] = fn

    # 2. Match remaining .mp4 files by canonical or versioned grammar.
    for p in vid_files:
        if p.name in claimed_files:
            continue
        stem = p.stem
        ver_m = VERSION_SUFFIX_RE.search(stem)
        clean_stem = VERSION_SUFFIX_RE.sub("", stem).strip() if ver_m else stem

        # 2a. Exact single/merged clip ID (e.g. 001, 002-003)
        if clean_stem in expected_set:
            if ver_m:
                versioned_videos.append({
                    "filename": p.name,
                    "clip_id": clean_stem,
                    "reason": f"version_suffix:{ver_m.group(0).strip()}",
                    "in_render_manifest": False,
                })
            else:
                canonical_matched.setdefault(clean_stem, p.name)
            continue

        # 2b. Macro clip filename: M01_001-004_24s[.mp4], M01a_001-002_12s, M08_031-034_26s_phuong_an_sai
        mm = MACRO_CLIP_RE.match(clean_stem)
        if mm:
            mid = mm.group(1)
            mid_base = re.sub(r"[a-z]$", "", mid, flags=re.IGNORECASE)
            target_id = mid if mid in expected_set else (mid_base if mid_base in expected_set else None)
            if target_id:
                if ver_m:
                    versioned_videos.append({
                        "filename": p.name,
                        "clip_id": target_id,
                        "reason": f"version_suffix:{ver_m.group(0).strip()}",
                        "in_render_manifest": False,
                    })
                else:
                    canonical_matched.setdefault(target_id, p.name)
                continue

        # 2c. Non-standard EP_XX scene-range replacement (e.g. EP40_023-026_wrapped_dad_present.mp4)
        em = EP_RANGE_CLIP_RE.match(clean_stem)
        if em and macro_ranges:
            sr = em.group(1)
            matched_mid = next((k for k, v in macro_ranges.items() if v == sr), None)
            if matched_mid:
                versioned_videos.append({
                    "filename": p.name,
                    "clip_id": matched_mid,
                    "reason": "non_canonical_replacement_filename",
                    "in_render_manifest": False,
                })
                continue

        unmatched_videos.append(p.name)

    present_ids = set(canonical_matched) | set(manifest_present)
    missing_videos = [c for c in expected_clips if c not in present_ids]
    return {
        "canonical_matched": canonical_matched,
        "manifest_present": manifest_present,
        "present_count": len(present_ids),
        "canonical_count": len(canonical_matched),
        "versioned_videos": versioned_videos,
        "unmatched_videos": unmatched_videos,
        "missing_videos": missing_videos,
    }


def _detect_delivery_mode_from_decisions(ep_dir: Path, ep_id: str) -> str | None:
    """Detect delivery_mode from decisions_XX.md when explicitly locked."""
    dp = ep_dir / f"decisions_{ep_id}.md"
    if not dp.exists():
        return None
    txt = dp.read_text(encoding="utf-8", errors="replace")
    if re.search(r"muse\s+video\s*2|muse2_macro|macro\s+clips?\s*\(?14|pure\s+meta\s+muse", txt, re.IGNORECASE):
        return "muse2_macro"
    return None


def _compute_phase1_readiness(ep_dir: Path, ep_id: str, state: dict) -> dict:
    """Measure real Phase 1 asset readiness from tag_registry_XX.md, refs/, contact sheet, and visual truth."""
    files = state.get("files", {})
    reg_p = ep_dir / files.get("tag_registry", f"tag_registry_{ep_id}.md")
    rows = parse_registry_rows(reg_p.read_text(encoding="utf-8", errors="replace"))[0] if reg_p.exists() else []

    refs_dir = ep_dir / files.get("refs_dir", "refs")
    alt_refs_dir = ep_dir / f"refs_{ep_id}"
    active_refs_dir = refs_dir if (refs_dir.is_dir() and any(refs_dir.iterdir())) else (alt_refs_dir if alt_refs_dir.is_dir() else refs_dir)
    ref_stems = {p.stem.lower(): p for p in active_refs_dir.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXTS} if active_refs_dir.is_dir() else {}

    missing_refs: list[str] = []
    review_only_refs: list[str] = []

    for r in rows:
        code = r.code.lower()
        if code not in ref_stems:
            missing_refs.append(r.code)
        if code.startswith("props_") and ("_grid" in code or code.startswith("props_scale_")):
            review_only_refs.append(r.code)

    # Contact sheet check (existence + staleness vs newest ref)
    cs_candidates = [ep_dir / f"refs_contact_sheet_{ep_id}.jpg", ep_dir / f"refs_contact_sheet_{ep_id}.png"]
    cs_path = next((p for p in cs_candidates if p.exists()), None)
    if cs_path is None:
        cs_glob = sorted(p for p in ep_dir.glob("*contact_sheet*") if p.is_file() and p.suffix.lower() in IMAGE_EXTS)
        cs_path = cs_glob[0] if cs_glob else None
    newest_ref_mtime = max((p.stat().st_mtime for p in ref_stems.values()), default=0.0)
    if cs_path is None:
        contact_sheet_status = "missing"
    elif newest_ref_mtime > 0 and cs_path.stat().st_mtime < newest_ref_mtime - 1.0:
        contact_sheet_status = "contact_sheet_stale"
    else:
        contact_sheet_status = "ok"

    # Visual truth check (cannot be 'approved' while Checkpoint 1 human_checkpoints.idea_and_refs_approved is false)
    hc = _ensure_human_checkpoints(state)
    vt_p = ep_dir / files.get("visual_truth", f"00_visual_truth_{ep_id}.md")
    if not vt_p.is_file():
        vt_status = "missing"
    else:
        vt_txt = vt_p.read_text(encoding="utf-8", errors="replace")
        if re.search(r"DRAFT\s*[—\-]+\s*NOT\s+APPROVED", vt_txt, re.IGNORECASE):
            vt_status = "draft"
        elif hc.get("idea_and_refs_approved"):
            vt_status = "approved"
        else:
            vt_status = "unapproved_file"

    refs_ready = bool(rows) and not missing_refs and contact_sheet_status == "ok"
    if hc.get("idea_and_refs_approved"):
        cp1_status = "approved"
    elif refs_ready:
        cp1_status = "ready_for_user_review"
    else:
        cp1_status = "incomplete_refs"

    return {
        "registry_codes_count": len(rows),
        "refs_present_count": len(rows) - len(missing_refs),
        "refs_ready": refs_ready,
        "missing_refs": missing_refs,
        "review_only_refs": review_only_refs,
        "contact_sheet": contact_sheet_status,
        "contact_sheet_file": cs_path.name if cs_path else None,
        "visual_truth": vt_status,
        "checkpoint_1_status": cp1_status,
    }


def _load_studio_queue(root: Path) -> dict:
    qp = root / "studio_queue.json"
    default_wip = CANON.get("wip_limits") or {"max_kb_prompt_episodes": 1, "max_render_episodes": 1}
    if qp.exists():
        try:
            q = json.loads(qp.read_text(encoding="utf-8"))
            q.setdefault("wip_limits", default_wip)
            q.setdefault("order", [])
            q.setdefault("override_wip", False)
            return q
        except (json.JSONDecodeError, OSError):
            pass
    return {"wip_limits": default_wip, "order": [], "override_wip": False}


def _queue_status_for_ep(ep_label_str: str, active_eps: list[str], queue_cfg: dict) -> tuple[str, str | None]:
    order = [str(x) for x in (queue_cfg.get("order") or []) if str(x) in active_eps]
    for e in active_eps:
        if e not in order:
            order.append(e)
    if not order:
        return "unscheduled", None
    first = order[0]
    if ep_label_str == first:
        return "active_next", first
    return f"queued (waiting for {first})", first


def derive_disk_state(ep_dir: Path, state: dict) -> dict:
    """Facts on disk only (never infers human approval)."""
    files = state.get("files", {})
    f = lambda k, d: ep_dir / files.get(k, d)  # noqa: E731
    ep_id = state_ep_id(state, ep_dir)
    img_md, vid_md = f("image", f"image_{ep_id}.md"), f("video", f"video_{ep_id}.md")
    scenes = [s for s, _ in _parse_id_units(img_md.read_text(encoding="utf-8"))] if img_md.exists() else []

    img_dir, vid_dir = ep_dir / "image", ep_dir / "video"
    imgs = sorted(p.stem for p in img_dir.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXTS) if img_dir.is_dir() else []
    vid_files = sorted(p for p in vid_dir.iterdir() if p.is_file() and p.suffix.lower() == ".mp4") if vid_dir.is_dir() else []
    vids = [p.stem for p in vid_files]

    # Determine expected_units & delivery_mode from render_manifest.json -> macro plan -> edit_plan.json -> video_XX.md
    rm_path = ep_dir / "render_manifest.json"
    ep_plan_path = f("edit_plan", "edit_plan.json")
    macro_clips, macro_src = _load_macro_plan_clips(ep_dir, ep_id)
    has_macro_files = any(MACRO_CLIP_RE.match(VERSION_SUFFIX_RE.sub("", p.stem).strip()) for p in vid_files)

    expected_source = "none"
    dec_mode = _detect_delivery_mode_from_decisions(ep_dir, ep_id)
    delivery_mode = str(state.get("delivery_mode") or dec_mode or "flow_clips")
    if dec_mode == "muse2_macro" and state.get("delivery_mode") in (None, "", "flow_clips") and not (ep_dir / "video").is_dir():
        delivery_mode = "muse2_macro"
    expected_clips: list[str] = []
    manifest_map: dict[str, dict] | None = None
    macro_ranges: dict[str, str] = {}
    provisional_macro_clips: str | None = None

    if rm_path.exists():
        try:
            rm = json.loads(rm_path.read_text(encoding="utf-8"))
            rm_clips = rm.get("clips") or []
            if rm_clips:
                expected_source = "render_manifest.json"
                delivery_mode = str(rm.get("delivery_mode") or "muse2_macro")
                manifest_map = {str(c["clip_id"]): c for c in rm_clips if c.get("clip_id")}
                expected_clips = list(manifest_map.keys())
                macro_ranges = {str(c["clip_id"]): str(c.get("scene_range") or "") for c in rm_clips if c.get("clip_id")}
        except (json.JSONDecodeError, OSError):
            pass

    if not expected_clips and macro_clips and (has_macro_files or delivery_mode == "muse2_macro"):
        expected_source = macro_src or f"batches/muse2_full_20_30s_{ep_id}.json"
        delivery_mode = "muse2_macro"
        expected_clips = [c["clip_id"] for c in macro_clips]
        macro_ranges = {c["clip_id"]: c["scene_range"] for c in macro_clips}

    if not expected_clips and ep_plan_path.exists():
        try:
            ep_obj = json.loads(ep_plan_path.read_text(encoding="utf-8"))
            ep_clips = [str(c.get("clip_id")) for c in (ep_obj.get("clips") or []) if c.get("clip_id")]
            if ep_clips:
                expected_source = ep_plan_path.name
                expected_clips = ep_clips
                if not rm_path.exists() and not has_macro_files:
                    delivery_mode = str(state.get("delivery_mode") or "flow_clips")
        except (json.JSONDecodeError, OSError):
            pass

    if not expected_clips and vid_md.exists():
        expected_source = vid_md.name
        expected_clips = [c for c, _ in _parse_id_units(vid_md.read_text(encoding="utf-8"))]

    if not scenes and ep_plan_path.exists():
        try:
            ep_obj = json.loads(ep_plan_path.read_text(encoding="utf-8"))
            scenes = sorted({str(s) for c in (ep_obj.get("clips") or []) for s in (c.get("source_scenes") or [])})
        except (json.JSONDecodeError, OSError):
            pass

    if not expected_clips and delivery_mode == "muse2_macro":
        expected_source = "decisions_provisional"
        provisional_macro_clips = "14–16 (TBD at edit_plan)"

    p1 = _compute_phase1_readiness(ep_dir, ep_id, state)

    qc_p = f("qc_notes", f"qc_notes_{ep_id}.md")
    qc_txt = qc_p.read_text(encoding="utf-8") if qc_p.exists() else ""
    qc_rows = len(re.findall(r"^\|\s*(?:QC-|IMG-|VID-|V\d|\d+\s*\|)", qc_txt, re.M))

    refs_dir = ep_dir / files.get("refs_dir", "refs")
    alt_refs_dir = ep_dir / f"refs_{ep_id}"
    has_refs = (refs_dir.is_dir() and any(refs_dir.iterdir())) or (alt_refs_dir.is_dir() and any(alt_refs_dir.iterdir()))
    has = {
        "refs": has_refs,
        "idea": f("idea", f"idea_{ep_id}.md").exists(),
        "kb": f("kb", f"kb_{ep_id}.md").exists(),
        "edit_plan": ep_plan_path.exists(),
        "image_md": img_md.exists(),
        "video_md": vid_md.exists(),
        "render_manifest": rm_path.exists(),
    }

    missing_imgs = [s for s in scenes if s not in imgs]
    vmatch = _match_video_files(vid_files, expected_clips, delivery_mode, manifest_map, macro_ranges)
    missing_vids = vmatch["missing_videos"]

    phase = PHASE_ORDER[0]
    if has["kb"] and has["edit_plan"]:
        phase = PHASE_ORDER[1]
    if has["image_md"] and (has["video_md"] or bool(macro_clips)):
        phase = PHASE_ORDER[2]
    if scenes and not missing_imgs:
        phase = PHASE_ORDER[3]
    if expected_clips and not missing_vids and (delivery_mode == "muse2_macro" or phase == PHASE_ORDER[3] or vmatch["present_count"] >= len(expected_clips)):
        phase = PHASE_ORDER[4]

    # Human-gated / downstream phases (strictly from explicit state, NEVER inferred from disk alone)
    hc = _ensure_human_checkpoints(state)
    master = _ensure_master(state)
    publish = _ensure_publish(state)
    master_exists = bool(master.get("ready") and master.get("path") and (ep_dir / str(master["path"])).exists())

    effective_phase = phase
    if phase == PHASE_ORDER[4] and hc.get("qc_approved"):
        effective_phase = PHASE_ORDER[5]  # PHASE_6_QC_APPROVED
    if effective_phase == PHASE_ORDER[5] and master_exists:
        effective_phase = PHASE_ORDER[6]  # PHASE_7_MASTER_READY
    if effective_phase == PHASE_ORDER[6] and publish.get("published"):
        effective_phase = PHASE_ORDER[7]  # PHASE_8_PUBLISHED
    if str(state.get("current_phase", "")).startswith("CLOSED") and hc.get("qc_approved") and master_exists and publish.get("published"):
        effective_phase = PHASE_ORDER[8]  # CLOSED

    integrity: list[str] = []
    if not (refs_dir.is_dir() and any(refs_dir.iterdir())) and (alt_refs_dir.is_dir() and any(alt_refs_dir.iterdir())):
        integrity.append(f"Refs stored in '{alt_refs_dir.name}/' instead of canonical '{refs_dir.name}/'")
    if re.search(r"54\s*/\s*54", qc_txt) and not imgs:
        integrity.append(f"{qc_p.name} claims 54/54 verified but image/ is empty")
    for vv in vmatch["versioned_videos"]:
        tag = "declared in render_manifest.json" if vv["in_render_manifest"] else "NOT counted as canonical clip"
        integrity.append(f"Versioned/non-canonical video '{vv['filename']}' (clip {vv['clip_id']}, {vv['reason']}) — {tag}")
    if expected_clips and vmatch["unmatched_videos"]:
        integrity.append(
            f"{len(vmatch['unmatched_videos'])} extra/unmatched video file(s) in video/ (e.g. {vmatch['unmatched_videos'][:4]})"
        )
    if vmatch["present_count"] > 0 and qc_rows == 0 and not re.search(r"USABLE_CLEAN|SIGN-OFF|PASS|PENDING_RECHECK", qc_txt):
        integrity.append(f"{vmatch['present_count']} videos on disk but no QC verdict in {qc_p.name}")

    # Stale warnings
    stale_warnings: list[str] = []
    synced_ts = _parse_iso_ts((state.get("disk_sync") or {}).get("synced_at") or (state.get("disk_facts") or {}).get("synced_at") or state.get("updated_at"))
    newest_media_ts, newest_media_rel = _newest_media_mtime(ep_dir, ep_id)
    now_ts = datetime.now(timezone.utc).timestamp()
    is_active = not (effective_phase in ("PHASE_8_PUBLISHED", "CLOSED") or is_frozen_episode(CANON, ep_id))
    if newest_media_ts and (synced_ts is None or newest_media_ts > synced_ts + 1.0):
        stale_warnings.append(f"STALE_STATE: newest media '{newest_media_rel}' is newer than last disk_sync")
    if is_active and synced_ts is not None:
        age_hours = (now_ts - synced_ts) / 3600.0
        if age_hours > STALE_SYNC_HOURS_THRESHOLD:
            stale_warnings.append(f"STALE_SYNC: disk_sync is {age_hours:.1f}h old (>{int(STALE_SYNC_HOURS_THRESHOLD)}h threshold)")

    # Derive owner / blocker / next_action
    owner = "agent"
    blocker: str | None = None
    next_action = "Review episode status"
    if effective_phase == "PHASE_1_IDEA_AND_REF_PROMPTS":
        if not p1["refs_ready"]:
            missing_parts = []
            if p1["missing_refs"]:
                missing_parts.append(f"refs({', '.join(p1['missing_refs'][:3])})")
            if p1["contact_sheet"] != "ok":
                missing_parts.append(f"contact_sheet({p1['contact_sheet']})")
            detail = "; ".join(missing_parts) or "tag_registry / refs"
            owner = "agent"
            blocker = f"Incomplete Phase 1 assets: {detail}"
            next_action = f"Complete missing Phase 1 assets: {detail}"
        elif not hc.get("idea_and_refs_approved"):
            owner = "user"
            blocker = "Awaiting Checkpoint 1 approval"
            next_action = "Review contact sheet and approve/reject refs"
        elif p1["visual_truth"] != "approved":
            owner = "agent"
            blocker = "Missing approved 00_visual_truth"
            next_action = f"Create 00_visual_truth_{ep_id}.md and reverse-sync tag_registry/decisions"
        else:
            owner = "agent"
            blocker = None
            next_action = f"Write kb_{ep_id}.md (Phase 2)"
    elif effective_phase == "PHASE_2_KB_LEDGER_EDITPLAN":
        next_action = "Pass Phase 2 gate and write Step 4 image/video prompts"
    elif effective_phase == "PHASE_3_PROMPTS_READY":
        next_action = f"Render images ({len(imgs)}/{len(scenes)}) and videos ({vmatch['present_count']}/{len(expected_clips)})"
    elif effective_phase == "PHASE_4_IMAGES_RENDERED":
        next_action = f"Render remaining videos ({vmatch['present_count']}/{len(expected_clips)})"
    elif effective_phase == "PHASE_5_VIDEOS_RENDERED":
        aqc_p = ep_dir / "qc_reports" / f"auto_qc_{ep_id}.json"
        if not aqc_p.exists():
            owner = "agent"
            blocker = f"Missing Auto-QC report ({aqc_p.relative_to(ep_dir).as_posix()})"
            next_action = f"Run local Auto-QC on EP_{ep_id} videos, then request user QC sign-off"
        else:
            owner = "user"
            blocker = "Awaiting human QC sign-off (human_checkpoints.qc_approved=false)"
            next_action = "User reviews FLAGGED + sample AUTO_PASS clips and approves QC"
    elif effective_phase == "PHASE_6_QC_APPROVED":
        owner = "user"
        blocker = "Awaiting upscale + NLE master export"
        next_action = "Upscale clips to 1080p/4K, assemble NLE master, and record master.path"
    elif effective_phase == "PHASE_7_MASTER_READY":
        owner = "user"
        blocker = "Awaiting user publish to YouTube"
        next_action = "Publish master video using youtube_pack_XX.md and record publish.url"
    elif effective_phase == "PHASE_8_PUBLISHED":
        owner = "user"
        next_action = "Mark episode CLOSED after post-publish check"
    elif effective_phase == "CLOSED":
        owner = "user"
        next_action = "None (Closed)"

    scene_target = len(scenes) if scenes else int(state.get("scene_count") or 0)
    return {
        "phase_from_disk": phase,
        "effective_phase": effective_phase,
        "delivery_mode": delivery_mode,
        "expected_units": {
            "source": expected_source,
            "scenes": scene_target,
            "clips": len(expected_clips) if expected_clips else None,
            "provisional_macro_clips": provisional_macro_clips,
            "clip_ids": expected_clips,
        },
        "phase1_readiness": p1,
        "has": has,
        "expected_scenes": scene_target,
        "images_on_disk": len(imgs),
        "missing_images": missing_imgs[:20],
        "expected_clips": len(expected_clips),
        "provisional_macro_clips": provisional_macro_clips,
        "videos_on_disk": vmatch["present_count"],
        "canonical_videos_on_disk": vmatch["canonical_count"],
        "total_mp4_files_on_disk": len(vid_files),
        "versioned_videos": vmatch["versioned_videos"],
        "unmatched_videos": vmatch["unmatched_videos"][:20],
        "missing_videos": missing_vids[:20],
        "qc_rows": qc_rows,
        "integrity_warnings": integrity,
        "stale_warnings": stale_warnings,
        "newest_media": newest_media_rel,
        "owner": owner,
        "blocker": blocker,
        "next_action": next_action,
        "synced_at": now_iso(),
    }


def cmd_sync_state(args: argparse.Namespace) -> int:
    ep_dir = Path(args.ep_dir).resolve()
    state = load_or_init_state(ep_dir)
    ep_id = state_ep_id(state, ep_dir)
    if is_closed_legacy_episode(CANON, ep_id) and not getattr(args, "allow_legacy", False):
        print(
            f"Refusing to sync-state on {ep_label(ep_id)}: marked as CLOSED LEGACY in fww_canon.json "
            f"(completed per user confirmation — lessons only). Pass --allow-legacy to override.",
            file=sys.stderr,
        )
        return 2

    ds = derive_disk_state(ep_dir, state)
    old_phase = str(state.get("current_phase") or "")
    target_phase = ds["effective_phase"]
    keep_closed = old_phase.startswith("CLOSED")
    if keep_closed or (_phase_rank(old_phase) > _phase_rank(target_phase) and _phase_rank(old_phase) >= 6):
        new_phase = old_phase
    else:
        new_phase = target_phase

    # Queue status from workspace studio_queue.json (if present)
    q_cfg = _load_studio_queue(ep_dir.parent)
    active_eps = sorted(
        [d.name for d in ep_dir.parent.iterdir() if d.is_dir() and re.fullmatch(r"EP_\d{2}", d.name) and not is_closed_legacy_episode(CANON, d.name)],
        key=ep_num,
    )
    q_status, _first = _queue_status_for_ep(ep_label(ep_id), active_eps, q_cfg)

    vid_disp = f"{ds['videos_on_disk']}/{ds['expected_clips']}" if ds["expected_clips"] else (ds.get("provisional_macro_clips") or "0/0")
    print(
        f"=== sync-state {state.get('episode_id')} [{ds['delivery_mode']}]: {old_phase or '-'} -> {new_phase} "
        f"| refs_ready={ds['phase1_readiness']['refs_ready']} | images {ds['images_on_disk']}/{ds['expected_scenes']} "
        f"| videos {vid_disp} | queue={q_status} | owner={ds['owner']}"
    )
    for w in ds["integrity_warnings"]:
        print(f"  ⚠️ INTEGRITY: {w}")
    for sw in ds["stale_warnings"]:
        print(f"  ⚠️ STALE: {sw}")
    if not args.apply:
        print("  (dry run — pass --apply to write pipeline_state.json)")
        return 0

    # Backup legacy schema state before first migration into ep_dir/archive/
    st_file = ep_dir / "pipeline_state.json"
    if st_file.exists() and "human_checkpoints" not in state:
        arch = ep_dir / "archive"
        arch.mkdir(exist_ok=True)
        bak = arch / f"pipeline_state_pre_migration_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        shutil.copy2(st_file, bak)
        print(f"  [backup] Saved pre-migration state -> {bak}")

    if not state.get("phase_entered_at"):
        # Estimate from existing updated_at if migrating an old state
        if state.get("updated_at") and new_phase == old_phase:
            state["phase_entered_at"] = state["updated_at"]
            state["phase_entered_at_estimated"] = True
        else:
            state["phase_entered_at"] = ds["synced_at"]
            state["phase_entered_at_estimated"] = False
    elif new_phase != old_phase:
        state["phase_entered_at"] = ds["synced_at"]
        state["phase_entered_at_estimated"] = False

    state["current_phase"] = new_phase
    state["delivery_mode"] = ds["delivery_mode"]
    state["expected_units"] = ds["expected_units"]
    state["disk_facts"] = ds
    state["disk_sync"] = ds  # backward-compatible alias
    state["human_checkpoints"] = _ensure_human_checkpoints(state)
    state["master"] = _ensure_master(state)
    state["publish"] = _ensure_publish(state)
    state["queue_status"] = q_status
    state["owner"] = ds["owner"]
    state["blocker"] = ds["blocker"]
    state["next_action"] = ds["next_action"]
    if isinstance(state.get("reference_inheritance"), dict) and state["reference_inheritance"]:
        state["reference_inheritance"].setdefault(
            "scope_note",
            "Historical snapshot at inherit-refs time; current ref completeness source of truth is tag_registry_XX.md + disk_facts.phase1_readiness.",
        )
    # NOTE: script NEVER sets human_checkpoints.*_approved or checkpoints.*_approved = True!
    save_state(ep_dir, state)
    return 0


def cmd_init_visual_truth(args: argparse.Namespace) -> int:
    """Create 00_visual_truth_XX.md. Official creation is BLOCKED until Checkpoint 1 is approved; --draft stamps DRAFT."""
    ep_dir = Path(args.ep_dir).resolve()
    state = load_or_init_state(ep_dir)
    ep_id = state_ep_id(state, ep_dir)
    if is_closed_legacy_episode(CANON, ep_id):
        print(f"Refusing init-visual-truth on closed legacy {ep_label(ep_id)}.", file=sys.stderr)
        return 2
    hc = _ensure_human_checkpoints(state)
    if not args.draft and not hc.get("idea_and_refs_approved"):
        print(
            f"❌ BLOCKED: Cannot create official 00_visual_truth_{ep_id}.md for {ep_label(ep_id)} — "
            f"human_checkpoints.idea_and_refs_approved is false (Checkpoint 1 not approved). "
            f"Pass --draft to generate a non-binding draft (blocked from Phase 2).",
            file=sys.stderr,
        )
        return 1
    out_p = ep_dir / f"00_visual_truth_{ep_id}.md"
    reg_p = ep_dir / state.get("files", {}).get("tag_registry", f"tag_registry_{ep_id}.md")
    rows = parse_registry_rows(reg_p.read_text(encoding="utf-8", errors="replace"))[0] if reg_p.exists() else []
    banner = (
        "> **STATUS: DRAFT — NOT APPROVED (Checkpoint 1 pending — BLOCKED from Phase 2 by audit_gate.py)**\n"
        if args.draft
        else f"> **STATUS: APPROVED** (Checkpoint 1 approved by `{hc.get('idea_and_refs_approved_by') or 'user'}` at `{hc.get('idea_and_refs_approved_at') or now_iso()}`)\n"
    )
    lines = [
        f"# {ep_label(ep_id)} — 00 Visual Truth Lock",
        "",
        banner.strip(),
        "",
        "| Code | Ref File | Observed Visual Truth (Pixel-Locked) | Reverse-Sync Notes |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for r in rows:
        lines.append(f"| `{r.code}` | `refs/{r.code}.png` | (TODO: verify from approved contact sheet) | — |")
    out_p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {out_p} ({'DRAFT' if args.draft else 'OFFICIAL'})")
    return 0


def _format_phase_age(entered_iso: str | None) -> str:
    ts = _parse_iso_ts(entered_iso)
    if ts is None:
        return "-"
    delta_h = max(0.0, (datetime.now(timezone.utc).timestamp() - ts) / 3600.0)
    if delta_h < 24.0:
        return f"{delta_h:.1f}h"
    return f"{delta_h / 24.0:.1f}d"


def cmd_status_all(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    include_legacy = bool(getattr(args, "include_legacy", False))
    queue_cfg = _load_studio_queue(root)

    active_dirs: list[Path] = []
    legacy_dirs: list[Path] = []
    seen_legacy: set[str] = set()

    for d in root.iterdir():
        if d.is_dir() and re.fullmatch(r"EP_\d{2}", d.name):
            if is_closed_legacy_episode(CANON, d.name):
                legacy_dirs.append(d)
                seen_legacy.add(d.name)
            else:
                active_dirs.append(d)
    done_dir = root / "DONE"
    if done_dir.is_dir():
        for d in done_dir.iterdir():
            if d.is_dir() and re.fullmatch(r"EP_\d{2}", d.name) and d.name not in seen_legacy:
                if is_closed_legacy_episode(CANON, d.name):
                    legacy_dirs.append(d)
                    seen_legacy.add(d.name)

    active_dirs.sort(key=lambda p: ep_num(p.name))
    legacy_dirs.sort(key=lambda p: ep_num(p.name))
    active_names = [d.name for d in active_dirs]

    rows = []
    kb_prompt_active: list[str] = []
    render_active: list[str] = []

    for ep_dir in active_dirs:
        state = load_or_init_state(ep_dir)
        ds = derive_disk_state(ep_dir, state)
        hc = _ensure_human_checkpoints(state)
        master = _ensure_master(state)
        publish = _ensure_publish(state)
        p1 = ds["phase1_readiness"]
        entered = state.get("phase_entered_at") or state.get("updated_at")
        ep_lbl = state.get("episode_id") or ep_dir.name
        q_status, first_ep = _queue_status_for_ep(ep_lbl, active_names, queue_cfg)

        eff = ds["effective_phase"]
        if eff in ("PHASE_2_KB_LEDGER_EDITPLAN", "PHASE_3_PROMPTS_READY"):
            kb_prompt_active.append(ep_lbl)
        elif eff in ("PHASE_4_IMAGES_RENDERED", "PHASE_5_VIDEOS_RENDERED"):
            render_active.append(ep_lbl)

        # Format Scenes / Clips clearly (never misleading '0/0' for macro TBD)
        if ds["expected_clips"]:
            img_disp = f"{ds['images_on_disk']}/{ds['expected_scenes']}"
            vid_disp = f"{ds['videos_on_disk']}/{ds['expected_clips']}"
        elif ds["delivery_mode"] == "muse2_macro":
            img_disp = f"—/{ds['expected_scenes']} scenes"
            vid_disp = ds.get("provisional_macro_clips") or "14–16 (TBD)"
        else:
            img_disp = f"{ds['images_on_disk']}/{ds['expected_scenes']}"
            vid_disp = "TBD"

        owner = ds["owner"]
        blocker = ds["blocker"] or "-"
        next_action = ds["next_action"]
        # Enforce queue visibility: if episode is queued and ready to write KB (post-CP1 + approved VT), show waiting on active EP
        if q_status.startswith("queued") and eff == "PHASE_1_IDEA_AND_REF_PROMPTS" and p1["refs_ready"] and hc.get("idea_and_refs_approved") and p1["visual_truth"] == "approved":
            blocker = f"Queued (waiting for {first_ep})"
            next_action = f"Wait in queue behind {first_ep}"

        ep_row = {
            "episode_id": ep_lbl,
            "delivery_mode": ds["delivery_mode"],
            "state_phase": state.get("current_phase") or "-",
            "disk_phase": ds["phase_from_disk"],
            "effective_phase": eff,
            "queue_status": q_status,
            "phase_age": _format_phase_age(entered),
            "phase_entered_at": entered,
            "images": img_disp,
            "videos": vid_disp,
            "canonical_videos": ds["canonical_videos_on_disk"],
            "versioned_videos_count": len(ds["versioned_videos"]),
            "refs_ready": p1["refs_ready"],
            "refs_present": f"{p1['refs_present_count']}/{p1['registry_codes_count']}",
            "missing_refs": p1["missing_refs"],
            "contact_sheet": p1["contact_sheet"],
            "visual_truth": p1["visual_truth"],
            "checkpoint_1_status": p1["checkpoint_1_status"],
            "qc_approved": bool(hc.get("qc_approved")),
            "master_ready": bool(master.get("ready")),
            "published": bool(publish.get("published")),
            "owner": owner,
            "blocker": blocker,
            "next_action": next_action,
            "stale_warnings": ds["stale_warnings"],
            "integrity_warnings": ds["integrity_warnings"],
        }
        rows.append(ep_row)

    # WIP limit check
    wip_cfg = queue_cfg.get("wip_limits") or CANON.get("wip_limits") or {"max_kb_prompt_episodes": 1, "max_render_episodes": 1}
    wip_violations: list[str] = []
    if not queue_cfg.get("override_wip"):
        max_kb = int(wip_cfg.get("max_kb_prompt_episodes", 1))
        max_ren = int(wip_cfg.get("max_render_episodes", 1))
        if len(kb_prompt_active) > max_kb:
            wip_violations.append(f"WIP_VIOLATION (KB/Prompt): {len(kb_prompt_active)} active ({', '.join(kb_prompt_active)}) > limit {max_kb}")
        if len(render_active) > max_ren:
            wip_violations.append(f"WIP_VIOLATION (Render): {len(render_active)} active ({', '.join(render_active)}) > limit {max_ren}")

    legacy_ids = [f"EP_{ep_num(e):02d}" for e in (CANON.get("closed_legacy_episodes") or [])]
    legacy_range = f"{legacy_ids[0]}–{legacy_ids[-1]}" if len(legacy_ids) >= 2 else (", ".join(legacy_ids) or "none")
    legacy_summary = {
        "count": len(legacy_ids),
        "range": legacy_range,
        "episodes": legacy_ids,
        "decision": CANON.get("closed_legacy_decision") or {"confirmed_by": "user", "confirmed_at": "2026-12-23"},
    }
    legacy_rows: list[dict] = []
    if include_legacy:
        for ep_id_str in legacy_ids:
            d = next((p for p in legacy_dirs if p.name == ep_id_str), None)
            legacy_rows.append({
                "episode_id": ep_id_str,
                "status": "CLOSED_LEGACY",
                "location": str(d.relative_to(root).as_posix()) if d else "archived",
                "note": "Completed per user confirmation (2026-12-23) — lessons only",
            })

    ts = now_iso()
    payload = {
        "auto_generated_warning": "AUTO-GENERATED by fww_autopilot.py status-all — DO NOT EDIT MANUALLY",
        "generated_at": ts,
        "root": str(root),
        "episode_count": len(rows),
        "closed_legacy": legacy_summary,
        "wip_limits": wip_cfg,
        "wip_violations": wip_violations,
        "episodes": rows,
        **({"legacy_episodes": legacy_rows} if include_legacy else {}),
    }
    json_out = Path(args.json_out).resolve() if args.json_out else (root / "studio_status.json")
    md_out = Path(args.md_out).resolve() if args.md_out else (root / "STUDIO_STATUS.md")
    json_out.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    md_lines = [
        "<!-- AUTO-GENERATED by fww_autopilot.py status-all — DO NOT EDIT MANUALLY -->",
        "# FIN'S WONDER WORLD — STUDIO STATUS",
        "",
        f"> **File sinh tự động — KHÔNG sửa tay.** Cập nhật lúc `{ts}` bởi `fww_autopilot.py status-all`.",
        f"> **Closed legacy:** `{legacy_range}` ({len(legacy_ids)} episodes, lessons only — completed per user confirmation `2026-12-23`).",
        f"> **WIP limits:** max `{wip_cfg.get('max_kb_prompt_episodes', 1)}` KB/prompt + max `{wip_cfg.get('max_render_episodes', 1)}` render (queue: `studio_queue.json`).",
    ]
    if wip_violations:
        md_lines.append(f"> **⚠️ WIP VIOLATIONS:** {' | '.join(wip_violations)}")
    md_lines += [
        "",
        "| EP | Mode | Phase | Queue | Refs | CS / VT | Scenes / Clips | Owner | Blocker | Next Action |",
        "| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :---: | :--- | :--- |",
    ]
    for r in rows:
        refs_lbl = f"{'READY' if r['refs_ready'] else 'INCOMPLETE'} ({r['refs_present']})"
        detail_p1 = f"cs:{r['contact_sheet']} · vt:{r['visual_truth']}"
        media_lbl = f"{r['images']} · {r['videos']}"
        md_lines.append(
            f"| `{r['episode_id']}` | `{r['delivery_mode']}` | `{r['effective_phase']}` | {r['queue_status']} "
            f"| {refs_lbl} | {detail_p1} | {media_lbl} | {r['owner']} | {r['blocker']} | {r['next_action']} |"
        )
    if include_legacy and legacy_rows:
        md_lines += [
            "",
            "## Closed Legacy Episodes (`--include-legacy`, read-only)",
            "",
            "| EP | Status | Location | Note |",
            "| :--- | :---: | :--- | :--- |",
        ]
        for lr in legacy_rows:
            md_lines.append(f"| `{lr['episode_id']}` | `{lr['status']}` | `{lr['location']}` | {lr['note']} |")

    md_out.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    print(f"Wrote {md_out} and {json_out} ({len(rows)} active episodes, {len(legacy_ids)} closed legacy)")
    return 0


def _parse_md_table_rows(path: Path) -> list[list[str]]:
    """Extract non-header, non-separator Markdown table rows from an episode record file."""
    if not path.exists():
        return []
    table_lines = [ln.strip() for ln in path.read_text(encoding="utf-8", errors="replace").splitlines() if ln.strip().startswith("|")]
    if len(table_lines) <= 2:
        return []
    rows: list[list[str]] = []
    for ln in table_lines[1:]:
        cells = [c.strip() for c in ln.strip("|").split("|")]
        if not cells or set("".join(cells)) <= set(":- "):
            continue
        if any(c for c in cells):
            rows.append(cells)
    return rows


def cmd_pack_context(args: argparse.Namespace) -> int:
    """Read-only L0 context pre-packer (L-01 AI Sandwich): emits phase-scoped canon + active Tier-3 state."""
    ep_dir = Path(args.ep_dir).resolve()
    if not ep_dir.exists():
        print(f"Error: Episode directory not found: {ep_dir}", file=sys.stderr)
        return 1
    state = load_or_init_state(ep_dir)
    ep_id = state_ep_id(state, ep_dir)
    ds = derive_disk_state(ep_dir, state)
    phase_arg = str(getattr(args, "phase", "auto")).lower()
    if phase_arg == "auto":
        m = re.match(r"PHASE_(\d+)", str(ds.get("phase_from_disk", "PHASE_1")))
        phase_num = int(m.group(1)) if m else 1
    else:
        phase_num = int(phase_arg)

    files = state.get("files", {})
    failed_gates = [k for k, v in (state.get("last_audit") or {}).items() if isinstance(v, dict) and not v.get("passed")]
    lines: list[str] = [f"# FWW L0 PACKED CONTEXT — {ep_label(ep_id)} (phase={phase_num})"]

    # [1. EPISODE & GATE STATUS]
    lines.append("\n## [1. EPISODE & GATE STATUS]")
    lines.append(
        f"- episode_id={ep_label(ep_id)} | skill_version={state.get('skill_version', SKILL_VERSION)} "
        f"| current_phase={state.get('current_phase', '-')} | phase_from_disk={ds['phase_from_disk']}"
    )
    lines.append(
        f"- scene_count={state.get('scene_count')} | cast_mode={state.get('cast_mode')} "
        f"| images={ds['images_on_disk']}/{ds['expected_scenes']} | videos={ds['videos_on_disk']}/{ds['expected_clips']} "
        f"| render_review={(state.get('render_review') or {}).get('status', '-')}"
    )
    if state.get("raw_concept"):
        lines.append(f"- raw_concept: {state['raw_concept']}")
    lines.append(f"- failed_gates: {', '.join(failed_gates) if failed_gates else 'all audited gates passed'}")
    for w in ds.get("integrity_warnings") or []:
        lines.append(f"- INTEGRITY_WARNING: {w}")

    # [2. PHASE-SCOPED CANON LOCKS]
    lines.append("\n## [2. PHASE-SCOPED CANON LOCKS]")
    heights = ((CANON.get("scale_and_wardrobe_v76") or {}).get("character_heights_cm") or {
        "char_fin": 85, "char_ruby": 115, "char_alex": 130, "char_emma": 167, "char_ben": 180,
    })
    lines.append("- character_heights_cm: " + ", ".join(f"{k}={v}cm" for k, v in heights.items()))
    gf = CANON.get("google_flow_and_studio_director_v515") or {}
    avoid_words = gf.get("flow_child_filter_avoid_words") or []
    if phase_num in (1, 2, 3, 4) and avoid_words:
        lines.append("- flow_child_filter_avoid_words: " + ", ".join(avoid_words))
    if phase_num in (2, 3, 4):
        vg = gf.get("video_generation") or {}
        vqc = CANON.get("video_render_qc_v76") or {}
        lines.append(
            f"- prompt_caps: image_hard_cap=2400, max_chain_depth=2, video_max_refs=7, non_storyboard_max_root_refs=6, "
            f"max_readable_chars=2, dialogue_max_wps={vg.get('english_dialogue_words_per_sec', 2.5)}, "
            f"tail_min_margin_s={vqc.get('dialogue_tail_min_margin_sec', 1.2)} (rec 1.5s)"
        )

    # [3. TIER-3 ACTIVE RECORDS]
    lines.append("\n## [3. TIER-3 ACTIVE RECORDS (EMPTY TEMPLATES SUPPRESSED)]")
    include_sup = bool(getattr(args, "include_superseded", False))
    record_status: dict[str, dict] = {}
    for key, default_name in (
        ("decisions", f"decisions_{ep_id}.md"),
        ("lessons", f"lessons_{ep_id}.md"),
        ("qc_notes", f"qc_notes_{ep_id}.md"),
    ):
        p = ep_dir / files.get(key, default_name)
        if not p.exists():
            lines.append(f"- {p.name}: MISSING")
            record_status[key] = {"status": "MISSING", "active_rows": 0, "superseded_omitted": 0}
            continue
        rows = _parse_md_table_rows(p)
        if not rows:
            lines.append(f"- {p.name}: EMPTY_TEMPLATE")
            record_status[key] = {"status": "EMPTY_TEMPLATE", "active_rows": 0, "superseded_omitted": 0}
            continue
        sup_omitted = 0
        active: list[list[str]] = []
        for r in rows:
            if key == "decisions" and not include_sup and r[-1].upper().startswith("SUPERSEDED"):
                sup_omitted += 1
                continue
            active.append(r)
        sup_note = f" ({sup_omitted} superseded rows omitted)" if sup_omitted else ""
        lines.append(f"- {p.name}: {len(active)} active row(s){sup_note}")
        for r in active[-15:]:
            lines.append("  * " + " | ".join(r))
        record_status[key] = {"status": "ACTIVE", "active_rows": len(active), "superseded_omitted": sup_omitted}

    # [4. TAG REGISTRY & VISUAL TRUTH LOCKS]
    reg_summary: list[str] = []
    if phase_num in (1, 2, 3, 4):
        lines.append("\n## [4. TAG REGISTRY & VISUAL TRUTH LOCKS]")
        reg_p = ep_dir / files.get("tag_registry", f"tag_registry_{ep_id}.md")
        if reg_p.exists():
            reg = Registry.from_file(reg_p, CANON, ep_id)
            todos = [r.code for r in reg.rows if "(TODO)" in r.plain]
            if todos:
                lines.append(f"- REGISTRY_TODO_WARNING: {todos}")
            for r in reg.rows:
                entry = f"@{r.code} | {r.plain} | grid={r.grid or '-'} | {r.source}"
                reg_summary.append(entry)
                lines.append(f"  * {entry}")
        else:
            lines.append(f"- {reg_p.name}: MISSING")
        vt_p = ep_dir / files.get("visual_truth", f"00_visual_truth_{ep_id}.md")
        if vt_p.exists():
            vt_lines = [
                ln.strip() for ln in vt_p.read_text(encoding="utf-8", errors="replace").splitlines()
                if ln.strip().startswith(("##", "###", "-", "*", "1.", "2.", "3.", "4.", "5.", "6.", "7.", "8.", "9.", "10."))
            ]
            lines.append(f"- {vt_p.name}: {len(vt_lines)} lock line(s)")
            for vln in vt_lines[:30]:
                lines.append(f"  {vln}")
        else:
            lines.append(f"- {vt_p.name}: MISSING")

    # [5. TIMELINE & AUTO-QC SUMMARY]
    lines.append("\n## [5. TIMELINE & AUTO-QC SUMMARY]")
    timeline_info: dict = {"present": False}
    ep_plan_p = ep_dir / files.get("edit_plan", "edit_plan.json")
    if phase_num >= 2 and ep_plan_p.exists():
        try:
            ep_data = json.loads(ep_plan_p.read_text(encoding="utf-8"))
            clips = [c for c in (ep_data.get("clips") or []) if isinstance(c, dict)]
            total_dur = sum(float(c.get("duration_seconds", 0) or 0) for c in clips)
            merged_ids = [str(c.get("clip_id")) for c in clips if "-" in str(c.get("clip_id", ""))]
            modes: dict[str, int] = {}
            for c in clips:
                vm = str(c.get("video_mode") or "start_frame")
                modes[vm] = modes.get(vm, 0) + 1
            timeline_info = {
                "present": True, "clips_count": len(clips), "total_duration_s": round(total_dur, 2),
                "merged_clip_ids": merged_ids, "video_modes": modes,
            }
            lines.append(
                f"- edit_plan.json: clips={len(clips)}, total_duration={total_dur:.1f}s, "
                f"merged={len(merged_ids)} ({merged_ids[:8]}), modes={modes}"
            )
        except Exception as exc:
            lines.append(f"- edit_plan.json: PARSE_ERROR ({exc})")
    aqc_p = ep_dir / "qc_reports" / f"auto_qc_{ep_id}.json"
    if phase_num >= 4 and aqc_p.exists():
        try:
            aqc = json.loads(aqc_p.read_text(encoding="utf-8"))
            items = [it for it in (aqc.get("items") or []) if isinstance(it, dict)]
            flagged = [it for it in items if str(it.get("verdict", "AUTO_PASS")) != "AUTO_PASS"]
            lines.append(f"- auto_qc_{ep_id}.json: total={len(items)}, auto_pass={len(items) - len(flagged)}, flagged={len(flagged)}")
            for fi in flagged[:15]:
                lines.append(f"  * [{fi.get('kind')}:{fi.get('id')}] {fi.get('verdict')}")
        except Exception as exc:
            lines.append(f"- auto_qc_{ep_id}.json: PARSE_ERROR ({exc})")

    text_out = "\n".join(lines)
    max_chars = max(500, int(getattr(args, "max_chars", 12000) or 12000))
    truncated = False
    if len(text_out) > max_chars:
        suffix = "\n... [TRUNCATED AT --max-chars; use slice-kb for scene cards]"
        text_out = text_out[: max(0, max_chars - len(suffix))] + suffix
        truncated = True

    if getattr(args, "out", None):
        out_p = Path(args.out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(text_out + "\n", encoding="utf-8")
    if getattr(args, "json_out", None):
        jp = Path(args.json_out)
        jp.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "episode_id": ep_label(ep_id),
            "phase": phase_num,
            "phase_from_disk": ds["phase_from_disk"],
            "failed_gates": failed_gates,
            "character_heights_cm": heights,
            "records": record_status,
            "registry_count": len(reg_summary),
            "timeline": timeline_info,
            "truncated": truncated,
            "char_length": len(text_out),
        }
        jp.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(text_out)
    return 0



# ---------------------------------------------------------------------------
# Studio QA Architecture (adopted from E:\motion\studio-core v1.0.0)
#   - Hook 1 (Pre-Flight): verify-lock + ledger-stats + premortem
#   - Hook 3 (Harvest):    harvest-defect + lock-qa (user-approved)
# ---------------------------------------------------------------------------
SKILL_ROOT_DIR = SCRIPT_DIR.parent
QA_DIR = SKILL_ROOT_DIR / "qa"
QA_MANIFEST_PATH = QA_DIR / "qa_manifest.json"
DEFECT_LEDGER_PATH = QA_DIR / "DEFECT_LEDGER.json"


def _sha256_upper(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def _qa_protected_files(skill_root: Path) -> list[Path]:
    files: list[Path] = []
    for rel in (
        "scripts/audit_gate.py",
        "scripts/calibrate_critic.py",
        "qa/BLIND_CRITIC_RUBRIC_FWW.md",
        "qa/anchors/anchors_manifest.json",
    ):
        p = skill_root / rel
        if p.is_file():
            files.append(p)
    for sub in ("qa/anchors/PASS", "qa/anchors/FAIL"):
        d = skill_root / sub
        if d.is_dir():
            for p in sorted(d.iterdir()):
                if p.is_file() and p.suffix.lower() in IMAGE_EXTS:
                    files.append(p)
    return files


def cmd_lock_qa(args: argparse.Namespace) -> int:
    note = str(args.approved_by_user or "").strip()
    if not note:
        print("❌ Refusing lock-qa: --approved-by-user is required (QA lock cannot be updated silently).", file=sys.stderr)
        return 1
    skill_root = Path(args.skill_root).resolve() if getattr(args, "skill_root", None) else SKILL_ROOT_DIR
    manifest_p = skill_root / "qa" / "qa_manifest.json"
    manifest_p.parent.mkdir(parents=True, exist_ok=True)
    if manifest_p.exists():
        manifest = json.loads(manifest_p.read_text(encoding="utf-8"))
    else:
        manifest = {
            "standard": "E:/Finn FWW Studio QA (adopted from E:/motion studio-core v1.0.0)",
            "core_version": "1.0.0",
            "success_metrics": {
                "definition": "Primary metric = user-found defects missed by gates (escapes) per episode & feedback rounds. Green reports are not a metric.",
                "targets": {"escapes_measurable": 0, "critic_false_pass_rate_on_known_P0": 0.0},
            },
            "promotion_policy": {
                "regression_test_for_fixed_defect": "auto_immediate",
                "fail_anchor": "auto_immediate",
                "pass_anchor": "auto_on_user_approval",
                "threshold_or_rubric_change": "requires_critic_recalibration_and_user_lock",
            },
            "critic_calibration": {"status": "READY_FOR_CALIBRATION", "false_pass_rate": 0.0},
        }
    locked_files = {}
    for p in _qa_protected_files(skill_root):
        rel = p.relative_to(skill_root).as_posix()
        locked_files[rel] = _sha256_upper(p)
    manifest["qa_lock"] = {
        "protected_paths": ["scripts/audit_gate.py", "scripts/calibrate_critic.py", "qa/BLIND_CRITIC_RUBRIC_FWW.md", "qa/anchors"],
        "files": locked_files,
        "locked_at": now_iso(),
        "approval_note": note,
    }
    manifest_p.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"🔒 Locked {len(locked_files)} QA files in {manifest_p}")
    return 0


def cmd_verify_lock(args: argparse.Namespace) -> int:
    skill_root = Path(args.skill_root).resolve() if getattr(args, "skill_root", None) else SKILL_ROOT_DIR
    manifest_p = skill_root / "qa" / "qa_manifest.json"
    if not manifest_p.exists():
        print(f"❌ QA LOCK MISSING: {manifest_p} not found. Run lock-qa --approved-by-user ...", file=sys.stderr)
        return 1
    manifest = json.loads(manifest_p.read_text(encoding="utf-8"))
    locked = (manifest.get("qa_lock") or {}).get("files") or {}
    if not locked:
        print("❌ QA LOCK EMPTY: no protected files registered in qa_manifest.json.", file=sys.stderr)
        return 1
    mismatches: list[str] = []
    for rel, expected_sha in sorted(locked.items()):
        p = skill_root / rel
        if not p.is_file():
            mismatches.append(f"MISSING: {rel}")
        else:
            actual = _sha256_upper(p)
            if actual != expected_sha.upper():
                mismatches.append(f"TAMPERED/DRIFT: {rel} (expected {expected_sha[:12]}, got {actual[:12]})")
    if mismatches:
        print(f"❌ QA LOCK VERIFICATION FAILED ({len(mismatches)} issue(s)):", file=sys.stderr)
        for m in mismatches:
            print(f"  - {m}", file=sys.stderr)
        print("Re-calibrate critic and run `fww_autopilot.py lock-qa --approved-by-user '...'` after user approval.", file=sys.stderr)
        return 1
    print(f"✅ QA LOCK VERIFIED: {len(locked)} protected files match SHA-256 (locked_at={(manifest.get('qa_lock') or {}).get('locked_at')}).")
    return 0


def cmd_ledger_stats(args: argparse.Namespace) -> int:
    ledger_p = Path(args.ledger).resolve() if getattr(args, "ledger", None) else DEFECT_LEDGER_PATH
    if not ledger_p.exists():
        print(f"❌ Defect ledger not found: {ledger_p}", file=sys.stderr)
        return 1
    data = json.loads(ledger_p.read_text(encoding="utf-8"))
    defs = data.get("defects") or []
    by_cat: dict[str, int] = {}
    by_layer: dict[str, int] = {}
    by_miss: dict[str, int] = {}
    for d in defs:
        cat = str(d.get("category") or "unknown")
        by_cat[cat] = by_cat.get(cat, 0) + 1
        lay = str(d.get("should_catch_layer") or "unknown")
        by_layer[lay] = by_layer.get(lay, 0) + 1
        mr = str(d.get("miss_reason") or "unknown")
        by_miss[mr] = by_miss.get(mr, 0) + 1
    print(f"=== FWW DEFECT LEDGER STATS ({len(defs)} defects) ===")
    print("  Top categories :", sorted(by_cat.items(), key=lambda kv: (-kv[1], kv[0]))[:8])
    print("  By catch layer :", sorted(by_layer.items()))
    print("  By miss_reason :", sorted(by_miss.items()))
    return 0


def cmd_harvest_defect(args: argparse.Namespace) -> int:
    ledger_p = Path(args.ledger).resolve() if getattr(args, "ledger", None) else DEFECT_LEDGER_PATH
    if not ledger_p.exists():
        print(f"❌ Defect ledger not found: {ledger_p}", file=sys.stderr)
        return 1
    data = json.loads(ledger_p.read_text(encoding="utf-8"))
    entry = json.loads(args.json)
    valid_layers = set(data.get("valid_layers") or ["T1_TEXT_GATE", "T2_AUTO_QC", "T3_BLIND_CRITIC", "T4_QA_LOCK"])
    valid_miss = set(data.get("valid_miss_reasons") or ["no_test", "threshold_too_loose", "critic_missing_anchor", "critic_ignored", "unmeasurable"])
    required = ("episode", "clip_or_scene", "category", "severity", "description", "should_catch_layer", "miss_reason", "fix")
    missing = [k for k in required if not str(entry.get(k) or "").strip()]
    if missing:
        print(f"❌ HARVEST REJECTED: missing required fields: {missing}", file=sys.stderr)
        return 1
    if entry["should_catch_layer"] not in valid_layers:
        print(f"❌ HARVEST REJECTED: invalid should_catch_layer '{entry['should_catch_layer']}' (allowed: {sorted(valid_layers)})", file=sys.stderr)
        return 1
    if entry["miss_reason"] not in valid_miss:
        print(f"❌ HARVEST REJECTED: invalid miss_reason '{entry['miss_reason']}' (allowed: {sorted(valid_miss)})", file=sys.stderr)
        return 1
    defs = data.setdefault("defects", [])
    if not entry.get("id"):
        nums = [int(m.group(1)) for d in defs if (m := re.match(r"D-(\d+)", str(d.get("id", ""))))]
        entry["id"] = f"D-{(max(nums) + 1) if nums else 1:04d}"
    entry.setdefault("regression_test", None)
    entry.setdefault("anchor", None)
    entry["logged_at"] = now_iso()
    defs.append(entry)
    ledger_p.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"✅ Harvested defect {entry['id']} ({entry['category']}, {entry['severity']}, {entry['miss_reason']}) -> {ledger_p}")
    return 0


def cmd_premortem(args: argparse.Namespace) -> int:
    ep_dir = Path(args.ep_dir).resolve()
    ep_dir.mkdir(parents=True, exist_ok=True)
    ep_id = get_ep_id_from_dir(ep_dir)
    ledger_p = Path(args.ledger).resolve() if getattr(args, "ledger", None) else DEFECT_LEDGER_PATH
    if not ledger_p.exists():
        print(f"❌ Defect ledger not found: {ledger_p}", file=sys.stderr)
        return 1
    data = json.loads(ledger_p.read_text(encoding="utf-8"))
    defs = data.get("defects") or []
    grouped: dict[str, list[dict]] = {}
    for d in defs:
        cat = str(d.get("category") or "unknown")
        grouped.setdefault(cat, []).append(d)
    ranked = sorted(grouped.items(), key=lambda kv: (-len(kv[1]), -sum(1 for x in kv[1] if x.get("severity") == "P0"), kv[0]))[:5]

    lines = [
        f"# {ep_label(ep_id)} — PRE-MORTEM RISK PLAN (Auto-Generated from DEFECT_LEDGER.json)",
        "",
        f"> **Hook 1 (Pre-Flight Sync):** Sinh tự động lúc `{now_iso()}` từ `{len(defs)}` lỗi lịch sử trong `qa/DEFECT_LEDGER.json`. Rà toàn bộ 5 rủi ro tái phạm cao nhất trước khi viết KB/Prompt hoặc render.",
        "",
        "## Top 5 Rủi Ro Tái Phạm Cao Nhất & Cách Chặn",
        "",
        "| # | Category | Số lần | Tầng chặn | Biện pháp chặn bắt buộc | Anchor / Test liên quan |",
        "| :---: | :--- | :---: | :---: | :--- | :--- |",
    ]
    for idx, (cat, items) in enumerate(ranked, 1):
        sample = items[0]
        layers = ", ".join(sorted({str(x.get("should_catch_layer") or "-") for x in items}))
        fixes = "; ".join(dict.fromkeys(str(x.get("fix") or "-") for x in items))[:140]
        refs = [str(x["anchor"]) for x in items if x.get("anchor")] + [str(x["regression_test"]) for x in items if x.get("regression_test")]
        ref_str = ", ".join(dict.fromkeys(refs))[:100] or "-"
        lines.append(f"| {idx} | `{cat}` | {len(items)} | `{layers}` | {fixes} | `{ref_str}` |")
    lines += [
        "",
        "## Checklist Trước Khi Khóa Bước 3 / 4",
        "- [ ] Đã chạy `fww_autopilot.py verify-lock` (SHA-256 QA lock PASS).",
        "- [ ] Đã đối chiếu `CHECKPOINT1_REVIEW` & khóa `00_visual_truth` sau khi người dùng duyệt.",
        "- [ ] Sau render: chạy `Auto-QC` (Tầng 2) + `Blind Critic` đọc mù (`BLIND_CRITIC_RUBRIC_FWW.md`, Tầng 3); nếu trượt sau 2 vòng sửa → báo trung thực toàn bộ lỗi còn lại.",
    ]
    out_p = Path(args.out).resolve() if getattr(args, "out", None) else (ep_dir / "PREMORTEM.md")
    out_p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {out_p} (Top {len(ranked)} risks from {len(defs)} historical defects)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=f"FWW v7.8 Episode Autopilot & Self-Healing Orchestrator CLI ({SKILL_VERSION})")
    sub = parser.add_subparsers(dest="cmd", required=True)
    counts = CANON["series_structure"]["allowed_scene_counts"]

    p_init = sub.add_parser("init", help="Initialize/upgrade an episode directory (pipeline_state.json + tag_registry_XX.md)")
    p_init.add_argument("--ep-dir", required=True, help="Path to episode folder (e.g. /home/hallo7/BINHDT/Phim/EP_03)")
    p_init.add_argument("--ep-id", help="2-digit episode ID (e.g. 03)")
    p_init.add_argument("--scenes", type=int, default=CANON["series_structure"]["default_scene_count"], help='Target scene count (e.g. 54 for HYBRID_54 or 60 for FULL_AI_60)')
    p_init.add_argument("--cast-mode", default=default_cast_mode(), choices=CANON["series_structure"]["cast_modes"])
    p_init.add_argument("--delivery-mode", default="auto", choices=["auto", "muse2_macro", "flow_clips", "hybrid"],
                        help="Delivery mode (default 'auto' detects from decisions_XX.md)")
    p_init.add_argument("--concept", default="", help="Raw episode anomaly idea from user")

    p_status = sub.add_parser("status", help="Show current Autopilot phase and file status")
    p_status.add_argument("--ep-dir", required=True)

    p_inh = sub.add_parser("inherit-refs", help="Copy reusable rendered refs from earlier episodes; rebuild tag_registry with [REUSED]/[NEW]")
    p_inh.add_argument("--ep-dir", required=True)
    p_inh.add_argument("--ep-id", help="Override episode id (e.g. for a test folder)")
    p_inh.add_argument("--prune-unused", action="store_true", help="Keep only registry rows actually used in this episode")
    p_inh.add_argument("--exclude", nargs="*", default=[], help="Extra codes never to inherit")
    p_inh.add_argument("--dry-run", action="store_true")

    p_slice = sub.add_parser("slice-kb", help="Extract verbatim KB scene slice + location lock table for a Subagent batch")
    p_slice.add_argument("--ep-dir", required=True)
    p_slice.add_argument("--start", required=True, help="Start scene number (e.g. 126)")
    p_slice.add_argument("--end", required=True, help="End scene number (e.g. 140)")
    p_slice.add_argument("--out", help="Optional output file path for the slice")

    p_heal = sub.add_parser("heal", help="Auto-heal 1:1 @code tags (legacy aliases), Rule A and Rule B on a file")
    p_heal.add_argument("--file", required=True)
    p_heal.add_argument("--registry", help="Path to tag_registry_XX.md (required by the v6.1 workflow)")
    p_heal.add_argument("--ep-id", help="2-digit episode id (auto-detected from path)")
    p_heal.add_argument("--in-place", action="store_true")
    p_heal.add_argument("--out", help="Output path if not --in-place")

    p_gate = sub.add_parser("gate-check", help="Run deterministic audit_gate.py across episode phase outputs")
    p_gate.add_argument("--ep-dir", required=True)
    p_gate.add_argument("--phase", default="all", choices=["1", "2", "3", "3a", "3b", "3c", "qc", "all"],
                        help="1 idea/refs, 2 kb + edit_plan + continuity ledger, 3a Mode 4A, 3b Mode 4B, 3c Mode 4C (storyboard sheets + video JSON)")
    p_gate.add_argument("--no-state-write", action="store_true", help="Do not update pipeline_state.json")

    p_flow = sub.add_parser("export-flow", help="Export Studio Director v5.15 batch files (.txt/.json) + Direct Google Flow Browser multi-threaded wave manifest")
    p_flow.add_argument("--ep-dir", required=True, help="Path to episode folder (e.g. EP_28)")
    p_flow.add_argument("--ep-id", help="Optional 2-digit episode ID override")
    p_flow.add_argument("--out-dir", help="Optional output folder (defaults to <ep-dir>/batches)")
    p_flow.add_argument("--allow-ref-trim", action="store_true", help="Warn instead of failing if >7 total refs (not recommended)")
    p_flow.add_argument("--allow-provisional", action="store_true", help="Export videos even when edit_plan has provisional_timeline=true")

    p_ver = sub.add_parser("verify-render", help="Run deterministic ffprobe spec, naming, staleness, and disk-state checks on rendered files")
    p_ver.add_argument("--ep-dir", required=True)
    p_ver.add_argument("--json-out", help="Write machine-readable JSON verification report")
    p_ver.add_argument("--strict", action="store_true", help="Return non-zero on spec/staleness warnings too")
    p_ver.add_argument("--auto-qc-json", help="Path to auto_qc_XX.json (defaults to <ep-dir>/qc_reports/auto_qc_XX.json if present)")
    p_ver.add_argument("--run-auto-qc", action="store_true", help="Run E:\\studio_core auto_qc episode check before evaluating")
    p_ver.add_argument("--gatekeeper", action="store_true", help="0-Token Gatekeeper mode: suppress AUTO_PASS items and wake only on errors/flagged items")

    p_ing = sub.add_parser("ingest-render", help="Deterministically match & ffprobe-verify downloaded renders (job_name / ID / perceptual dHash)")
    p_ing.add_argument("--ep-dir", required=True)
    p_ing.add_argument("--src-dir", required=True)
    p_ing.add_argument("--kind", choices=["image", "video"], required=True)
    p_ing.add_argument("--dhash-threshold", type=int, default=12, help="Max 64-bit dHash Hamming distance for frame matching")
    p_ing.add_argument("--apply", action="store_true", help="Actually copy matched files into EP_XX/image or video (default: dry-run)")
    p_ing.add_argument("--overwrite", action="store_true", help="Allow overwriting existing canonical files")

    p_svm = sub.add_parser("suggest-video-modes", help="Suggest start_frame vs start_end_frame per clip (read-only report)")
    p_svm.add_argument("--ep-dir", required=True)
    p_svm.add_argument("--json-out")

    p_cs = sub.add_parser("compile-seedance", help="Compile video_prompts_seedance_XX.md deterministically from video_XX.md")
    p_cs.add_argument("--ep-dir", required=True)
    p_cs.add_argument("--write", action="store_true", help="Overwrite video_prompts_seedance_XX.md (default: batches/*.compiled.md preview)")

    p_ss = sub.add_parser("sync-state", help="Sync pipeline_state.json disk facts without auto-approving human checkpoints (dry run unless --apply)")
    p_ss.add_argument("--ep-dir", required=True)
    p_ss.add_argument("--apply", action="store_true")
    p_ss.add_argument("--allow-legacy", action="store_true", help="Explicitly allow syncing a closed legacy episode")

    p_sa = sub.add_parser("status-all", help="Generate STUDIO_STATUS.md and studio_status.json across active EP_XX folders")
    p_sa.add_argument("--root", default=".", help="Workspace root containing EP_XX folders (default: current directory)")
    p_sa.add_argument("--md-out", help="Optional Markdown output path (default: <root>/STUDIO_STATUS.md)")
    p_sa.add_argument("--json-out", help="Optional JSON output path (default: <root>/studio_status.json)")
    p_sa.add_argument("--include-legacy", action="store_true", help="Include read-only table of closed legacy episodes")

    p_vt = sub.add_parser("init-visual-truth", help="Create 00_visual_truth_XX.md (blocked before Checkpoint 1 unless --draft)")
    p_vt.add_argument("--ep-dir", required=True)
    p_vt.add_argument("--draft", action="store_true", help="Write a non-binding DRAFT (blocked from Phase 2)")

    p_vl = sub.add_parser("verify-lock", help="Hook 1 (Tier 4): Verify SHA-256 QA lock in qa/qa_manifest.json")
    p_vl.add_argument("--skill-root", help="Optional override path to skill root")

    p_lq = sub.add_parser("lock-qa", help="Re-lock QA scripts/rubric/anchors SHA-256 hashes (requires --approved-by-user)")
    p_lq.add_argument("--approved-by-user", required=True, help="Explicit user approval note")
    p_lq.add_argument("--skill-root", help="Optional override path to skill root")

    p_ls = sub.add_parser("ledger-stats", help="Print defect counts by category, layer, and miss_reason from DEFECT_LEDGER.json")
    p_ls.add_argument("--ledger", help="Optional path to DEFECT_LEDGER.json")

    p_hd = sub.add_parser("harvest-defect", help="Hook 3: Append a structured defect entry into DEFECT_LEDGER.json")
    p_hd.add_argument("--json", required=True, help="JSON object describing the defect")
    p_hd.add_argument("--ledger", help="Optional path to DEFECT_LEDGER.json")

    p_pm = sub.add_parser("premortem", help="Hook 1: Generate EP_XX/PREMORTEM.md from Top-5 recurring risks in DEFECT_LEDGER.json")
    p_pm.add_argument("--ep-dir", required=True)
    p_pm.add_argument("--ledger", help="Optional path to DEFECT_LEDGER.json")
    p_pm.add_argument("--out", help="Optional output path (default: <ep-dir>/PREMORTEM.md)")

    p_pc = sub.add_parser("pack-context", help="Pre-pack compact read-only L0 episode & phase context (suppresses empty templates & superseded rows)")
    p_pc.add_argument("--ep-dir", required=True)
    p_pc.add_argument("--phase", default="auto", choices=["auto", "1", "2", "3", "4", "5"])
    p_pc.add_argument("--max-chars", type=int, default=12000)
    p_pc.add_argument("--include-superseded", action="store_true")
    p_pc.add_argument("--out", help="Optional Markdown output path")
    p_pc.add_argument("--json-out", help="Optional structured JSON summary path")

    args = parser.parse_args()
    return {
        "init": cmd_init, "status": cmd_status, "inherit-refs": cmd_inherit_refs, "slice-kb": cmd_slice_kb,
        "heal": cmd_heal, "gate-check": cmd_gate_check, "export-flow": cmd_export_flow,
        "verify-render": cmd_verify_render, "ingest-render": cmd_ingest_render,
        "suggest-video-modes": cmd_suggest_video_modes, "compile-seedance": cmd_compile_seedance,
        "sync-state": cmd_sync_state, "status-all": cmd_status_all, "init-visual-truth": cmd_init_visual_truth,
        "verify-lock": cmd_verify_lock, "lock-qa": cmd_lock_qa, "ledger-stats": cmd_ledger_stats,
        "harvest-defect": cmd_harvest_defect, "premortem": cmd_premortem,
        "pack-context": cmd_pack_context,
    }[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
