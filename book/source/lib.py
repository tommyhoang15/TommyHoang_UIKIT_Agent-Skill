"""Shared helpers for the UI Refactor Playbook 2026 book (by Tommy Hoang)."""
import html, os, re, math

ROOT = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(ROOT, "node_modules", "@fontsource")

AUTHOR = "Tommy Hoàng"
AUTHOR_FULL = "Hoàng Tiến Đạt (Tommy Hoàng)"
TITLE = "UI Refactor Playbook"
YEAR = "2026"
REPO = "github.com/tommyhoang15/TommyHoang_UIKIT_Agent-Skill"


RANGES = (
    ("vietnamese", "U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB"),
    ("latin-ext", "U+0100-02AF,U+0304,U+0308,U+0329,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"),
    ("latin", "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"),
)


def font_faces():
    from merge_fonts import merged
    fams = {
        "be-vietnam-pro": ("Be Vietnam Pro", [300, 400, 500, 600, 700, 800]),
        "inter": ("Inter", [400, 500, 600, 700, 800]),
        "lora": ("Lora", [400, 600, 700]),
        "nunito": ("Nunito", [400, 600, 700, 800]),
        "playfair-display": ("Playfair Display", [400, 600, 700]),
        "jetbrains-mono": ("JetBrains Mono", [400, 600]),
    }
    outdir = os.path.join(ROOT, "build", "fonts")
    out = []
    for slug_, (name, weights) in fams.items():
        for w in weights:
            for style in ("normal", "italic"):
                p = merged(FONTS, outdir, slug_, w, style)
                if p:
                    out.append(f"@font-face{{font-family:'{name}';font-weight:{w};font-style:{style};src:url('file://{p}');}}")
    return "\n".join(out)


def esc(s):
    return html.escape(s, quote=False)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def md(s):
    """Tiny inline markdown: **bold**, *italic*, `code`."""
    s = esc(s)
    for ch in "→≤≥≈×":
        s = s.replace(ch, f'<span class="arr">{ch}</span>')
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*]+)\*(?!\w)", r"<em>\1</em>", s)
    return s


# ---------------------------------------------------------------- block builders
def P(*paras):
    return [("p", x) for x in paras]

def H(text):
    return ("h3", text)

def L(*items):
    return ("ul", list(items))

def OL(*items):
    return ("ol", list(items))

def CODE(text, lang="css"):
    return ("code", text, lang)

def TIP(text, label="Tip"):
    return ("tip", text, label)

def NOW(text):
    """A '2026 update' callout."""
    return ("tip", text, "2026 update")

def FIG(html_, caption=None):
    return ("fig", html_, caption)

def TABLE(head, rows, cls=""):
    return ("table", head, rows, cls)

def BREAK():
    return ("break",)

def RAW(h):
    return ("html", h)

def INCODE(*parts, title="In code"):
    """Labelled code blocks: INCODE(("CSS", code), ("Tailwind", code, "html"))."""
    return ("incode", title, parts)

def QUICK(*items, title="Quick check"):
    return ("quick", title, list(items))

def SEE(text):
    """A small 'in practice' note with a real-world scenario."""
    return ("tip", text, "In practice")


def mk(n, dark=False):
    """Numbered annotation marker to drop inside a mock."""
    return f'<span class="mk{" mk-d" if dark else ""}">{n}</span>'


def ring(html_, radius=7, color="#4338ca", w=2, off=2, style="solid"):
    """Focus ring that follows the control's rounded corners (WeasyPrint outlines are square)."""
    r = radius + off + w
    return (f'<span style="display:inline-block;vertical-align:middle;border:{w}px {style} {color};'
            f'border-radius:{r}px;padding:{off}px;line-height:0">{html_}</span>')


def pin(html_, n, dark=False, top=-7, right=-7):
    """Wrap a mock element and pin a numbered marker on its top-right corner."""
    return (f'<div style="position:relative">{html_}<span class="mk{" mk-d" if dark else ""}" '
            f'style="position:absolute;top:{top}px;right:{right}px">{n}</span></div>')


def legend(*notes, cols=2):
    return f'<ol class="legend" style="columns:{cols}">' + "".join(f"<li><span class='mk'>{i}</span>{md(t)}</li>" for i, t in enumerate(notes, 1)) + "</ol>"


