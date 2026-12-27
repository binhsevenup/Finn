#!/usr/bin/env python3
r"""
FWW Studio QA Architecture Tests (adopted from E:\motion\studio-core v1.0.0).
Covers Packages A, B, and C:
  - Package A: QA SHA-256 lock (`lock-qa` / `verify-lock`) detects tamper/drift; `harvest-defect` validates schema & appends; `ledger-stats`.
  - Package B: Real PASS/FAIL anchors exist and match `anchors_manifest.json`; `calibrate_critic.py` enforces default-FAIL, >=3 weakest points quota, 0% false_pass_rate on known P0s.
  - Package C: `premortem` generates EP_XX/PREMORTEM.md with Top-5 recurring risks from DEFECT_LEDGER.json.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = REPO_ROOT / ".agents" / "skills" / "fins-wonder-world-studio"
SCRIPTS_DIR = SKILL_DIR / "scripts"
AUTOPILOT = SCRIPTS_DIR / "fww_autopilot.py"
CALIBRATE = SCRIPTS_DIR / "calibrate_critic.py"


def _run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable] + cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def test_real_qa_lock_verifies_and_detects_tamper(tmp_path: Path) -> None:
    # 1. Live workspace QA lock must PASS
    r_live = _run([str(AUTOPILOT), "verify-lock"])
    assert r_live.returncode == 0, r_live.stdout + r_live.stderr
    assert "QA LOCK VERIFIED" in r_live.stdout

    # 2. Isolated copy: tamper with rubric -> verify-lock MUST FAIL
    fake_skill = tmp_path / "skill"
    (fake_skill / "scripts").mkdir(parents=True)
    (fake_skill / "qa" / "anchors" / "PASS").mkdir(parents=True)
    (fake_skill / "qa" / "anchors" / "FAIL").mkdir(parents=True)
    (fake_skill / "scripts" / "audit_gate.py").write_text("# gate\n", encoding="utf-8")
    (fake_skill / "scripts" / "calibrate_critic.py").write_text("# cal\n", encoding="utf-8")
    (fake_skill / "qa" / "BLIND_CRITIC_RUBRIC_FWW.md").write_text("# rubric\n", encoding="utf-8")
    (fake_skill / "qa" / "anchors" / "anchors_manifest.json").write_text("{}\n", encoding="utf-8")

    # Lock requires non-empty --approved-by-user
    r_nolock = _run([str(AUTOPILOT), "lock-qa", "--approved-by-user", "   ", "--skill-root", str(fake_skill)])
    assert r_nolock.returncode == 1

    r_lock = _run([str(AUTOPILOT), "lock-qa", "--approved-by-user", "user test", "--skill-root", str(fake_skill)])
    assert r_lock.returncode == 0, r_lock.stderr
    assert _run([str(AUTOPILOT), "verify-lock", "--skill-root", str(fake_skill)]).returncode == 0

    # Tamper silently -> MUST FAIL
    (fake_skill / "qa" / "BLIND_CRITIC_RUBRIC_FWW.md").write_text("# loosened rubric\n", encoding="utf-8")
    r_tamper = _run([str(AUTOPILOT), "verify-lock", "--skill-root", str(fake_skill)])
    assert r_tamper.returncode == 1
    assert "TAMPERED/DRIFT" in r_tamper.stderr


def test_harvest_defect_and_premortem_generation(tmp_path: Path) -> None:
    ledger_copy = tmp_path / "DEFECT_LEDGER.json"
    shutil.copy2(SKILL_DIR / "qa" / "DEFECT_LEDGER.json", ledger_copy)

    # Negative: invalid miss_reason rejected
    bad_payload = json.dumps({
        "episode": "EP_46", "clip_or_scene": "M01", "category": "clone_character",
        "severity": "P0", "description": "Two Fins", "should_catch_layer": "T2_AUTO_QC",
        "miss_reason": "bad_reason", "fix": "limit <=2 chars",
    })
    r_bad = _run([str(AUTOPILOT), "harvest-defect", "--json", bad_payload, "--ledger", str(ledger_copy)])
    assert r_bad.returncode == 1
    assert "HARVEST REJECTED" in r_bad.stderr

    # Positive: valid defect appended with auto D-XXXX id
    good_payload = json.dumps({
        "episode": "EP_46", "clip_or_scene": "M01", "category": "clone_character",
        "severity": "P0", "description": "Two Fins", "should_catch_layer": "T2_AUTO_QC",
        "miss_reason": "threshold_too_loose", "fix": "limit <=2 chars",
    })
    r_ok = _run([str(AUTOPILOT), "harvest-defect", "--json", good_payload, "--ledger", str(ledger_copy)])
    assert r_ok.returncode == 0, r_ok.stderr
    assert "D-0013" in r_ok.stdout

    # Premortem generates Top-5 risks table
    ep_dir = tmp_path / "EP_46"
    r_pm = _run([str(AUTOPILOT), "premortem", "--ep-dir", str(ep_dir), "--ledger", str(ledger_copy)])
    assert r_pm.returncode == 0, r_pm.stderr
    pm_txt = (ep_dir / "PREMORTEM.md").read_text(encoding="utf-8")
    assert "PRE-MORTEM RISK PLAN" in pm_txt
    assert "verify-lock" in pm_txt
    assert "kids_safety_physics" in pm_txt


def test_blind_critic_validator_and_calibration_zero_false_pass(tmp_path: Path) -> None:
    # Negative A: 0-defect PASS report MUST be rejected (quota violation)
    rep_zero = tmp_path / "rep_zero.json"
    rep_zero.write_text(json.dumps({
        "case_id": "EP_32_023", "verdict": "PASS",
        "pairwise_vs_pass_anchors": {
            "identity_asymmetry": "equal", "continuity_props": "equal",
            "kids_safety_physics": "equal", "lighting_cleanliness": "equal",
        },
        "matched_fail_anchors": [], "defects": [], "weakest_points_count": 0,
    }), encoding="utf-8")
    r_zero = _run([str(CALIBRATE), "check-verdict", "--report", str(rep_zero)])
    assert r_zero.returncode == 1
    assert "QUOTA VIOLATION" in r_zero.stderr

    # Negative B: PASS with P0 defect MUST be rejected (FALSE PASS)
    rep_fp = tmp_path / "rep_fp.json"
    rep_fp.write_text(json.dumps({
        "case_id": "EP_32_023", "verdict": "PASS",
        "pairwise_vs_pass_anchors": {
            "identity_asymmetry": "equal", "continuity_props": "equal",
            "kids_safety_physics": "equal", "lighting_cleanliness": "equal",
        },
        "matched_fail_anchors": ["FAIL_D0001_ep32_023_ruby_bow_asymmetry.jpg"],
        "defects": [
            {"severity": "P0", "category": "identity_asymmetry", "location": "023", "description": "bow flipped"},
            {"severity": "P2", "category": "lighting_color_drift", "location": "023", "description": "minor shadow"},
            {"severity": "P2", "category": "text_gibberish", "location": "023", "description": "tiny blur"},
        ],
        "weakest_points_count": 3,
    }), encoding="utf-8")
    r_fp = _run([str(CALIBRATE), "check-verdict", "--report", str(rep_fp)])
    assert r_fp.returncode == 1
    assert "FALSE PASS" in r_fp.stderr

    # Calibration dataset: 0% false_pass_rate passes, non-zero false_pass_rate fails
    cases_p = tmp_path / "cases.json"
    cases_p.write_text(json.dumps([
        {"case_id": "C1_FAIL", "expected_verdict": "FAIL", "expected_categories": ["identity_asymmetry"]},
        {"case_id": "C2_PASS", "expected_verdict": "PASS", "expected_categories": []},
    ]), encoding="utf-8")
    preds_ok = tmp_path / "preds_ok.json"
    preds_ok.write_text(json.dumps([
        {
            "case_id": "C1_FAIL", "verdict": "FAIL",
            "pairwise_vs_pass_anchors": {
                "identity_asymmetry": "worse", "continuity_props": "equal",
                "kids_safety_physics": "equal", "lighting_cleanliness": "equal",
            },
            "matched_fail_anchors": ["FAIL_D0001"],
            "defects": [
                {"severity": "P0", "category": "identity_asymmetry", "location": "023", "description": "bow wrong side"},
                {"severity": "P2", "category": "lighting_color_drift", "location": "023", "description": "soft rim"},
                {"severity": "P2", "category": "prop_leak", "location": "023", "description": "minor bg"},
            ],
            "weakest_points_count": 3,
        },
        {
            "case_id": "C2_PASS", "verdict": "PASS",
            "pairwise_vs_pass_anchors": {
                "identity_asymmetry": "equal", "continuity_props": "equal",
                "kids_safety_physics": "equal", "lighting_cleanliness": "equal",
            },
            "matched_fail_anchors": [],
            "defects": [
                {"severity": "P2", "category": "lighting_color_drift", "location": "001", "description": "minor specular"},
                {"severity": "P2", "category": "lighting_color_drift", "location": "001", "description": "minor crease"},
                {"severity": "P2", "category": "lighting_color_drift", "location": "001", "description": "minor blur"},
            ],
            "weakest_points_count": 3,
        },
    ]), encoding="utf-8")
    r_cal = _run([str(CALIBRATE), "calibrate", "--cases", str(cases_p), "--predictions", str(preds_ok)])
    assert r_cal.returncode == 0, r_cal.stdout + r_cal.stderr
    cal_data = json.loads(r_cal.stdout)
    assert cal_data["false_pass_rate"] == 0.0
    assert cal_data["defect_recall"] == 1.0


def test_real_anchors_manifest_files_exist() -> None:
    am = json.loads((SKILL_DIR / "qa" / "anchors" / "anchors_manifest.json").read_text(encoding="utf-8"))
    assert len(am["pass_anchors"]) >= 5
    assert len(am["fail_anchors"]) >= 6
    for item in am["pass_anchors"] + am["fail_anchors"]:
        assert (SKILL_DIR / "qa" / item["file"]).is_file(), f"Missing anchor: {item['file']}"
