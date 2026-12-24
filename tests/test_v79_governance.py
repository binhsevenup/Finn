#!/usr/bin/env python3
r"""
v7.9 Governance Test Suite for FIN'S WONDER WORLD (E:\Finn).
Covers autonomous governance decisions adopted from knowledge_sources/phan_tich_sau_n8n_ai_agent_tiet_kiem_token_2026-12-21.md:
  - L-01 -> METHOD_L0_CLI: `fww_autopilot.py pack-context` (read-only compact pre-packer)
  - L-03 -> METHOD_L0_CLI: `fww_autopilot.py verify-render --gatekeeper` (0-Token Gatekeeper consuming auto_qc_XX.json)
  - L-05 -> METHOD_L0_GATE: `audit_gate.py` SECRET LEAK blocker with mandatory redaction + .gitignore hardening
  - Constitutional Byte Ceiling: `AGENTS.md` strictly < 19,850 bytes (< 20,000 hard limit)
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from PIL import Image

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


def _write_minimal_registry(path: Path) -> Path:
    path.write_text(
        "# TAG REGISTRY\n\n"
        "| Asset Description | Code | Tool tag | Plain name | Source | Grid |\n"
        "| :--- | :--- | :--- | :--- | :--- | :--- |\n"
        "| Fin — Toddler Boy (85 cm) | `char_fin` | `@char_fin` | Fin | [REUSED: EP_00] | — |\n"
        "| Ruby — Older Sister (115 cm) | `char_ruby` | `@char_ruby` | Ruby | [REUSED: EP_00] | — |\n"
        "| Family Kitchen | `env_01_family_kitchen` | `@env_01_family_kitchen` | the family kitchen | [REUSED: EP_00] | 3x3 |\n"
        "| Props Grid | `props_ep40_grid` | `@props_ep40_grid` | prop #N | [NEW: EP_40] | — |\n",
        encoding="utf-8",
    )
    return path


def test_secret_leak_gate_blocks_and_redacts_across_modes(tmp_path: Path) -> None:
    ep_dir = tmp_path / "EP_40"
    ep_dir.mkdir()
    reg = _write_minimal_registry(ep_dir / "tag_registry_40.md")

    # Synthetic tokens built dynamically so test source itself holds no static credential literal
    ant_tail = "SecretTailAnthropic998877665544332211"
    ant_key = "sk-ant-api03-" + ant_tail
    tg_tail = "AAH99887766554433221100_SecretBotToken"
    tg_tok = "123456789:" + tg_tail
    gh_tail = "Z9y8X7w6V5u4T3s2R1q0P9o8N7m6L5k4J3i2"
    gh_tok = "ghp_" + gh_tail
    muse_tail = "eyJhbGciOiJIUzI1NiJ9_SecretCookieValue123"
    muse_cookie = "hatch_sess=" + muse_tail
    g_tail = "SySecretGoogleKey123456789012345678"
    g_key = "AIza" + g_tail

    cases = [
        ("image_40.md", [], f"001 |\nKB trace: 001. @char_fin stands in @env_01_family_kitchen. Debug {ant_key} {g_key}\n"),
        ("edit_plan.json", ["--mode", "edit_plan", "--no-cross-check"], json.dumps({"note": tg_tok, "clips": []})),
        (
            "video_prompts_seedance_40.md",
            ["--mode", "non_storyboard", "--no-cross-check"],
            f"001 |\n8-second 3D sequence. {gh_tok} and {muse_cookie} and -----BEGIN OPENSSH PRIVATE KEY-----\n",
        ),
    ]

    for fname, extra_args, body in cases:
        fpath = ep_dir / fname
        fpath.write_text(body, encoding="utf-8")
        json_out = ep_dir / f"{fname}.report.json"
        res = _run([str(AUDIT_GATE), "--file", str(fpath), "--registry", str(reg), "--json-out", str(json_out)] + extra_args)
        assert res.returncode == 1, f"Expected SECRET LEAK failure on {fname}, got 0: {res.stdout}"
        assert "SECRET LEAK" in res.stdout
        assert "[REDACTED" in res.stdout
        report_raw = json_out.read_text(encoding="utf-8")
        for tail in (ant_tail, tg_tail, gh_tail, muse_tail, g_tail, "OPENSSH PRIVATE KEY"):
            assert tail not in res.stdout, f"Raw secret tail '{tail}' leaked to stdout!"
            assert tail not in res.stderr, f"Raw secret tail '{tail}' leaked to stderr!"
            assert tail not in report_raw, f"Raw secret tail '{tail}' leaked to --json-out!"


def test_secret_leak_gate_zero_false_positives_on_prose_and_ep_files(tmp_path: Path) -> None:
    ep_dir = tmp_path / "EP_40"
    ep_dir.mkdir()
    reg = _write_minimal_registry(ep_dir / "tag_registry_40.md")
    clean_ledger = ep_dir / "continuity_ledger_40.md"
    clean_ledger.write_text(
        "# EP_40 — Continuity ledger\n\n"
        "| ID | Cast, position & direction | Props + hand | Wardrobe state | Body marks + side | Count real/visible | Change + cause |\n"
        "| --- | --- | --- | --- | --- | --- | --- |\n"
        "| 001 | Fin (left, facing right) in ASIA map corner at 00:16:18 | wooden spoon (right hand) | frog romper clean | clean — | 1/1 | hash a1b2c3d4e5f60718 & `hatch_sess` doc ref |\n",
        encoding="utf-8",
    )
    res = _run([str(AUDIT_GATE), "--mode", "ledger", "--file", str(clean_ledger), "--registry", str(reg), "--no-cross-check"])
    assert "SECRET LEAK" not in res.stdout
    assert res.returncode == 0, res.stdout

    # Spot-check real active episode files in workspace for zero false positives
    for real_rel in ("EP_36/edit_plan.json", "EP_37/edit_plan.json", "EP_37/tag_registry_37.md"):
        real_p = REPO_ROOT / real_rel
        if real_p.exists():
            r2 = _run([str(AUDIT_GATE), "--file", str(real_p), "--no-cross-check"])
            assert "SECRET LEAK" not in r2.stdout, f"False positive SECRET LEAK on {real_rel}: {r2.stdout}"


def test_pack_context_compacts_canon_skips_empty_templates_and_is_readonly(tmp_path: Path) -> None:
    ep_dir = tmp_path / "EP_40"
    res_init = _run([str(AUTOPILOT), "init", "--ep-dir", str(ep_dir), "--ep-id", "40", "--scenes", "54", "--concept", "Fin bakes cookies"])
    assert res_init.returncode == 0, res_init.stderr
    _write_minimal_registry(ep_dir / "tag_registry_40.md")

    # Populate decisions_40.md with 1 SUPERSEDED row and 1 APPROVED row; leave lessons_40.md as empty template
    (ep_dir / "decisions_40.md").write_text(
        "# EP_40 — Decisions log\n\n"
        "| Date | Decision | Scope | Affected files | Status |\n"
        "| --- | --- | --- | --- | --- |\n"
        "| 2026-12-19 | Old draft cookies | episode | kb_40.md | SUPERSEDED by v2 |\n"
        "| 2026-12-20 | Use blue mixing bowl #1 | episode | kb_40.md | APPROVED |\n",
        encoding="utf-8",
    )
    (ep_dir / "edit_plan.json").write_text(
        json.dumps({
            "episode_id": "EP_40",
            "clips": [
                {"clip_id": "001", "duration_seconds": 8, "video_mode": "start_frame"},
                {"clip_id": "002-003", "duration_seconds": 10, "video_mode": "start_end_frame"},
            ],
        }),
        encoding="utf-8",
    )

    state_before = (ep_dir / "pipeline_state.json").read_bytes()
    json_out = tmp_path / "packed.json"
    res = _run([str(AUTOPILOT), "pack-context", "--ep-dir", str(ep_dir), "--phase", "3", "--json-out", str(json_out)])
    assert res.returncode == 0, res.stderr
    assert (ep_dir / "pipeline_state.json").read_bytes() == state_before, "pack-context must be strictly read-only!"

    out = res.stdout
    assert "char_fin=85cm" in out
    assert "flow_child_filter_avoid_words" in out
    assert "lessons_40.md: EMPTY_TEMPLATE" in out
    assert "1 superseded rows omitted" in out
    assert "Old draft cookies" not in out
    assert "Use blue mixing bowl #1" in out
    assert "002-003" in out

    payload = json.loads(json_out.read_text(encoding="utf-8"))
    assert payload["records"]["lessons"]["status"] == "EMPTY_TEMPLATE"
    assert payload["records"]["decisions"]["active_rows"] == 1
    assert payload["records"]["decisions"]["superseded_omitted"] == 1
    assert payload["timeline"]["clips_count"] == 2

    # Verify --max-chars ceiling truncation
    res_trunc = _run([str(AUTOPILOT), "pack-context", "--ep-dir", str(ep_dir), "--phase", "3", "--max-chars", "600"])
    assert res_trunc.returncode == 0
    assert len(res_trunc.stdout.strip()) <= 600
    assert "TRUNCATED AT --max-chars" in res_trunc.stdout


def test_verify_render_gatekeeper_suppresses_autopass_and_wakes_on_flagged(tmp_path: Path) -> None:
    ep_dir = tmp_path / "EP_40"
    (ep_dir / "image").mkdir(parents=True)
    (ep_dir / "qc_reports").mkdir(parents=True)
    _run([str(AUTOPILOT), "init", "--ep-dir", str(ep_dir), "--ep-id", "40", "--scenes", "54"])

    # Create 2 valid 16:9 images matching image_40.md
    (ep_dir / "image_40.md").write_text("001 |\nPrompt 1\n\n002 |\nPrompt 2\n", encoding="utf-8")
    for sid in ("001", "002"):
        Image.new("RGB", (1280, 720), color=(120, 180, 220)).save(ep_dir / "image" / f"{sid}.jpg")

    # Touch rendered images slightly newer than prompt to avoid STALE warning
    aqc_path = ep_dir / "qc_reports" / "auto_qc_40.json"
    aqc_path.write_text(
        json.dumps({
            "episode": "EP_40",
            "items": [
                {"id": "001", "kind": "image", "verdict": "AUTO_PASS", "flags": []},
                {"id": "002", "kind": "image", "verdict": "AUTO_PASS", "flags": []},
            ],
        }),
        encoding="utf-8",
    )

    json_rep = tmp_path / "vr_pass.json"
    res_pass = _run([str(AUTOPILOT), "verify-render", "--ep-dir", str(ep_dir), "--gatekeeper", "--json-out", str(json_rep)])
    assert res_pass.returncode == 0, res_pass.stdout + res_pass.stderr
    lines_pass = [ln for ln in res_pass.stdout.strip().splitlines() if ln.strip()]
    assert len(lines_pass) == 1
    assert "0-TOKEN GATEKEEPER [EP_40]: PASS" in lines_pass[0]
    assert "auto_pass=2, flagged=0" in lines_pass[0]
    rep_data = json.loads(json_rep.read_text(encoding="utf-8"))
    assert rep_data["auto_qc_summary"]["flagged_items"] == []

    # Now inject 1 FLAGGED_ERROR on 002 while 001 remains AUTO_PASS
    aqc_path.write_text(
        json.dumps({
            "episode": "EP_40",
            "items": [
                {"id": "001", "kind": "image", "verdict": "AUTO_PASS", "flags": []},
                {
                    "id": "002",
                    "kind": "image",
                    "verdict": "FLAGGED_ERROR",
                    "flags": [{"code": "CLONE_COUNT", "severity": "error", "detail": "3 persons > expected 2"}],
                },
            ],
        }),
        encoding="utf-8",
    )
    res_fail = _run([str(AUTOPILOT), "verify-render", "--ep-dir", str(ep_dir), "--gatekeeper"])
    assert res_fail.returncode == 1
    assert "BLOCKED" in res_fail.stdout
    assert "[image:002] FLAGGED_ERROR — CLONE_COUNT: 3 persons > expected 2" in res_fail.stdout
    assert "[image:001]" not in res_fail.stdout


def test_agents_md_constitutional_byte_budget() -> None:
    agents_bytes = (REPO_ROOT / "AGENTS.md").read_bytes()
    assert len(agents_bytes) < 19_850, f"AGENTS.md ({len(agents_bytes)} bytes) exceeded 19,850 target (< 20,000 limit)!"
    assert len(agents_bytes) < 20_000
    gitignore_txt = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8")
    assert ".env" in gitignore_txt
    assert "*hatch_sess*" in gitignore_txt
