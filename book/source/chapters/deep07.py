from lib import *
from kit import *


def _ph(h, w, grad, inner="", r=8):
    return f'<div class="photo" style="position:relative;width:{w}px;height:{h}px;background:{grad};border-radius:{r}px;overflow:hidden">{inner}</div>'


ROOM = "linear-gradient(180deg,#f5f5f4 0,#e7e5e4 58%,#a8a29e 59%,#78716c 100%)"
DIM = "linear-gradient(180deg,#57534e 0,#44403c 58%,#292524 59%,#1c1917 100%)"


def _room(w, h, grad=ROOM, dim=False):
    sofa = "#64748b" if not dim else "#334155"
    win = "#bae6fd" if not dim else "#475569"
    return _ph(h, w, grad, f'<div style="position:absolute;left:12%;top:14%;width:28%;height:36%;background:{win};border:3px solid #fff"></div>'
               f'<div style="position:absolute;left:46%;bottom:20%;width:44%;height:22%;background:{sofa};border-radius:6px 6px 2px 2px"></div>'
               f'<div style="position:absolute;left:52%;bottom:38%;width:10%;height:10%;background:#fbbf24;border-radius:3px"></div>')


def _isz(items):
    top = "".join(f'<td style="height:62px;vertical-align:middle;text-align:center;padding:0 12px"><div style="display:inline-block">{el}</div></td>' for el, _ in items)
    bot = "".join(f'<td class="t-xs c5" style="text-align:center;padding:6px 12px 0;white-space:nowrap">{cap}</td>' for _, cap in items)
    return f'<div class="ui"><table style="border-collapse:collapse;margin:0 auto"><tr>{top}</tr><tr>{bot}</tr></table></div>'


