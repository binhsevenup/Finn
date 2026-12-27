#!/usr/bin/env python3
r"""
Round 2 System Improvement Acceptance Tests (EP_41–EP_45 Readiness, Closed Legacy, WIP Queue, Visual Truth Gate).
Covers all 9 mandatory acceptance cases:
  1. Closed legacy EP_26–EP_40 excluded from default status-all; shown read-only with --include-legacy.
  2. sync-state refuses/no-ops on closed legacy without --allow-legacy.
  3. Phase 1 complete refs + unapproved CP1 -> owner='user', blocker='Awaiting Checkpoint 1 approval', no 'Generate refs'.
  4. Phase 1 missing ref / contact_sheet -> owner='agent', next_action names exact missing item.
  5. EP_41–EP_45 have delivery_mode='muse2_macro' and never display misleading '0/0'.
  6. Migration preserves all checkpoints False and never auto-approves.
  7. Queue: only 1 active_next, rest queued; WIP limit violations flagged.
  8. Official init-visual-truth blocked before CP1; --draft visual truth blocked by Phase 2 KB gate.
  9. status-all does not mutate any episode's pipeline_state.json.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = REPO_ROOT / ".agents" / "skills" / "fins-wonder-world-studio" / "scripts"
AUDIT_GATE = SCRIPTS_DIR / "audit_gate.py"
AUTOPILOT = SCRIPTS_DIR / "fww_autopilot.py"


def _run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable] + cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def _write_reg(ep_dir: Path, ep_id: str, include_creature: bool = False) -> None:
    rows = [
        "| Fin | `char_fin` | `@char_fin` | Fin | [REUSED: EP_40] | — |",
        "| Courtyard | `env_27_courtyard` | `@env_27_courtyard` | the courtyard | [NEW: EP_" + ep_id + "] | 3x3 |",
        "| Props Grid | `props_ep" + ep_id + "_grid` | `@props_ep" + ep_id + "_grid` | prop #N | [NEW: EP_" + ep_id + "] | — |",
        "| Scale Ref | `props_scale_ep" + ep_id + "` | `@props_scale_ep" + ep_id + "` | scale ref | [NEW: EP_" + ep_id + "] | single |",
    ]
    if include_creature:
        rows.append("| Baby Piggy | `creature_piggy_ep" + ep_id + "` | `@creature_piggy_ep" + ep_id + "` | piggy | [NEW: EP_" + ep_id + "] | 4-view |")
    (ep_dir / f"tag_registry_{ep_id}.md").write_text(
        "# TAG REGISTRY\n\n| Asset Description | Code | Tool tag | Plain name | Source | Grid |\n| :--- | :--- | :--- | :--- | :--- | :--- |\n"
        + "\n".join(rows) + "\n",
        encoding="utf-8",
    )


def _populate_complete_p1(ep_dir: Path, ep_id: str) -> None:
    (ep_dir / "refs").mkdir(exist_ok=True)
    for code in ("char_fin", "env_27_courtyard", f"props_ep{ep_id}_grid", f"props_scale_ep{ep_id}"):
        (ep_dir / "refs" / f"{code}.png").write_bytes(b"png")
    (ep_dir / f"refs_contact_sheet_{ep_id}.jpg").write_bytes(b"cs")


# ---------------------------------------------------------------------------
# 1 & 9. Closed legacy excluded by default; --include-legacy adds read-only table; no state mutation
# ---------------------------------------------------------------------------
def test_closed_legacy_excluded_and_include_legacy_flag(tmp_path: Path) -> None:
    ep41_before = (REPO_ROOT / "EP_41" / "pipeline_state.json").read_bytes()
    md_def = tmp_path / "status_def.md"
    js_def = tmp_path / "status_def.json"
    r1 = _run([str(AUTOPILOT), "status-all", "--root", str(REPO_ROOT), "--md-out", str(md_def), "--json-out", str(js_def)])
    assert r1.returncode == 0, r1.stderr
    assert (REPO_ROOT / "EP_41" / "pipeline_state.json").read_bytes() == ep41_before

    txt_def = md_def.read_text(encoding="utf-8")
    assert "Closed legacy:" in txt_def and "EP_26–EP_40" in txt_def
    for leg in range(26, 41):
        assert f"| `EP_{leg:02d}`" not in txt_def
        assert f"EP_{leg:02d}" not in txt_def or "EP_26–EP_40" in txt_def
    data_def = json.loads(js_def.read_text(encoding="utf-8"))
    active_ids = [e["episode_id"] for e in data_def["episodes"]]
    for n in range(41, 46):
        assert f"EP_{n:02d}" in active_ids
    for leg in range(26, 41):
        assert f"EP_{leg:02d}" not in active_ids
    assert "legacy_episodes" not in data_def

    md_leg = tmp_path / "status_leg.md"
    js_leg = tmp_path / "status_leg.json"
    r2 = _run([str(AUTOPILOT), "status-all", "--root", str(REPO_ROOT), "--include-legacy", "--md-out", str(md_leg), "--json-out", str(js_leg)])
    assert r2.returncode == 0, r2.stderr
    txt_leg = md_leg.read_text(encoding="utf-8")
    assert "Closed Legacy Episodes" in txt_leg and "| `EP_40` | `CLOSED_LEGACY`" in txt_leg
    data_leg = json.loads(js_leg.read_text(encoding="utf-8"))
    assert len(data_leg["legacy_episodes"]) == 15


# ---------------------------------------------------------------------------
# 2. sync-state refuses closed legacy without --allow-legacy
# ---------------------------------------------------------------------------
def test_sync_state_refuses_closed_legacy(tmp_path: Path) -> None:
    ep40 = tmp_path / "EP_40"
    ep40.mkdir()
    (ep40 / "pipeline_state.json").write_text(json.dumps({"episode_id": "EP_40", "current_phase": "PHASE_5_VIDEOS_RENDERED"}), encoding="utf-8")
    before = (ep40 / "pipeline_state.json").read_bytes()
    r = _run([str(AUTOPILOT), "sync-state", "--ep-dir", str(ep40), "--apply"])
    assert r.returncode == 2
    assert "CLOSED LEGACY" in r.stderr
    assert (ep40 / "pipeline_state.json").read_bytes() == before


# ---------------------------------------------------------------------------
# 3 & 4. Phase 1 readiness: complete -> owner=user; missing single/stale CS -> owner=agent
# ---------------------------------------------------------------------------
def test_phase1_readiness_complete_vs_incomplete(tmp_path: Path) -> None:
    ep = tmp_path / "EP_46"
    _run([str(AUTOPILOT), "init", "--ep-dir", str(ep), "--ep-id", "46", "--scenes", "58", "--delivery-mode", "muse2_macro"])
    _write_reg(ep, "46", include_creature=False)
    _populate_complete_p1(ep, "46")

    r_ok = _run([str(AUTOPILOT), "sync-state", "--ep-dir", str(ep), "--apply"])
    assert r_ok.returncode == 0, r_ok.stderr
    st_ok = json.loads((ep / "pipeline_state.json").read_text(encoding="utf-8"))
    assert st_ok["disk_facts"]["phase1_readiness"]["refs_ready"] is True
    assert st_ok["owner"] == "user"
    assert "Checkpoint 1" in (st_ok["blocker"] or "")
    assert "Generate" not in st_ok["next_action"]
    assert st_ok["human_checkpoints"]["idea_and_refs_approved"] is False

    # Now add a creature in registry without ref file -> owner must switch to agent naming exact missing ref
    _write_reg(ep, "46", include_creature=True)
    r_miss = _run([str(AUTOPILOT), "sync-state", "--ep-dir", str(ep), "--apply"])
    assert r_miss.returncode == 0
    st_miss = json.loads((ep / "pipeline_state.json").read_text(encoding="utf-8"))
    assert st_miss["disk_facts"]["phase1_readiness"]["refs_ready"] is False
    assert "creature_piggy_ep46" in st_miss["disk_facts"]["phase1_readiness"]["missing_refs"]
    assert "missing_refs_single" not in st_miss["disk_facts"]["phase1_readiness"]
    assert st_miss["owner"] == "agent"
    assert "creature_piggy_ep46" in st_miss["next_action"]

    # Contact sheet older than newest ref -> contact_sheet_stale
    (ep / "refs" / "creature_piggy_ep46.png").write_bytes(b"png")
    cs_p = ep / "refs_contact_sheet_46.jpg"
    old_t = time.time() - 3600
    os.utime(cs_p, (old_t, old_t))
    _run([str(AUTOPILOT), "sync-state", "--ep-dir", str(ep), "--apply"])
    st_stale = json.loads((ep / "pipeline_state.json").read_text(encoding="utf-8"))
    assert st_stale["disk_facts"]["phase1_readiness"]["contact_sheet"] == "contact_sheet_stale"


# ---------------------------------------------------------------------------
# 5 & 6. Real EP_41..EP_45: muse2_macro, no '0/0' in Phase 1, human_checkpoints stay False
# ---------------------------------------------------------------------------
def test_real_ep41_to_ep45_schema_mode_and_unapproved_checkpoints(tmp_path: Path) -> None:
    md_p = tmp_path / "s.md"
    js_p = tmp_path / "s.json"
    r = _run([str(AUTOPILOT), "status-all", "--root", str(REPO_ROOT), "--md-out", str(md_p), "--json-out", str(js_p)])
    assert r.returncode == 0, r.stderr
    assert "0/0" not in md_p.read_text(encoding="utf-8")
    data = json.loads(js_p.read_text(encoding="utf-8"))
    by_ep = {e["episode_id"]: e for e in data["episodes"]}

    assert by_ep["EP_41"]["queue_status"] == "active_next"
    for num in range(41, 46):
        eid = f"EP_{num:02d}"
        assert by_ep[eid]["delivery_mode"] == "muse2_macro"
        assert by_ep[eid]["refs_ready"] is True
        st = json.loads((REPO_ROOT / eid / "pipeline_state.json").read_text(encoding="utf-8"))
        assert "human_checkpoints" in st and "disk_facts" in st
        assert "missing_refs_single" not in st["disk_facts"]["phase1_readiness"]
        if num > 41:
            assert by_ep[eid]["queue_status"].startswith("queued")


# ---------------------------------------------------------------------------
# 7. Queue & WIP violation detection
# ---------------------------------------------------------------------------
def test_queue_wip_violation_flagged(tmp_path: Path) -> None:
    (tmp_path / "studio_queue.json").write_text(
        json.dumps({"wip_limits": {"max_kb_prompt_episodes": 1, "max_render_episodes": 1}, "order": ["EP_46", "EP_47"], "override_wip": False}),
        encoding="utf-8",
    )
    for num in (46, 47):
        ep = tmp_path / f"EP_{num}"
        _run([str(AUTOPILOT), "init", "--ep-dir", str(ep), "--ep-id", str(num), "--scenes", "58"])
        (ep / f"kb_{num}.md").write_text("# KB\n", encoding="utf-8")
        (ep / "edit_plan.json").write_text(json.dumps({"clips": [{"clip_id": "001", "source_scenes": ["001"]}]}), encoding="utf-8")

    js_p = tmp_path / "s.json"
    r = _run([str(AUTOPILOT), "status-all", "--root", str(tmp_path), "--md-out", str(tmp_path / "s.md"), "--json-out", str(js_p)])
    assert r.returncode == 0, r.stderr
    data = json.loads(js_p.read_text(encoding="utf-8"))
    assert any("WIP_VIOLATION (KB/Prompt)" in v for v in data["wip_violations"])


# ---------------------------------------------------------------------------
# 8. Visual truth official blocked before CP1; --draft blocked by Phase 2 KB gate
# ---------------------------------------------------------------------------
def test_visual_truth_blocked_before_cp1_and_draft_blocked_in_phase2(tmp_path: Path) -> None:
    ep = tmp_path / "EP_46"
    _run([str(AUTOPILOT), "init", "--ep-dir", str(ep), "--ep-id", "46", "--scenes", "58"])
    _write_reg(ep, "46")

    # Official visual truth refused while CP1 is False
    r_off = _run([str(AUTOPILOT), "init-visual-truth", "--ep-dir", str(ep)])
    assert r_off.returncode == 1
    assert "BLOCKED" in r_off.stderr
    assert not (ep / "00_visual_truth_46.md").exists()

    # --draft succeeds with DRAFT banner, and Phase 2 KB gate MUST reject it
    r_dr = _run([str(AUTOPILOT), "init-visual-truth", "--ep-dir", str(ep), "--draft"])
    assert r_dr.returncode == 0
    assert "DRAFT — NOT APPROVED" in (ep / "00_visual_truth_46.md").read_text(encoding="utf-8")

    kb = ep / "kb_46.md"
    kb.write_text(
        "# KB 46\n\n### Cảnh 001 (0:00–0:06)\n- Location: `env_27_courtyard` cell 1\n- Action: @char_fin waves.\n",
        encoding="utf-8",
    )
    r_gate = _run([str(AUDIT_GATE), "--file", str(kb), "--registry", str(ep / "tag_registry_46.md"), "--ep-id", "46"])
    assert r_gate.returncode == 1
    assert "VISUAL TRUTH DRAFT" in r_gate.stdout
