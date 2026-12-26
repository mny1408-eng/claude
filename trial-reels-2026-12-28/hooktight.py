import sys, json
from PIL import Image, ImageDraw, ImageFont
out, lines, gold, top, size = sys.argv[1], json.loads(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
GREEN=(0x1C,0x4A,0x3E,255); IVORY=(0xF9,0xF6,0xF0,255); GOLD=(0xC9,0xA8,0x4C,255)
f=ImageFont.truetype('/tmp/claude-0/s/112624536891/scratchpad/fonts/Poppins-800.ttf',size)
lh=int(size*1.15); padx,pady=36,26
w=max(f.getlength(l) for l in lines); h=lh*len(lines)
x0=int(540-w/2-padx); x1=int(540+w/2+padx); y1=top+h+2*pady
im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
d.rounded_rectangle([x0,top,x1,y1],radius=22,fill=GREEN)
y=top+pady-int(size*0.12)
for l in lines:
    x=540-f.getlength(l)/2; i=l.find(gold)
    for s,c in ([(l,IVORY)] if i<0 else [(l[:i],IVORY),(gold,GOLD),(l[i+len(gold):],IVORY)]):
        d.text((x,y),s,font=f,fill=c); x+=f.getlength(s)
    y+=lh
im.save(out); print(x0,top,x1,y1)
