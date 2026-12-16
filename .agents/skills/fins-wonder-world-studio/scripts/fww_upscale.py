#!/usr/bin/env python3
"""
FWW Local 4K Upscale Pipeline (v1.0 — RTX 5060 Real-ESRGAN + FFmpeg QC Gate)
Combines Real-ESRGAN Vulkan GPU super-resolution with FFmpeg normalization,
atomic temp-file writes, ffprobe verification, and CSV manifest logging.

Presets:
  - 3D_KEYFRAME_ESRGAN (default): Real-ESRGAN x4plus (4x GPU) -> FFmpeg area 3840x2160
  - 3D_KEYFRAME_FFMPEG:           FFmpeg Lanczos + unsharp=5:5:0.3:5:5:0 (CPU fast fallback)
  - REFERENCE_SAFE:               FFmpeg pure Lanczos 2x PNG rgb24 (no AI, no unsharp)
  - QC_WHITE:                     FFmpeg Lanczos fit + white pad to 3840x2160
  - ALPHA_MASTER:                 FFmpeg Lanczos 2x preserving RGBA transparency
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

DEFAULT_ESRGAN_EXE = r"E:\Tools\realesrgan-ncnn-vulkan\realesrgan-ncnn-vulkan.exe"
VALID_EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def ffprobe_stream(path: str) -> dict:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-select_streams", "v:0",
            "-show_entries", "stream=codec_name,width,height,pix_fmt,sample_aspect_ratio",
            "-of", "json", path,
        ],
        text=True,
    )
    return json.loads(out)["streams"][0]


def process_image(
    src_path: str,
    dst_dir: str,
    preset: str,
    target_w: int,
    target_h: int,
    out_fmt: str,
    esrgan_exe: str,
    esrgan_model: str,
    overwrite: bool,
) -> dict:
    t0 = time.perf_counter()
    stem = Path(src_path).stem
    ext = ".png" if out_fmt == "png" else ".jpg"
    out_path = os.path.join(dst_dir, f"{stem}{ext}")
    tmp_path = os.path.join(dst_dir, f"{stem}.partial{ext}")

    row = {
        "input": src_path,
        "output": out_path,
        "preset": preset,
        "src_size": "",
        "dst_size": "",
        "pix_fmt": "",
        "size_kb": 0,
        "seconds": 0.0,
        "status": "FAIL",
    }

    if os.path.exists(out_path) and not overwrite:
        try:
            info = ffprobe_stream(out_path)
            row["dst_size"] = f"{info['width']}x{info['height']}"
            row["pix_fmt"] = info.get("pix_fmt", "")
            row["size_kb"] = os.path.getsize(out_path) // 1024
        except Exception:
            pass
        row["status"] = "SKIP_EXISTS"
        row["seconds"] = round(time.perf_counter() - t0, 2)
        return row

    try:
        src_info = ffprobe_stream(src_path)
        sw, sh = int(src_info["width"]), int(src_info["height"])
        row["src_size"] = f"{sw}x{sh}"

        if preset in ("3D_KEYFRAME_ESRGAN", "3D_KEYFRAME_FFMPEG", "QC_WHITE"):
            if sw >= target_w and sh >= target_h:
                row["status"] = "SKIP_ALREADY_TARGET"
                row["seconds"] = round(time.perf_counter() - t0, 2)
                return row

        if os.path.exists(tmp_path):
            os.remove(tmp_path)

        expected_w, expected_h = target_w, target_h

        if preset == "3D_KEYFRAME_ESRGAN":
            if not os.path.exists(esrgan_exe):
                raise FileNotFoundError(f"Real-ESRGAN executable not found: {esrgan_exe}")
            with tempfile.TemporaryDirectory(prefix="fww_esr_") as tmp_dir:
                esr_raw = os.path.join(tmp_dir, f"{stem}_4x.png")
                r1 = subprocess.run(
                    [esrgan_exe, "-i", src_path, "-o", esr_raw, "-n", esrgan_model, "-s", "4", "-f", "png"],
                    capture_output=True, text=True,
                )
                if r1.returncode != 0 or not os.path.exists(esr_raw):
                    row["status"] = f"FAIL_ESRGAN: {(r1.stderr or r1.stdout).strip()[:140]}"
                    return row

                raw_info = ffprobe_stream(esr_raw)
                rw, rh = int(raw_info["width"]), int(raw_info["height"])
                scale_flag = "area" if rw > target_w else "lanczos"
                vf = f"scale={target_w}:{target_h}:flags={scale_flag},setsar=1"
                cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", esr_raw, "-vf", vf, "-frames:v", "1"]
                if out_fmt == "png":
                    cmd += ["-c:v", "png", "-pix_fmt", "rgb24", "-update", "1", tmp_path]
                else:
                    cmd += ["-c:v", "mjpeg", "-q:v", "2", "-pix_fmt", "yuvj420p", "-update", "1", tmp_path]
                r2 = subprocess.run(cmd, capture_output=True, text=True)
                if r2.returncode != 0:
                    row["status"] = f"FAIL_FFMPEG: {r2.stderr.strip()[:140]}"
                    return row

        elif preset == "3D_KEYFRAME_FFMPEG":
            vf = f"scale={target_w}:{target_h}:flags=lanczos,unsharp=5:5:0.3:5:5:0,setsar=1"
            cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src_path, "-vf", vf, "-frames:v", "1"]
            if out_fmt == "png":
                cmd += ["-c:v", "png", "-pix_fmt", "rgb24", "-update", "1", tmp_path]
            else:
                cmd += ["-c:v", "mjpeg", "-q:v", "2", "-pix_fmt", "yuvj420p", "-update", "1", tmp_path]
            r = subprocess.run(cmd, capture_output=True, text=True)
            if r.returncode != 0:
                row["status"] = f"FAIL_FFMPEG: {r.stderr.strip()[:140]}"
                return row

        elif preset == "REFERENCE_SAFE":
            expected_w, expected_h = sw * 2, sh * 2
            cmd = [
                "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src_path,
                "-vf", "scale=iw*2:ih*2:flags=lanczos,setsar=1",
                "-frames:v", "1", "-c:v", "png", "-pix_fmt", "rgb24", "-update", "1", tmp_path,
            ]
            r = subprocess.run(cmd, capture_output=True, text=True)
            if r.returncode != 0:
                row["status"] = f"FAIL_FFMPEG: {r.stderr.strip()[:140]}"
                return row

        elif preset == "QC_WHITE":
            vf = (
                f"scale={target_w}:{target_h}:force_original_aspect_ratio=decrease:flags=lanczos,"
                f"pad={target_w}:{target_h}:(ow-iw)/2:(oh-ih)/2:color=white,setsar=1"
            )
            cmd = [
                "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src_path,
                "-vf", vf, "-frames:v", "1", "-c:v", "png", "-pix_fmt", "rgb24", "-update", "1", tmp_path,
            ]
            r = subprocess.run(cmd, capture_output=True, text=True)
            if r.returncode != 0:
                row["status"] = f"FAIL_FFMPEG: {r.stderr.strip()[:140]}"
                return row

        elif preset == "ALPHA_MASTER":
            expected_w, expected_h = sw * 2, sh * 2
            cmd = [
                "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src_path,
                "-vf", "scale=iw*2:ih*2:flags=lanczos,setsar=1",
                "-frames:v", "1", "-c:v", "png", "-pix_fmt", "rgba", "-update", "1", tmp_path,
            ]
            r = subprocess.run(cmd, capture_output=True, text=True)
            if r.returncode != 0:
                row["status"] = f"FAIL_FFMPEG: {r.stderr.strip()[:140]}"
                return row
        else:
            raise ValueError(f"Unknown preset: {preset}")

        dst_info = ffprobe_stream(tmp_path)
        dw, dh = int(dst_info["width"]), int(dst_info["height"])
        pix = dst_info.get("pix_fmt", "")
        row["dst_size"] = f"{dw}x{dh}"
        row["pix_fmt"] = pix

        if dw == expected_w and dh == expected_h:
            os.replace(tmp_path, out_path)
            row["size_kb"] = os.path.getsize(out_path) // 1024
            row["status"] = "PASS_TECHNICAL"
        else:
            row["status"] = f"FAIL_VERIFY(got {dw}x{dh}, expected {expected_w}x{expected_h})"
    except Exception as exc:
        row["status"] = f"FAIL_EXC: {exc}"
    finally:
        row["seconds"] = round(time.perf_counter() - t0, 2)

    return row


def main() -> int:
    parser = argparse.ArgumentParser(description="FWW Local 4K Upscale Pipeline (Real-ESRGAN + FFmpeg QC)")
    parser.add_argument("--input", required=True, help="Source image directory (kept immutable)")
    parser.add_argument("--output", required=True, help="Destination directory for upscaled images")
    parser.add_argument(
        "--preset",
        default="3D_KEYFRAME_ESRGAN",
        choices=["3D_KEYFRAME_ESRGAN", "3D_KEYFRAME_FFMPEG", "REFERENCE_SAFE", "QC_WHITE", "ALPHA_MASTER"],
    )
    parser.add_argument("--width", type=int, default=3840, help="Target width (default 3840)")
    parser.add_argument("--height", type=int, default=2160, help="Target height (default 2160)")
    parser.add_argument("--format", choices=["jpg", "png"], default=None, help="Output format (default: jpg for ESRGAN, png for others)")
    parser.add_argument("--esrgan-exe", default=DEFAULT_ESRGAN_EXE, help="Path to realesrgan-ncnn-vulkan.exe")
    parser.add_argument("--esrgan-model", default="realesrgan-x4plus", help="Real-ESRGAN model name")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite existing output files")
    args = parser.parse_args()

    out_fmt = args.format
    if out_fmt is None:
        out_fmt = "jpg" if args.preset == "3D_KEYFRAME_ESRGAN" else "png"
    if args.preset in ("REFERENCE_SAFE", "QC_WHITE", "ALPHA_MASTER"):
        out_fmt = "png"

    os.makedirs(args.output, exist_ok=True)
    files = sorted(
        p for p in glob.glob(os.path.join(args.input, "*"))
        if os.path.isfile(p) and Path(p).suffix.lower() in VALID_EXTS
    )
    if not files:
        print(f"No images found in {args.input}", file=sys.stderr)
        return 1

    t_all = time.perf_counter()
    results = []
    total = len(files)
    print(f"[fww_upscale] Starting {total} images | preset={args.preset} | target={args.width}x{args.height} | fmt={out_fmt}", flush=True)

    for idx, fpath in enumerate(files, 1):
        row = process_image(
            src_path=fpath,
            dst_dir=args.output,
            preset=args.preset,
            target_w=args.width,
            target_h=args.height,
            out_fmt=out_fmt,
            esrgan_exe=args.esrgan_exe,
            esrgan_model=args.esrgan_model,
            overwrite=args.overwrite,
        )
        results.append(row)
        if idx == 1 or idx % 10 == 0 or idx == total or row["status"].startswith("FAIL"):
            print(f"  [{idx:02d}/{total:02d}] {os.path.basename(fpath)} -> {row['status']} ({row['dst_size']}, {row['size_kb']} KB, {row['seconds']}s)", flush=True)

    csv_path = os.path.join(args.output, "upscale_manifest.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["input", "output", "preset", "src_size", "dst_size", "pix_fmt", "size_kb", "seconds", "status"],
        )
        writer.writeheader()
        writer.writerows(results)

    passed = sum(1 for r in results if r["status"] == "PASS_TECHNICAL")
    skipped = sum(1 for r in results if r["status"].startswith("SKIP"))
    failed = [r for r in results if not (r["status"] == "PASS_TECHNICAL" or r["status"].startswith("SKIP"))]
    total_mb = sum(r["size_kb"] for r in results) / 1024.0
    print(
        f"[fww_upscale] DONE in {time.perf_counter() - t_all:.1f}s | PASS={passed} | SKIP={skipped} | FAIL={len(failed)} | Total={total_mb:.1f} MB",
        flush=True,
    )
    print(f"[fww_upscale] MANIFEST: {csv_path}", flush=True)
    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
