"""Portraits assigned by rotation: all 5 used once before any repeats.
Generate hybrid carousels (photo cover, plain 2-4, photo CTA) at 1080x1440.
Content source: Notion ACTIVE WEEK PLAN 21-27 DEC 2026, Diamond Carousel ChatGPT.
Usage: python3 gen.py  -> writes <slug>/slideN.html ; then render with render.js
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

PHOTO = """.c{position:relative;width:1080px;height:1440px;background-image:url(../portraits/%(img)s.png);background-repeat:no-repeat;%(bg)s}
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


Y = lambda s: f'<span class="y">{s}</span>'

CAROUSELS = [
    dict(slug="1-isnin-2130", img="IMG_1873", pill="TIPS LUNCH", kick="Lunch depan laptop?",
         h1=f"Email boleh {Y('tunggu')} masa lunch",
         s=[(f"Sebelum buka bekal, {Y('mute notification')} dan {Y('tutup laptop')} sekejap.", None),
            (f"Kalau meja tu buat tangan automatik cari mouse, cuba {Y('makan kat pantry')} bila ada ruang.", None),
            (f"Lepas makan, {Y('baru buka balik email')} yang awak nak sambung tadi.", None)],
         cta=f"{Y('Save')} untuk lunch kerja esok.", btn="🔖 Simpan post ni"),
    dict(slug="2-selasa-2130", img="IMG_1867", pill="INFO PINGGAN", kick="Suku · suku · separuh",
         h1=f"Kat nasi campur, mana {Y('suku')} awak?",
         s=[(f"{Y('Suku pinggan')} untuk nasi. Kalau ambil ubi atau mi, itu pun masuk bahagian ni.", "KKM, Pinggan Sihat Malaysia"),
            (f"{Y('Suku lagi')} untuk lauk macam ikan, ayam, telur atau tempe.", "KKM, Pinggan Sihat Malaysia"),
            (f"{Y('Separuh lagi')} untuk sayur dan buah. Contoh kat kedai: kubis, timun dan betik kalau ada.", "KKM, Pinggan Sihat Malaysia")],
         cta=f"{Y('Share')} dengan geng nasi campur awak.", btn="📤 Share post ni"),
    dict(slug="3-rabu-2130", img="IMG_1883", pill="21-DAY CHALLENGE", kick="Azam tahun baru?",
         h1=f"{Y('Check-in')} bila jadual minggu dah lari",
         s=[(f"Dalam 21-Day Challenge, ada {Y('check-in mingguan')} untuk tengok apa yang jalan dalam rutin awak.", None),
            (f"Masa check-in, bawa {Y('satu situasi yang susah')}. Contohnya, lunch selalu tertunda bila jadual kerja berubah.", None),
            (f"Ada soalan sebelum check-in seterusnya? Awak boleh {Y('tanya tengah minggu')} juga.", None)],
         cta=f"Nak join? {Y('Tekan link kat bio.')}", btn="👉 Link kat bio", disc="Result berbeza ikut individu."),
    dict(slug="4-khamis-2130", img="IMG_1878", pill="TIPS CUTI", kick="Balik kampung",
         h1=f"Jem balik kampung? {Y('Bekal')} apa?",
         s=[(f"Sebelum keluar, pack {Y('air kosong')}, {Y('buah')} yang senang makan dan {Y('kacang')} kalau sesuai.", None),
            (f"Kalau nak bawa telur rebus, simpan dalam {Y('cooler bag dengan ice pack')}.", "USDA FSIS, Keeping Bag Lunches Safe"),
            (f"Bila dah berhenti dan nak makan betul-betul, {Y('tengok lauk dulu')}. Ikan, ayam atau tempe antara pilihan kat R&amp;R.", None)],
         cta=f"{Y('Save')} sebelum zip beg balik kampung.", btn="🔖 Simpan post ni"),
    dict(slug="5-jumaat-2130", img="IMG_1874", pill="INFO PROTEIN", kick="Lauk lunch",
         h1=f"Kenapa lauk lunch boleh bantu {Y('kenyang')}?",
         s=[(f"Kajian jangka pendek dapati hidangan lebih tinggi protein {Y('boleh bantu')} sesetengah orang rasa lebih kenyang.", "Leidy et al., Am J Clin Nutr 2015"),
            (f"Kat nasi campur, lauk protein boleh jadi {Y('telur, ikan, ayam, tauhu atau tempe')}.", None),
            (f"Cuba perasan {Y('bila awak mula lapar semula')}. Bandingkan hari yang waktu lunch dan portion lebih kurang sama.", None)],
         cta=f"{Y('Save')} untuk pilih lauk nanti.", btn="🔖 Simpan post ni"),
    dict(slug="6-sabtu-0700", img="IMG_1867", pill="TIPS CUTI", kick="Minum petang",
         h1=f"Kuih petang cuti, {Y('susun meja')} dulu",
         s=[(f"Letak {Y('buah yang dah siap potong')} kat tengah meja, senang semua orang ambil.", None),
            (f"Kalau nak kuih, ambil yang awak memang teringin dan letak atas {Y('pinggan kecil')}.", None),
            (f"Kalau bancuh teh sekali, cuba buat {Y('kurang manis')} dari biasa.", None)],
         cta=f"{Y('Komen')} kuih yang awak selalu cari.", btn="💬 Komen kat bawah"),
    dict(slug="7-sabtu-2130", img="IMG_1883", pill="21-DAY CHALLENGE", kick="Kerja shift?",
         h1=f"Shift berubah, {Y('plan makan')} macam mana?",
         s=[(f"21-Day Challenge sesuai dipertimbangkan kalau {Y('waktu makan berubah')} ikut shift atau urusan keluarga.", None),
            (f"Plan makan disusun {Y('ikut jadual kerja awak')}. Tengok waktu yang memang ada ruang untuk makan.", None),
            (f"Kalau awak okay {Y('share gambar lunch')} dalam group, itu salah satu rutin program.", None)],
         cta=f"Nak join? {Y('Tekan link kat bio.')}", btn="👉 Link kat bio", disc="Result berbeza ikut individu."),
    dict(slug="8-ahad-0700", img="IMG_1873", pill="INFO", kick="Lepas makan",
         h1=f"Dah sarapan? {Y('Bangun jalan')} sekejap",
         s=[(f"Dalam kajian jangka pendek, selang duduk lama dengan {Y('jalan ringan')} kurangkan kenaikan gula selepas makan berbanding duduk berterusan.", "Buffey et al., Sports Med 2022"),
            (f"Kajian tu tengok kesan {Y('dalam hari yang sama')}, dalam keadaan kajian yang terkawal.", "Buffey et al., Sports Med 2022"),
            (f"Kalau lepas sarapan biasanya terus duduk lama, cuba selit {Y('satu jalan santai')} ikut ruang yang ada.", None)],
         cta=f"{Y('Save')} untuk sarapan hujung minggu.", btn="🔖 Simpan post ni"),
    dict(slug="9-ahad-2130", img="IMG_1878", pill="AZAM JANUARI", kick="Satu habit je",
         h1=f"Malam Isnin, letak {Y('bekas bekal')} dulu",
         s=[(f"Untuk minggu pertama Januari, {Y('pilih satu benda')} yang awak nak ulang. Contoh ni cuma sediakan bekas lunch.", None),
            (f"Bila lepas kemas makan malam, letak bekas tu kat {Y('hujung kaunter dapur')}.", None),
            (f"Esok sebelum keluar, guna bekas tu kalau ada lauk dah siap. Kalau tak sempat, pilih {Y('tempat tapau yang awak dah kenal')}.", None)],
         cta=f"{Y('Save')} sebelum plan minggu pertama Januari.", btn="🔖 Simpan post ni"),
]

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    for c in CAROUSELS:
        d = os.path.join(here, c["slug"]); os.makedirs(d, exist_ok=True)
        files = [cover(c)] + [plain(c, i + 2, t, s) for i, (t, s) in enumerate(c["s"])] + [cta(c)]
        for i, html in enumerate(files, 1):
            open(os.path.join(d, f"slide{i}.html"), "w").write(html)
    print("ok", len(CAROUSELS))
