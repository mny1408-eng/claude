"""Replace the old ivory header panel with a new forest-green hook panel that follows the
old panel's motion frame by frame. Writes an RGBA overlay video (qtrle .mov).
usage: panel.py src.mp4 seconds out.mov label '["L1","L2"]' gold [force_full_frames]"""
import sys, json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
src, secs, out, label, lines, gold = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4], json.loads(sys.argv[5]), sys.argv[6]
force = int(sys.argv[7]) if len(sys.argv) > 7 else 0   # first N frames: panel shown at full position
W, H, PB = 1080, 1920, 760          # panel occupies y 0..PB (old ivory 0..751 + green rule 752..760)
GREEN=(0x1C,0x4A,0x3E,255); IVORY=(0xF9,0xF6,0xF0,255); GOLD=(0xC9,0xA8,0x4C,255); MUTED=(0xF9,0xF6,0xF0,170)
F800='/tmp/claude-0/s/112624536891/scratchpad/fonts/Poppins-800.ttf'; F700='/tmp/claude-0/s/112624536891/scratchpad/fonts/Poppins-700.ttf'
# ---- panel artwork
pan = Image.new('RGBA', (W, PB), GREEN); d = ImageDraw.Draw(pan)
X0, X1, TOP = 90, 990, 330            # text inside safe zone (>=250 from top, 90 px sides)
lf = ImageFont.truetype(F700, 30)
x = X0
for ch in label:                      # letter-spaced label
    d.text((x, TOP), ch, font=lf, fill=MUTED); x += lf.getlength(ch) + 4
size = 120
while True:
    f = ImageFont.truetype(F800, size); lh = int(size * 1.12)
    if max(f.getlength(l) for l in lines) <= X1 - X0 and TOP + 60 + lh * len(lines) <= PB - 50: break
    size -= 2
y = TOP + 60
for l in lines:
    i = l.find(gold); x = X0
    for s, c in ([(l, IVORY)] if i < 0 else [(l[:i], IVORY), (gold, GOLD), (l[i+len(gold):], IVORY)]):
        d.text((x, y), s, font=f, fill=c); x += f.getlength(s)
    y += lh
print('hook font', size, file=sys.stderr)
# ---- track old panel's bottom edge per frame (green rule colour ~ (28,74,62))
raw = subprocess.run(['ffmpeg','-v','error','-t',str(secs),'-i',src,'-vf','fps=30,crop=1080:820:0:0,scale=270:820',
                      '-pix_fmt','rgb24','-f','rawvideo','-'], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, 820, 270, 3).astype(int)
ref = np.array([0x1C, 0x4A, 0x3E])
enc = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-',
                       '-c:v','qtrle','-pix_fmt','argb',out], stdin=subprocess.PIPE)
blank = np.zeros((H, W, 4), np.uint8); panarr = np.asarray(pan)
offs = []
for k, a in enumerate(fr):
    match = (np.abs(a - ref).sum(axis=2) < 60).mean(axis=1) > 0.9
    rows = np.where(match)[0]
    if k < force: bottom = PB
    elif len(rows): bottom = rows.max() + 1          # old panel's current bottom edge
    else: bottom = 0
    offs.append(int(bottom))
    img = blank.copy()
    if bottom > 0:
        sh = PB - bottom                              # panel slid up by sh px
        img[0:bottom] = panarr[sh:PB]
    enc.stdin.write(img.tobytes())
enc.stdin.close(); enc.wait()
print('bottoms', offs[:8], '...', offs[-25:], file=sys.stderr)