def trio(cols, caption=None, h=None):
    """Three-step progression: cols = [(label, tone, html), ...]; tone in bad/mid/good/neutral."""
    st = f' style="min-height:{h}"' if h else ""
    inner = "".join(f'<div class="t-col"><div class="tag {tone}">{esc(lab)}</div><div class="stage"{st}>{html_}</div></div>' for lab, tone, html_ in cols)
    return FIG(f'<div class="trio">{inner}</div>', caption)


def anatomy(inner, notes, label=None, caption=None):
    tag = f'<div class="tag neutral">{esc(label)}</div>' if label else ""
    return FIG(f'<div class="solo">{tag}<div class="stage">{inner}</div>{legend(*notes)}</div>', caption)


# ---------------------------------------------------------------- code highlighting
_CSS_TOK = re.compile(r"(/\*.*?\*/)|(&quot;[^&]*?&quot;|\"[^\"\n]*\"|'[^'\n]*')|(?<![\w-])(--?[a-zA-Z][\w-]*|[a-z][a-z-]*)(?=\s*:\s)|(@[a-z-]+)|(-?\d*\.?\d+(?:px|rem|em|ms|s|%|vw|vh|ch|deg|fr|dvh|svh)?\b)", re.S)
_HTML_TOK = re.compile(r"(&lt;!--.*?--&gt;)|(&lt;/?[a-zA-Z][\w-]*)|(\s[a-zA-Z:@-]+)(?==)|(\"[^\"\n]*\")|(/?&gt;)", re.S)
_JS_TOK = re.compile(r"(//[^\n]*|/\*.*?\*/)|(\"[^\"\n]*\"|'[^'\n]*'|`[^`]*`)|\b(const|let|function|return|if|else|await|async|import|from|export|default|new|true|false|null)\b|(-?\d*\.?\d+\b)", re.S)


def highlight(code, lang="css"):
    s = esc(code)
    if lang == "css":
        cls = ("cm", "st", "pr", "at", "nu")
        rx = _CSS_TOK
    elif lang == "html":
        cls = ("cm", "tg", "an", "st", "tg")
        rx = _HTML_TOK
    elif lang in ("js", "ts", "jsx"):
        cls = ("cm", "st", "kw", "nu")
        rx = _JS_TOK
    else:
        return s
    def rep(m):
        for i, g in enumerate(m.groups()):
            if g is not None:
                return f'<span class="{cls[i]}">{g}</span>'
        return m.group(0)
    return rx.sub(rep, s)


def compare(bad, good, bad_label="Before", good_label="After", stacked=False, caption=None, h=None):
    cls = "cmp stacked" if stacked else "cmp"
    st = f' style="min-height:{h}"' if h else ""
    return FIG(f"""<div class="{cls}">
      <div class="cmp-col"><div class="tag bad">{esc(bad_label)}</div><div class="stage"{st}>{bad}</div></div>
      <div class="cmp-col"><div class="tag good">{esc(good_label)}</div><div class="stage"{st}>{good}</div></div>
    </div>""", caption)


def single(inner, label=None, caption=None):
    tag = f'<div class="tag neutral">{esc(label)}</div>' if label else ""
    return FIG(f'<div class="solo">{tag}<div class="stage">{inner}</div></div>', caption)


def window(inner, w=None, title=""):
    style = f' style="width:{w}px"' if w else ""
    return f'<div class="win e3"{style}><div class="win-bar"><i></i><i></i><i></i><span>{esc(title)}</span></div><div class="win-body">{inner}</div></div>'


def phone(inner, bg="#fff", h=None, w=None):
    hs = f"min-height:{h}px;" if h else ""
    ws = f' style="width:{w}px"' if w else ""
    return f'<div class="phone e4"{ws}><div class="phone-body" style="background:{bg};{hs}">{inner}</div></div>'


