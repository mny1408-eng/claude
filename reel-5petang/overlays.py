# Build transparent PNG overlays for the "Pukul 5 petang" reel (1080x1920).
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = '/root/.claude/skills/effects/fonts/'
W, H = 1080, 1920
GREEN = (22, 61, 45); CREAM = (247, 241, 228); GOLD = (196, 160, 82)
def font(name, size):
    f = ImageFont.truetype(F + name, size)
    return f
def mont(size, weight=800):
    f = font('Montserrat.ttf', size)
    try: f.set_variation_by_axes([weight])
    except Exception: pass
    return f
def shadowed(canvas, draw_fn):
    sh = Image.new('RGBA', canvas.size, (0,0,0,0)); draw_fn(ImageDraw.Draw(sh), (0,0,0,110))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
def hook(path, l1='Pukul 5 petang,', l2='baru sedar lapar?'):
    im = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
    f1, f2 = mont(64, 700), mont(86, 900)
    w = max(d.textlength(l1, font=f1), d.textlength(l2, font=f2)) + 110
    x0, y0 = (W - w) / 2, 250; box = (x0, y0, x0 + w, y0 + 250)
    shadowed(im, lambda dd, c: dd.rounded_rectangle(box, 36, fill=c))
    d.rounded_rectangle(box, 36, fill=CREAM + (245,))
    d.rounded_rectangle((W/2-60, y0+20, W/2+60, y0+28), 4, fill=GOLD)
    d.text((W/2, y0+85), l1, font=f1, fill=GREEN, anchor='mm')
    d.text((W/2, y0+175), l2, font=f2, fill=GREEN, anchor='mm')
    im.save(path)
def footer(path):
    im = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
    f = mont(34, 600); t = '@coachnas.pharmacist'
    w = d.textlength(t, font=f) + 60; box = ((W-w)/2, H-150, (W+w)/2, H-92)
    d.rounded_rectangle(box, 29, fill=GREEN + (215,))
    d.text((W/2, H-121), t, font=f, fill=CREAM, anchor='mm')
    im.save(path)
def caption(path, text):
    im = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
    f = mont(58, 800); words = text.split(); lines, cur = [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if d.textlength(t, font=f) > W * 0.8 and cur: lines.append(cur); cur = w_
        else: cur = t
    lines.append(cur); y = H * 0.70
    for i, ln in enumerate(lines):
        d.text((W/2, y + i*78), ln, font=f, fill=(255,255,255), anchor='mm', stroke_width=7, stroke_fill=(10,30,22))
    im.save(path)
def cta(path):
    im = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
    box = (140, 1180, W-140, 1330)
    shadowed(im, lambda dd, c: dd.rounded_rectangle(box, 75, fill=c))
    d.rounded_rectangle(box, 75, fill=CREAM + (250,))
    d.ellipse((170, 1205, 270, 1305), fill=GREEN)
    d.text((220, 1255), 'CN', font=mont(36, 800), fill=CREAM, anchor='mm')
    d.text((300, 1255), 'QUIZ', font=mont(64, 900), fill=GREEN, anchor='lm')
    d.ellipse((W-270, 1205, W-170, 1305), fill=GOLD)
    d.polygon([(W-235, 1230), (W-235, 1280), (W-195, 1255)], fill=CREAM)
    d.text((W/2, 1390), 'Komen QUIZ, saya DM link 😃'.replace(' 😃',''), font=mont(44, 700), fill=(255,255,255), anchor='mm', stroke_width=5, stroke_fill=(10,30,22))
    im.save(path)
if __name__ == '__main__':
    hook('hook.png'); footer('footer.png'); cta('cta.png'); caption('cap_demo.png', 'Pagi minum kopi. Tengah hari makan sikit sebab meeting.')
