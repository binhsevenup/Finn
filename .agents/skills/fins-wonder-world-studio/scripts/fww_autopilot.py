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
    ep_num, env_state_by_code, all_state_declarations, is_banned_vehicle_env, is_canonical_tag, is_frozen_episode,
    is_placeholder_code, load_canon, parse_kb_cards, parse_registry_rows, suggested_tool_tag, _ep_matches,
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
    return {
        "project": CANON.get("project", "FWW"),
        "skill_version": SKILL_VERSION,
        "episode_id": f"EP_{ep_id}",
        "episode_dir": str(ep_dir.resolve()),
        "scene_count": scenes,
        "cast_mode": cast_mode,
        "raw_concept": concept,
        "current_phase": "PHASE_1_IDEA_AND_REF_PROMPTS",
        "checkpoints": {
            "checkpoint_1_idea_and_refs_approved": False,
            "checkpoint_2_kb_approved": False,
            "checkpoint_3_final_prompts_completed": False,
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
        "updated_at": now_iso(),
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

    report = {
        "episode": ep_label(ep_id),
        "images_count": len(img_files),
        "images_resolutions": img_res_counts,
        "videos_count": len(vid_files),
        "videos_resolutions": vid_res_counts,
        "errors": errors,
        "warnings": warnings,
    }
    print(f"=== verify-render {ep_label(ep_id)}: {len(img_files)} images {img_res_counts}, {len(vid_files)} videos {vid_res_counts} ===")
    for w in warnings:
        print(f"  ⚠️ {w}")
    for e in errors:
        print(f"  ❌ {e}")
    if getattr(args, "json_out", None):
        out_p = Path(args.json_out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if errors or (getattr(args, "strict", False) and warnings):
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
    "PHASE_1_IDEA_AND_REF_PROMPTS", "PHASE_2_KB_LEDGER_EDITPLAN", "PHASE_3_PROMPTS_READY",
    "PHASE_4_IMAGES_RENDERED", "PHASE_5_VIDEOS_RENDERED",
]


def derive_disk_state(ep_dir: Path, state: dict) -> dict:
    """Facts on disk only (never infers human approval)."""
    files = state.get("files", {})
    f = lambda k, d: ep_dir / files.get(k, d)  # noqa: E731
    ep_id = state_ep_id(state, ep_dir)
    img_md, vid_md = f("image", f"image_{ep_id}.md"), f("video", f"video_{ep_id}.md")
    scenes = [s for s, _ in _parse_id_units(img_md.read_text(encoding="utf-8"))] if img_md.exists() else []
    clips = [c for c, _ in _parse_id_units(vid_md.read_text(encoding="utf-8"))] if vid_md.exists() else []
    img_dir, vid_dir = ep_dir / "image", ep_dir / "video"
    imgs = sorted(p.stem for p in img_dir.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXTS) if img_dir.is_dir() else []
    vids = sorted(p.stem for p in vid_dir.iterdir() if p.is_file() and p.suffix.lower() == ".mp4") if vid_dir.is_dir() else []
    qc_p = f("qc_notes", f"qc_notes_{ep_id}.md")
    qc_txt = qc_p.read_text(encoding="utf-8") if qc_p.exists() else ""
    qc_rows = len(re.findall(r"^\|\s*(?:QC-|IMG-|VID-|V\d|\d{2}\s*\|)", qc_txt, re.M))
    refs_dir = ep_dir / files.get("refs_dir", "refs")
    has = {
        "refs": refs_dir.is_dir() and any(refs_dir.iterdir()),
        "idea": f("idea", f"idea_{ep_id}.md").exists(),
        "kb": f("kb", f"kb_{ep_id}.md").exists(),
        "edit_plan": f("edit_plan", "edit_plan.json").exists(),
        "image_md": img_md.exists(), "video_md": vid_md.exists(),
    }
    missing_imgs = [s for s in scenes if s not in imgs]
    missing_vids = [c for c in clips if c not in vids]
    phase = PHASE_ORDER[0]
    if has["kb"] and has["edit_plan"]:
        phase = PHASE_ORDER[1]
    if has["image_md"] and has["video_md"]:
        phase = PHASE_ORDER[2]
    if scenes and not missing_imgs:
        phase = PHASE_ORDER[3]
    if phase == PHASE_ORDER[3] and clips and not missing_vids:
        phase = PHASE_ORDER[4]
    integrity = []
    if re.search(r"54\s*/\s*54", qc_txt) and not imgs:
        integrity.append(f"{qc_p.name} claims 54/54 verified but image/ is empty")
    extra_vids = [v for v in vids if v not in clips]
    if clips and vids and extra_vids:
        integrity.append(f"{len(extra_vids)} video file(s) do not match {vid_md.name} clip ids (e.g. {extra_vids[:4]}) — plan changed after render?")
    if vids and qc_rows == 0 and not re.search(r"USABLE_CLEAN|SIGN-OFF|PASS", qc_txt):
        integrity.append(f"{len(vids)} videos on disk but no QC verdict in {qc_p.name}")
    return {
        "phase_from_disk": phase, "has": has,
        "expected_scenes": len(scenes), "images_on_disk": len(imgs), "missing_images": missing_imgs[:20],
        "expected_clips": len(clips), "videos_on_disk": len(vids), "missing_videos": missing_vids[:20],
        "qc_rows": qc_rows, "integrity_warnings": integrity, "synced_at": now_iso(),
    }


def cmd_sync_state(args: argparse.Namespace) -> int:
    ep_dir = Path(args.ep_dir).resolve()
    state = load_or_init_state(ep_dir)
    ds = derive_disk_state(ep_dir, state)
    old_phase = state.get("current_phase", "")
    keep_closed = str(old_phase).startswith("CLOSED")
    rank = lambda ph: int(m.group(1)) if (m := re.match(r"PHASE_(\d+)", str(ph))) else 0  # noqa: E731
    # never move backwards: keep a richer human-set phase name when it is at least as advanced as the disk facts
    new_phase = old_phase if (keep_closed or rank(old_phase) >= rank(ds["phase_from_disk"])) else ds["phase_from_disk"]
    print(f"=== sync-state {state.get('episode_id')}: {old_phase or '-'} -> {new_phase} | images {ds['images_on_disk']}/{ds['expected_scenes']} "
          f"| videos {ds['videos_on_disk']}/{ds['expected_clips']} | qc_rows {ds['qc_rows']} | render_review stays '{state.get('render_review', {}).get('status')}'")
    for w in ds["integrity_warnings"]:
        print(f"  ⚠️ INTEGRITY: {w}")
    if not args.apply:
        print("  (dry run — pass --apply to write pipeline_state.json)")
        return 0
    state["current_phase"] = new_phase
    state["disk_sync"] = ds
    ck = state.setdefault("checkpoints", {})
    idx = PHASE_ORDER.index(ds["phase_from_disk"]) if ds["phase_from_disk"] in PHASE_ORDER else 0
    if idx >= 1:
        ck["checkpoint_1_idea_and_refs_approved"] = True
    if idx >= 2:
        ck["checkpoint_2_kb_approved"] = True
        ck["checkpoint_3_final_prompts_completed"] = True
    ck["inferred_from_disk_at"] = ds["synced_at"]
    save_state(ep_dir, state)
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
    p_gate.add_argument("--phase", default="all", choices=["1", "2", "3", "3a", "3b", "3c", "all"],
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

    p_ss = sub.add_parser("sync-state", help="Sync pipeline_state.json phase/checkpoints with files on disk (dry run unless --apply)")
    p_ss.add_argument("--ep-dir", required=True)
    p_ss.add_argument("--apply", action="store_true")

    args = parser.parse_args()
    return {
        "init": cmd_init, "status": cmd_status, "inherit-refs": cmd_inherit_refs, "slice-kb": cmd_slice_kb,
        "heal": cmd_heal, "gate-check": cmd_gate_check, "export-flow": cmd_export_flow,
        "verify-render": cmd_verify_render, "ingest-render": cmd_ingest_render,
        "suggest-video-modes": cmd_suggest_video_modes, "compile-seedance": cmd_compile_seedance,
        "sync-state": cmd_sync_state,
    }[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