ICONS = {
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
    "x": '<path d="M7 7l10 10M17 7L7 17" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>',
    "arrow": '<path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
    "search": '<circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M16 16l4.5 4.5" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>',
    "bell": '<path d="M6 16V11a6 6 0 0112 0v5l1.5 2h-15z" fill="currentColor"/><circle cx="12" cy="20.5" r="2" fill="currentColor"/>',
    "star": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.8z" fill="currentColor"/>',
    "heart": '<path d="M12 20s-7.5-4.4-7.5-10A4.3 4.3 0 0112 7.6 4.3 4.3 0 0119.5 10c0 5.6-7.5 10-7.5 10z" fill="currentColor"/>',
    "user": '<circle cx="12" cy="8.5" r="4" fill="currentColor"/><path d="M4 20.5c1.2-4.2 4.3-6 8-6s6.8 1.8 8 6z" fill="currentColor"/>',
    "home": '<path d="M4 11l8-7 8 7v9h-5.5v-6h-5v6H4z" fill="currentColor"/>',
    "chart": '<rect x="4" y="12" width="3.5" height="8" rx="1" fill="currentColor"/><rect x="10.2" y="7" width="3.5" height="13" rx="1" fill="currentColor"/><rect x="16.5" y="4" width="3.5" height="16" rx="1" fill="currentColor"/>',
    "mail": '<rect x="3.5" y="6" width="17" height="12.5" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M4 7l8 6 8-6" fill="none" stroke="currentColor" stroke-width="2"/>',
    "alert": '<path d="M12 3.5l9.5 16.5h-19z" fill="currentColor"/><path d="M12 10v4.5" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/><circle cx="12" cy="17.2" r="1.2" fill="#fff"/>',
    "info": '<circle cx="12" cy="12" r="9" fill="currentColor"/><path d="M12 11v6" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/><circle cx="12" cy="7.8" r="1.3" fill="#fff"/>',
    "plus": '<path d="M12 5v14M5 12h14" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>',
    "sparkle": '<path d="M12 3l1.8 5.4L19 10l-5.2 1.6L12 17l-1.8-5.4L5 10l5.2-1.6z" fill="currentColor"/><path d="M18.5 15.5l.8 2.2 2.2.8-2.2.8-.8 2.2-.8-2.2-2.2-.8 2.2-.8z" fill="currentColor"/>',
    "trash": '<path d="M5 7h14M10 7V5h4v2M7 7l1 13h8l1-13" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
    "box": '<path d="M4 8l8-4 8 4v8l-8 4-8-4z M4 8l8 4 8-4 M12 12v8" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    "dots": '<circle cx="6" cy="12" r="1.8" fill="currentColor"/><circle cx="12" cy="12" r="1.8" fill="currentColor"/><circle cx="18" cy="12" r="1.8" fill="currentColor"/>',
    "card": '<rect x="3" y="6" width="18" height="12" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M3 10h18" stroke="currentColor" stroke-width="2"/>',
    "map": '<path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0113 0c0 5-6.5 11-6.5 11z" fill="currentColor"/><circle cx="12" cy="10" r="2.4" fill="#fff"/>',
    "calendar": '<rect x="4" y="5.5" width="16" height="15" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "pause": '<rect x="6.5" y="5" width="4" height="14" rx="1.2" fill="currentColor"/><rect x="13.5" y="5" width="4" height="14" rx="1.2" fill="currentColor"/>',
    "play": '<path d="M8 5.5v13l11-6.5z" fill="currentColor"/>',
    "close": '<path d="M7 7l10 10M17 7L7 17" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>',
    "refresh": '<path d="M19 12a7 7 0 11-2.1-5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><path d="M19.5 4.5v4.2h-4.2" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
    "settings": '<circle cx="12" cy="12" r="3.2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "lock": '<rect x="5" y="10.5" width="14" height="10" rx="2" fill="currentColor"/><path d="M8 10.5V8a4 4 0 018 0v2.5" fill="none" stroke="currentColor" stroke-width="2"/>',
    "filter": '<path d="M4 6h16M7 12h10M10 18h4" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>',
    "download": '<path d="M12 4v11M7 10.5l5 5 5-5M5 20h14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
    "upload": '<path d="M12 16V5M7 9.5l5-5 5 5M5 20h14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
    "eye": '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="3" fill="currentColor"/>',
    "chev": '<path d="M9 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
    "chevd": '<path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>',
    "cart": '<path d="M3.5 4.5h2.5l2.2 10.5h10l2-7.5H7" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="9.5" cy="19" r="1.6" fill="currentColor"/><circle cx="17" cy="19" r="1.6" fill="currentColor"/>',
    "tag": '<path d="M3.5 12.5V4h8.5l8.5 8.5-8.5 8.5z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><circle cx="8" cy="8.5" r="1.6" fill="currentColor"/>',
    "clock": '<circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 7.5V12l3 2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "globe": '<circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M3.5 12h17M12 3.5c2.5 2.6 2.5 14.4 0 17M12 3.5c-2.5 2.6-2.5 14.4 0 17" fill="none" stroke="currentColor" stroke-width="1.6"/>',
    "bolt": '<path d="M13 2.5L5 13.5h6l-1 8 8-11h-6z" fill="currentColor"/>',
    "shield": '<path d="M12 3l7.5 3v5.5c0 4.5-3.2 8-7.5 9.5-4.3-1.5-7.5-5-7.5-9.5V6z" fill="currentColor"/>',
    "image": '<rect x="3.5" y="5" width="17" height="14" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="9" cy="10" r="1.8" fill="currentColor"/><path d="M4 17l5-4.5 4 3.5 3-2.5 4 3.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
    "file": '<path d="M6 3.5h8l4 4v13H6z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M14 3.5v4h4M9 13h6M9 16.5h6" stroke="currentColor" stroke-width="1.8"/>',
    "msg": '<path d="M4 5.5h16v10.5H9.5L5 20v-4H4z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
    "send": '<path d="M4 12l16-7.5-5.5 16-3-6.5z" fill="currentColor"/>',
    "mic": '<rect x="9" y="3.5" width="6" height="11" rx="3" fill="currentColor"/><path d="M6 11.5a6 6 0 0012 0M12 17.5v3" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "bed": '<path d="M3 18V7M3 13.5h18V18M21 13.5V11a2.5 2.5 0 00-2.5-2.5H11v5" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><circle cx="7" cy="10.5" r="1.8" fill="currentColor"/>',
    "bath": '<path d="M4 12h16v2.5a4.5 4.5 0 01-4.5 4.5h-7A4.5 4.5 0 014 14.5zM6.5 12V6a2 2 0 014 0" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
    "area": '<rect x="4" y="4" width="16" height="16" rx="1.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M4 9h5V4M20 15h-5v5" fill="none" stroke="currentColor" stroke-width="1.6"/>',
    "wallet": '<rect x="3.5" y="6" width="17" height="13" rx="2.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15 12.5h5.5" stroke="currentColor" stroke-width="2"/><circle cx="16" cy="12.5" r="1.3" fill="currentColor"/>',
    "up": '<path d="M12 19V6M6.5 11.5L12 6l5.5 5.5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
    "down": '<path d="M12 5v13M6.5 12.5L12 18l5.5-5.5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
    "edit": '<path d="M5 19l1-4L16 5l3 3L9 18z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
    "copy": '<rect x="8" y="8" width="11.5" height="11.5" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5 15.5V5.5a1 1 0 011-1h10" fill="none" stroke="currentColor" stroke-width="2"/>',
    "link": '<path d="M10 14a4 4 0 005.7 0l3-3a4 4 0 00-5.7-5.7l-1.2 1.2M14 10a4 4 0 00-5.7 0l-3 3a4 4 0 005.7 5.7l1.2-1.2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "sun": '<circle cx="12" cy="12" r="4" fill="currentColor"/><path d="M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "moon": '<path d="M19 14.5A7.5 7.5 0 019.5 5a7.5 7.5 0 109.5 9.5z" fill="currentColor"/>',
    "grid": '<rect x="4" y="4" width="7" height="7" rx="1.5" fill="currentColor"/><rect x="13" y="4" width="7" height="7" rx="1.5" fill="currentColor"/><rect x="4" y="13" width="7" height="7" rx="1.5" fill="currentColor"/><rect x="13" y="13" width="7" height="7" rx="1.5" fill="currentColor"/>',
    "list": '<path d="M9 7h11M9 12h11M9 17h11" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><circle cx="5" cy="7" r="1.4" fill="currentColor"/><circle cx="5" cy="12" r="1.4" fill="currentColor"/><circle cx="5" cy="17" r="1.4" fill="currentColor"/>',
    "folder": '<path d="M3.5 6.5a1.5 1.5 0 011.5-1.5h4.5l2 2.5H19a1.5 1.5 0 011.5 1.5v8.5A1.5 1.5 0 0119 19H5a1.5 1.5 0 01-1.5-1.5z" fill="currentColor"/>',
    "users": '<circle cx="9" cy="8.5" r="3.5" fill="currentColor"/><path d="M2.5 19.5c.8-3.6 3.4-5.3 6.5-5.3s5.7 1.7 6.5 5.3z" fill="currentColor"/><circle cx="17" cy="9" r="2.7" fill="currentColor" opacity=".6"/><path d="M15.5 14.4c2.6-.4 5 1 5.9 5.1h-4" fill="currentColor" opacity=".6"/>',
    "pin": '<path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0113 0c0 5-6.5 11-6.5 11z" fill="currentColor"/><circle cx="12" cy="10" r="2.4" fill="#fff"/>'
}


