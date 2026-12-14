"""Small builders for the mock interfaces drawn in figures (book-only)."""
from lib import icon, ibox, esc


def card(inner, w=230, pad=14, e=2, style=""):
    return f'<div class="ui card e{e}" style="width:{w}px;padding:{pad}px;{style}">{inner}</div>'


def kpi(label, value, delta=None, up=True, w=None, extra=""):
    d = ""
    if delta:
        col = "var(--green-700)" if up else "var(--red-700)"
        bg = "var(--green-50)" if up else "var(--red-50)"
        d = f'<span class="badge" style="background:{bg};color:{col}">{icon("up" if up else "down", 10, col)} {esc(delta)}</span>'
    ws = f"width:{w}px;" if w else ""
    return f'<div style="{ws}{extra}"><div class="t-xs c5 w5">{esc(label)}</div><div class="row" style="gap:8px;margin-top:2px"><span class="t-2xl w7 c9">{esc(value)}</span>{d}</div></div>'


def field(label, value, help=None, err=None, ph=False, mb=12):
    h = f'<div class="help">{esc(help)}</div>' if help else ""
    e = f'<div class="err">{esc(err)}</div>' if err else ""
    ist = ' style="border-color:var(--red-600)"' if err else ""
    return f'<div style="margin-bottom:{mb}px"><span class="label">{esc(label)}</span><div class="input{" ph" if ph else ""}"{ist}>{esc(value)}</div>{h}{e}</div>'


def person(initials, name, sub, av=1, right="", size=30):
    return (f'<div class="row" style="gap:10px"><span class="avatar av{av}" style="width:{size}px;height:{size}px;line-height:{size}px;font-size:{int(size*.36)}px">{initials}</span>'
            f'<div class="grow"><div class="w6 c9">{name if "<" in name else esc(name)}</div><div class="t-xs c5">{sub if "<" in sub else esc(sub)}</div></div>{right}</div>')


def photo(h=80, w=None, grad="linear-gradient(135deg,#94a3b8,#475569)", r=8, extra=""):
    ws = f"width:{w}px;" if w else ""
    if "border" in extra:
        extra += "background-clip:padding-box;"
    return f'<div class="photo" style="{ws}height:{h}px;background:{grad};border-radius:{r}px;{extra}"></div>'


SKY = "linear-gradient(180deg,#bae6fd 0,#e0f2fe 55%,#cbd5e1 56%,#94a3b8 100%)"
DUSK = "linear-gradient(160deg,#1e293b 0,#334155 45%,#0e7490 100%)"
WARM = "linear-gradient(135deg,#fde68a,#f59e0b 60%,#b45309)"
LEAF = "linear-gradient(135deg,#bbf7d0,#22c55e 55%,#15803d)"
ROSE = "linear-gradient(135deg,#fecdd3,#fb7185 55%,#be123c)"
OCEAN = "linear-gradient(135deg,#a5f3fc,#06b6d4 50%,#1e3a8a)"
GRAPE = "linear-gradient(135deg,#ddd6fe,#8b5cf6 55%,#4c1d95)"


def tabs(items, on=0, accent="var(--brand-700)"):
    out = []
    for i, t in enumerate(items):
        st = f"color:{accent};border-bottom:2px solid {accent};font-weight:600" if i == on else "color:var(--g500);border-bottom:2px solid transparent"
        out.append(f'<span style="padding:6px 2px;margin-right:14px;font-size:12.5px;{st}">{esc(t)}</span>')
    return f'<div style="border-bottom:1px solid var(--g200);white-space:nowrap">{"".join(out)}</div>'


def switch(on=True):
    bg = "var(--brand-700)" if on else "var(--g300)"
    pos = "16px" if on else "2px"
    return f'<span style="display:inline-block;width:34px;height:20px;border-radius:99px;background:{bg};position:relative;flex:none"><span style="position:absolute;top:2px;left:{pos};width:16px;height:16px;border-radius:50%;background:#fff"></span></span>'


def bar(pct, color="var(--brand-600)", h=6, bg="var(--g200)"):
    return f'<div style="height:{h}px;background:{bg};border-radius:99px"><div style="height:{h}px;width:{pct}%;background:{color};border-radius:99px"></div></div>'


def chat(text, me=False, ai=False):
    if me:
        return f'<div class="row" style="justify-content:flex-end"><div style="background:var(--brand-700);color:#fff;padding:8px 12px;border-radius:14px 14px 4px 14px;max-width:75%;font-size:12.5px">{esc(text)}</div></div>'
    bg = "var(--g100)"
    return f'<div class="row top" style="gap:8px">{ibox("sparkle", "var(--brand-50)", "var(--brand-700)", 24, 13, 99) if ai else ""}<div style="background:{bg};color:var(--g900);padding:8px 12px;border-radius:14px 14px 14px 4px;max-width:80%;font-size:12.5px">{esc(text)}</div></div>'


def spark(points, w=120, h=34, color="#4f46e5", fill=True):
    mx, mn = max(points), min(points)
    rng = (mx - mn) or 1
    xs = [i * w / (len(points) - 1) for i in range(len(points))]
    ys = [h - 3 - (p - mn) / rng * (h - 6) for p in points]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    area = f'<path d="{d} L{w},{h} L0,{h} Z" fill="{color}" opacity=".12"/>' if fill else ""
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="width:{w}px;height:{h}px;display:block">{area}<path d="{d}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/></svg>'


def bars_svg(vals, w=200, h=80, colors=None, gap=6, labels=None):
    n = len(vals)
    bw = (w - gap * (n - 1)) / n
    mx = max(vals)
    out = [f'<svg width="{w}" height="{h + (14 if labels else 0)}" viewBox="0 0 {w} {h + (14 if labels else 0)}" style="display:block">']
    for i, v in enumerate(vals):
        bh = v / mx * (h - 4)
        c = colors[i] if colors else "#6366f1"
        out.append(f'<rect x="{i*(bw+gap):.1f}" y="{h-bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="3" fill="{c}"/>')
        if labels:
            out.append(f'<text x="{i*(bw+gap)+bw/2:.1f}" y="{h+12}" font-size="9" text-anchor="middle" font-family="Inter" fill="#64748b">{esc(labels[i])}</text>')
    out.append("</svg>")
    return "".join(out)


def gap(px, label=None, vertical=True, w=None):
    """A pink redline showing a spacing value inside a mock."""
    t = label if label is not None else f"{px}"
    if vertical:
        return f'<div class="red" style="height:{px}px;{f"width:{w}px;" if w else ""}">{t if px >= 10 else ""}</div>'
    return f'<div class="red" style="width:{px}px;align-self:stretch">{t if px >= 14 else ""}</div>'


def swatch(hexv, w=28, h=28, r=6, label=None):
    lab = f'<div class="t-xs c6" style="margin-top:3px;text-align:center">{esc(label)}</div>' if label else ""
    return f'<div><div style="width:{w}px;height:{h}px;border-radius:{r}px;background:{hexv};box-shadow:inset 0 0 0 1px rgba(15,23,42,.1)"></div>{lab}</div>'
