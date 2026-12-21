import sys
plain_css = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1440px;overflow:hidden;font-family:'Montserrat',sans-serif}
.c{position:relative;width:1080px;height:1440px;background:radial-gradient(circle at 85% 10%,#24584A 0%,#1C4A3E 40%,#123329 100%);color:#fff}
.top{position:absolute;top:56px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:24px;letter-spacing:3px}
.pill{background:#FFD23F;color:#10241F;padding:10px 22px;border-radius:40px;font-weight:800;letter-spacing:2px}
.num{position:absolute;top:210px;left:80px;font-weight:900;font-size:200px;line-height:1;color:transparent;-webkit-text-stroke:3px rgba(255,210,63,.55)}
.body{position:absolute;left:80px;right:80px;top:470px}
.bar{width:90px;height:8px;background:#FFD23F;margin-bottom:44px}
p{font-weight:800;font-size:76px;line-height:1.14;letter-spacing:-1px}
p span{color:#FFD23F}
.foot{position:absolute;left:80px;right:80px;bottom:64px;display:flex;justify-content:space-between;align-items:center;color:rgba(255,255,255,.85);font-size:26px;font-weight:600;border-top:2px solid rgba(255,210,63,.5);padding-top:26px}
.swipe{color:#FFD23F;font-weight:800;letter-spacing:2px}
"""
head = '<!DOCTYPE html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800;900&display=block" rel="stylesheet"><style>%s</style></head><body>'
def plain(n, html, fs=76):
    return head % (plain_css.replace("font-size:76px", f"font-size:{fs}px")) + f'''<div class="c">
<div class="top"><span>COACH NAS</span><span class="pill">TIPS LUNCH</span></div>
<div class="num">0{n}</div>
<div class="body"><div class="bar"></div><p>{html}</p></div>
<div class="foot"><span>@coachnas.pharmacist</span><span class="swipe">SWIPE →</span></div></div></body></html>'''
slides = {
 2: ("Sebelum buka bekal, <span>mute notification</span> dan <span>tutup laptop</span> sekejap.", 84),
 3: ("Kalau meja tu buat tangan automatik cari mouse, cuba <span>makan kat pantry</span> bila ada ruang.", 72),
 4: ("Lepas makan, <span>baru buka balik email</span> yang awak nak sambung tadi.", 80),
}
for n,(t,fs) in slides.items():
    open(f"slide{n}.html","w").write(plain(n,t,fs))
# slide 5: photo CTA
cta = head % """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1440px;overflow:hidden;font-family:'Montserrat',sans-serif}
.c{position:relative;width:1080px;height:1440px;background:url(portrait.png) center 20%/cover no-repeat}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,28,24,.55) 0%,rgba(10,28,24,0) 16%,rgba(10,28,24,0) 40%,rgba(10,28,24,.85) 60%,rgba(8,22,19,.97) 100%)}
.top{position:absolute;top:56px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;color:#fff;font-weight:700;font-size:24px;letter-spacing:3px}
.pill{background:#FFD23F;color:#10241F;padding:10px 22px;border-radius:40px;font-weight:800;letter-spacing:2px}
.txt{position:absolute;left:72px;right:72px;bottom:200px}
h1{font-weight:900;font-size:120px;line-height:1.0;color:#fff;letter-spacing:-2px;text-transform:uppercase}
h1 span{color:#FFD23F}
.save{display:inline-flex;align-items:center;gap:18px;margin-top:40px;background:#FFD23F;color:#10241F;font-weight:800;font-size:34px;padding:20px 34px;border-radius:60px;letter-spacing:1px}
.foot{position:absolute;left:72px;right:72px;bottom:64px;display:flex;justify-content:space-between;align-items:center;color:rgba(255,255,255,.9);font-size:26px;font-weight:600;border-top:2px solid rgba(255,210,63,.6);padding-top:26px}
""" + '''<div class="c"><div class="shade"></div>
<div class="top"><span>COACH NAS</span><span class="pill">TIPS LUNCH</span></div>
<div class="txt"><h1><span>Save</span> untuk lunch kerja esok.</h1>
<div class="save">🔖 Simpan post ni</div></div>
<div class="foot"><span>@coachnas.pharmacist</span><span>Clinical pharmacist · Wellness coach</span></div></div></body></html>'''
open("slide5.html","w").write(cta)
