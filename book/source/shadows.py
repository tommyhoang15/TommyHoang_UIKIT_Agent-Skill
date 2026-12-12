"""Pre-rendered nine-slice shadow images.

WeasyPrint draws CSS blur shadows with visible seams, so the book uses
Gaussian-blurred PNGs (made with Pillow) applied through border-image on a
::before layer. The card area is cut out of each PNG, so the shadow never
covers the element it belongs to.
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageChops

S = 4  # supersampling: image px per CSS px

# elevation tokens: (offset-y, blur, alpha) layers, ink = slate-900
LEVELS = {
    1: [(1, 3, .14), (1, 2, .20)],
    2: [(3, 6, .15), (2, 4, .12)],
    3: [(10, 20, .15), (3, 6, .10)],
    4: [(15, 25, .17), (5, 10, .06)],
    5: [(22, 44, .24)],
    6: [(14, 28, .20)],   # key light only
    7: [(1, 2, .26)],     # ambient (contact) only
    8: [(-10, 20, .22)],  # light from below: wrong
    9: [(12, 24, .26)],   # 'one big soft shadow' (used as a bad example)
}
RADII = [0, 4, 7, 10, 14, 30, 99]


def make(path, layers, radius, color=(15, 23, 42)):
    pad = max(int(b + abs(dy)) for dy, b, a in layers) + 4
    r = min(radius, 40)
    core = 2 * r + 8
    W = H = 2 * pad + core
    out = Image.new("RGBA", (W * S, H * S), color + (0,))
    for dy, b, a in layers:
        m = Image.new("L", (W * S, H * S), 0)
        ImageDraw.Draw(m).rounded_rectangle(
            [pad * S, (pad + dy) * S, (pad + core) * S, (pad + core + dy) * S], r * S, fill=int(255 * a))
        if b:
            m = m.filter(ImageFilter.GaussianBlur(b * S / 2))
        layer = Image.new("RGBA", (W * S, H * S), color + (0,))
        layer.putalpha(m)
        out = Image.alpha_composite(out, layer)
    cut = Image.new("L", (W * S, H * S), 255)
    ImageDraw.Draw(cut).rounded_rectangle([pad * S, pad * S, (pad + core) * S - 1, (pad + core) * S - 1], r * S, fill=0)
    out.putalpha(ImageChops.multiply(out.getchannel("A"), cut))
    out.save(path, optimize=True)
    return pad, pad + r + 2


def css(outdir):
    os.makedirs(outdir, exist_ok=True)
    rules = []
    for lv, layers in LEVELS.items():
        for r in RADII:
            p = os.path.join(outdir, f"e{lv}-r{r}.png")
            pad, sl = make(p, layers, r if r != 99 else 40)
            sel = f".e{lv}.r{r}" if r != 10 else f".e{lv}"
            rules.append(
                f"{sel}{{position:relative}}{sel}::before{{content:'';position:absolute;left:-{pad}px;top:-{pad}px;right:-{pad}px;bottom:-{pad}px;"
                f"border:{sl}px solid transparent;border-image:url('file://{p}') {sl*S} stretch;}}")
    return "\n".join(rules)


# ---------------------------------------------------------------- exact-size shadows
# The nine-slice images above meet at seams that PDF viewers draw as faint lines
# around every card. The build now measures each shadowed element after a first
# layout pass and paints one image of exactly that size, so no slices exist.

import re as _re

SX = 3  # image px per CSS px for exact shadows


def tag(html):
    """Give every element whose class list holds an elevation class (e1..e9) a
    numbered data-sh attribute, so pass two can address it."""
    n = [0]

    def rep(m):
        cls = m.group(1)
        lv = _re.search(r"(?<![\w-])e(\d)(?![\w-])", cls)
        if not lv:
            return m.group(0)
        n[0] += 1
        return f'class="{cls}" data-sh="{n[0]}" data-lv="{lv.group(1)}"'
    return _re.sub(r'class="([^"]*)"', rep, html)


def measure(document):
    """Return {id: (level, w, h, radii, (bt, br, bb, bl))} from a rendered document."""
    found = {}

    def walk(box):
        el = getattr(box, "element", None)
        if el is not None and getattr(box, "element_tag", "") == el.tag and el.get("data-sh") \
                and hasattr(box, "border_top_width"):
            k = int(el.get("data-sh"))
            if k not in found:
                x, y, w, h, *radii = box.rounded_border_box()
                found[k] = (int(el.get("data-lv")), w, h, radii,
                            (box.border_top_width, box.border_right_width,
                             box.border_bottom_width, box.border_left_width))
        for c in getattr(box, "children", []) or []:
            walk(c)
    for p in document.pages:
        walk(p._page_box)
    return found


def _exact(path, layers, w, h, radii, color=(15, 23, 42)):
    pad = max(int(b + abs(dy)) for dy, b, a in layers) + 4
    W, H = w + 2 * pad, h + 2 * pad
    fw, fh = int(round(W * SX)), int(round(H * SX))
    K = SX * 2  # draw at double size, then downsample for smooth edges
    iw, ih = fw * 2, fh * 2
    out = Image.new("RGBA", (iw, ih), color + (0,))

    def rr(draw, dx, dy, fill):
        # rounded rectangle with per-corner radii (tl, tr, br, bl), each (rx, ry)
        x0, y0 = (pad + dx) * K, (pad + dy) * K
        x1, y1 = x0 + w * K, y0 + h * K
        r = [min(max(c[0], c[1]), w / 2, h / 2) * K for c in radii]
        draw.rectangle([x0 + max(r[0], r[3]), y0, x1 - max(r[1], r[2]), y1], fill=fill)
        draw.rectangle([x0, y0 + max(r[0], r[1]), x1, y1 - max(r[2], r[3])], fill=fill)
        for (cx, cy, rad) in ((x0 + r[0], y0 + r[0], r[0]), (x1 - r[1], y0 + r[1], r[1]),
                              (x1 - r[2], y1 - r[2], r[2]), (x0 + r[3], y1 - r[3], r[3])):
            if rad > 0:
                draw.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=fill)

    for dy, b, a in layers:
        m = Image.new("L", (iw, ih), 0)
        rr(ImageDraw.Draw(m), 0, dy, int(255 * a))
        if b:
            m = m.filter(ImageFilter.GaussianBlur(b * K / 2))
        layer = Image.new("RGBA", (iw, ih), color + (0,))
        layer.putalpha(m)
        out = Image.alpha_composite(out, layer)
    cut = Image.new("L", (iw, ih), 0)
    rr(ImageDraw.Draw(cut), 0, 0, 255)
    cut = ImageChops.invert(cut)
    out.putalpha(ImageChops.multiply(out.getchannel("A"), cut))
    out = out.resize((fw, fh), Image.LANCZOS)
    out.save(path, optimize=True)
    return pad


def exact_css(found, outdir):
    os.makedirs(outdir, exist_ok=True)
    rules, cache = [], {}
    for k, (lv, w, h, radii, bw) in sorted(found.items()):
        key = (lv, round(w, 1), round(h, 1), tuple(tuple(round(v, 1) for v in c) for c in radii))
        if key not in cache:
            p = os.path.join(outdir, f"x{len(cache):03d}.png")
            pad = _exact(p, LEVELS[lv], w, h, radii)
            cache[key] = (p, pad)
        p, pad = cache[key]
        bt, br, bb, bl = bw
        rules.append(
            f'[data-sh="{k}"]{{position:relative}}'
            f'[data-sh="{k}"]::before{{content:"";position:absolute;left:{-pad - bl:.3f}px;top:{-pad - bt:.3f}px;'
            f'width:{w + 2 * pad:.3f}px;height:{h + 2 * pad:.3f}px;'
            f"background:url('file://{p}') no-repeat 0 0;background-size:100% 100%;}}")
    return "\n".join(rules)
