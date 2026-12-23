"""Turn IG-palette custom overlays (ivory/forest/gold) into the TikTok bold look (black/yellow/pink).
Usage inside a spec builder: spec["custom_tt"] = tt_bold(spec["custom"]); spec["tt_style"] = "bold"."""
import copy

SWAP = [
    ("background:rgba(247,245,237,.96)", "background:rgba(14,14,14,.94)"),
    ("border-left:12px solid #C9A84C", "border-left:12px solid #FFE500"),
    ("color:#173C30;", "color:#FFFFFF;"),
    ("color:#1C4A3E; opacity:.75;", "color:#FE2C55; opacity:1;"),
    ("background:#1C4A3E; color:#F7F5ED", "background:#FFE500; color:#0E0E0E"),
    ("background:#2E7D5B; color:#F7F5ED", "background:#FFFFFF; color:#0E0E0E"),
    ("background:#C0613E; color:#F7F5ED", "background:#FE2C55; color:#FFFFFF"),
    ("background:#EAD49C;", "background:#FFE500; color:#0E0E0E;"),
    ("color:#C0613E", "color:#FE2C55"),
    ("color:#C9A84C", "color:#FFE500"),
    ("color:#2E7D5B", "color:#FFE500"),
    ("color:#3A3A36", "color:#DDDDDD"),
]


def tt_bold(custom):
    out = copy.deepcopy(custom)
    for c in out:
        for a, b in SWAP:
            c["html"] = c["html"].replace(a, b)
    return out
