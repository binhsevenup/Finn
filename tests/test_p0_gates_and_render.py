#!/usr/bin/env python3
r"""
P0 Regression & Gate Test Suite for FIN'S WONDER WORLD (E:\Finn).
Every gate fix and render-verification check includes positive and negative cases
derived from real incidents in EP_26..EP_40 qc_notes and lessons.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from PIL import Image, ImageDraw

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / ".agents" / "skills" / "fins-wonder-world-studio" / "scripts"
AUDIT_GATE = SCRIPTS_DIR / "audit_gate.py"
AUTOPILOT = SCRIPTS_DIR / "fww_autopilot.py"

sys.path.insert(0, str(SCRIPTS_DIR))
import fww_common  # noqa: E402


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
        "| Fin — Young Curly Blonde Toddler Boy (85 cm, 4-View 16:9) | `char_fin` | `@char_fin` | Fin | [REUSED: EP_00] | — |\n"
        "| Ruby — Older Sister (115 cm, 4-View 16:9) | `char_ruby` | `@char_ruby` | Ruby | [REUSED: EP_00] | — |\n"
        "| Alex — Mom (165 cm, 4-View 16:9) | `char_alex` | `@char_alex` | Alex | [REUSED: EP_00] | — |\n"
        "| Family Kitchen | `env_01_family_kitchen` | `@env_01_family_kitchen` | the family kitchen | [REUSED: EP_00] | 3x3 |\n"
        "| Props Grid | `props_ep40_grid` | `@props_ep40_grid` | prop #N | [NEW: EP_40] | — |\n"
        "| Scale Ref | `group_scale_ep40` | `@group_scale_ep40` | scale ref | [NEW: EP_40] | single |\n",
        encoding="utf-8",
    )
    return path


def _seedance_block(
    cid: str,
    dur: int = 10,
    refs_line: str = "@char_fin @char_ruby @env_01_family_kitchen @props_ep40_grid",
    dialogue: str = 'Ruby (0.5s–3.5s): "Look, Fin! Keep it neat!"',
    lip_sync: str = "Ruby speaks from t=0.5s to t=3.5s while Fin keeps closed lips (>=2.0s tail margin).",
    extra_body: str = "",
) -> str:
    return (
        f"{cid} |\n"
        f"{dur}-second 3D stylized 16:9 animated family sequence generated from locked design references.\n"
        f"[Subject & Reference Locks] {refs_line} anchor the kitchen scene. {extra_body}\n"
        "[Opening Frame] At 0s (35mm Wide Shot, Eye Level): Ruby sets prop #1 on the counter while Fin smiles.\n"
        "[Action]\n"
        "- 0–5s (Shot 1): Ruby slides prop #1 gently across the marble counter.\n"
        "[Beat Timeline (3 beats)]\n"
        "  * 0.0–3.0s: Ruby places the wooden board gently on the white marble island.\n"
        "  * 3.0–6.0s: Fin claps both hands and leans toward the wooden board.\n"
        "  * 6.0–10.0s: Ruby smiles warmly and gestures toward the kitchen doorway.\n"
        "[Camera] Shot 1 (0–10s): 35mm Wide Two-Shot, gentle push-in. Straight hard cuts only.\n"
        "[Style & Audio] Crisp ~5500K midday daylight, zero yellow cast. Natural matte eyes. "
        f"English dialogue: {dialogue} "
        "Voice direction (3-Force): Ruby: warm, clear, encouraging US big-sister cadence. "
        f"Lip-sync: {lip_sync}\n"
        "[Constraints] End frame lock: At 10s Ruby and Fin smile beside prop #1. "
        "Negative Prompt: photorealistic live-action human, 2D anime, panel borders, watermark.\n"
    )


def _video_json_obj(
    cid: str = "001-002",
    dur: str = "10 seconds",
    refs: str = " @001 @002 @char_fin @char_ruby @env_01_family_kitchen @props_ep40_grid",
    speech: str = 'Ruby (0.5s–3.5s): "Look, Fin! Keep it neat!"',
    lip_sync: str = "Ruby speaks from t=0.5s to t=3.5s while Fin keeps closed lips (>=2.0s tail margin).",
    readable: list[str] | None = None,
) -> dict:
    d_num = int(dur.split()[0])
    half = round(d_num / 2.0, 1)
    rc = readable if readable is not None else ["Ruby", "Fin"]
    return {
        "scene_type": "REAL",
        "duration": dur,
        "references": refs,
        "kb_trace": "KB re-read: kb_40.md lines 0001–0020 | kb location: env_01_family_kitchen cell 1",
        "camera": {
            "framing": "Medium Two-Shot across island",
            "movement": "Gentle optical push-in",
            "lens": "35mm stylized cinema lens",
            "true_background": "White cabinets and sunlit sink window",
        },
        "subjects_and_staging": {
            "cast_positions": "Ruby on Screen-Right; Fin on step stool Screen-Left",
            "opening_frame": "At 0s, matching 001: Ruby sets prop #1 on the marble island.",
        },
        "shots": [
            {
                "start": 0,
                "end": d_num,
                "framing": "Medium Two-Shot, 35mm",
                "action": "Ruby sets prop #1 on the counter while Fin claps happily beside her.",
                "transition_out": "end of clip",
                "readable_characters": rc,
                "background_only": [],
                "image_anchor": "001.jpg",
                "environment_reference": "env_01_family_kitchen cell 1",
            }
        ],
        "lighting_lock": "Crisp ~5500K midday window daylight, zero yellow cast.",
        "dialogue": {"speech": speech, "lip_sync": lip_sync},
        "audio": {
            "on_set_sound": "Soft wooden thud on marble, warm US big-sister voice (affectionate, clear, patient guidance)."
        },
        "end_frame": f"At {d_num}s, Ruby and Fin smile beside prop #1 on the spotless counter.",
        "timed_beats": [
            {"start": 0.0, "end": round(d_num / 3, 1), "action": "Ruby lowers the wooden board gently onto the center marble island."},
            {"start": round(d_num / 3, 1), "end": round(2 * d_num / 3, 1), "action": "Fin claps both hands and leans excitedly toward the board."},
            {"start": round(2 * d_num / 3, 1), "end": d_num, "action": "Ruby nods warmly and points toward the sunny kitchen archway."},
        ],
        "negative_prompt": "photorealistic live-action human, 2D anime, panel borders, watermark",
    }


def _ffmpeg_exe() -> str:
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    import imageio_ffmpeg  # type: ignore
    return imageio_ffmpeg.get_ffmpeg_exe()


# ---------------------------------------------------------------------------
# 1. EP_39 regression: merged clip regex in --mode non_storyboard
# ---------------------------------------------------------------------------
def test_non_storyboard_merged_clips_caught_and_passed(tmp_path: Path):
    reg = _write_minimal_registry(tmp_path / "tag_registry_40.md")
    # Negative: merged clip `001-002 |` with duplicate @char_fin (Rule A) MUST fail
    bad_file = tmp_path / "video_prompts_seedance_40.md"
    bad_file.write_text(
        _seedance_block("001-002", extra_body="Later @char_fin smiles again."),
        encoding="utf-8",
    )
    res_bad = _run([str(AUDIT_GATE), "--mode", "non_storyboard", "--file", str(bad_file), "--registry", str(reg), "--ep-id", "40", "--no-cross-check"])
    assert res_bad.returncode == 1
    assert "DUPLICATE @TAG" in res_bad.stdout

    # Positive: clean merged clip `001-002 |` passes and audits 1 prompt
    good_file = tmp_path / "video_prompts_seedance_40_ok.md"
    good_file.write_text(_seedance_block("001-002"), encoding="utf-8")
    res_good = _run([str(AUDIT_GATE), "--mode", "non_storyboard", "--file", str(good_file), "--registry", str(reg), "--ep-id", "40", "--no-cross-check"])
    assert res_good.returncode == 0, res_good.stdout
    assert "Audited 1 v7.8 Non-Storyboard" in res_good.stdout


# ---------------------------------------------------------------------------
# 2. EP_32 / EP_40 regression: 2.5 w/s dialogue rate on single & merged clips
# ---------------------------------------------------------------------------
def test_dialogue_rate_words_per_sec_single_and_merged(tmp_path: Path):
    reg = _write_minimal_registry(tmp_path / "tag_registry_40.md")
    # Negative (EP_32 027-028 incident: 26 words in 8s -> 3.25 w/s)
    v_bad = tmp_path / "video_40.md"
    too_fast = (
        'Ruby (0.4s–6.5s): "Good job Captain Fin watch out for those bumpy tree roots ahead '
        'I will tell Dad you are halfway there see you at the top"'
    )
    v_bad.write_text(
        "027-028 |\n" + json.dumps(_video_json_obj("027-028", "8 seconds", " @027 @028 @char_fin @char_ruby @env_01_family_kitchen @props_ep40_grid", speech=too_fast, lip_sync="Ruby speaks t=0.4s to t=6.5s, Fin closed lips (>=1.5s margin)."), indent=2),
        encoding="utf-8",
    )
    res_bad = _run([str(AUDIT_GATE), "--mode", "direct_video", "--file", str(v_bad), "--registry", str(reg), "--ep-id", "40", "--no-cross-check"])
    assert res_bad.returncode == 1
    assert "DIALOGUE RATE" in res_bad.stdout

    # Positive: 6 words in 3.0s (2.0 w/s) + short 2-word exclamation ("Oh no!" in 0.5s) -> PASS
    v_good = tmp_path / "video_40_ok.md"
    ok_speech = 'Fin (0.5s–1.0s): "Oh no!" | Ruby (2.0s–5.0s): "Let us clean this mess together."'
    v_good.write_text(
        "027-028 |\n" + json.dumps(_video_json_obj("027-028", "8 seconds", " @027 @028 @char_fin @char_ruby @env_01_family_kitchen @props_ep40_grid", speech=ok_speech, lip_sync="Fin speaks t=0.5s to t=1.0s; Ruby speaks t=2.0s to t=5.0s, closed lips (>=3.0s margin)."), indent=2),
        encoding="utf-8",
    )
    res_good = _run([str(AUDIT_GATE), "--mode", "direct_video", "--file", str(v_good), "--registry", str(reg), "--ep-id", "40", "--no-cross-check"])
    assert res_good.returncode == 0, res_good.stdout


# ---------------------------------------------------------------------------
# 3. Q65 / EP_33 049-050 regression: lip_sync tail margin checks END time
# ---------------------------------------------------------------------------
def test_dialogue_tail_margin_checks_end_timestamp(tmp_path: Path):
    reg = _write_minimal_registry(tmp_path / "tag_registry_40.md")
    # Negative: starts early at t=0.4s (old bug ignored end!) but speaks until t=7.6s on 8s clip (0.4s < 1.2s)
    v_bad = tmp_path / "video_40.md"
    obj_bad = _video_json_obj(
        "049-050",
        "8 seconds",
        " @049 @050 @char_fin @char_ruby @env_01_family_kitchen @props_ep40_grid",
        speech='Fin (0.4s–7.6s): "Welcome home Captain Froggy, we missed you so much today!"',
        lip_sync="Fin speaks from t=0.4s to t=7.6s while Ruby keeps closed lips.",
    )
    v_bad.write_text("049-050 |\n" + json.dumps(obj_bad, indent=2), encoding="utf-8")
    res_bad = _run([str(AUDIT_GATE), "--mode", "direct_video", "--file", str(v_bad), "--registry", str(reg), "--ep-id", "40", "--no-cross-check"])
    assert res_bad.returncode == 1
    assert "DIALOGUE TAIL MARGIN" in res_bad.stdout

    # Positive: ends at t=6.2s on 8s clip (1.8s >= 1.2s)
    v_good = tmp_path / "video_40_ok.md"
    obj_good = _video_json_obj(
        "049-050",
        "8 seconds",
        " @049 @050 @char_fin @char_ruby @env_01_family_kitchen @props_ep40_grid",
        speech='Fin (2.0s–6.0s): "Welcome home, Froggy! We missed you!"',
        lip_sync="Fin speaks from t=2.0s to t=6.0s then closes lips (>=2.0s margin).",
    )
    v_good.write_text("049-050 |\n" + json.dumps(obj_good, indent=2), encoding="utf-8")
    res_good = _run([str(AUDIT_GATE), "--mode", "direct_video", "--file", str(v_good), "--registry", str(reg), "--ep-id", "40", "--no-cross-check"])
    assert res_good.returncode == 0, res_good.stdout


# ---------------------------------------------------------------------------
# 4. EP_26/27/28 regression: flow_child_filter_avoid_words
# ---------------------------------------------------------------------------
def test_flow_child_filter_avoid_words_enforced(tmp_path: Path):
    reg = _write_minimal_registry(tmp_path / "tag_registry_40.md")
    img_bad = tmp_path / "image_40.md"
    img_bad.write_text(
        "001 |\n"
        "(KB re-read: kb_40.md lines 0001–0010 | kb location: env_01_family_kitchen cell 1) "
        "**Identity Anchor:** @char_fin. **Subject:** [REAL] 3yo Fin wearing a sleeveless frog romper barefoot on the floor. "
        "**Environment:** @env_01_family_kitchen cell 1. Single full frame from this cell, no 3x3 grid. "
        "**Props:** @props_ep40_grid prop #1. **Lighting:** ~5500K. **Camera:** Wide shot. "
        "**Negative Prompt:** panel borders, watermark.\n",
        encoding="utf-8",
    )
    res_bad = _run([str(AUDIT_GATE), "--mode", "image", "--file", str(img_bad), "--registry", str(reg), "--ep-id", "40", "--no-cross-check"])
    assert res_bad.returncode == 1
    assert "FLOW CHILD FILTER" in res_bad.stdout

    img_good = tmp_path / "image_40_ok.md"
    img_good.write_text(
        "001 |\n"
        "(KB re-read: kb_40.md lines 0001–0010 | kb location: env_01_family_kitchen cell 1) "
        "**Identity Anchor:** @char_fin. **Subject:** [REAL] Young curly blonde toddler boy Fin wearing a strap-shoulder green frog romper indoors. "
        "**Environment:** @env_01_family_kitchen cell 1. Single full frame from this cell, no 3x3 grid. "
        "**Props:** @props_ep40_grid prop #1. **Lighting:** ~5500K. **Camera:** Wide shot. "
        "**Negative Prompt:** panel borders, watermark.\n",
        encoding="utf-8",
    )
    res_good = _run([str(AUDIT_GATE), "--mode", "image", "--file", str(img_good), "--registry", str(reg), "--ep-id", "40", "--no-cross-check"])
    assert res_good.returncode == 0, res_good.stdout


# ---------------------------------------------------------------------------
# 5. Cross-check video_XX / seedance <-> edit_plan.json & thoai_XX.md + JSON out
# ---------------------------------------------------------------------------
def test_video_cross_check_edit_plan_thoai_and_json_report(tmp_path: Path):
    reg = _write_minimal_registry(tmp_path / "tag_registry_40.md")
    (tmp_path / "edit_plan.json").write_text(
        json.dumps({
            "episode": "EP_40",
            "clips": [
                {"clip_id": "001-002", "source_scenes": ["001", "002"], "act": "I", "duration_seconds": 10, "source_duration_seconds": 12, "delta_seconds": -2},
            ],
        }),
        encoding="utf-8",
    )
    (tmp_path / "thoai_40.md").write_text(
        "# EP_40\n\n001 | Ruby: Look, Fin! Keep it neat!\n\n002 | Fin: None (silent)\n",
        encoding="utf-8",
    )
    # Negative: wrong duration (8s vs 10s) and wrong thoai
    v_bad = tmp_path / "video_40.md"
    v_bad.write_text(
        "001-002 |\n" + json.dumps(_video_json_obj("001-002", "8 seconds", speech='Ruby (0.5s–3.5s): "Wrong line completely!"'), indent=2),
        encoding="utf-8",
    )
    report_p = tmp_path / "gate_report.json"
    res_bad = _run([str(AUDIT_GATE), "--mode", "direct_video", "--file", str(v_bad), "--registry", str(reg), "--ep-id", "40", "--json-out", str(report_p)])
    assert res_bad.returncode == 1
    assert "EDIT PLAN SYNC" in res_bad.stdout
    assert "THOAI SYNC" in res_bad.stdout
    rep = json.loads(report_p.read_text(encoding="utf-8"))
    assert rep["passed"] is False and rep["error_count"] >= 2

    # Positive: matches edit_plan & thoai
    v_good = tmp_path / "video_40.md"
    v_good.write_text("001-002 |\n" + json.dumps(_video_json_obj("001-002", "10 seconds"), indent=2), encoding="utf-8")
    res_good = _run([str(AUDIT_GATE), "--mode", "direct_video", "--file", str(v_good), "--registry", str(reg), "--ep-id", "40", "--json-out", str(report_p)])
    assert res_good.returncode == 0, res_good.stdout
    assert json.loads(report_p.read_text(encoding="utf-8"))["passed"] is True


# ---------------------------------------------------------------------------
# 6. Regression for undefined `blk` in check_sheet_units + >2 readable warning
# ---------------------------------------------------------------------------
def test_sheet_units_no_nameerror_and_readable_clone_warning(tmp_path: Path):
    reg = _write_minimal_registry(tmp_path / "tag_registry_40.md")
    sheet = tmp_path / "storyboard_sheet_40.md"
    sheet.write_text(
        "001sb |\n"
        "(KB re-read: kb_40.md lines 0001–0005 | kb location: env_01_family_kitchen cell 1) "
        "ONE brand-new storyboard sheet with EXACTLY 3 panels showing 3 key moments within 1 shot "
        "(image1 = @char_fin, image2 = @env_01_family_kitchen, @props_ep40_grid). "
        "01 · 0–3s Fin arrives; 02 · 3–6s Fin points; 03 · 6–10s Fin claps. "
        "No text inside panels. Negative Prompt: panel borders, watermark.\n",
        encoding="utf-8",
    )
    res_s = _run([str(AUDIT_GATE), "--mode", "image", "--file", str(sheet), "--registry", str(reg), "--ep-id", "40", "--no-cross-check"])
    assert "NameError" not in res_s.stderr
    assert res_s.returncode == 0, res_s.stdout + res_s.stderr

    # >2 readable characters triggers CLONE RISK warning
    v_clone = tmp_path / "video_40.md"
    v_clone.write_text(
        "001-002 |\n" + json.dumps(_video_json_obj("001-002", "10 seconds", refs=" @001 @002 @char_fin @char_ruby @char_alex @env_01_family_kitchen @props_ep40_grid", readable=["Fin", "Ruby", "Alex"]), indent=2),
        encoding="utf-8",
    )
    res_c = _run([str(AUDIT_GATE), "--mode", "direct_video", "--file", str(v_clone), "--registry", str(reg), "--ep-id", "40", "--no-cross-check"])
    assert res_c.returncode == 0
    assert "CLONE RISK" in res_c.stdout


# ---------------------------------------------------------------------------
# 7. export-flow ref overflow fails cleanly + render_manifest + verify/ingest
# ---------------------------------------------------------------------------
def test_export_flow_overflow_fails_and_verify_ingest_render(tmp_path: Path):
    ep_dir = tmp_path / "EP_40"
    ep_dir.mkdir()
    _write_minimal_registry(ep_dir / "tag_registry_40.md")
    (ep_dir / "pipeline_state.json").write_text(
        json.dumps({
            "episode_id": "EP_40",
            "scene_count": 2,
            "cast_mode": "FIN_RUBY",
            "files": {
                "tag_registry": "tag_registry_40.md",
                "image": "image_40.md",
                "video": "video_40.md",
                "edit_plan": "edit_plan.json",
                "qc_notes": "qc_notes_40.md",
            },
            "render_review": {"status": "approved", "reviewed_ids": []},
        }),
        encoding="utf-8",
    )
    (ep_dir / "edit_plan.json").write_text(
        json.dumps({"episode": "EP_40", "clips": [{"clip_id": "001-002", "source_scenes": ["001", "002"], "act": "I", "duration_seconds": 10, "source_duration_seconds": 10, "delta_seconds": 0}]}),
        encoding="utf-8",
    )
    (ep_dir / "image_40.md").write_text(
        "001 |\n@char_fin @env_01_family_kitchen @props_ep40_grid scene 1.\n\n"
        "002 |\n@char_ruby @env_01_family_kitchen @props_ep40_grid scene 2.\n",
        encoding="utf-8",
    )
    # 2 implied scene anchors (001, 002) + 6 root tags = 8 > 7 -> MUST FAIL export-flow!
    v_over = ep_dir / "video_40.md"
    v_over.write_text(
        "001-002 |\n" + json.dumps(_video_json_obj("001-002", "10 seconds", refs=" @char_fin @char_ruby @char_alex @char_emma @char_ben @env_01_family_kitchen"), indent=2),
        encoding="utf-8",
    )
    res_over = _run([str(AUTOPILOT), "export-flow", "--ep-dir", str(ep_dir)])
    assert res_over.returncode == 1
    assert "EXPORT REF OVERFLOW" in res_over.stderr

    # Fix to <=7 total refs -> export-flow succeeds and writes deterministic manifest
    v_over.write_text("001-002 |\n" + json.dumps(_video_json_obj("001-002", "10 seconds"), indent=2), encoding="utf-8")
    res_ok = _run([str(AUTOPILOT), "export-flow", "--ep-dir", str(ep_dir)])
    assert res_ok.returncode == 0, res_ok.stderr
    manifest = json.loads((ep_dir / "batches" / "render_manifest_40.json").read_text(encoding="utf-8"))
    assert manifest["images"]["001"]["job_name"] == "ep40_img_001"
    assert manifest["videos"]["001-002"]["job_name"] == "ep40_vid_001-002"

    # verify-render catches approved state with 0 images on disk (EP_36 bug) + non-ASCII path
    (ep_dir / "Tháng 12 15 - 11 53").mkdir()
    res_ver_bad = _run([str(AUTOPILOT), "verify-render", "--ep-dir", str(ep_dir)])
    assert res_ver_bad.returncode == 1
    assert "STATE INTEGRITY" in res_ver_bad.stdout
    assert "PATH HYGIENE" in res_ver_bad.stdout

    # Create real 16:9 image & video fixtures via Pillow + ffmpeg and test dHash ingest-render
    src_dl = tmp_path / "downloads"
    src_dl.mkdir()
    im1 = Image.new("RGB", (640, 360), (240, 200, 120))
    draw1 = ImageDraw.Draw(im1)
    draw1.rectangle([40, 40, 260, 300], fill=(30, 140, 60))
    im1_p = src_dl / "ep40_img_001_download.jpg"
    im1.save(im1_p)

    im2 = Image.new("RGB", (640, 360), (90, 120, 220))
    draw2 = ImageDraw.Draw(im2)
    draw2.ellipse([360, 50, 590, 290], fill=(240, 80, 140))
    im2_p = src_dl / "002_flow.jpg"
    im2.save(im2_p)

    # First ingest images into EP_40/image/
    res_ing_img = _run([str(AUTOPILOT), "ingest-render", "--ep-dir", str(ep_dir), "--src-dir", str(src_dl), "--kind", "image", "--apply"])
    assert res_ing_img.returncode == 0, res_ing_img.stderr
    assert (ep_dir / "image" / "001.jpg").exists()
    assert (ep_dir / "image" / "002.jpg").exists()

    # Create an unnamed Flow video starting with frame 001 (8.04s, silent) -> test dHash match + ffprobe drift/silent flags
    vid_src = tmp_path / "vid_downloads"
    vid_src.mkdir()
    unnamed_mp4 = vid_src / "random_flow_clip.mp4"
    subprocess.run(
        [_ffmpeg_exe(), "-hide_banner", "-loglevel", "error", "-y", "-loop", "1", "-i", str(ep_dir / "image" / "001.jpg"),
         "-t", "8.04", "-vf", "scale=1280:720", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(unnamed_mp4)],
        check=True,
    )
    res_ing_vid = _run([str(AUTOPILOT), "ingest-render", "--ep-dir", str(ep_dir), "--src-dir", str(vid_src), "--kind", "video", "--apply"])
    assert res_ing_vid.returncode == 0, res_ing_vid.stderr
    assert (ep_dir / "video" / "001-002.mp4").exists()

    # Now verify-render runs ffprobe and flags 720p spec drift, 8.04s vs 10s duration drift, and missing audio!
    rep_v = tmp_path / "verify_rep.json"
    res_ver_v = _run([str(AUTOPILOT), "verify-render", "--ep-dir", str(ep_dir), "--json-out", str(rep_v)])
    assert res_ver_v.returncode == 0, res_ver_v.stdout
    assert "VIDEO DURATION DRIFT" in res_ver_v.stdout
    assert "VIDEO NO AUDIO STREAM" in res_ver_v.stdout
    assert "VIDEO SPEC DRIFT" in res_ver_v.stdout
    assert fww_common.sanitize_ascii_name("Tháng 12 15 - 11 53") == "Thang_12_15_11_53"


# ---------------------------------------------------------------------------
# 8. Q70 & Q71: 'cranes his neck' verb not flagged; 'silently' lip-sync accepted; camera crane caught
# ---------------------------------------------------------------------------
def test_cranes_verb_and_silently_lipsync_semantics(tmp_path: Path):
    reg = _write_minimal_registry(tmp_path / "tag_registry_40.md")
    # Positive: 'cranes his neck' + 'silently' in lip_sync
    v_ok = tmp_path / "video_40.md"
    obj_ok = _video_json_obj(
        "001-002",
        "10 seconds",
        lip_sync="Ruby speaks from t=0.5s to t=3.5s while Fin watches silently until t=10.0s.",
    )
    obj_ok["shots"][0]["action"] = "Ruby sets prop #1 down while Fin cranes his neck over the counter."
    v_ok.write_text("001-002 |\n" + json.dumps(obj_ok, indent=2), encoding="utf-8")
    res_ok = _run([str(AUDIT_GATE), "--mode", "direct_video", "--file", str(v_ok), "--registry", str(reg), "--ep-id", "40", "--no-cross-check"])
    assert res_ok.returncode == 0, res_ok.stdout

    # Negative: actual 'camera crane' gear in visible field MUST still fail CAMERA GEAR
    v_gear = tmp_path / "video_40.md"
    obj_gear = _video_json_obj("001-002", "10 seconds")
    obj_gear["shots"][0]["camera"] = "Sweeping crane shot high above the kitchen table."
    v_gear.write_text("001-002 |\n" + json.dumps(obj_gear, indent=2), encoding="utf-8")
    res_gear = _run([str(AUDIT_GATE), "--mode", "direct_video", "--file", str(v_gear), "--registry", str(reg), "--ep-id", "40", "--no-cross-check"])
    assert res_gear.returncode == 1
    assert "CAMERA GEAR" in res_gear.stdout