EXTRA = {
"Start with good images": [
    H("One listing, two photo sets"),
    P("The listing data is identical in both cards. The left uses a dim phone photo; the right uses a bright, level, wide shot taken at the right time of day. In listing products, the photo is the product."),
    compare('<div class="ui card" style="width:210px;padding:0;overflow:hidden">' + _room(210, 110, DIM, True) + '<div style="padding:8px 10px"><div class="w7" style="font-size:12px">2BR · Masteri Thảo Điền</div><div class="c5" style="font-size:10px">₫5.8B · 72 m² · 18th floor</div></div></div>',
            '<div class="ui card" style="width:210px;padding:0;overflow:hidden">' + _room(210, 110) + '<div style="padding:8px 10px"><div class="w7" style="font-size:12px">2BR · Masteri Thảo Điền</div><div class="c5" style="font-size:10px">₫5.8B · 72 m² · 18th floor</div></div></div>',
            "Dim, tilted phone photo", "Daylight, level, wide"),
    TABLE(["Need", "Good source", "Watch out for"],
          [["Product and listing photos", "Shot for the product, with a brief", "Mixed lighting and angles across items"],
           ["Marketing heroes", "Licensed stock or commissioned", "Generic 'team smiling at laptop'"],
           ["Empty states, onboarding", "Illustration in your style", "Mixing 3 illustration styles"],
           ["People in the product", "Real users, with consent", "Faces that look AI-generated"]]),
    INCODE(("Brief", """Photo brief: apartment listings
- Daylight, 10:00–15:00, all lights on, curtains open
- Camera at 1.4 m, verticals straight (no tilt), 16–24 mm
- Order: living room, kitchen, master bedroom, bath, view
- Export 2400 px long edge, sRGB, no filters or text""", "js"),),
    QUICK("Is there a written brief for photos shot for the product?",
          "Do images on one screen share lighting, angle and style?",
          "Are placeholder stock photos replaced before launch?"),
],
"Make text on images reliably readable": [
    H("Four techniques, side by side"),
    P("The same busy photo with the same white caption, treated four ways. Each passes; each changes the photo differently. Pick the lightest touch that holds contrast across every image the slot will ever show."),
    single('<div class="ui" style="display:grid;grid-template-columns:1fr 1fr;gap:10px;width:440px">' + "".join(
        f'<div><div style="position:relative">{_room(214, 96)}<div style="position:absolute;inset:0;border-radius:8px;{ov}"></div><div style="position:absolute;left:10px;bottom:8px;color:#fff;{ts}"><div class="w7" style="font-size:12px">Thảo Điền 2BR</div><div style="font-size:9.5px">₫5.8B · 72 m²</div></div></div><div class="t-xs c5" style="margin-top:4px">{lab}</div></div>'
        for ov, ts, lab in [("background:linear-gradient(180deg,rgba(15,23,42,0) 35%,rgba(15,23,42,.78))", "", "1 · Bottom gradient"),
                            ("background:rgba(15,23,42,.45)", "", "2 · Even dark scrim"),
                            ("background:rgba(67,56,202,.62)", "", "3 · Brand tint"),
                            ("", "text-shadow:0 0 8px rgba(0,0,0,.9),0 0 2px rgba(0,0,0,.8)", "4 · Soft text shadow")]) + '</div>',
           "Same photo, four treatments"),
    INCODE(("CSS", """.media-card { position: relative; isolation: isolate; }
.media-card::after {                       /* gradient only where the text sits */
  content: ""; position: absolute; inset: 0; z-index: -1;
  background: linear-gradient(to bottom,
              oklch(20% .02 255 / 0) 35%, oklch(20% .02 255 / .78));
}
.media-card img { position: absolute; inset: 0; z-index: -2;
                  width: 100%; height: 100%; object-fit: cover; }
.media-card .caption {
  color: white;
  text-shadow: 0 0 .5rem oklch(0% 0 0 / .45);   /* extra safety on bright spots */
}"""),
           ("Tailwind", """<div class="relative isolate overflow-hidden rounded-xl">
  <img class="absolute inset-0 -z-10 size-full object-cover" src="…" alt="">
  <div class="absolute inset-0 -z-10 bg-gradient-to-b from-transparent
              from-35% to-slate-950/80"></div>
  <p class="p-4 pt-24 text-white font-semibold">Thảo Điền 2BR</p>
</div>""", "html")),
    QUICK("Have you tested the caption over the brightest image the slot can show?",
          "Is the overlay strongest only where the text sits?",
          "Does the text pass 4.5:1 against the darkest overlay point under it?"),
],
"Everything has an intended size": [
    H("Icons: draw for the size you ship"),
    P("A 64px illustration scaled down to 16px turns to mush; a 16px icon scaled up to 64px looks crude and empty. Icon sets ship size-specific versions for a reason: stroke widths and detail change with size."),
    compare(_isz([('<div style="width:16px;height:16px;border-radius:4px;background:radial-gradient(circle at 30% 30%,#fde68a,#f59e0b 50%,#b45309)"></div>', "64px art at 16px"), (icon("home", 56, "#94a3b8"), "16px icon at 56px")]),
            _isz([(icon("home", 16, "#334155"), "16px icon"), ('<div style="width:56px;height:56px;border-radius:16px;background:var(--brand-50);display:flex;align-items:center;justify-content:center">' + icon("home", 28, "#4338ca") + '</div>', "28px in a 56px tile")]),
            "Scaled: mush and emptiness", "16px icon, 28px icon in a 56px tile"),
    TABLE(["Asset", "Intended size", "If you need it bigger"],
          [["UI icon", "16–24px, 1.5–2px stroke", "Put it in a tinted tile, don't scale it"],
           ["Avatar", "24–96px", "Request a larger source at upload"],
           ["Screenshot", "Shown at 100% or 50% (2×)", "Crop to the area that matters"],
           ["Illustration", "Its designed frame", "Commission a variant for that size"]]),
    INCODE(("CSS", """.icon    { width: 1.25rem; height: 1.25rem; stroke-width: 2; }
.icon-sm { width: 1rem;    height: 1rem;    stroke-width: 2.25; }
/* Large: keep the icon small, grow the container */
.icon-tile {
  inline-size: 3.5rem; block-size: 3.5rem; border-radius: 1rem;
  display: grid; place-items: center;
  background: var(--brand-50); color: var(--brand-700);
}
.icon-tile > .icon { width: 1.75rem; height: 1.75rem; }"""),),
    QUICK("Are icons drawn at, or near, the size they are displayed?",
          "Are screenshots cropped rather than shrunk until unreadable?",
          "Do large icon placements use a tile instead of a scaled glyph?"),
],
"Plan for images people upload": [
    H("Avatars, covers and galleries that survive real uploads"),
    P("Users upload portraits, panoramas, screenshots, tiny logos and white-background product shots. Fixed aspect ratios plus `object-fit` keep layouts stable; an inner border keeps white images from bleeding into a white page."),
    compare('<div class="ui row" style="gap:8px;align-items:flex-start;width:220px">' + _ph(70, 50, LEAF) + _ph(40, 110, OCEAN) + '<div style="width:50px;height:50px;background:#fff;border-radius:8px"><div style="margin:12px auto;width:26px;height:26px;border-radius:50%;background:#e11d48"></div></div></div>',
            '<div class="ui row" style="gap:8px;width:220px">' + "".join(f'<div style="width:66px;height:66px;border-radius:8px;overflow:hidden;position:relative;background:{g}">{x}<div style="position:absolute;inset:0;border-radius:8px;box-shadow:inset 0 0 0 1px rgba(15,23,42,.1)"></div></div>' for g, x in [(LEAF, ""), (OCEAN, ""), ("#fff", '<div style="margin:20px auto;width:26px;height:26px;border-radius:50%;background:#e11d48"></div>')]) + '</div>',
            "Raw sizes, white bleeds", "1:1 crop + inner border"),
    single('<div class="ui row" style="gap:14px;align-items:center">' + "".join(
        f'<div style="text-align:center"><div style="width:44px;height:44px;border-radius:50%;margin:0 auto;{st}">{inner}</div><div class="t-xs c5" style="margin-top:5px;width:78px">{lab}</div></div>'
        for st, inner, lab in [("background:" + ROSE, "", "Photo"), ("background:#e0e7ff;color:#3730a3;font-weight:700;font-size:15px;line-height:44px", "TM", "Initials fallback"),
                               ("background:#f1f5f9;display:flex;align-items:center;justify-content:center", icon("user", 20, "#94a3b8"), "No name yet"),
                               ("background:linear-gradient(90deg,#e2e8f0,#f1f5f9 50%,#e2e8f0)", "", "Loading")]) + '</div>', "Every avatar state"),
    INCODE(("CSS", """.avatar {
  inline-size: 2.75rem; aspect-ratio: 1; border-radius: 50%;
  object-fit: cover; object-position: 50% 30%;   /* favour faces */
  outline: 1px solid oklch(20% .02 255 / .1);     /* white photos on white */
  outline-offset: -1px;
  background: var(--brand-100);                   /* shows while loading */
}
.gallery img { aspect-ratio: 4 / 3; width: 100%; object-fit: cover; }"""),
           ("JS", """// initials fallback when no photo, or the photo fails to load
img.addEventListener("error", () => {
  img.replaceWith(Object.assign(document.createElement("span"), {
    className: "avatar avatar-initials",
    textContent: initials(user.name),   // "Trần Minh" -> "TM"
  }));
});""", "js")),
    QUICK("Does every upload slot have a fixed aspect ratio?",
          "Do white-background images keep a visible edge?",
          "Is there a fallback for missing, broken and loading images?"),
],
"Ship modern image formats": [
    H("Same photo, three formats"),
    P("The numbers below are typical for a 1600px listing photo at visually equal quality. The savings compound: a gallery of twenty photos drops from 6 MB to under 2 MB."),
    single('<div class="ui" style="width:430px">' + "".join(
        f'<div class="row" style="gap:10px;margin-bottom:7px"><span class="w6" style="width:52px;font-size:11px">{f}</span><div style="flex:1;background:var(--g100);border-radius:5px;height:16px"><div style="width:{p}%;height:16px;border-radius:5px;background:{c}"></div></div><span class="mono" style="width:62px;text-align:right;font-size:10px">{kb} KB</span></div>'
        for f, p, c, kb in [("JPEG", 100, "#94a3b8", 310), ("WebP", 68, "#38bdf8", 210), ("AVIF", 42, "#4f46e5", 130)]) + '</div>', "Typical file size, 1600 px photo"),
    INCODE(("HTML", """<img src="listing-800.jpg"
     srcset="listing-400.avif 400w, listing-800.avif 800w,
             listing-1600.avif 1600w"
     sizes="(min-width: 64rem) 33vw, (min-width: 40rem) 50vw, 100vw"
     width="1600" height="1200" alt="Living room with river view"
     loading="lazy" decoding="async">""", "html"),
           ("JS", """// build step: sharp generates every width and format
import sharp from "sharp";
for (const w of [400, 800, 1600]) {
  await sharp("in/listing.jpg").resize(w)
    .avif({ quality: 55 }).toFile(`out/listing-${w}.avif`);
  await sharp("in/listing.jpg").resize(w)
    .webp({ quality: 75 }).toFile(`out/listing-${w}.webp`);
}""", "js")),
    QUICK("Are AVIF (or WebP) versions served with a JPEG fallback?",
          "Does every image have width and height to prevent layout shift?",
          "Are below-the-fold images lazy-loaded and the hero image not?"),
],
"Use AI imagery honestly": [
    H("Label it where people decide"),
    P("Generated or heavily edited images are fine for mood and illustration. Where people make decisions from the image (a room, a product, a person), say clearly what is real."),
    compare('<div class="ui card" style="width:210px;padding:0;overflow:hidden">' + _room(210, 100) + '<div style="padding:8px 10px"><div class="w7" style="font-size:12px">Furnished 2BR, ready to move in</div><div class="c5" style="font-size:10px">₫5.8B · 72 m²</div></div></div>',
            '<div class="ui card" style="width:210px;padding:0;overflow:hidden"><div style="position:relative">' + _room(210, 100) + '<span class="badge" style="position:absolute;left:8px;top:8px;background:rgba(15,23,42,.75);color:#fff">' + icon("sparkle", 10, "#fff") + ' Virtually staged</span></div><div style="padding:8px 10px"><div class="w7" style="font-size:12px">2BR, sold unfurnished</div><div class="c5" style="font-size:10px">₫5.8B · 72 m² · <u>See original photo</u></div></div></div>',
            "Staged room, no label", "Label + link to the original"),
    INCODE(("HTML", """<figure class="listing-photo">
  <img src="b1204-staged.avif" alt="Living room, virtually staged">
  <figcaption class="ai-label">
    <svg aria-hidden="true">…</svg> Virtually staged
    <a href="b1204-original.avif">See original photo</a>
  </figcaption>
</figure>""", "html"),),
    QUICK("Are AI-generated or staged images labelled where decisions are made?",
          "Can people see the unedited original?",
          "Do generated people avoid standing in for real staff or customers?"),
],
"Video and 360° need controls": [
    H("A video hero that respects the user"),
    P("Autoplaying background video is acceptable only when it is muted, short, has a visible pause button and stops for people who ask for reduced motion. Anything longer than 5 seconds that moves must be pausable under WCAG 2.2."),
    anatomy('<div style="width:300px;height:150px;border-radius:12px;position:relative;overflow:hidden;background:' + DUSK + '">'
            '<div style="position:absolute;left:14px;top:14px;color:#fff"><div class="w7" style="font-size:15px">Sunrise Riverside ' + mk(1) + '</div><div style="font-size:10px;opacity:.85">Show units launch 20 Dec</div></div>'
            '<span style="position:absolute;left:14px;bottom:14px;background:rgba(255,255,255,.92);border-radius:99px;padding:5px 10px;font-size:10.5px;font-weight:600;color:#0f172a">' + icon("pause", 11, "#0f172a") + ' Pause ' + mk(2) + '</span>'
            '<span style="position:absolute;right:14px;bottom:14px;background:rgba(15,23,42,.7);border-radius:99px;padding:5px 10px;font-size:10px;color:#fff">Muted · 0:12 ' + mk(3, True) + '</span>'
            '<span style="position:absolute;right:14px;top:14px;color:#fff;font-size:10px">' + mk(4, True) + ' poster frame</span></div>',
            ["**Text over a darkened, slow loop:** never over cuts or flashes.", "**Pause, always visible:** not hidden on hover.",
             "**Muted and short:** under 15 seconds, sound only on request.", "**Poster image:** shown for reduced motion and slow connections."],
            "Background video, done responsibly"),
    INCODE(("HTML", """<video class="hero-video" autoplay muted loop playsinline
       poster="hero-poster.avif" aria-label="Drone view of Sunrise Riverside">
  <source src="hero.av1.mp4" type='video/mp4; codecs="av01.0.05M.08"'>
  <source src="hero.h264.mp4" type="video/mp4">
</video>
<button class="video-toggle" aria-pressed="false">Pause</button>""", "html"),
           ("JS", """const video = document.querySelector(".hero-video");
const btn   = document.querySelector(".video-toggle");
const still = matchMedia("(prefers-reduced-motion: reduce)");
if (still.matches) video.removeAttribute("autoplay"), video.pause();
btn.addEventListener("click", () => {
  const paused = video.paused ? (video.play(), false) : (video.pause(), true);
  btn.textContent = paused ? "Play" : "Pause";
  btn.setAttribute("aria-pressed", String(paused));
});""", "js")),
    QUICK("Can every moving video be paused with a visible control?",
          "Does reduced motion show the poster instead of playing?",
          "Are 360° views closable, with a clear way back?"),
],
}
