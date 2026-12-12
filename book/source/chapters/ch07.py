from lib import *

def _scene(w=240, h=150, extra=""):
    # A busy, high-contrast "photo" made of shapes, to test text legibility.
    return (f'<div class="photo" style="width:{w}px;height:{h}px;background:linear-gradient(180deg,#bae6fd 0%,#fef3c7 55%,#a3a3a3 56%,#404040 100%)">'
            '<div style="position:absolute;left:10px;bottom:34px;width:40px;height:80px;background:#f8fafc"></div>'
            '<div style="position:absolute;left:56px;bottom:34px;width:34px;height:110px;background:#1e293b"></div>'
            '<div style="position:absolute;left:96px;bottom:34px;width:50px;height:64px;background:#fde68a"></div>'
            '<div style="position:absolute;left:152px;bottom:34px;width:30px;height:96px;background:#f1f5f9"></div>'
            '<div style="position:absolute;left:188px;bottom:34px;width:44px;height:72px;background:#0f172a"></div>'
            f'{extra}</div>')

def _caption(color="#fff", shadow="none", bg="transparent"):
    return (f'<div style="position:absolute;left:12px;right:12px;bottom:12px;color:{color};text-shadow:{shadow};background:{bg};padding:4px 0">'
            '<div class="w7 t-lg">Riverside Tower</div><div class="t-sm">From $420k · Ready 2027</div></div>')

