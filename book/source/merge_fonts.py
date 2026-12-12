"""Merge @fontsource subset files (latin, latin-ext, vietnamese) into one TTF per weight.

WeasyPrint does not honour unicode-range across several @font-face rules of the
same family, so Vietnamese diacritics need a single complete font file.
"""
import os
from fontTools.ttLib import TTFont
from fontTools.merge import Merger

SUBSETS = ("latin", "latin-ext", "vietnamese")


def merged(fonts_dir, out_dir, slug, weight, style="normal"):
    out = os.path.join(out_dir, f"{slug}-{weight}-{style}.ttf")
    if os.path.exists(out):
        return out
    srcs = [os.path.join(fonts_dir, slug, "files", f"{slug}-{s}-{weight}-{style}.woff2") for s in SUBSETS]
    srcs = [s for s in srcs if os.path.exists(s)]
    if not srcs:
        return None
    os.makedirs(out_dir, exist_ok=True)
    tmp = []
    for i, s in enumerate(srcs):
        f = TTFont(s)
        f.flavor = None
        p = os.path.join(out_dir, f"_tmp{i}.ttf")
        f.save(p)
        tmp.append(p)
    if len(tmp) == 1:
        os.replace(tmp[0], out)
        return out
    m = Merger()
    font = m.merge(tmp)
    font.save(out)
    for p in tmp:
        os.remove(p)
    return out
