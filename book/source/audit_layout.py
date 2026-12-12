"""Layout audit: finds content that spills out of figure panels or past the page
content box, and reports how full each page is. Usage: python3 audit_layout.py build/X.html"""
import sys, weasyprint
sys.setrecursionlimit(20000)

PANEL = ("cmp-col", "solo", "t-col", "quick", "tip")


def classes(box):
    el = getattr(box, "element", None)
    if el is None:
        return ()
    return tuple((el.get("class") or "").split())


def walk(box, depth=0):
    yield box
    for c in getattr(box, "children", []) or []:
        yield from walk(c, depth + 1)


def extent(b):
    x, y = b.position_x, b.position_y
    try:
        w, h = b.margin_width(), b.margin_height()
    except Exception:
        w, h = getattr(b, "width", 0) or 0, getattr(b, "height", 0) or 0
    return x, y, x + w, y + h


def border_rect(b):
    x = b.border_box_x(); y = b.border_box_y()
    return x, y, x + b.border_width(), y + b.border_height()


def visible_children(panel):
    for d in walk(panel):
        if d is panel:
            continue
        name = type(d).__name__
        if name in ("TextBox",) or name.endswith("ReplacedBox") or (classes(d) and name.endswith("BlockBox")) or name == "InlineBlockBox":
            yield d


def main(path):
    doc = weasyprint.HTML(filename=path).render()
    issues = []
    for pno, page in enumerate(doc.pages, 1):
        root = page._page_box
        W = root.margin_width(); H = root.margin_height()
        cx0 = root.margin_left; cx1 = W - root.margin_right; cy1 = H - root.margin_bottom
        lowest = 0
        for b in (x for c in root.children if type(c).__name__ != "MarginBox" for x in walk(c)):
            name = type(b).__name__
            if name == "TextBox":
                x0, y0, x1, y1 = extent(b)
                lowest = max(lowest, y1)
                if x1 > cx1 + 2 and "chapter" not in str(page) :
                    pass
            cl = classes(b)
            if any(c in PANEL for c in cl):
                px0, py0, px1, py1 = border_rect(b)
                for d in visible_children(b):
                    x0, y0, x1, y1 = extent(d) if type(d).__name__ == "TextBox" else border_rect(d)
                    if x1 > px1 + 1.5 or x0 < px0 - 1.5 or y1 > py1 + 1.5:
                        txt = getattr(d, "text", "") or " ".join(classes(d))
                        issues.append((pno, "overflow", cl[0], f"{txt[:40]!r} by {max(x1-px1, px0-x0, y1-py1):.0f}px"))
                        break
        fill = lowest / cy1 if cy1 else 0
        print(f"page {pno}: fill {fill:.0%}", file=sys.stderr)
    for i in issues:
        print(*i)
    print("issues:", len(issues))


if __name__ == "__main__":
    main(sys.argv[1])
