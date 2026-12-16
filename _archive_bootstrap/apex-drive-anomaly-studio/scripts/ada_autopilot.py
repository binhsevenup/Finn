#!/usr/bin/env python3
"""
ADA v7.5 Episode Autopilot & State-Machine CLI (ada_autopilot.py)
Orchestrates the end-to-end production pipeline for Apex Drive: Anomaly Chronicles (ADA)
with 3 Human-in-the-Loop Checkpoints, Fresh-Context Subagent batch slices, multi-episode reference
inheritance, the 1:1 `@code_name` lock (Tool tag == "@" + Code) and self-healing gate verification.

Commands:
  1. init          --ep-dir <dir> --ep-id <02> [--scenes 180] [--cast-mode DUO_MODE] [--concept "..."]
  2. status        --ep-dir <dir>
  3. inherit-refs  --ep-dir <dir> [--prune-unused] [--exclude code ...] [--dry-run]
  4. slice-kb      --ep-dir <dir> --start <001> --end <020> [--out <file>]
  5. heal          --file <path> --registry <tag_registry_XX.md> [--ep-id 02] [--in-place | --out <file>]
  6. gate-check    --ep-dir <dir> --phase <1|2|3a|3b|all>

Maintenance rule: production sessions never edit this script, audit_gate.py, ada_common.py, ada_canon.json or
references/. Report gate/script bugs to the skill maintenance session instead.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ada_common import (  # noqa: E402
    BARE_CODE_RE, SKILL_VERSION, TAG_RE, Registry, RegistryRow, character_states_for_ep, detect_ep_id, ep_label,
    ep_num, env_state_by_code, all_state_declarations, is_banned_vehicle_env, is_canonical_tag, is_frozen_episode,
    is_placeholder_code, load_canon, parse_kb_cards, parse_registry_rows, suggested_tool_tag, _ep_matches,
    ID_HEADER_RE,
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
        "project": CANON.get("project", "ADA"),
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


def load_or_init_state(ep_dir: Path, ep_id: str | None = None) -> dict:
    state_file = ep_dir / "pipeline_state.json"
    if state_file.exists():
        return json.loads(state_file.read_text(encoding="utf-8"))
    ep_id = ep_id or get_ep_id_from_dir(ep_dir)
    return default_state(ep_dir, ep_id, CANON["series_structure"]["default_scene_count"], "DUO_MODE", "")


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
    "| Asset Description | Code | Tool tag | Plain name | Source |",
    "| :--- | :--- | :--- | :--- | :--- |",
]


def render_registry(ep_id: str, rows: list[RegistryRow]) -> str:
    ep = ep_label(ep_id)
    md = [h.format(ep=ep) for h in REGISTRY_HEADER]
    for r in rows:
        md.append(f"| {r.desc} | `{r.code}` | `{r.tool_tag}` | {r.plain} | {r.source} |")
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
                                f"[NEW: {ep_label(ep_id)}]" if ep_num(ep_id) == 1 else "[REUSED: pending inherit-refs]"))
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
    print(f"Initialized ADA {SKILL_VERSION} workspace at: {ep_dir}")
    if any(ch == " " or ord(ch) > 127 for ch in ep_dir.name):
        print(f"Warning (v7.5 Path Hygiene): folder '{ep_dir.name}' contains spaces or non-ASCII characters — "
              f"prefer ASCII + underscores (_) to prevent Python/FFmpeg/ComfyUI/CLI Agent path issues.")
    if ep_num(ep_id) > 1:
        print(f"Next: python3 scripts/ada_autopilot.py inherit-refs --ep-dir {ep_dir} --prune-unused  (after idea/ref_prompts exist)")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    ep_dir = Path(args.ep_dir).resolve()
    if not ep_dir.exists():
        print(f"Episode directory does not exist yet: {ep_dir}", file=sys.stderr)
        return 1
    state = load_or_init_state(ep_dir)
    ep_id = state_ep_id(state, ep_dir)
    print(f"=== ADA {SKILL_VERSION} AUTOPILOT STATUS: {state['episode_id']} ({ep_dir}) ===")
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
        m = re.fullmatch(r"EP[_\-]?(\d{1,2})", d.name, flags=re.IGNORECASE)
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
    if args.phase in ("3a", "all"):
        targets.append(("image", ep_dir / state["files"]["image"], "image"))
        targets.append(("video", ep_dir / state["files"]["video"], "video"))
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

    if not is_frozen_episode(CANON, ep_id):
        state.setdefault("render_review", {"status": CANON.get("production_status", {}).get(
            "default_render_status", "render review pending"), "reviewed_ids": []})
        save_state(ep_dir, state)
    print("\nNote: gate results cover text structure only — render review stays pending until a human checks the outputs.")
    return overall_rc


def main() -> int:
    parser = argparse.ArgumentParser(description=f"ADA v7.4 Episode Autopilot & Self-Healing Orchestrator CLI ({SKILL_VERSION})")
    sub = parser.add_subparsers(dest="cmd", required=True)
    counts = CANON["series_structure"]["allowed_scene_counts"]

    p_init = sub.add_parser("init", help="Initialize/upgrade an episode directory (pipeline_state.json + tag_registry_XX.md)")
    p_init.add_argument("--ep-dir", required=True, help="Path to episode folder (e.g. /home/hallo7/BINHDT/Phim/EP_03)")
    p_init.add_argument("--ep-id", help="2-digit episode ID (e.g. 03)")
    p_init.add_argument("--scenes", type=int, default=CANON["series_structure"]["default_scene_count"], choices=counts)
    p_init.add_argument("--cast-mode", default="DUO_MODE", choices=CANON["series_structure"]["cast_modes"])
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
    p_gate.add_argument("--phase", default="all", choices=["1", "2", "3a", "3b", "3c", "all"],
                        help="1 idea/refs, 2 kb + edit_plan + continuity ledger, 3a Mode 4A, 3b Mode 4B, 3c Mode 4C (storyboard sheets + video JSON)")

    args = parser.parse_args()
    return {
        "init": cmd_init, "status": cmd_status, "inherit-refs": cmd_inherit_refs, "slice-kb": cmd_slice_kb,
        "heal": cmd_heal, "gate-check": cmd_gate_check,
    }[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
