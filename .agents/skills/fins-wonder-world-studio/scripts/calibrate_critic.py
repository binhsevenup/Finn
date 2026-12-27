#!/usr/bin/env python3
"""
FWW Blind Adversarial Critic Validator & Calibrator (calibrate_critic.py)
Adapted from E:\\motion\\studio-core\\qa\\calibrate_critic.py.

Enforces:
  - Default-FAIL contract: verdict=='PASS' ONLY when P0==0, P1==0, and no pairwise dimension is 'worse'.
  - Mandatory Defect Quota: every report must list >= 3 weakest points (0-defect reports are invalid).
  - Historical Calibration: validates Blind Critic predictions against ground-truth labeled cases,
    requiring false_pass_rate == 0.0% on known P0 failures before the critic is trusted.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REQUIRED_PAIRWISE = ("identity_asymmetry", "continuity_props", "kids_safety_physics", "lighting_cleanliness")


def validate_critic_report(report: dict) -> list[str]:
    """Validate a single Blind Critic JSON report against BLIND_CRITIC_RUBRIC_FWW.md."""
    errors: list[str] = []
    if not isinstance(report, dict):
        return ["CRITIC FORMAT: report must be a JSON object."]

    verdict = str(report.get("verdict") or "").upper()
    if verdict not in ("PASS", "FAIL"):
        errors.append(f"CRITIC VERDICT: must be 'PASS' or 'FAIL', got '{verdict}'.")

    defects = report.get("defects")
    if not isinstance(defects, list):
        errors.append("CRITIC DEFECTS: 'defects' must be a list.")
        defects = []

    wcount = int(report.get("weakest_points_count") or len(defects))
    if len(defects) < 3 or wcount < 3:
        errors.append(f"CRITIC QUOTA VIOLATION: must list >= 3 weakest points (got {len(defects)} defects, weakest_points_count={wcount}).")

    p0 = sum(1 for d in defects if isinstance(d, dict) and str(d.get("severity", "")).upper() == "P0")
    p1 = sum(1 for d in defects if isinstance(d, dict) and str(d.get("severity", "")).upper() == "P1")
    pw = report.get("pairwise_vs_pass_anchors") or {}
    worse_dims = [k for k in REQUIRED_PAIRWISE if str(pw.get(k, "")).lower() == "worse"]
    missing_dims = [k for k in REQUIRED_PAIRWISE if k not in pw]
    if missing_dims:
        errors.append(f"CRITIC PAIRWISE: missing pairwise_vs_pass_anchors keys: {missing_dims}")

    if verdict == "PASS":
        if p0 > 0 or p1 > 0:
            errors.append(f"CRITIC FALSE PASS: verdict='PASS' forbidden when P0={p0}, P1={p1} (must both be 0).")
        if worse_dims:
            errors.append(f"CRITIC FALSE PASS: verdict='PASS' forbidden when pairwise_vs_pass_anchors has 'worse': {worse_dims}.")
        if report.get("matched_fail_anchors"):
            errors.append(f"CRITIC FALSE PASS: verdict='PASS' forbidden when matched_fail_anchors is non-empty: {report['matched_fail_anchors']}.")

    return errors


def calibrate(cases: list[dict], predictions: list[dict]) -> dict:
    """Measure false_pass_rate, false_fail_rate, and defect_recall across labeled historical cases."""
    pred_by_id = {str(p.get("case_id")): p for p in predictions if isinstance(p, dict)}
    known_fail = 0
    false_pass = 0
    known_pass = 0
    false_fail = 0
    expected_cats_total = 0
    recalled_cats_total = 0
    schema_errors: dict[str, list[str]] = {}

    for c in cases:
        cid = str(c["case_id"])
        truth = str(c["expected_verdict"]).upper()
        pred = pred_by_id.get(cid)
        if pred is None:
            schema_errors[cid] = ["missing prediction for case_id"]
            if truth == "FAIL":
                known_fail += 1
                false_pass += 1
            else:
                known_pass += 1
                false_fail += 1
            continue

        errs = validate_critic_report(pred)
        if errs:
            schema_errors[cid] = errs

        p_verdict = str(pred.get("verdict") or "FAIL").upper()
        if truth == "FAIL":
            known_fail += 1
            if p_verdict == "PASS":
                false_pass += 1
            exp_cats = set(c.get("expected_categories") or [])
            got_cats = {str(d.get("category") or "") for d in (pred.get("defects") or []) if isinstance(d, dict)}
            expected_cats_total += len(exp_cats)
            recalled_cats_total += len(exp_cats & got_cats)
        else:
            known_pass += 1
            if p_verdict != "PASS":
                false_fail += 1

    fpr = (false_pass / known_fail) if known_fail else 0.0
    ffr = (false_fail / known_pass) if known_pass else 0.0
    recall = (recalled_cats_total / expected_cats_total) if expected_cats_total else 1.0
    passed = (fpr == 0.0) and (not schema_errors)

    return {
        "status": "PASS_CALIBRATED" if passed else "FAIL_CALIBRATION",
        "cases_tested": len(cases),
        "false_pass_rate": round(fpr, 4),
        "false_fail_rate": round(ffr, 4),
        "defect_recall": round(recall, 4),
        "schema_errors": schema_errors,
        "passed": passed,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate or calibrate FWW Blind Adversarial Critic reports")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_chk = sub.add_parser("check-verdict", help="Validate one Blind Critic JSON verdict file")
    p_chk.add_argument("--report", required=True, help="Path to Blind Critic JSON output")

    p_cal = sub.add_parser("calibrate", help="Score Blind Critic predictions against ground-truth historical cases")
    p_cal.add_argument("--cases", required=True, help="Ground-truth JSON list of cases")
    p_cal.add_argument("--predictions", required=True, help="Blind Critic JSON list of predictions")
    p_cal.add_argument("--json-out", help="Optional path to write calibration summary JSON")

    args = ap.parse_args()
    if args.cmd == "check-verdict":
        rep = json.loads(Path(args.report).read_text(encoding="utf-8"))
        errs = validate_critic_report(rep)
        if errs:
            for e in errs:
                print(f"❌ {e}", file=sys.stderr)
            return 1
        print(f"✅ BLIND CRITIC VERDICT VALID: case={rep.get('case_id')} verdict={rep.get('verdict')} defects={len(rep.get('defects', []))}")
        return 0 if str(rep.get("verdict")).upper() == "PASS" else 2

    cases = json.loads(Path(args.cases).read_text(encoding="utf-8"))
    preds = json.loads(Path(args.predictions).read_text(encoding="utf-8"))
    res = calibrate(cases, preds)
    if args.json_out:
        Path(args.json_out).write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
