"""Render the UI Refactor Playbook 2026 book to PDF with WeasyPrint.

Usage: python3 build_book.py [out.pdf]
Chapters live in chapters/chNN.py and each exports CHAPTER (see chapters/ch01.py).
"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import shadows

CHAPTERS = [f"ch{n:02d}" for n in range(0, 14)]


FIG_SCALE = 1.15


_KEEP = re.compile(r"^\s*(border(-(top|right|bottom|left))?(-width)?|outline(-width)?|outline-offset)\s*$")


def _scale_num(s, f):
    """Scale px numbers in a CSS declaration list, except border and outline widths:
    a 1px hairline must stay 1px in print, or it reads as a heavy rule."""
    out = []
    for d in s.split(";"):
        prop = d.split(":", 1)[0]
        if ":" in d and _KEEP.match(prop):
            out.append(d)
        else:
            out.append(re.sub(r"(-?\d+(?:\.\d+)?)px", lambda m: f"{float(m.group(1)) * f:.2f}px", d))
    return ";".join(out)


def scale_px(s, f=FIG_SCALE):
    """Scale CSS px values inside style attributes only (figures are drawn at screen
    size; print wants them a bit larger). Text such as '4px-based' is left alone."""
    return re.sub(r'style="([^"]*)"', lambda m: 'style="' + _scale_num(m.group(1), f) + '"', s)


def scaled_kit_css(css):
    """A copy of the mock-UI kit rules, scoped to figures and scaled up."""
    a = css.index("/* ---- mock UI kit")
    z = css.index("/* palette appendix")
    out = []
    for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css[a:z]):
        sel = re.sub(r"/\*.*?\*/", "", sel, flags=re.S).strip()
        if not sel:
            continue
        sels = ",".join(".stage " + x.strip() for x in sel.split(","))
        out.append(f"{sels}{{{_scale_num(body, FIG_SCALE)}}}")
    return "\n".join(out)


LONG = []


def _check_code(text):
    for ln in text.split(chr(10)):
        if len(ln) > 82:
            LONG.append(ln)


def _wrap(p):
    lang = p[2] if len(p) > 2 else None
    return css_wrap(p[1]) if (lang in (None, "css")) else p[1]


def render_block(b):
    k = b[0]
    if k == "code" and len(b) > 2 and b[2] == "css":
        b = (b[0], css_wrap(b[1])) + tuple(b[2:])
    if k == "incode":
        b = (b[0], b[1], tuple((p[0], _wrap(p) if p[0].lower() not in ("html", "tailwind", "jsx", "js", "skill.md", "components.json") else p[1]) + tuple(p[2:]) for p in b[2]))
    if k == "code":
        _check_code(b[1])
    if k == "incode":
        for p in b[2]:
            _check_code(p[1])
    if k == "p":
        return f"<p>{md(b[1])}</p>"
    if k == "h3":
        return f"<h3>{md(b[1])}</h3>"
    if k in ("ul", "ol"):
        return f"<{k}>" + "".join(f"<li>{md(i)}</li>" for i in b[1]) + f"</{k}>"
    if k == "code":
        return f'<pre class="code{' long' if b[1].count(chr(10)) > 12 else ''}">{highlight(b[1].strip(chr(10)), b[2] if len(b) > 2 else "css")}</pre>'
    if k == "incode":
        parts = "".join(f'<div class="codewrap"><div class="codehead"><span class="codetab">{esc(p[0])}</span></div><pre class="code{' long' if p[1].count(chr(10)) > 12 else ''}">{highlight(p[1].strip(chr(10)), p[2] if len(p) > 2 else ("html" if p[0].lower() in ("html", "tailwind", "jsx") else "css"))}</pre></div>' for p in b[2])
        return f'<div class="incode"><div class="incode-h">{esc(b[1])}</div>{parts}</div>'
    if k == "quick":
        items = "".join(f"<li>{md(i)}</li>" for i in b[2])
        return f'<div class="quick"><b class="qh">{esc(b[1])}</b><ul class="check">{items}</ul></div>'
    if k == "tip":
        cls = "tip now" if b[2] == "2026 update" else ("tip ip" if b[2] == "In practice" else "tip")
        return f'<div class="{cls}"><b>{esc(b[2])}</b>{md(b[1])}</div>'
    if k == "fig":
        cap = f"<figcaption>{md(b[2])}</figcaption>" if b[2] else ""
        return f"<figure>{scale_px(b[1])}{cap}</figure>"
    if k == "table":
        head = "".join(f"<th>{md(h)}</th>" for h in b[1])
        rows = "".join("<tr>" + "".join(f"<td>{md(c)}</td>" for c in r) + "</tr>" for r in b[2])
        return f'<table class="data {b[3]}"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>'
    if k == "break":
        return '<div class="pbreak"></div>'
    if k == "html":
        return b[1]
    raise ValueError(k)


def flatten(blocks):
    for b in blocks:
        if isinstance(b, list):
            yield from flatten(b)
        else:
            yield b


def ch_label(ch):
    return ch.get("label") or (f"Chapter {ch['n']}" if ch["n"] else "Introduction")


def render_principle(ch, pr):
    new = '<span class="new">New in 2026</span>' if pr.get("new") else ""
    body = "".join(render_block(b) for b in flatten(pr["blocks"]))
    eb = esc(ch_label(ch)) if ch.get("intro") else f'{esc(ch_label(ch))} · {esc(ch["title"])}'
    return (f'<section class="principle" id="{slug(pr["title"])}"><div class="eyebrow">{eb}{new}</div>'
            f'<h2>{esc(pr["title"])}</h2>{body}</section>')


def render_chapter(ch):
    body = "".join(render_principle(ch, p) for p in ch["principles"])
    if ch.get("intro"):
        return body
    items = "".join(f"<li>{esc(p['title'])}</li>" for p in ch["principles"])
    big = ch.get("big", f"{ch['n']:02d}")
    opener = (f'<section class="chapter" id="ch-{slug(ch["title"])}" style="background:{ch.get("color", "#4338ca")}"><div class="num">{big}</div>'
              f'<div class="inner"><div class="k">{esc(ch_label(ch) + (" · " + ch["tag"] if ch.get("tag") else ""))}</div><h2>{esc(ch["title"])}</h2><div class="lead">{md(ch["lead"])}</div><ul>{items}</ul></div></section>')
    return opener + body


def cover():
    mock = window('''<div class="ui"><div class="row between"><div class="t-lg w7">Projects</div><span class="btn btn-p btn-sm">+ New project</span></div>
<div class="divider"></div>
<div class="col">
<table style="width:100%;border-collapse:collapse"><tr><td style="width:34px;vertical-align:middle;padding:4px 0"><span class="avatar av1">TH</span></td><td style="vertical-align:middle;padding:4px 0 4px 10px"><div class="w6">Tower landing page</div><div class="t-sm c5">Updated 2 hours ago</div></td><td style="vertical-align:middle;text-align:right;padding:4px 0;white-space:nowrap"><span class="badge b-green">Live</span></td></tr></table>
<table style="width:100%;border-collapse:collapse"><tr><td style="width:34px;vertical-align:middle;padding:4px 0"><span class="avatar av2">AN</span></td><td style="vertical-align:middle;padding:4px 0 4px 10px"><div class="w6">360° virtual tour</div><div class="t-sm c5">Updated yesterday</div></td><td style="vertical-align:middle;text-align:right;padding:4px 0;white-space:nowrap"><span class="badge b-amber">In review</span></td></tr></table>
<table style="width:100%;border-collapse:collapse"><tr><td style="width:34px;vertical-align:middle;padding:4px 0"><span class="avatar av3">MK</span></td><td style="vertical-align:middle;padding:4px 0 4px 10px"><div class="w6">Design system v2</div><div class="t-sm c5">3 days ago</div></td><td style="vertical-align:middle;text-align:right;padding:4px 0;white-space:nowrap"><span class="badge b-brand">Draft</span></td></tr></table>
</div></div>''', title="playbook.app")
    return f'''<section class="cover"><div class="gridbg"></div>
<div class="blob" style="width:6in;height:6in;right:-2in;top:-2in;background:radial-gradient(circle,rgba(99,102,241,.75) 0,rgba(99,102,241,0) 65%)"></div>
<div class="blob" style="width:5in;height:5in;left:-2in;bottom:-1.6in;background:radial-gradient(circle,rgba(13,148,136,.6) 0,rgba(13,148,136,0) 65%)"></div>
<div class="inner"><div class="kicker">{YEAR} Edition</div><h1>UI Refactor<br>Playbook</h1>
<div class="sub">Practical principles for turning "good enough" interfaces into professional ones, updated for OKLCH color, motion, glass and the AI era.</div></div>
<div class="mock">{mock}</div>
<div class="author">{AUTHOR}<span>Hoàng Tiến Đạt · Product Designer &amp; Product Owner</span></div></section>'''


def front(chapters):
    title = f'''<section class="front" style="padding-top:2.2in"><div style="font-size:10pt;letter-spacing:.2em;text-transform:uppercase;color:var(--brand-600);font-weight:700">{YEAR} Edition</div>
<h2 style="font-size:42pt;margin:.15in 0 .2in;line-height:1.02">UI Refactor Playbook</h2>
<p style="font-size:14pt;width:5.6in;color:var(--ink2)">Written and designed by<br><strong style="white-space:nowrap">{AUTHOR_FULL}</strong></p>
<div style="margin-top:2.5in;font-size:9.5pt;color:var(--ink3);line-height:1.7">
<p>© {YEAR} {AUTHOR}. All text, figures, palettes and code samples in this book were written and designed by the author.</p>
<p>This book is inspired by <em>Refactoring UI</em> by Adam Wathan &amp; Steve Schoger (2018). It is not a copy or translation of that book: the ideas it builds on are restated in the author's own words, updated for the tools and standards of {YEAR}, and extended with new chapters on motion, modern color, glass materials and designing for AI products. All product names belong to their owners.</p>
<p>Tokens and components that accompany this book: {REPO}</p></div></section>'''
    rows = []
    for ch in chapters:
        if ch.get("intro"):
            for p in ch["principles"]:
                rows.append(f'<li class="ch"><a href="#{slug(p["title"])}"><span class="no"></span>{esc(p["title"])}</a></li>')
            continue
        no = ch.get("toc_no", str(ch["n"]))
        rows.append(f'<li class="ch"><a href="#ch-{slug(ch["title"])}"><span class="no">{no}</span>{esc(ch["title"])}</a></li>')
        for p in ch["principles"]:
            new = '<span class="new">2026</span>' if p.get("new") else ""
            rows.append(f'<li class="pr"><a href="#{slug(p["title"])}">{esc(p["title"])}{new}</a></li>')
    toc = f'<section class="front"><h2>Contents</h2><ul class="toc">{"".join(rows)}</ul></section>'
    return title + toc


def load_chapters():
    chapters = []
    for name in CHAPTERS:
        try:
            m = importlib.import_module(f"chapters.{name}")
        except ModuleNotFoundError:
            continue
        ch = m.CHAPTER
        try:
            d = importlib.import_module(f"chapters.deep{name[2:]}")
        except ModuleNotFoundError:
            d = None
        if d is not None:
            titles = {p["title"] for p in ch["principles"]}
            for t in getattr(d, "EXTRA", {}):
                if t not in titles:
                    raise KeyError(f"{name}: no principle titled {t!r}")
            for p in ch["principles"]:
                p["blocks"] = list(p["blocks"]) + list(getattr(d, "EXTRA", {}).get(p["title"], []))
            for after, np in getattr(d, "NEW", []):
                i = next(i for i, p in enumerate(ch["principles"]) if p["title"] == after)
                ch["principles"].insert(i + 1, np)
        chapters.append(ch)
    return chapters


def build(out_pdf):
    import weasyprint
    chapters = load_chapters()
    css = open(os.path.join(ROOT, "style.css")).read()
    body = shadows.tag(cover() + front(chapters) + "".join(render_chapter(c) for c in chapters))
    html_path = out_pdf.replace(".pdf", ".html")

    def page(sh):
        return f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>{TITLE} {YEAR}</title><meta name='author' content='{AUTHOR_FULL}'><style>{font_faces()}\n{css}\n{scaled_kit_css(css)}\n{sh}</style></head><body>{body}</body></html>"
    # pass 1: lay out without shadows and measure every shadowed element
    open(html_path, "w").write(page(""))
    first = weasyprint.HTML(filename=html_path).render()
    sh = shadows.exact_css(shadows.measure(first), os.path.join(ROOT, "build", "shadows"))
    # pass 2: the same layout with one exact-size shadow image per element
    open(html_path, "w").write(page(sh))
    weasyprint.HTML(filename=html_path).write_pdf(out_pdf)
    return chapters


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "build", "UI-Refactor-Playbook-2026.pdf")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    chs = build(out)
    import pypdf
    for ln in LONG:
        print("LONG CODE:", len(ln), ln[:70])
    print("pages:", len(pypdf.PdfReader(out).pages), "chapters:", len(chs), "principles:", sum(len(c["principles"]) for c in chs))
