import json, re, shutil, subprocess
from pathlib import Path

FF = shutil.which("ffmpeg")
EP_DIR = Path("E:/Finn/EP_27")
VID_DIR = EP_DIR / "video"
POST_DIR = EP_DIR / "post"
CLIPS_DIR = POST_DIR / "clips_ready"
CLIPS_DIR.mkdir(parents=True, exist_ok=True)

edit_plan = json.loads((EP_DIR / "edit_plan.json").read_text(encoding="utf-8"))
clip_ids = [c["clip_id"] for c in edit_plan["clips"]]
SKIP = {"017-018"}  # Pending user re-render

def probe_dur(p: Path) -> float:
    r = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    m = re.search(r"Duration:\s*(\d+):(\d+):(\d+\.\d+)", r.stderr)
    return int(m.group(1))*3600 + int(m.group(2))*60 + float(m.group(3)) if m else 0.0

def normalize_clip(src: Path, dst: Path):
    cmd = [
        FF, "-hide_banner", "-loglevel", "error", "-y",
        "-i", str(src),
        "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=24,format=yuv420p",
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart",
        str(dst),
    ]
    subprocess.run(cmd, check=True)

print(f"Normalizing {len(clip_ids) - len(SKIP)} ready clips to -16 LUFS / 1920x1080 / 24fps...")
durations = {}
for cid in clip_ids:
    src = VID_DIR / f"{cid}.mp4"
    if cid in SKIP:
        durations[cid] = 10.0  # Placeholder for SRT offset until re-rendered
        continue
    dst = CLIPS_DIR / f"{cid}.mp4"
    normalize_clip(src, dst)
    durations[cid] = round(probe_dur(dst), 3)

# Stitch Part 1 (001 .. 015-016) and Part 2 (019-020 .. 054)
part1_ids = [c for c in clip_ids[:clip_ids.index("017-018")]]
part2_ids = [c for c in clip_ids[clip_ids.index("017-018") + 1:]]

def concat_clips(ids, out_mp4: Path):
    lst = POST_DIR / f"{out_mp4.stem}_list.txt"
    lst.write_text("\n".join(f"file '{(CLIPS_DIR / (cid + '.mp4')).as_posix()}'" for cid in ids) + "\n", encoding="utf-8")
    cmd = [FF, "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-movflags", "+faststart", str(out_mp4)]
    subprocess.run(cmd, check=True)
    print(f"Built {out_mp4.name} ({len(ids)} clips, {probe_dur(out_mp4):.2f}s)")

concat_clips(part1_ids, POST_DIR / "EP_27_Part1_001_to_016.mp4")
concat_clips(part2_ids, POST_DIR / "EP_27_Part2_019_to_054.mp4")

# Generate accurate English SRT subtitle file from thoai_27.md + real clip offsets
thoai_text = (EP_DIR / "thoai_27.md").read_text(encoding="utf-8")
by_clip = {}
for line in thoai_text.splitlines():
    m = re.match(r"^\|\s*`(\d{3})`\s*\|\s*`([^`]+)`\s*\|\s*`\[([^\]]+)\]`\s*\|\s*([^|]+?)\s*\|\s*`([^`]+)`\s*\|\s*(\d+)\s*\|\s*`([^`]+)`", line)
    if m:
        cid = m.group(2)
        spk = m.group(4).strip()
        txt = m.group(5).strip().strip('"')
        wm = re.search(r"(\d+\.\d+)s[–-](\d+\.\d+)s", m.group(7))
        ts, te = (float(wm.group(1)), float(wm.group(2))) if wm else (0.5, 4.0)
        by_clip.setdefault(cid, []).append((spk, txt, ts, te))

def fmt_srt(sec: float) -> str:
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

srt_lines = []
idx = 1
offset = 0.0
for cid in clip_ids:
    cdur = durations[cid]
    for spk, txt, ts, te in by_clip.get(cid, []):
        s0 = offset + min(ts, max(0.0, cdur - 0.5))
        s1 = offset + min(te, max(0.2, cdur - 0.1))
        if s1 <= s0:
            s1 = min(offset + cdur, s0 + 1.5)
        srt_lines.append(f"{idx}\n{fmt_srt(s0)} --> {fmt_srt(s1)}\n{txt}\n")
        idx += 1
    offset += cdur

(POST_DIR / "EP_27_en_subtitles.srt").write_text("\n".join(srt_lines), encoding="utf-8")
print(f"Generated EP_27_en_subtitles.srt ({idx-1} captions, total timeline {offset:.2f}s)")
