"""Coach Nas weekly carousel generator (hybrid: photo cover, plain 2-4, photo CTA), 1080x1440 JPG.

Usage:
  python3 gen.py weeks/YYYY-MM-DD.json      # writes weeks/YYYY-MM-DD/<slug>/slideN.html
  node render.js weeks/YYYY-MM-DD           # renders JPGs + preview.png + covers.png + zip

Week JSON: {"week": "YYYY-MM-DD", "carousels": [{slug, img?, pill, kick, h1, slides:[{text, src}] x3,
            cta, btn, disc?}]}  Wrap words in *asterisks* to make them yellow.
If "img" is missing, portraits in ./portraits are assigned by rotation (all used once before any repeat,
never the same portrait two carousels in a row).
"""
import os

HANDLE = "@coachnas.pharmacist"
FONT = '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800;900&display=block" rel="stylesheet">'

# per-portrait background placement (IMG_1867: face sits low, so zoom + anchor bottom)
BG = {
    "IMG_1867": "background-size:auto 122%;background-position:center bottom",
}
DEFAULT_BG = "background-size:cover;background-position:center 20%"

FIT = """<script>
function fit(sel,maxH,min){const e=document.querySelector(sel);if(!e)return;let s=parseFloat(getComputedStyle(e).fontSize);
while(e.offsetHeight>maxH&&s>min){s-=2;e.style.fontSize=s+'px';}}
document.fonts.ready.then(()=>{fit('h1',FITH1,60);fit('p.main',620,48);document.body.dataset.ready=1;});
</script>"""

BASE = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1440px;overflow:hidden;font-family:'Montserrat',sans-serif}
.top{position:absolute;top:56px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;color:#fff;font-weight:700;font-size:24px;letter-spacing:3px;z-index:2}
.pill{background:#FFD23F;color:#10241F;padding:10px 22px;border-radius:40px;font-weight:800;letter-spacing:2px}
.foot{position:absolute;left:72px;right:72px;bottom:64px;display:flex;justify-content:space-between;align-items:center;color:rgba(255,255,255,.9);font-size:26px;font-weight:600;border-top:2px solid rgba(255,210,63,.55);padding-top:26px;z-index:2}
.swipe{color:#FFD23F;font-weight:800;letter-spacing:2px}
span.y{color:#FFD23F}
"""

PHOTO = """.c{position:relative;width:1080px;height:1440px;background-image:url(../../../portraits/%(img)s.png);background-repeat:no-repeat;%(bg)s}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,28,24,.55) 0%%,rgba(10,28,24,0) 16%%,rgba(10,28,24,0) 40%%,rgba(10,28,24,.84) 61%%,rgba(8,22,19,.97) 100%%)}
.txt{position:absolute;left:72px;right:72px;bottom:190px;z-index:2}
.kick{color:#fff;font-weight:700;font-size:30px;letter-spacing:4px;text-transform:uppercase;margin-bottom:22px;display:flex;align-items:center;gap:16px}
.kick:before{content:"";width:56px;height:5px;background:#FFD23F;display:inline-block}
h1{font-weight:900;font-size:%(h1)spx;line-height:1.0;color:#fff;letter-spacing:-2px;text-transform:uppercase}
.btn{display:inline-flex;align-items:center;gap:14px;margin-top:36px;background:#FFD23F;color:#10241F;font-weight:800;font-size:34px;padding:20px 34px;border-radius:60px}
.disc{margin-top:22px;color:rgba(255,255,255,.8);font-size:24px;font-weight:600;font-style:italic}
"""

PLAIN = """.c{position:relative;width:1080px;height:1440px;background:radial-gradient(circle at 85% 10%,#24584A 0%,#1C4A3E 40%,#123329 100%);color:#fff}
.num{position:absolute;top:200px;left:80px;font-weight:900;font-size:200px;line-height:1;color:transparent;-webkit-text-stroke:3px rgba(255,210,63,.55)}
.body{position:absolute;left:80px;right:80px;top:480px}
.bar{width:90px;height:8px;background:#FFD23F;margin-bottom:44px}
p.main{font-weight:800;font-size:84px;line-height:1.14;letter-spacing:-1px}
.src{position:absolute;left:80px;right:80px;bottom:150px;font-size:22px;font-weight:600;color:rgba(255,255,255,.6)}
"""


def page(css, body, fith1=430):
    return ("<!DOCTYPE html><html><head><meta charset='utf-8'>" + FONT +
            "<style>" + BASE + css + "</style></head><body>" + body +
            FIT.replace("FITH1", str(fith1)) + "</body></html>")


def top(pill):
    return f'<div class="top"><span>COACH NAS</span><span class="pill">{pill}</span></div>'


def cover(c):
    css = PHOTO % {"img": c["img"], "bg": BG.get(c["img"], DEFAULT_BG), "h1": 112}
    body = (f'<div class="c"><div class="shade"></div>{top(c["pill"])}'
            f'<div class="txt"><div class="kick">{c["kick"]}</div><h1>{c["h1"]}</h1></div>'
            f'<div class="foot"><span>{HANDLE}</span><span class="swipe">SWIPE →</span></div></div>')
    return page(css, body, 470)


def plain(c, n, text, src=None):
    body = (f'<div class="c">{top(c["pill"])}<div class="num">0{n}</div>'
            f'<div class="body"><div class="bar"></div><p class="main">{text}</p></div>'
            + (f'<div class="src">Sumber: {src}</div>' if src else '') +
            f'<div class="foot"><span>{HANDLE}</span><span class="swipe">SWIPE →</span></div></div>')
    return page(PLAIN, body)


def cta(c):
    css = PHOTO % {"img": c["img"], "bg": BG.get(c["img"], DEFAULT_BG), "h1": 120}
    disc = f'<div class="disc">{c["disc"]}</div>' if c.get("disc") else ''
    body = (f'<div class="c"><div class="shade"></div>{top(c["pill"])}'
            f'<div class="txt"><h1>{c["cta"]}</h1><div class="btn">{c["btn"]}</div>{disc}</div>'
            f'<div class="foot"><span>{HANDLE}</span><span>Clinical pharmacist · Wellness coach</span></div></div>')
    return page(css, body, 400)



import json, random, re, sys, glob

def Y(s):
    return re.sub(r"\*(.+?)\*", r'<span class="y">\1</span>', (s or "").replace("&", "&amp;"))


def rotate(n, pool):
    order = []
    while len(order) < n:
        batch = random.sample(pool, len(pool))
        if order and batch[0] == order[-1]:
            batch.append(batch.pop(0))
        order += batch
    return order[:n]


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    wk = json.load(open(sys.argv[1]))
    pool = sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(here, "portraits", "*.png")))
    missing = [c for c in wk["carousels"] if not c.get("img")]
    for c, img in zip(missing, rotate(len(missing), pool)):
        c["img"] = img
    json.dump(wk, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)  # record assignment
    outdir = os.path.join(here, "weeks", wk["week"])
    for c in wk["carousels"]:
        c = dict(c, h1=Y(c["h1"]), cta=Y(c["cta"]), s=[(Y(s["text"]), s.get("src")) for s in c["slides"]])
        d = os.path.join(outdir, c["slug"]); os.makedirs(d, exist_ok=True)
        files = [cover(c)] + [plain(c, i + 2, t, s) for i, (t, s) in enumerate(c["s"])] + [cta(c)]
        for i, html in enumerate(files, 1):
            open(os.path.join(d, f"slide{i}.html"), "w").write(html)
        print(c["slug"], c["img"])
