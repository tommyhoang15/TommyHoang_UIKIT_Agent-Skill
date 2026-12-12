"""Stricter layout audit for the mock UIs inside figures.

1. Containment: a child box that sticks out of its parent's content box by more
   than 1px (unless the child is absolutely positioned or the parent is a
   decorative wrapper) is reported. This catches chips spilling past a card's
   padding, labels wider than a pill, and so on.
2. Alignment: inside a flex row with align-items:center, every item's vertical
   centre should match the row's centre.
3. Splits: any bordered or rounded box that was cut by a page break.
Usage: python3 audit_ui.py build/UI-Refactor-Playbook-2026.html
"""
import sys, weasyprint


def kids(b):
    return getattr(b, "children", None) or []


def walk(b, parents=()):
    yield b, parents
    for c in kids(b):
        yield from walk(c, parents + (b,))


def cls(b):
    el = getattr(b, "element", None)
    return (el.get("class") or "") if el is not None else ""


def in_figure(parents):
    return any(("stage" in cls(p).split()) or ("mock" in cls(p).split()) for p in parents)


def text(b, n=28):
    t = " ".join(x.text for x, _ in walk(b) if type(x).__name__ == "TextBox")
    return ('"' + " ".join(t.split())[:n] + '"') if t.strip() else ""


def boxy(b):
    return hasattr(b, "border_width") and hasattr(b, "padding_left")


def main(path):
    doc = weasyprint.HTML(filename=path).render()
    out = []
    for pno, page in enumerate(doc.pages, 1):
        for b, parents in walk(page._page_box):
            if not boxy(b) or not parents:
                continue
            name = type(b).__name__
            st = b.style
            # 3. split boxes
            if getattr(b, "remove_decoration_sides", None) and (
                    st["border_top_width"] or st["border_top_left_radius"][0].value) and in_figure(parents + (b,)):
                out.append((pno, "split", cls(b)[:40], ""))
            if not in_figure(parents) or name in ("LineBox", "TextBox"):
                continue
            if st["position"] in ("absolute", "fixed") or b.is_floated():
                continue
            p = parents[-1]
            # walk up past line boxes / inline boxes to the block container
            k = len(parents) - 1
            while k > 0 and type(parents[k]).__name__ in ("LineBox", "InlineBox"):
                k -= 1
            p = parents[k]
            if not boxy(p) or p.style["overflow"] == "hidden":
                continue
            px0 = p.content_box_x(); px1 = px0 + p.width
            bx0 = b.border_box_x(); bx1 = bx0 + b.border_width()
            ml = b.margin_left if isinstance(b.margin_left, (int, float)) else 0
            if (bx1 > px1 + 1.0 or bx0 < px0 - 1.0) and ml >= 0 and (b.margin_right or 0) >= 0:
                out.append((pno, "overflow", cls(b)[:40] or name, f"{max(bx1 - px1, px0 - bx0):.1f}px out of [{cls(p)[:30]}] {text(b)}"))
            # 2. vertical centring inside flex rows
            if p.style["display"] == ("block", "flex") or "flex" in str(p.style["display"]):
                if p.style["align_items"] == ("center",) and p.style["flex_direction"] == "row":
                    pc = p.content_box_y() + p.height / 2
                    bc = b.border_box_y() + b.border_height() / 2
                    if abs(pc - bc) > 1.2 and b.border_height() < p.height - 1:
                        out.append((pno, "off-centre", cls(b)[:40] or name, f"{bc - pc:+.1f}px in [{cls(p)[:30]}] {text(b)}"))
    seen = set()
    for o in out:
        if o in seen:
            continue
        seen.add(o)
        print(*o)
    print("issues:", len(seen))


if __name__ == "__main__":
    main(sys.argv[1])
