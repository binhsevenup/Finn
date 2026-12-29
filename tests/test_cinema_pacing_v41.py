#!/usr/bin/env python3
"""Regression tests for v7.9 Cinema Pacing & Room-Presence Continuity gates (EP_46+)."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
AUDIT_GATE = REPO_ROOT / ".agents" / "skills" / "fins-wonder-world-studio" / "scripts" / "audit_gate.py"


def _run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable] + cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def _write_reg(path: Path) -> Path:
    path.write_text(
        "# TAG REGISTRY\n\n"
        "| Asset Description | Code | Tool tag | Plain name | Source | Grid |\n"
        "| :--- | :--- | :--- | :--- | :--- | :--- |\n"
        "| Fin | `char_fin` | `@char_fin` | Fin | [REUSED: EP_00] | — |\n"
        "| Ruby | `char_ruby` | `@char_ruby` | Ruby | [REUSED: EP_00] | — |\n"
        "| Ben | `char_ben` | `@char_ben` | Ben | [REUSED: EP_00] | — |\n"
        "| Hall | `env_38_aquarium_starfish_hall` | `@env_38_aquarium_starfish_hall` | starfish hall | [NEW: EP_46] | 3x3 |\n"
        "| Props | `props_ep46_grid` | `@props_ep46_grid` | prop #N | [NEW: EP_46] | 5x2 |\n",
        encoding="utf-8",
    )
    return path


def _make_v7_clip(cid: str, bg: list[str], lip: str, action: str) -> dict:
    return {
        "scene_type": "REAL",
        "video_mode": "start_frame",
        "duration": "6 seconds",
        "references": " @001 @char_fin @char_ruby @env_38_aquarium_starfish_hall @props_ep46_grid",
        "offscreen_entities": ["char_ben"],
        "kb_trace": "KB re-read: kb_46.md lines 0001–0007 | kb location: env_38_aquarium_starfish_hall cell 1",
        "camera": {"framing": "Wide Shot", "movement": "Static hold", "lens": "28mm", "true_background": "Starfish hall."},
        "subjects_and_staging": {"cast_positions": "Fin Screen-Left; Ruby background right.", "opening_frame": "At 0s, matching 001.jpg."},
        "shots": [{
            "start": 0, "end": 6, "framing": "Wide Shot, 28mm",
            "action": action, "transition_out": "end of clip",
            "readable_characters": ["Fin"], "background_only": bg,
            "image_anchor": "001.jpg", "environment_reference": "env_38_aquarium_starfish_hall cell 1",
        }],
        "lighting_lock": "bright neutral ~5500K aquarium daylight",
        "dialogue": {"speech": 'Fin (0.5s–2.5s): "Oh no! Foam!"', "lip_sync": lip},
        "audio": {"on_set_sound": "splash. Fin voice: Bright high US toddler cadence with gentle breathless urgency."},
        "end_frame": "At 6s, foam continues spilling over pool edge.",
        "timed_beats": [
            {"start": 0.0, "end": 2.0, "action": "Fin tips bubble bottle straight over touch pool rim."},
            {"start": 2.0, "end": 4.0, "action": "Thick white suds cascade across the mint mat."},
            {"start": 4.0, "end": 6.0, "action": "Fin gasps staring down as foam reaches shoes."},
        ],
        "negative_prompt": "photorealistic, watermark",
    }


def test_warm_reaction_cap_kb_and_video(tmp_path: Path) -> None:
    ep = tmp_path / "EP_46"
    ep.mkdir()
    reg = _write_reg(ep / "tag_registry_46.md")

    # KB negative: 10 warm cards > 8 -> MUST FAIL
    cards_bad = []
    for i in range(1, 11):
        cards_bad.append(
            f"#### Cảnh {i:03d} — [REAL] Scene {i} — 6s\n"
            f"- **Bối cảnh & Raccord Môi trường:** @env_38_aquarium_starfish_hall (cell 1) | **State:** s{i}\n"
            f"- **Nhân vật & Tỉ lệ:** @char_fin (85 cm, foreground).\n"
            f"- **Hành động & Vật lý:** Fin beams warmly at the room.\n"
            f"- **Thoại (EN):** Fin: \"Look!\"\n"
            f"- **SFX & Góc máy:** Wide Shot.\n"
        )
    kb_bad = ep / "kb_46.md"
    kb_bad.write_text("\n".join(cards_bad), encoding="utf-8")
    r_kb_bad = _run([str(AUDIT_GATE), "--file", str(kb_bad), "--registry", str(reg), "--ep-id", "46", "--no-cross-check"])
    assert r_kb_bad.returncode == 1
    assert "WARM REACTION CAP" in r_kb_bad.stdout

    # KB positive: 6 warm cards <= 8 -> PASS
    cards_ok = []
    for i in range(1, 11):
        act = "Fin beams warmly after fixing the seam." if i <= 6 else "Fin squeezes wet suds steadily into the bucket."
        cards_ok.append(
            f"#### Cảnh {i:03d} — [REAL] Scene {i} — 6s\n"
            f"- **Bối cảnh & Raccord Môi trường:** @env_38_aquarium_starfish_hall (cell 1) | **State:** s{i}\n"
            f"- **Nhân vật & Tỉ lệ:** @char_fin (85 cm, foreground).\n"
            f"- **Hành động & Vật lý:** {act}\n"
            f"- **Thoại (EN):** Fin: \"Look!\"\n"
            f"- **SFX & Góc máy:** Wide Shot.\n"
        )
    kb_ok = ep / "kb_46.md"
    kb_ok.write_text("\n".join(cards_ok), encoding="utf-8")
    r_kb_ok = _run([str(AUDIT_GATE), "--file", str(kb_ok), "--registry", str(reg), "--ep-id", "46", "--no-cross-check"])
    assert r_kb_ok.returncode == 0, r_kb_ok.stdout

    # Video JSON negative: >8 warm clips fails
    v_bad = ep / "video_46.md"
    blocks_bad = [
        f"{i:03d} |\n" + json.dumps(_make_v7_clip(
            f"{i:03d}", ["Ruby"],
            "Fin speaks t=0.5s to t=2.5s; background character Ruby keeps lips firmly closed.",
            "Fin sets bucket down and beams warmly at the hall."
        ))
        for i in range(1, 10)
    ]
    v_bad.write_text("\n\n".join(blocks_bad), encoding="utf-8")
    r_v_bad = _run([str(AUDIT_GATE), "--mode", "direct_video", "--file", str(v_bad), "--registry", str(reg), "--ep-id", "46", "--no-cross-check"])
    assert r_v_bad.returncode == 1
    assert "WARM REACTION CAP" in r_v_bad.stdout


def test_background_lip_lock_enforced_for_ep46(tmp_path: Path) -> None:
    ep = tmp_path / "EP_46"
    ep.mkdir()
    reg = _write_reg(ep / "tag_registry_46.md")

    # Negative: Ruby in background_only during speech, but lip_sync does NOT mention background/Ruby closed lips
    v_bad = ep / "video_46.md"
    obj_bad = _make_v7_clip("001", ["Ruby"], "Fin speaks t=0.5s to t=2.5s then closes lips.", "Fin dumps bubble bottle while Ruby watches.")
    v_bad.write_text("001 |\n" + json.dumps(obj_bad, indent=2), encoding="utf-8")
    r_bad = _run([str(AUDIT_GATE), "--mode", "direct_video", "--file", str(v_bad), "--registry", str(reg), "--ep-id", "46", "--no-cross-check"])
    assert r_bad.returncode == 1
    assert "BACKGROUND LIP LOCK" in r_bad.stdout

    # Positive: explicitly locks background Ruby lips closed
    v_ok = ep / "video_46.md"
    obj_ok = _make_v7_clip("001", ["Ruby"], "Fin speaks t=0.5s to t=2.5s then stops; background character Ruby keeps lips firmly closed.", "Fin dumps bubble bottle while Ruby watches.")
    v_ok.write_text("001 |\n" + json.dumps(obj_ok, indent=2), encoding="utf-8")
    r_ok = _run([str(AUDIT_GATE), "--mode", "direct_video", "--file", str(v_ok), "--registry", str(reg), "--ep-id", "46", "--no-cross-check"])
    assert r_ok.returncode == 0, r_ok.stdout


def test_muse2_macro_gate_blocks_boilerplate_and_passes_clean(tmp_path: Path) -> None:
    ep = tmp_path / "EP_46"
    ep.mkdir()
    reg = _write_reg(ep / "tag_registry_46.md")

    m_bad = ep / "muse2_full_20_30s_46.md"
    m_bad.write_text(
        "# META MUSE VIDEO 2 (`muse-video-2.0`) — EP_46\n\n"
        "## M01 — Hook (`001-004` · `22s`)\n"
        "- `@char_fin` → `EP_46/refs/char_fin.png`\n"
        "- `@char_ruby` → `EP_46/refs/char_ruby.png`\n"
        "- `@char_ben` → `EP_46/refs/char_ben.png`\n\n"
        "```text\n"
        "Shot 1 (0-5s): Fin pours soap.\n"
        "Shot 2 (5-8s): Hard cut to crisp 50mm reaction punch-in: warm family reaction.\n"
        "```\n",
        encoding="utf-8",
    )
    r_bad = _run([str(AUDIT_GATE), "--mode", "muse2", "--file", str(m_bad), "--registry", str(reg), "--ep-id", "46", "--no-cross-check"])
    assert r_bad.returncode == 1
    assert "REPETITIVE REACTION PUNCH-IN" in r_bad.stdout
    assert "MUSE2 STOP LOCK" in r_bad.stdout
    assert "BACKGROUND LIP LOCK" in r_bad.stdout

    m_ok = ep / "muse2_full_20_30s_46.md"
    m_ok.write_text(
        "# META MUSE VIDEO 2 (`muse-video-2.0`) — EP_46\n\n"
        "## M01 — Hook (`001-004` · `22s`)\n"
        "- `@char_fin` → `EP_46/refs/char_fin.png`\n"
        "- `@char_ruby` → `EP_46/refs/char_ruby.png`\n"
        "- `@char_ben` → `EP_46/refs/char_ben.png`\n\n"
        "```text\n"
        "16:9 22s 24fps bright ~5500K. Background characters keep lips firmly closed throughout silent background reactions.\n\n"
        "Shot 1 (0.0-6.0s): [SINGLE_CONTINUOUS_TAKE] Fin pours bubble bottle into pool while Ruby freezes in background.\n\n"
        "Shot 2 (6.0-11.0s): [CONSEQUENCE_INSERT] Foam surges across mint mat while Ben rushes through archway. No dialogue. STOP.\n"
        "```\n",
        encoding="utf-8",
    )
    r_ok = _run([str(AUDIT_GATE), "--mode", "muse2", "--file", str(m_ok), "--registry", str(reg), "--ep-id", "46", "--no-cross-check"])
    assert r_ok.returncode == 0, r_ok.stdout