ICONS.update({
    "bold": '<path d="M7 5h6a3.5 3.5 0 0 1 0 7H7zM7 12h7a3.5 3.5 0 0 1 0 7H7z" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/>',
    "italic": '<path d="M10 5h8M6 19h8M14 5l-4 14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "underline": '<path d="M7 4v7a5 5 0 0 0 10 0V4M5 20h14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "align": '<path d="M4 6h16M4 10h10M4 14h16M4 18h10" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "quote": '<path d="M7 7h4v5c0 3-1.5 5-4 5M14 7h4v5c0 3-1.5 5-4 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
    "code": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
    "phone": '<rect x="7" y="3" width="10" height="18" rx="2.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M11 18h2" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "palette": '<path d="M12 3a9 9 0 1 0 0 18c1.2 0 1.8-.8 1.8-1.7 0-1.3-1-1.6-1-2.6 0-.9.7-1.6 1.6-1.6H17a4 4 0 0 0 4-4C21 6.6 17 3 12 3z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="7.5" cy="11" r="1.3" fill="currentColor"/><circle cx="10" cy="7" r="1.3" fill="currentColor"/><circle cx="15" cy="7" r="1.3" fill="currentColor"/>',
    "type": '<path d="M5 7V5h14v2M12 5v14M9 19h6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
    "layers": '<path d="M12 3l9 5-9 5-9-5 9-5zM3 13l9 5 9-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
    "box3": '<rect x="4" y="4" width="16" height="16" rx="3" fill="none" stroke="currentColor" stroke-width="2"/>',
})

