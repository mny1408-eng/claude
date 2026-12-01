#!/usr/bin/env python3
"""Draw the TikTok/IG Reels safe zone over a frame (WORKFLOW rule 10).
usage: safezone.py frame.jpg|video.mp4 [out.jpg] [--at SECONDS]"""
import subprocess, sys

args = [a for a in sys.argv[1:]]
at = None
if "--at" in args:
    i = args.index("--at"); at = args[i + 1]; del args[i:i + 2]
src = args[0]
out = args[1] if len(args) > 1 else src.rsplit(".", 1)[0] + "-safe.jpg"
boxes = [
    "drawbox=x=0:y=0:w=1080:h=250:color=red@0.28:t=fill",        # top UI
    "drawbox=x=930:y=250:w=150:h=1190:color=red@0.28:t=fill",    # right icons
    "drawbox=x=0:y=1440:w=1080:h=480:color=red@0.28:t=fill",     # bottom caption + nav
    "drawbox=x=0:y=1440:w=930:h=80:color=orange@0.45:t=fill",    # long caption / IG warning band
    "drawbox=x=60:y=250:w=870:h=1190:color=lime@1:t=6",          # safe box
    "drawbox=x=60:y=1150:w=870:h=150:color=white@0.8:t=3",       # subtitle band
]
vf = "scale=1080:1920," + ",".join(boxes)
cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y"] + (["-ss", at] if at else []) + ["-i", src, "-frames:v", "1", "-vf", vf, "-q:v", "3", out]
subprocess.run(cmd, check=True)
print(out)
