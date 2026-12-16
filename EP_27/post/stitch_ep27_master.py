import json, shutil, subprocess
from pathlib import Path

FF = shutil.which("ffmpeg")
EP_DIR = Path("E:/Finn/EP_27")
VID_DIR = EP_DIR / "video"
POST_DIR = EP_DIR / "post"
CLIPS_DIR = POST_DIR / "clips_ready"
CLIPS_DIR.mkdir(parents=True, exist_ok=True)

edit_plan = json.loads((EP_DIR / "edit_plan.json").read_text(encoding="utf-8"))
clip_ids = [c["clip_id"] for c in edit_plan["clips"]]

# Normalize newly re-rendered 017-018.mp4 (and any missing clip in clips_ready)
for cid in clip_ids:
    dst = CLIPS_DIR / f"{cid}.mp4"
    src = VID_DIR / f"{cid}.mp4"
    if cid == "017-018" or not dst.exists():
        print(f"Normalizing {cid}.mp4 to -16 LUFS / 1920x1080 / 24fps...")
        subprocess.run([
            FF, "-hide_banner", "-loglevel", "error", "-y",
            "-i", str(src),
            "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=24,format=yuv420p",
            "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000",
            "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            "-movflags", "+faststart",
            str(dst),
        ], check=True)

lst = POST_DIR / "EP_27_full_master_list.txt"
lst.write_text("\n".join(f"file '{(CLIPS_DIR / (cid + '.mp4')).as_posix()}'" for cid in clip_ids) + "\n", encoding="utf-8")
out_mp4 = POST_DIR / "EP_27_STORY_MASTER_1080p.mp4"
subprocess.run([
    FF, "-hide_banner", "-loglevel", "error", "-y",
    "-f", "concat", "-safe", "0", "-i", str(lst),
    "-c", "copy", "-movflags", "+faststart",
    str(out_mp4),
], check=True)
print(f"SUCCESS! Built full 36-clip master: {out_mp4}")