def icon(name, size=18, color="currentColor", cls=""):
    cs = "" if color in ("currentColor", "inherit", None) else f"color:{color};"
    return f'<svg class="icon {cls}" width="{size}" height="{size}" viewBox="0 0 24 24" style="{cs}width:{size}px;height:{size}px">{ICONS[name]}</svg>'


def ibox(name, bg, fg, size=36, isz=18, radius=9):
    return f'<span class="icon-box" style="background:{bg};color:{fg};width:{size}px;height:{size}px;border-radius:{radius}px">{icon(name, isz, fg)}</span>'


# ---------------------------------------------------------------- SVG helpers
def bezier_svg(p1x, p1y, p2x, p2y, label, w=180, h=150, color="#4f46e5"):
    pad = 16
    W, Hh = w - 2 * pad, h - 2 * pad - 14
    def X(x): return pad + x * W
    def Y(y): return pad + (1 - y) * Hh
    path = f"M{X(0)},{Y(0)} C{X(p1x)},{Y(p1y)} {X(p2x)},{Y(p2y)} {X(1)},{Y(1)}"
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" class="curve">
<rect x="{pad}" y="{pad}" width="{W}" height="{Hh}" fill="none" stroke="#e2e8f0"/>
<line x1="{X(0)}" y1="{Y(0)}" x2="{X(p1x)}" y2="{Y(p1y)}" stroke="#cbd5e1" stroke-dasharray="3 3"/>
<line x1="{X(1)}" y1="{Y(1)}" x2="{X(p2x)}" y2="{Y(p2y)}" stroke="#cbd5e1" stroke-dasharray="3 3"/>
<path d="{path}" fill="none" stroke="{color}" stroke-width="3" stroke-linecap="round"/>
<circle cx="{X(p1x)}" cy="{Y(p1y)}" r="3.5" fill="{color}"/><circle cx="{X(p2x)}" cy="{Y(p2y)}" r="3.5" fill="{color}"/>
<text x="{w/2}" y="{h-6}" text-anchor="middle" font-size="11" font-family="JetBrains Mono" fill="#334155">{esc(label)}</text></svg>'''


def spring_svg(zeta, label, w=180, h=150, color="#4f46e5"):
    pad = 16
    W, Hh = w - 2 * pad, h - 2 * pad - 14
    pts = []
    wn = 12.0
    for i in range(121):
        t = i / 120
        if zeta < 1:
            wd = wn * math.sqrt(1 - zeta ** 2)
            y = 1 - math.exp(-zeta * wn * t) * (math.cos(wd * t) + zeta * wn / wd * math.sin(wd * t))
        else:
            y = 1 - math.exp(-wn * t) * (1 + wn * t)
        pts.append((pad + t * W, pad + (1 - y / 1.35) * Hh))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    target = pad + (1 - 1 / 1.35) * Hh
    return f'''<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" class="curve">
