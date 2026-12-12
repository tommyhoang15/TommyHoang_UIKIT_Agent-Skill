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