CHAPTER = {
    "n": 7, "title": "Working with Images", "color": "#9a3412",
    "lead": "A beautiful layout can be ruined by one poor photo or one unreadable caption. Treat images as part of the design system: sized, cropped and tested like everything else.",
    "principles": [
        {"title": "Start with good images", "blocks": [
            P("No amount of spacing or typography will rescue a design built around low-quality photography. Bad images make a product look cheap faster than any other mistake, and they're much harder to fix later than a color or a font."),
            L("**Budget for real photography** when the product is visual: real estate, food, hospitality, retail. Your own photos of the actual product beat any stock image.",
              "**Use high-quality stock** when you can't shoot. Pick a consistent set: the same light, palette and mood across the whole product.",
              "**Never design with placeholders you plan to swap later.** Grey boxes hide problems: a layout that works with a calm placeholder may collapse under a busy real photo."),
            TIP("Decide on an image style the way you decide on a palette: light or dark, warm or cool, people or no people, close-up or wide. Write it down so the next image fits."),
        ]},
        {"title": "Make text on images reliably readable", "blocks": [
            P("Photos have bright and dark areas, so text placed on top will be readable in one spot and unreadable in another. You need to reduce the image's dynamic range under the text. In rough order from least to most intrusive:"),
            compare('<div class="ui">' + _scene(extra=_caption()) + '</div>',
                    '<div class="ui">' + _scene(extra='<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,23,42,0) 30%,rgba(15,23,42,.78) 100%)"></div>' + _caption()) + '</div>',
                    "Text straight on the photo", "Gradient overlay"),
            OL("**Add an overlay.** A semi-transparent dark layer (for light text) or light layer (for dark text). A gradient that's only dark where the text sits keeps most of the photo intact.",
               "**Lower the image's contrast** and adjust brightness, so no part of it is as bright or as dark as the text.",
               "**Colorize it.** Desaturate the photo and tint it with one brand color. Very reliable, and a strong stylistic choice.",
               "**Add a soft text shadow:** large blur, no offset, low opacity. It only darkens the area right around the letters."),
        ]},
        {"title": "Everything has an intended size", "blocks": [
            P("Assets are drawn for a particular size, and they don't survive being scaled far beyond it."),
            L("**Icons** designed for 16–24px look clumsy at 64px; the details are too coarse. If you need a large icon, put a small icon inside a colored shape instead of scaling it up.",
              "**Screenshots** scaled down to fit a marketing page turn 14px text into 3px noise. Take the screenshot at a smaller layout, crop to the part that matters, or draw a simplified illustration of the interface.",
              "**Favicons and app icons** are not shrunken logos. Redraw a simplified mark for 16–32px."),
            compare('<div class="ui row" style="gap:14px">' + icon("chart", 64, "#475569") + icon("bell", 64, "#475569") + '</div>',
                    '<div class="ui row" style="gap:14px">' + ibox("chart", "#e0e7ff", "#4338ca", 64, 26, 16) + ibox("bell", "#ccfbf1", "#0f766e", 64, 26, 16) + '</div>',
                    "Small icon scaled up", "Small icon in a shape"),
        ]},
        {"title": "Plan for images people upload", "blocks": [
            P("When users supply the images, you control nothing about their size, aspect ratio, color or quality. Design the container, not the content."),
            L("**Fix the frame.** Give avatars, thumbnails and cards a set aspect ratio and crop the image to fill it with `object-fit: cover`.",
              "**Prevent bleed.** An image whose background matches yours (a white product photo on a white card) loses its edges. Add a subtle inner shadow such as `box-shadow: inset 0 0 0 1px rgb(0 0 0 / .08)`; a normal border clashes with the image's own colors.",
              "**Handle the missing case.** A fallback avatar with initials or a neutral placeholder illustration, never a broken-image icon."),
            single('<div class="ui row" style="gap:14px">' + "".join(f'<div style="width:96px"><div class="photo" style="height:72px;background:{bg};box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)"></div><div class="t-xs c6" style="margin-top:4px">{t}</div></div>' for bg, t in (("linear-gradient(135deg,#fecaca,#f87171)", "Cover, 4:3"), ("#ffffff", "White photo + inset"), ("linear-gradient(135deg,#bbf7d0,#22c55e)", "Cover, 4:3"))) + '<div style="width:96px"><div style="height:72px;border-radius:8px;background:#e0e7ff;color:#4338ca;font-weight:700;font-size:22px;text-align:center;line-height:72px">MK</div><div class="t-xs c6" style="margin-top:4px">Missing: fallback</div></div></div>', "Fixed frames for unpredictable uploads"),
        ]},
        {"title": "Ship modern image formats", "new": True, "blocks": [
            P("Images are usually the heaviest thing on the page, and the layout shift they cause while loading is one of the most visible signs of an unpolished product. Both problems are solved in 2026."),
            L("**AVIF first, WebP as fallback**, served through `<picture>` with `srcset` and `sizes`, so each device downloads the size it needs.",
              "**Always reserve space:** set `width` and `height` attributes or `aspect-ratio` so the layout doesn't jump when the image arrives (Cumulative Layout Shift).",
              "**Lazy-load below the fold** with `loading=\"lazy\"`, and mark the hero image as high priority."),
            CODE("""<picture>
  <source type="image/avif" srcset="tower-800.avif 800w, tower-1600.avif 1600w">
  <source type="image/webp" srcset="tower-800.webp 800w, tower-1600.webp 1600w">
  <img src="tower-800.jpg" alt="Riverside Tower at dusk"
       width="1600" height="1000" sizes="(min-width: 960px) 50vw, 100vw"
       fetchpriority="high">
</picture>""", "html"),
        ]},
        {"title": "Use AI imagery honestly", "new": True, "blocks": [
            P("Generated images are now part of everyday design work: illustrations, mood boards, empty states, marketing visuals and fast mockups. They save time, and they bring two new responsibilities."),
            H("Keep a consistent look"),
            P("A set of AI images made with different prompts looks like clip art from five sources. Fix a style reference and prompt template, reuse it for the whole set, and check the usual failure points: hands, text inside the image, and repeated details."),
            H("Don't fake reality"),
            P("Never use a generated image where people will assume it's a photo of the real thing: an apartment they might buy, a product they'll receive, a person who gives a testimonial. That's a trust problem and, increasingly, a legal one."),
            TIP("Visible trust is a 2026 pattern: label generated or edited media where it matters, and show provenance (for example Content Credentials) when your platform supports it."),
        ]},
        {"title": "Video and 360° need controls", "new": True, "blocks": [
            P("Background video, product loops and 360° tours are common on landing pages and real-estate sites. They're powerful and easy to get wrong."),
            L("**Compress hard** and provide a sharp poster frame; many visitors will only ever see the poster.",
              "**No sound on autoplay**, and a visible pause button for anything that moves for more than five seconds (WCAG 2.2.2).",
              "**Respect reduced motion:** don't autoplay when `prefers-reduced-motion: reduce` is set; show the poster and a play button instead.",
              "**For 360° and 3D:** show a loading state with progress, keep controls large enough for thumbs, and always give an obvious way out."),
            single('<div class="ui" style="width:360px;position:relative"><div class="photo" style="height:170px;background:linear-gradient(135deg,#0f172a,#334155 50%,#0e7490)"></div><div style="position:absolute;left:12px;bottom:12px;right:12px" class="row between"><span class="btn btn-sm" style="background:rgba(255,255,255,.92);color:#0f172a">' + icon("pause", 12, "#0f172a") + ' Pause</span><span class="badge" style="background:rgba(15,23,42,.7);color:#fff">360° · drag to look around</span></div><div style="position:absolute;right:12px;top:12px"><span class="btn btn-sm" style="background:rgba(255,255,255,.92);color:#0f172a">' + icon("x", 12, "#0f172a") + ' Exit tour</span></div></div>', "Visible pause and exit"),
        ]},
    ],
}