<rect x="{pad}" y="{pad}" width="{W}" height="{Hh}" fill="none" stroke="#e2e8f0"/>
<line x1="{pad}" y1="{target}" x2="{pad+W}" y2="{target}" stroke="#cbd5e1" stroke-dasharray="3 3"/>
<path d="{d}" fill="none" stroke="{color}" stroke-width="3" stroke-linecap="round"/>
<text x="{w/2}" y="{h-6}" text-anchor="middle" font-size="11" font-family="JetBrains Mono" fill="#334155">{esc(label)}</text></svg>'''


def timeline_svg(items, total, w=620):
    """items: list of (label, start_ms, dur_ms, color)."""
    rowh = 30
    h = 30 + rowh * len(items) + 24
    left = 150
    W = w - left - 20
    s = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" class="curve">']
    step = 100 if total <= 1000 else 200
    for k in range(0, total + 1, step):
        x = left + k / total * W
        s.append(f'<line x1="{x}" y1="20" x2="{x}" y2="{h-24}" stroke="#eef2f7"/>')
        s.append(f'<text x="{x}" y="{h-8}" font-size="10" text-anchor="middle" font-family="JetBrains Mono" fill="#64748b">{k}ms</text>')
    for i, (lab, st, du, col) in enumerate(items):
        y = 26 + i * rowh
        s.append(f'<text x="{left-10}" y="{y+14}" font-size="12" text-anchor="end" font-family="Inter" fill="#0f172a">{esc(lab)}</text>')
        s.append(f'<rect x="{left + st/total*W:.1f}" y="{y}" width="{du/total*W:.1f}" height="20" rx="5" fill="{col}"/>')
    s.append("</svg>")
    return "".join(s)


# ---------------------------------------------------------------- color math (OKLCH <-> sRGB, WCAG contrast)
def _lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def _gam(c):
    c = max(0.0, min(1.0, c))
    return 255 * (12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055)

def hex_rgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def luminance(h):
    r, g, b = (_lin(c) for c in hex_rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)

def hex_to_oklch(h):
    r, g, b = (_lin(c) for c in hex_rgb(h))
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l, m, s = (x ** (1 / 3) for x in (l, m, s))
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    A = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    B = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    C = math.hypot(A, B)
    H = math.degrees(math.atan2(B, A)) % 360
    return L, C, H

def oklch_to_hex(L, C, H):
    a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    r = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    bb = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    return "#%02x%02x%02x" % tuple(round(_gam(x)) for x in (r, g, bb))

def oklch_str(h):
    L, C, H = hex_to_oklch(h)
    return f"oklch({L*100:.1f}% {C:.3f} {H:.0f})"


def css_wrap(code, limit=82):
    """Expand CSS rules that have an over-long line into one declaration per line."""
    lines = code.split("\n")
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if "{" in ln and not ln.strip().startswith(("/*", "@media", "@container", "@supports", "@layer", "@theme")) or (
                "{" in ln and ln.strip().startswith("@theme")):
            # collect until braces balance
            j, depth, buf = i, 0, []
            while j < len(lines):
                buf.append(lines[j])
                depth += lines[j].count("{") - lines[j].count("}")
                if depth <= 0:
                    break
                j += 1
            if any(len(x) > limit for x in buf) and depth == 0 and sum(x.count("{") for x in buf) == 1:
                text = " ".join(x.strip() for x in buf)
                ind = ln[:len(ln) - len(ln.lstrip())]
                sel, rest = text.split("{", 1)
                body, tail = rest.rsplit("}", 1)
                com = ""
                if "/*" in sel:
                    sel, c = sel.split("/*", 1)
                    com = " /*" + c
                tail = tail.strip()
                if tail:
                    com += " " + tail
                decls = []
                for part in re.findall(r"(/\*.*?\*/|[^;]+;?)", body):
                    part = part.strip()
                    if part:
                        if part.startswith("/*") and decls:
                            decls[-1] += " " + part
                        else:
                            decls.append(part if part.endswith(";") or part.startswith("/*") else part + ";")
                out.append(f"{ind}{sel.strip()} {{{com}")
                out.extend(f"{ind}  {d}" for d in decls)
                out.append(f"{ind}}}")
                i = j + 1
                continue
        out.append(ln)
        i += 1
    return "\n".join(out)
