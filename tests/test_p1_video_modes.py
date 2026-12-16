r"""
P1 tests: two clearly separated video production tracks.
  - start_frame      : I2V from approved NNN.jpg + <= 6 root refs (Flow MODE: video)
  - start_end_frame  : Flow MODE: frames with START + END images, ONE continuous shot, no REF/@tags
Positive / negative cases mirror the real EP_31..34 clone-after-hard-cut incidents and the
Kid-song EP_02 frames-batch pilot (ep02_vid_001-002 / 004-005 rendered via MODE: frames).
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

from test_p0_gates_and_render import (  # type: ignore
    AUDIT_GATE,
    AUTOPILOT,
    _run,
    _video_json_obj,
    _write_minimal_registry,
)


def _frames_obj(end: str = "002.jpg", shots: int = 1) -> dict:
    obj = _video_json_obj("001-002", "8 seconds")
    obj["video_mode"] = "start_end_frame"
    obj["start_frame_image"] = "001.jpg"
    obj["end_frame_image"] = end
    obj["timed_beats"] = [
        {"start": 0.0, "end": 2.7, "action": "Ruby lowers the wooden board gently onto the center marble island."},
        {"start": 2.7, "end": 5.4, "action": "Fin claps both hands and leans excitedly toward the board."},
        {"start": 5.4, "end": 8.0, "action": "Ruby nods warmly and settles beside Fin at the island."},
    ]
    obj["dialogue"] = {"speech": 'Ruby (0.5s–3.0s): "Look, Fin! Keep it neat!"',
                       "lip_sync": "Ruby speaks from t=0.5s to t=3.0s while Fin keeps closed lips."}
    if shots == 2:
        s1 = copy.deepcopy(obj["shots"][0])
        s1["end"] = 4
        s1["transition_out"] = "Straight cut."
        s2 = copy.deepcopy(obj["shots"][0])
        s2["start"], s2["end"], s2["image_anchor"] = 4, 8, "002.jpg"
        obj["shots"] = [s1, s2]
    else:
        obj["shots"][0]["end"] = 8
    return obj


def _gate(tmp_path: Path, obj: dict, reg: Path):
    v = tmp_path / "video_40.md"
    v.write_text("001-002 |\n" + json.dumps(obj, indent=2), encoding="utf-8")
    return _run([str(AUDIT_GATE), "--mode", "direct_video", "--file", str(v), "--registry", str(reg),
                 "--ep-id", "40", "--no-cross-check"])


def test_start_end_frame_valid_and_ignores_ref_overflow(tmp_path: Path):
    reg = _write_minimal_registry(tmp_path / "tag_registry_40.md")
    obj = _frames_obj()
    # 2 scene anchors + 6 root tags would overflow in start_frame mode, but frames mode attaches no refs.
    obj["references"] = " @001 @002 @char_fin @char_ruby @char_alex @env_01_family_kitchen @props_ep40_grid"
    res = _gate(tmp_path, obj, reg)
    assert "FRAMES" not in res.stdout, res.stdout
    assert "EXPORT OVERFLOW" not in res.stdout, res.stdout
    assert "MULTI-CUT" not in res.stdout


def test_start_end_frame_negative_cases(tmp_path: Path):
    reg = _write_minimal_registry(tmp_path / "tag_registry_40.md")
    res_cut = _gate(tmp_path, _frames_obj(shots=2), reg)
    assert res_cut.returncode == 1 and "FRAMES HARD CUT" in res_cut.stdout
    res_missing = _gate(tmp_path, _frames_obj(end=""), reg)
    assert res_missing.returncode == 1 and "FRAMES END MISSING" in res_missing.stdout
    res_same = _gate(tmp_path, _frames_obj(end="001.jpg"), reg)
    assert res_same.returncode == 1 and "end frame equals start frame" in res_same.stdout
    res_badkey = _gate(tmp_path, _frames_obj(end="002e.jpg"), reg)
    assert res_badkey.returncode == 1 and "must belong to the start scene" in res_badkey.stdout
    bad_mode = _frames_obj()
    bad_mode["video_mode"] = "frames_magic"
    res_mode = _gate(tmp_path, bad_mode, reg)
    assert res_mode.returncode == 1 and "VIDEO MODE" in res_mode.stdout


def test_start_frame_two_shots_warns_multicut(tmp_path: Path):
    reg = _write_minimal_registry(tmp_path / "tag_registry_40.md")
    obj = _frames_obj(shots=2)
    obj.pop("video_mode")
    obj.pop("end_frame_image")
    res = _gate(tmp_path, obj, reg)
    assert "MULTI-CUT CLONE RISK" in res.stdout, res.stdout
    assert "FRAMES" not in res.stdout


def _make_ep(tmp_path: Path, video_objs: dict[str, dict], image_units: str) -> Path:
    ep = tmp_path / "EP_40"
    ep.mkdir()
    _write_minimal_registry(ep / "tag_registry_40.md")
    (ep / "pipeline_state.json").write_text(json.dumps({
        "episode_id": "EP_40", "scene_count": 3, "cast_mode": "FIN_RUBY",
        "files": {"tag_registry": "tag_registry_40.md", "image": "image_40.md", "video": "video_40.md",
                  "edit_plan": "edit_plan.json", "qc_notes": "qc_notes_40.md"},
    }), encoding="utf-8")
    (ep / "image_40.md").write_text(image_units, encoding="utf-8")
    body = "\n\n".join(f"{cid} |\n{json.dumps(o, indent=2)}" for cid, o in video_objs.items())
    (ep / "video_40.md").write_text(body, encoding="utf-8")
    return ep


def test_export_flow_splits_tracks_and_end_keyframe_edit(tmp_path: Path):
    frames = _frames_obj()
    single = _video_json_obj("003", "8 seconds", refs=" @003 @char_fin @env_01_family_kitchen")
    single["shots"][0]["end"] = 8
    single["shots"][0]["image_anchor"] = "003.jpg"
    key_end = _frames_obj(end="003e.jpg")
    key_end["start_frame_image"] = "003.jpg"
    key_end["shots"][0]["image_anchor"] = "003.jpg"
    imgs = ("001 |\n@char_fin @env_01_family_kitchen Fin at the island.\n\n"
            "002 |\n@char_ruby @env_01_family_kitchen Ruby at the island.\n\n"
            "003 |\n@char_fin @env_01_family_kitchen Fin reaches for the board.\n\n"
            "003e |\nSame camera, framing and light as 003; Fin now holds the board up proudly.\n")
    ep = _make_ep(tmp_path, {"001-002": frames, "003": single, "003-004": key_end}, imgs)
    out = tmp_path / "out"
    res = _run([str(AUTOPILOT), "export-flow", "--ep-dir", str(ep), "--out-dir", str(out)])
    assert res.returncode == 0, res.stdout + res.stderr
    se = (out / "dt_flow_auto_videos_start_end_40.txt").read_text(encoding="utf-8")
    sf = (out / "dt_flow_auto_videos_start_frame_40.txt").read_text(encoding="utf-8")
    assert "ep40_vid_001-002 |\nMODE: frames\nSTART: ep40_img_001\nEND: ep40_img_002" in se
    assert "END: ep40_img_003e" in se
    assert "REF:" not in se and "@" not in se
    assert "ep40_vid_003 |\nMODE: video\nREF: ep40_img_003, char_fin, env_01_family_kitchen" in sf
    assert "ep40_vid_001-002" not in sf
    dt_img = (out / "dt_flow_auto_images_40.txt").read_text(encoding="utf-8")
    assert "ep40_img_003e |\nREF: ep40_img_003\n" in dt_img
    man = json.loads((out / "render_manifest_40.json").read_text(encoding="utf-8"))
    assert man["videos"]["001-002"]["video_mode"] == "start_end_frame"
    assert man["videos"]["001-002"]["flow_mode"] == "frames"
    assert man["videos"]["003"]["video_mode"] == "start_frame"
    assert man["video_mode_summary"] == {"start_frame": 1, "start_end_frame": 2,
                                         "render_order": man["video_mode_summary"]["render_order"]}
    assert "003e" in man["images"]


def test_gate_cross_check_missing_end_keyframe_image(tmp_path: Path):
    key_end = _frames_obj(end="001e.jpg")
    ep = _make_ep(tmp_path, {"001-002": key_end}, "001 |\n@char_fin Fin.\n\n002 |\n@char_ruby Ruby.\n")
    res = _run([str(AUDIT_GATE), "--mode", "direct_video", "--file", str(ep / "video_40.md"),
                "--registry", str(ep / "tag_registry_40.md"), "--ep-id", "40"])
    assert res.returncode == 1
    assert "FRAMES IMAGE MISSING: 001e.jpg" in res.stdout, res.stdout


def test_lipsync_windows_vs_speech_lines(tmp_path: Path):
    """EP_33 015-016: lip_sync promised a 2nd speaking window but speech had 1 line -> Omni invented a line."""
    reg = _write_minimal_registry(tmp_path / "tag_registry_40.md")
    bad = _video_json_obj("001-002", "8 seconds")
    bad["shots"][0]["end"] = 8
    bad["dialogue"] = {"speech": 'Ruby (0.4s–3.0s): "Look, Fin! Keep it neat!"',
                       "lip_sync": "Ruby speaks from t=0.4s to t=3.0s then closes lips. Fin speaks from t=5.0s to t=6.5s then smiles."}
    r = _gate(tmp_path, bad, reg)
    assert r.returncode == 1 and "LIP SYNC/SPEECH MISMATCH" in r.stdout
    good = copy.deepcopy(bad)
    good["dialogue"]["speech"] = 'Ruby (0.4s–3.0s): "Look, Fin! Keep it neat!" | Fin (5.0s–6.5s): "Okay, Ruby!"'
    r2 = _gate(tmp_path, good, reg)
    assert "LIP SYNC/SPEECH MISMATCH" not in r2.stdout
