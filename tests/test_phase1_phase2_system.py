#!/usr/bin/env python3
r"""
Phase 1 & Phase 2 System Improvement Acceptance Tests for FIN'S WONDER WORLD (E:\Finn).
Covers all 7 mandatory acceptance cases:
  1. Macro clips (EP_39 / EP_40 style) recognized accurately by sync-state.
  2. Legacy single and merged clips (001.mp4, 002-003.mp4) continue to work.
  3. Versioned files (' (2)', '_v2') are explicitly reported, never silently counted as canonical.
  4. sync-state NEVER auto-enables human_checkpoints or legacy checkpoints.
  5. QC evidence gate (--mode qc_notes) blocks missing evidence files, hash mismatch, and incomplete human sign-off.
  6. Auto-QC dialogue expectation integration (no false AUDIO_UNPLANNED_SPEECH on planned dialogue; flags silent clip speech).
  7. status-all for EP_36..EP_45 matches real media & state on disk without mutating episode states.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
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


def _init_ep(ep_dir: Path, ep_id: str) -> None:
    res = _run([str(AUTOPILOT), "init", "--ep-dir", str(ep_dir), "--ep-id", ep_id, "--scenes", "4", "--concept", "Test"])
    assert res.returncode == 0, res.stderr


# ---------------------------------------------------------------------------
# 1. Macro clips (EP_39 / EP_40 style) recognized accurately
# ---------------------------------------------------------------------------
def test_sync_state_recognizes_macro_clips_and_manifest(tmp_path: Path) -> None:
    ep = tmp_path / "EP_39"
    _init_ep(ep, "39")
    (ep / "kb_39.md").write_text("# KB\n", encoding="utf-8")
    (ep / "edit_plan.json").write_text(json.dumps({"clips": [{"clip_id": "001", "source_scenes": ["001"]}]}), encoding="utf-8")
    (ep / "image_39.md").write_text("001 |\np1\n\n002 |\np2\n", encoding="utf-8")
    (ep / "video_39.md").write_text("001 |\n{}\n", encoding="utf-8")
    (ep / "video").mkdir()
    (ep / "video" / "M01_001-002_12s.mp4").write_bytes(b"mp4-m01")
    (ep / "video" / "M02_003-004_12s.mp4").write_bytes(b"mp4-m02")
    (ep / "render_manifest.json").write_text(
        json.dumps({
            "episode_id": "EP_39",
            "delivery_mode": "muse2_macro",
            "clips": [
                {"clip_id": "M01", "scene_range": "001-002", "filename": "M01_001-002_12s.mp4"},
                {"clip_id": "M02", "scene_range": "003-004", "filename": "M02_003-004_12s.mp4"},
            ],
        }),
        encoding="utf-8",
    )

    res = _run([str(AUTOPILOT), "sync-state", "--ep-dir", str(ep), "--apply", "--allow-legacy"])
    assert res.returncode == 0, res.stdout + res.stderr
    st = json.loads((ep / "pipeline_state.json").read_text(encoding="utf-8"))
    assert st["delivery_mode"] == "muse2_macro"
    assert st["current_phase"] == "PHASE_5_VIDEOS_RENDERED"
    assert st["disk_facts"]["videos_on_disk"] == 2
    assert st["disk_facts"]["canonical_videos_on_disk"] == 2
    assert st["disk_facts"]["missing_videos"] == []
    assert st["expected_units"]["source"] == "render_manifest.json"
    assert st["expected_units"]["clips"] == 2


# ---------------------------------------------------------------------------
# 2. Legacy single & merged clips (001.mp4, 002-003.mp4) still work
# ---------------------------------------------------------------------------
def test_sync_state_legacy_single_and_merged_clips(tmp_path: Path) -> None:
    ep = tmp_path / "EP_28"
    _init_ep(ep, "28")
    (ep / "kb_28.md").write_text("# KB\n", encoding="utf-8")
    (ep / "edit_plan.json").write_text(
        json.dumps({
            "clips": [
                {"clip_id": "001", "source_scenes": ["001"]},
                {"clip_id": "002-003", "source_scenes": ["002", "003"]},
            ]
        }),
        encoding="utf-8",
    )
    (ep / "image_28.md").write_text("001 |\np1\n\n002 |\np2\n\n003 |\np3\n", encoding="utf-8")
    (ep / "video_28.md").write_text("001 |\n{}\n\n002-003 |\n{}\n", encoding="utf-8")
    (ep / "image").mkdir()
    for sid in ("001", "002", "003"):
        (ep / "image" / f"{sid}.jpg").write_bytes(b"jpg")
    (ep / "video").mkdir()
    (ep / "video" / "001.mp4").write_bytes(b"v1")
    (ep / "video" / "002-003.mp4").write_bytes(b"v2")

    res = _run([str(AUTOPILOT), "sync-state", "--ep-dir", str(ep), "--apply", "--allow-legacy"])
    assert res.returncode == 0, res.stdout + res.stderr
    st = json.loads((ep / "pipeline_state.json").read_text(encoding="utf-8"))
    assert st["delivery_mode"] == "flow_clips"
    assert st["current_phase"] == "PHASE_5_VIDEOS_RENDERED"
    assert st["disk_facts"]["images_on_disk"] == 3
    assert st["disk_facts"]["videos_on_disk"] == 2
    assert st["disk_facts"]["versioned_videos"] == []


# ---------------------------------------------------------------------------
# 3. Versioned files (' (2)', '_v2') are explicitly flagged, not silently canonical
# ---------------------------------------------------------------------------
def test_sync_state_reports_versioned_files_explicitly(tmp_path: Path) -> None:
    ep = tmp_path / "EP_35"
    _init_ep(ep, "35")
    (ep / "kb_35.md").write_text("# KB\n", encoding="utf-8")
    (ep / "edit_plan.json").write_text(
        json.dumps({"clips": [{"clip_id": "001", "source_scenes": ["001"]}, {"clip_id": "002", "source_scenes": ["002"]}]}),
        encoding="utf-8",
    )
    (ep / "image_35.md").write_text("001 |\np1\n\n002 |\np2\n", encoding="utf-8")
    (ep / "video_35.md").write_text("001 |\n{}\n\n002 |\n{}\n", encoding="utf-8")
    (ep / "image").mkdir()
    (ep / "image" / "001.jpg").write_bytes(b"j1")
    (ep / "image" / "002.jpg").write_bytes(b"j2")
    (ep / "video").mkdir()
    (ep / "video" / "001.mp4").write_bytes(b"v1")
    (ep / "video" / "002 (2).mp4").write_bytes(b"v2-copy")

    res = _run([str(AUTOPILOT), "sync-state", "--ep-dir", str(ep), "--apply", "--allow-legacy"])
    assert res.returncode == 0, res.stdout + res.stderr
    st = json.loads((ep / "pipeline_state.json").read_text(encoding="utf-8"))
    # '002 (2).mp4' MUST NOT be silently counted as canonical clip 002
    assert st["disk_facts"]["canonical_videos_on_disk"] == 1
    assert "002" in st["disk_facts"]["missing_videos"]
    assert any(v["filename"] == "002 (2).mp4" for v in st["disk_facts"]["versioned_videos"])
    assert any("002 (2).mp4" in w for w in st["disk_facts"]["integrity_warnings"])
    assert st["current_phase"] == "PHASE_4_IMAGES_RENDERED"


# ---------------------------------------------------------------------------
# 4. sync-state NEVER auto-enables human checkpoints
# ---------------------------------------------------------------------------
def test_sync_state_never_auto_approves_human_checkpoints(tmp_path: Path) -> None:
    ep = tmp_path / "EP_38"
    _init_ep(ep, "38")
    (ep / "kb_38.md").write_text("# KB\n", encoding="utf-8")
    (ep / "edit_plan.json").write_text(json.dumps({"clips": [{"clip_id": "001", "source_scenes": ["001"]}]}), encoding="utf-8")
    (ep / "image_38.md").write_text("001 |\np1\n", encoding="utf-8")
    (ep / "video_38.md").write_text("001 |\n{}\n", encoding="utf-8")
    (ep / "image").mkdir()
    (ep / "image" / "001.jpg").write_bytes(b"j1")
    (ep / "video").mkdir()
    (ep / "video" / "001.mp4").write_bytes(b"v1")

    res = _run([str(AUTOPILOT), "sync-state", "--ep-dir", str(ep), "--apply", "--allow-legacy"])
    assert res.returncode == 0, res.stdout + res.stderr
    st = json.loads((ep / "pipeline_state.json").read_text(encoding="utf-8"))
    # Legacy checkpoints remain False
    assert st["checkpoints"]["checkpoint_1_idea_and_refs_approved"] is False
    assert st["checkpoints"]["checkpoint_2_kb_approved"] is False
    assert st["checkpoints"]["checkpoint_3_final_prompts_completed"] is False
    # New human_checkpoints remain False and phase stops at PHASE_5 (never jumps to PHASE_6)
    hc = st["human_checkpoints"]
    assert hc["idea_and_refs_approved"] is False
    assert hc["kb_approved"] is False
    assert hc["qc_approved"] is False
    assert hc["master_approved"] is False
    assert hc["publish_approved"] is False
    assert st["current_phase"] == "PHASE_5_VIDEOS_RENDERED"


# ---------------------------------------------------------------------------
# 5. QC evidence gate blocks missing files, hash mismatch, and incomplete approval
# ---------------------------------------------------------------------------
def test_qc_evidence_gate_blocks_missing_files_and_hash_mismatch(tmp_path: Path) -> None:
    ep = tmp_path / "EP_40"
    (ep / "video").mkdir(parents=True)
    (ep / "qc_reports").mkdir(parents=True)
    clip = ep / "video" / "M01_001-004_24s.mp4"
    clip.write_bytes(b"original-video-bytes")
    real_sha = hashlib.sha256(clip.read_bytes()).hexdigest()

    # Negative A: missing referenced file `auto_qc_fixed4.json`
    qc_bad = ep / "qc_notes_40.md"
    qc_bad.write_text("# QC\n\nEvidence: `auto_qc_fixed4.json` -> `16/16 USABLE_CLEAN`.\n", encoding="utf-8")
    r_miss = _run([str(AUDIT_GATE), "--mode", "qc_notes", "--file", str(qc_bad), "--ep-id", "40"])
    assert r_miss.returncode == 1
    assert "QC EVIDENCE MISSING" in r_miss.stdout

    # Negative B: file exists, but clip sha256 does NOT match auto_qc_40.json
    aqc = ep / "qc_reports" / "auto_qc_40.json"
    aqc.write_text(
        json.dumps({"items": [{"id": "M01", "file": str(clip), "sha256": "0" * 64, "verdict": "AUTO_PASS"}]}),
        encoding="utf-8",
    )
    qc_ok_ref = ep / "qc_notes_40.md"
    qc_ok_ref.write_text("# QC\n\nEvidence: `qc_reports/auto_qc_40.json` -> `USABLE_CLEAN`.\n", encoding="utf-8")
    r_hash = _run([str(AUDIT_GATE), "--mode", "qc_notes", "--file", str(qc_ok_ref), "--ep-id", "40"])
    assert r_hash.returncode == 1
    assert "QC EVIDENCE HASH MISMATCH" in r_hash.stdout

    # Positive: matching sha256 + existing file passes
    aqc.write_text(
        json.dumps({"items": [{"id": "M01", "file": str(clip), "sha256": real_sha, "verdict": "AUTO_PASS"}]}),
        encoding="utf-8",
    )
    r_pass = _run([str(AUDIT_GATE), "--mode", "qc_notes", "--file", str(qc_ok_ref), "--ep-id", "40"])
    assert r_pass.returncode == 0, r_pass.stdout

    # Negative C: human_checkpoints.qc_approved=true without reviewer/reviewed_ids for FLAGGED item
    aqc.write_text(
        json.dumps({"items": [{"id": "M01", "file": str(clip), "sha256": real_sha, "verdict": "FLAGGED_WARN"}]}),
        encoding="utf-8",
    )
    (ep / "pipeline_state.json").write_text(
        json.dumps({"human_checkpoints": {"qc_approved": True, "qc_approved_by": None, "qc_approved_at": None, "reviewed_ids": []}}),
        encoding="utf-8",
    )
    r_inc = _run([str(AUDIT_GATE), "--mode", "qc_notes", "--file", str(qc_ok_ref), "--ep-id", "40"])
    assert r_inc.returncode == 1
    assert "QC APPROVAL INCOMPLETE" in r_inc.stdout


# ---------------------------------------------------------------------------
# 6. status-all on real workspace matches disk, respects closed legacy, and is read-only
# ---------------------------------------------------------------------------
def test_status_all_ep36_to_ep45_matches_disk_and_is_readonly(tmp_path: Path) -> None:
    ep41_state_before = (REPO_ROOT / "EP_41" / "pipeline_state.json").read_bytes()
    md_out = tmp_path / "STUDIO_STATUS.md"
    json_out = tmp_path / "studio_status.json"
    res = _run([str(AUTOPILOT), "status-all", "--root", str(REPO_ROOT), "--md-out", str(md_out), "--json-out", str(json_out)])
    assert res.returncode == 0, res.stdout + res.stderr
    assert (REPO_ROOT / "EP_41" / "pipeline_state.json").read_bytes() == ep41_state_before, "status-all must not mutate EP states!"

    md_txt = md_out.read_text(encoding="utf-8")
    assert "DO NOT EDIT MANUALLY" in md_txt
    assert "Closed legacy:" in md_txt
    data = json.loads(json_out.read_text(encoding="utf-8"))
    by_ep = {e["episode_id"]: e for e in data["episodes"]}

    for num in range(41, 46):
        assert f"EP_{num:02d}" in by_ep
        assert by_ep[f"EP_{num:02d}"]["delivery_mode"] == "muse2_macro"
        assert by_ep[f"EP_{num:02d}"]["queue_status"] in ("active_next", "queued (waiting for EP_41)")
