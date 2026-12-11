"""Prepend a silent 2 s cold open (still photo with slow push-in, or video clip) to work/talk.mp4
and shift work/words.json. Keeps talk_noco.mp4 / words_noco.json so it can be re-run.
usage: cold_open.py <proj> <src> [crop_filter] [seconds] [start]"""
import json, subprocess, sys, shutil
from pathlib import Path
proj, src = Path(sys.argv[1]), sys.argv[2]
crop = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] else "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
dur = float(sys.argv[4]) if len(sys.argv) > 4 else 2.0
ss = sys.argv[5] if len(sys.argv) > 5 else "0"
w = proj / "work"
if not (w / "talk_noco.mp4").exists():
    shutil.copy(w / "talk.mp4", w / "talk_noco.mp4"); shutil.copy(w / "words.json", w / "words_noco.json")
still = src.lower().endswith((".jpg", ".jpeg", ".png"))
n = int(dur * 30)
if still:
    vin = ["-loop", "1", "-t", str(dur), "-i", src]
    vf = f"{crop},scale=2160:3840,zoompan=z='1+0.08*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,setsar=1,format=yuv420p"
else:
    vin = ["-ss", ss, "-t", str(dur), "-i", src]
    vf = f"{crop},fps=30,setsar=1,format=yuv420p"
run = lambda a: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y"] + a, check=True)
run(vin + ["-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex", f"[0:v]{vf}[v]",
           "-map", "[v]", "-map", "1:a", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-ar", "48000", "-t", str(dur), str(w / "co.mp4")])
run(["-i", str(w / "co.mp4"), "-i", str(w / "talk_noco.mp4"), "-filter_complex",
     "[1:v]fps=30,setsar=1,format=yuv420p[t];[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];"
     "[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];[0:v][a0][t][a1]concat=n=2:v=1:a=1[v][a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-c:a", "aac", "-b:a", "192k", str(w / "talk.mp4")])
words = json.loads((w / "words_noco.json").read_text())
for x in words:
    x[0] += dur; x[1] += dur
(w / "words.json").write_text(json.dumps(words, ensure_ascii=False))
out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(w / "talk.mp4")], capture_output=True, text=True).stdout.strip()
print(f"cold open {dur}s added; talk.mp4 {out}s")
