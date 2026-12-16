#!/usr/bin/env python3
"""
FWW v7.8 — Render review contact sheets, true last frame & mid-clip rescue frame (make_review_sheet.py)

Lesson from EP_05 (2026-11-16): reviewing a rendered clip as a grid of frames sampled every 0.5 s exposed
scale drift (Goz 84 cm -> 20 cm) that was easy to miss while watching. Every clip gets a review sheet before
the user marks it approved (`pipeline_state.json -> render_review`).

Also extracts:
- the TRUE last frame of a clip (`--last-frame`) for the next clip's panel 01 continuity (`NNNend.png`) —
  never a timestamp estimate such as "14 s";
- a clean MID-CLIP RESCUE frame (`--rescue-at <seconds>`, v7.5) right before mid-clip drift (`NNNr_t045.png`)
  for the 3rd rescue path: Capture -> Still-Image Enhance -> Continue remaining seconds.

Requirements: ffmpeg (on PATH, or `pip install imageio-ffmpeg`) and Pillow (`pip install pillow`).

Usage:
  python scripts/make_review_sheet.py <clip.mp4> [--every 0.5] [--cols 3] [--rows 5] [--width 480] [--out DIR]
  python scripts/make_review_sheet.py <clip.mp4> --last-frame --out EP_XX/refs_continuity [--id 012]
  python scripts/make_review_sheet.py <clip.mp4> --rescue-at 4.5 --no-sheet --out EP_XX/refs_rescue [--id 012]
Outputs: <stem>_review_1.jpg, <stem>_review_2.jpg ..., <ID>end.png, and/or <ID>r_t045.png
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def ffmpeg_exe() -> str:
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    for parent in Path(__file__).resolve().parents:
        tools_dir = parent / ".tools" / "video_review"
        if tools_dir.is_dir() and str(tools_dir) not in sys.path:
            sys.path.insert(0, str(tools_dir))
            break
    try:
        import imageio_ffmpeg  # type: ignore
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        sys.exit("ffmpeg not found: install ffmpeg or `pip install imageio-ffmpeg`.")


def run(cmd: list[str]) -> None:
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        sys.exit(f"ffmpeg failed:\n{r.stderr[-1500:]}")


def extract_frames(video: Path, every: float, width: int, tmp: Path) -> list[Path]:
    run([ffmpeg_exe(), "-hide_banner", "-loglevel", "error", "-i", str(video),
         "-vf", f"fps=1/{every},scale={width}:-2", "-q:v", "3", str(tmp / "f_%04d.jpg")])
    return sorted(tmp.glob("f_*.jpg"))


def last_frame(video: Path, out_png: Path) -> None:
    """Decode the real final frame: seek near the end, keep overwriting one output file -> last decoded frame."""
    out_png.parent.mkdir(parents=True, exist_ok=True)
    run([ffmpeg_exe(), "-hide_banner", "-loglevel", "error", "-sseof", "-1.5", "-i", str(video),
         "-update", "1", "-q:v", "1", "-y", str(out_png)])


def rescue_frame(video: Path, sec: float, out_png: Path) -> None:
    """v7.5 Mid-Clip Frame Rescue: extract one exact full-resolution clean frame at `sec` before drift."""
    if sec < 0:
        sys.exit(f"--rescue-at must be >= 0 (got {sec}).")
    out_png.parent.mkdir(parents=True, exist_ok=True)
    run([ffmpeg_exe(), "-hide_banner", "-loglevel", "error", "-ss", f"{sec:.3f}", "-i", str(video),
         "-frames:v", "1", "-q:v", "1", "-y", str(out_png)])
    if not out_png.exists() or out_png.stat().st_size == 0:
        sys.exit(f"Failed to extract rescue frame at t={sec}s (timestamp may exceed clip duration).")


def build_sheets(frames: list[Path], every: float, cols: int, rows: int, out_dir: Path, stem: str) -> list[Path]:
    try:
        from PIL import Image, ImageDraw  # type: ignore
    except ImportError:
        sys.exit("Pillow not found: `pip install pillow`.")
    if not frames:
        sys.exit("No frames extracted.")
    w, h = Image.open(frames[0]).size
    label_h = 24
    per = cols * rows
    outs = []
    for start in range(0, len(frames), per):
        chunk = frames[start:start + per]
        n_rows = (len(chunk) + cols - 1) // cols
        canvas = Image.new("RGB", (cols * w, n_rows * (h + label_h)), (240, 240, 240))
        draw = ImageDraw.Draw(canvas)
        for j, f in enumerate(chunk):
            x, y = (j % cols) * w, (j // cols) * (h + label_h)
            canvas.paste(Image.open(f).convert("RGB"), (x, y + label_h))
            draw.text((x + 8, y + 5), f"t={(start + j) * every:.1f}s", fill=(0, 0, 0))
        out = out_dir / f"{stem}_review_{start // per + 1}.jpg"
        canvas.save(out, quality=88)
        outs.append(out)
    return outs


def main() -> int:
    ap = argparse.ArgumentParser(description="FWW v7.8 render review contact sheets / true last frame / mid-clip rescue frame")
    ap.add_argument("video")
    ap.add_argument("--every", type=float, default=0.5, help="sampling interval in seconds (default 0.5)")
    ap.add_argument("--cols", type=int, default=3)
    ap.add_argument("--rows", type=int, default=5)
    ap.add_argument("--width", type=int, default=480)
    ap.add_argument("--out", help="output directory (default: next to the video)")
    ap.add_argument("--last-frame", action="store_true", help="also/only write the true last frame as <ID>end.png")
    ap.add_argument("--rescue-at", type=float, default=None,
                    help="v7.5 Mid-Clip Frame Rescue: extract exact clean PNG at timestamp in seconds as <ID>r_tXXX.png")
    ap.add_argument("--id", help="clip ID for the last-frame / rescue-frame file name (default: first 3 digits of file name)")
    ap.add_argument("--no-sheet", action="store_true", help="skip contact sheets (only extract last/rescue frame)")
    a = ap.parse_args()
    video = Path(a.video)
    if not video.exists():
        sys.exit(f"File not found: {video}")
    out_dir = Path(a.out) if a.out else video.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    import re
    cid = a.id or (re.search(r"\d{3}[A-Z]?", video.stem) or [video.stem])[0]
    if a.last_frame:
        target = out_dir / f"{cid}end.png"
        last_frame(video, target)
        print(f"True last frame -> {target}")
    if a.rescue_at is not None:
        tenths = int(round(a.rescue_at * 10))
        target = out_dir / f"{cid}r_t{tenths:03d}.png"
        rescue_frame(video, a.rescue_at, target)
        print(f"Mid-Clip Rescue frame (t={a.rescue_at:.1f}s) -> {target}")
        print("Next (v7.5 Mid-Clip Rescue): still-image enhance this clean frame, then generate the remaining seconds from it.")
    if not a.no_sheet:
        with tempfile.TemporaryDirectory() as td:
            frames = extract_frames(video, a.every, a.width, Path(td))
            outs = build_sheets(frames, a.every, a.cols, a.rows, out_dir, video.stem)
        print(f"{len(frames)} frames every {a.every}s -> " + ", ".join(str(o) for o in outs))
        print("Review status stays 'render review pending' until the user approves the clip.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
