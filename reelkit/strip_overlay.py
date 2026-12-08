"""Top-strip overlays for talking-head reels (Coach Nas, Dec 2026): a slim ivory box under the 250 px UI band,
face left clear, no dimming, straight type. Use from a spec builder; `tt_bold` makes the TikTok palette."""
P = "position:absolute; left:60px; top:285px; width:870px; z-index:24;"
BOX = "background:rgba(247,245,237,.96); border-radius:24px; border-left:12px solid #C9A84C; box-shadow:0 10px 30px rgba(0,0,0,.25); padding:18px 26px; color:#173C30;"
K = "font-size:24px; font-weight:800; letter-spacing:3px; color:#1C4A3E; opacity:.75;"
ROW = "display:flex; align-items:center; gap:14px; margin-top:8px; flex-wrap:nowrap;"
ARROW = '<span style="font-size:36px; font-weight:800; color:#C9A84C">→</span>'


def chip(id_, t, bg="#1C4A3E"):
    return f'<span id="{id_}" style="padding:6px 16px; border-radius:12px; background:{bg}; color:#F7F5ED; font-size:34px; font-weight:800; white-space:nowrap">{t}</span>'


def big(id_, t, size=46, color=None, hl=False):
    st = f"font-size:{size}px; font-weight:900; white-space:nowrap;" + (f" color:{color};" if color else "") + (" background:#EAD49C; padding:2px 14px; border-radius:10px;" if hl else "")
    return f'<span id="{id_}" style="{st}">{t}</span>'


def line(id_, t, size=36):
    return f'<div id="{id_}" style="margin-top:8px; font-size:{size}px; font-weight:800; white-space:nowrap">{t}</div>'


def overlay(i, a, b, label, body, pops=(), sfx=()):
    """i: index, a/b: start/end phrases, body: html, pops: [(element id, phrase[, '+delay'])]"""
    html = (f'<div id="dg{i}" class="clip" data-start="{{@{a}}}" data-duration="{{dur:{a}|{b}}}" data-track-index="{31 + i}" style="{P}">'
            f'<div id="dg{i}p" style="{BOX}"><div style="{K}">{label}</div>{body}</div></div>')
    js = (f'tl.fromTo("#dg{i}p",{{opacity:0,y:-16}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},{{@{a}}});'
          f'tl.to("#dg{i}p",{{opacity:0,duration:0.18}},{{@{b}}}-0.2);')
    for p in pops:
        el, ph = p[0], p[1]
        extra = p[2] if len(p) > 2 else ""
        js += f'tl.fromTo("#{el}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.22,ease:"power2.out"}},{{@{ph}}}{extra});'
    return {"html": html, "js": js, "sfx": [list(s) for s in sfx]}


def row(*parts, gap=14):
    return f'<div style="{ROW} gap:{gap}px">{"".join(parts)}</div>'
