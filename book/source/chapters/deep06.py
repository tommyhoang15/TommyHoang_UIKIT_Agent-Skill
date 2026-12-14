from lib import *
from kit import *


def _btn3d(label, good=True):
    if good:
        st = ("background:linear-gradient(180deg,#5b5bf0,#4338ca);color:#fff;border-radius:8px;padding:8px 16px;font-weight:600;font-size:12px;"
              "box-shadow:inset 0 1px 0 rgba(255,255,255,.28),0 1px 2px rgba(15,23,42,.35)")
    else:
        st = ("background:linear-gradient(0deg,#5b5bf0,#4338ca);color:#fff;border-radius:8px;padding:8px 16px;font-weight:600;font-size:12px;"
              "box-shadow:inset 0 -1px 0 rgba(255,255,255,.28),0 -1px 2px rgba(15,23,42,.35)")
    return f'<span style="{st}">{label}</span>'


def _inp(text, good=True):
    sh = "inset 0 1px 2px rgba(15,23,42,.14)" if good else "inset 0 -1px 2px rgba(15,23,42,.18)"
    return f'<div style="border:1px solid #cbd5e1;border-radius:7px;padding:7px 9px;font-size:11.5px;color:#0f172a;box-shadow:{sh};background:#fff">{text}</div>'


def _lvl(n, name, use, z):
    return (f'<div style="text-align:center;width:72px"><div class="card e{n}" style="width:66px;height:50px;padding:6px;margin:0 auto">'
            f'<div class="mono" style="font-size:9px;color:#64748b">e{n}</div></div>'
            f'<div class="w6" style="font-size:10px;margin-top:10px">{name}</div><div class="c5" style="font-size:8.5px;line-height:1.3">{use}<br>z {z}</div></div>')


EXTRA = {
"Pick a light source and stick to it": [
    H("Light from above, everywhere"),
    P("When one element is lit from above and another from below, the screen feels subtly wrong even if nobody can say why. On the left, the button's highlight is at the bottom and its shadow above; the input's inner shadow sits at the bottom. On the right everything agrees: light comes from above."),
    compare('<div class="ui" style="width:220px"><span class="label">Promo code</span>' + _inp("SUMMER26", False) + '<div style="margin-top:12px">' + _btn3d("Apply code", False) + '</div></div>',
            '<div class="ui" style="width:220px"><span class="label">Promo code</span>' + _inp("SUMMER26") + '<div style="margin-top:12px">' + _btn3d("Apply code") + '</div></div>',
            "Mixed light directions", "One light, from above"),
    anatomy('<table style="border-collapse:collapse;margin:0 auto"><tr>'
            '<td style="vertical-align:middle;text-align:center;padding:0 14px">' + _btn3d("Pay ₫1.250.000") + '</td>'
            '<td style="vertical-align:middle;text-align:center;padding:0 14px"><div style="width:150px;text-align:left">' + _inp("•••• •••• 4242") + '</div></td>'
            '<td style="vertical-align:middle;text-align:center;padding:0 14px"><div class="card e4" style="width:84px;padding:8px 10px;font-size:10px;text-align:left"><div class="w6 c9">Popover</div><div class="c5" style="font-size:9px">Floats above</div></div></td>'
            '</tr><tr>'
            '<td style="text-align:center;padding:10px 14px 0">' + mk(1) + ' ' + mk(2) + '</td>'
            '<td style="text-align:center;padding:10px 14px 0">' + mk(3) + '</td>'
            '<td style="text-align:center;padding:10px 14px 0">' + mk(4) + '</td>'
            '</tr></table>',
            ["**Top edge highlight:** a 1px light inset line where light hits the raised surface.", "**Shadow below:** the button blocks light, so the shadow falls downward.",
             "**Inner shadow at the top:** the input is recessed, so its top edge is in shadow.", "**Further up = shadow further down:** offset grows with elevation, never sideways."],
            "Raised versus inset, one light source"),
    INCODE(("CSS", """/* Raised: highlight on top, shadow below */
.btn-raised {
  background: linear-gradient(to bottom, var(--brand-500), var(--brand-700));
  box-shadow:
    inset 0 1px 0 oklch(100% 0 0 / .25),   /* top edge catches the light */
    0 1px 2px oklch(20% .02 255 / .35);     /* sits on the page */
}
/* Inset: shadow inside, at the top */
.input-inset {
  box-shadow: inset 0 1px 2px oklch(20% .02 255 / .14);
}
/* Pressed: the button sinks, its highlight disappears */
.btn-raised:active {
  box-shadow: inset 0 1px 3px oklch(20% .02 255 / .35);
  transform: translateY(1px);
}"""),),
    QUICK("Do all shadows fall downward, with no sideways or upward offsets?",
          "Are inputs and wells shaded at the top, buttons lit at the top?",
          "Does the pressed state remove the highlight and the outer shadow?"),
],
"Elevation is a token": [
    H("Five levels, each with a job"),
    P("A product rarely needs more than five elevation levels. Give each a name and a purpose, and tie its z-index to the same scale so stacking order and shadow size never disagree."),
    single('<div class="ui row center" style="gap:16px;align-items:flex-start;padding:6px 4px 2px">' + "".join(_lvl(n, nm, use, z) for n, nm, use, z in [(1, "Raised", "cards, list rows", 1), (2, "Overlay", "dropdowns, menus", 10), (3, "Popover", "popovers, toasts", 20), (4, "Dialog", "modals, sheets", 30), (5, "Drag", "item being dragged", 40)]) + '</div>',
           "Elevation scale e1 to e5"),
    TABLE(["Level", "Use for", "z-index", "Shadow layers"],
          [["e1", "Cards resting on the page", "1", "0 1 2 + 0 1 3"], ["e2", "Menus, dropdowns, sticky headers", "10", "0 2 4 + 0 3 6"],
           ["e3", "Popovers, toasts, floating buttons", "20", "0 3 6 + 0 10 20"], ["e4", "Modals and bottom sheets", "30", "0 5 10 + 0 15 25"],
           ["e5", "The item under the cursor while dragging", "40", "0 22 44"]]),
    INCODE(("CSS", """:root {
  --shadow-color: 220 40% 15%;
  --elevation-1: 0 1px 2px hsl(var(--shadow-color) / .20),
                 0 1px 3px hsl(var(--shadow-color) / .14);
  --elevation-2: 0 2px 4px hsl(var(--shadow-color) / .12),
                 0 3px 6px hsl(var(--shadow-color) / .15);
  --elevation-3: 0 3px 6px hsl(var(--shadow-color) / .10),
                 0 10px 20px hsl(var(--shadow-color) / .15);
  --elevation-4: 0 5px 10px hsl(var(--shadow-color) / .06),
                 0 15px 25px hsl(var(--shadow-color) / .17);
  --z-raised: 1; --z-overlay: 10; --z-popover: 20; --z-dialog: 30;
}
.menu   { box-shadow: var(--elevation-2); z-index: var(--z-overlay); }
.dialog { box-shadow: var(--elevation-4); z-index: var(--z-dialog); }"""),
           ("Tailwind", """// tailwind.config.js (v3) or @theme in v4
boxShadow: { e1: "var(--elevation-1)", e2: "var(--elevation-2)",
             e3: "var(--elevation-3)", e4: "var(--elevation-4)" },
zIndex:    { overlay: "10", popover: "20", dialog: "30" },""", "js")),
    QUICK("Does every shadow in the CSS come from an elevation token?",
          "Does the z-index of each layer match its elevation level?",
          "Is there a single, documented use for each level?"),
],
"Two shadows look better than one": [
    H("Take the shadow apart"),
    P("Rendered separately, the two layers make their jobs obvious. The key shadow alone says 'floating'; the contact shadow alone says 'touching'. Together they say 'resting just above the surface'."),
    trio([("Key light only", "mid", '<div class="ui" style="padding:12px 8px 22px"><div class="card e6" style="width:110px;height:56px;padding:8px;font-size:10px">Saved home</div></div>'),
          ("Contact only", "mid", '<div class="ui" style="padding:12px 8px 22px"><div class="card e7" style="width:110px;height:56px;padding:8px;font-size:10px">Saved home</div></div>'),
          ("Both, as one token", "good", '<div class="ui" style="padding:12px 8px 22px"><div class="card e3" style="width:110px;height:56px;padding:8px;font-size:10px">Saved home</div></div>')],
         caption="The contact layer is small and dark; the key layer is large, soft and offset."),
    P("As an element rises, the key shadow grows and the contact shadow fades. A dragged card at e5 has almost no contact shadow left."),
    INCODE(("CSS", """.card {
  box-shadow:
    0 1px 2px  oklch(20% .02 255 / .22),   /* contact: tight, dark */
    0 10px 20px oklch(20% .02 255 / .14);  /* key: soft, offset   */
  transition: box-shadow .2s ease, transform .2s ease;
}
.card:hover {                              /* lifts: key grows, contact fades */
  box-shadow:
    0 1px 2px  oklch(20% .02 255 / .10),
    0 18px 32px oklch(20% .02 255 / .18);
  transform: translateY(-2px);
}"""),),
    QUICK("Does each elevation token combine a tight and a soft shadow?",
          "Does the contact shadow fade as elevation increases?",
          "Is the shadow tinted with the neutral hue, not pure black?"),
],
"Flat designs still have depth": [
    H("Three ways to show depth without a shadow"),
    P("A flat style still needs to say what is on top. These three settings panels use no blur at all; each separates layers with a different tool."),
    trio([("Surface tiers", "neutral", '<div class="ui" style="width:136px;background:#f1f5f9;border-radius:10px;padding:8px"><div style="background:#fff;border-radius:7px;padding:7px;font-size:10px"><b>Notifications</b><div style="background:#f8fafc;border-radius:5px;padding:5px;margin-top:5px;font-size:9px" class="c5">Email · Push</div></div></div>'),
          ("Hairline borders", "neutral", '<div class="ui" style="width:136px;border:1px solid #e2e8f0;border-radius:10px;padding:8px"><div style="font-size:10px"><b>Notifications</b></div><div style="border-top:1px solid #e2e8f0;margin-top:6px;padding-top:6px;font-size:9px" class="c5">Email · Push</div></div>'),
          ("Hard offset", "neutral", '<div class="ui" style="width:130px;border:1.5px solid #0f172a;border-radius:10px;padding:8px;box-shadow:4px 4px 0 #0f172a;font-size:10px;background:#fef9c3"><b>Notifications</b><div style="font-size:9px;margin-top:5px">Email · Push</div></div>')],
         caption="Tiers suit calm products, hairlines suit dense tools, hard offsets suit playful brands."),
    INCODE(("CSS", """:root {
  --surface-0: oklch(96.5% .006 255);  /* app background  */
  --surface-1: oklch(100% 0 0);        /* cards           */
  --surface-2: oklch(98.5% .004 255);  /* wells in cards  */
}
.panel      { background: var(--surface-1); border-radius: 12px; }
.panel-well { background: var(--surface-2); border-radius: 8px; }

/* Playful flat: a hard shadow with no blur renders crisply everywhere */
.sticker {
  border: 1.5px solid var(--neutral-900);
  box-shadow: 4px 4px 0 var(--neutral-900);
}
.sticker:active { box-shadow: 1px 1px 0 var(--neutral-900);
                  translate: 3px 3px; }"""),),
    QUICK("Can you tell which layer is on top with every shadow removed?",
          "Do surface tiers differ by at least 2–3% lightness?",
          "Is one depth technique used consistently, not three at once?"),
],
"Overlap elements to create layers": [
    H("Overlap in commerce and listings"),
    P("Overlap works because it shows order directly: whatever covers something else is in front. Two common patterns: a badge or price that breaks the edge of a photo, and a card that rises into the hero above it."),
    compare('<div class="ui card" style="width:200px;padding:0;overflow:hidden">' + photo(96, None, WARM, 0) + '<div style="padding:9px 10px"><div class="row between"><span class="w7" style="font-size:12px">Ceramic mug set</span><span class="badge b-red">−20%</span></div><div class="w7" style="font-size:13px;margin-top:3px">₫320.000</div></div></div>',
            '<div class="ui card" style="width:200px;padding:0">' + '<div style="position:relative">' + photo(96, None, WARM, 10) + '<span class="badge b-red" style="position:absolute;left:8px;top:8px">−20%</span><span style="position:absolute;right:10px;bottom:-14px;background:#fff;border-radius:99px;padding:5px 10px;font-weight:700;font-size:12px;box-shadow:0 2px 6px rgba(15,23,42,.18)">₫320.000</span></div><div style="padding:14px 10px 9px"><span class="w7" style="font-size:12px">Ceramic mug set</span><div class="c5" style="font-size:10px">4 pieces · stoneware</div></div></div>',
            "Everything in its own box", "Badge and price break the edge"),
    single('<div class="ui" style="width:440px;border-radius:12px;overflow:hidden;background:#f8fafc;border:1px solid var(--g200)">' + photo(90, None, SKY, 0) +
           '<div class="row" style="gap:10px;padding:0 14px 14px;margin-top:-34px;align-items:flex-end">' + "".join(
               f'<div class="card e2" style="width:132px;padding:9px"><div class="t-xs c5">{a}</div><div class="w7" style="font-size:14px">{b}</div></div>' for a, b in [("Price", "₫6.2B"), ("Area", "84 m²"), ("Handover", "Q3 2027")]) + '</div></div>',
           "Key facts rise into the hero"),
    INCODE(("CSS", """.listing-facts {
  display: flex; gap: .75rem;
  margin-top: -2.25rem;          /* pull up over the photo */
  padding-inline: 1rem;
  position: relative;            /* paint above the image */
}
.price-pill {
  position: absolute; right: .75rem; bottom: -.875rem;
  background: white; border-radius: 999px; padding: .3rem .7rem;
  box-shadow: var(--elevation-2);
}
.product-media { position: relative; isolation: isolate; }"""),
           ("HTML", """<figure class="product-media">
  <img src="mug.avif" alt="Four stoneware mugs in sand glaze">
  <span class="badge badge-sale">−20%</span>
  <span class="price-pill">₫320.000</span>
</figure>""", "html")),
    QUICK("Is there at least one deliberate overlap on key screens?",
          "Does the overlapping element have its own background so text stays readable?",
          "Does the overlap still work when the image fails to load?"),
],
"Glass is for controls, not content": [
    H("A glass tab bar, with fallbacks"),
    P("When glass is right, it sits over moving content and carries only short labels and icons. It must still read when the content beneath is white, black or a busy photo, and when the user has asked for less transparency."),
    anatomy('<div style="width:250px;height:160px;border-radius:16px;overflow:hidden;position:relative;background:' + OCEAN + '">'
            '<div style="position:absolute;left:16px;top:16px;color:#fff" class="w7">Phú Quốc villas ' + mk(1) + '</div>'
            '<div style="position:absolute;left:12px;right:12px;bottom:12px;background:rgba(255,255,255,.78);border:1px solid rgba(255,255,255,.7);border-radius:99px;padding:7px 14px" class="row between">'
            + "".join(f'<span style="text-align:center;font-size:9px;color:{"#4338ca" if i == 0 else "#334155"};font-weight:{600 if i == 0 else 500}">{icon(ic, 15, "#4338ca" if i == 0 else "#334155")}<br>{t}</span>' for i, (ic, t) in enumerate([("home", "Explore"), ("heart", "Saved"), ("msg", "Inbox"), ("user", "Profile")]))
            + '</div><div style="position:absolute;right:20px;bottom:56px">' + mk(2, True) + ' ' + mk(3, True) + '</div></div>',
            ["**Content scrolls beneath:** photos, text, anything.", "**Frosted fill at 75–85% opacity:** blur plus enough white to hold contrast.",
             "**Short labels and icons only:** no paragraphs on glass."], "Glass for a floating control"),
    INCODE(("CSS", """.tabbar {
  background: oklch(100% 0 0 / .78);
  border: 1px solid oklch(100% 0 0 / .6);
}
@supports (backdrop-filter: blur(1px)) {
  .tabbar {
    background: oklch(100% 0 0 / .62);
    backdrop-filter: blur(18px) saturate(1.6);
  }
}
@media (prefers-reduced-transparency: reduce), (prefers-contrast: more) {
  .tabbar { background: var(--surface-1); backdrop-filter: none; }
}"""),),
    QUICK("Is glass used only for floating controls, never for reading text?",
          "Do labels on glass still pass 4.5:1 over white, black and photo content?",
          "Is there a solid fallback for reduced transparency and high contrast?"),
],
"Treat decorative materials as decoration": [
    H("Clay for the hero, plain for the form"),
    P("Expressive materials earn their place in hero art, empty states and marketing. They do not belong on the controls people use every day, where they slow scanning and date the product."),
    compare('<div class="ui" style="width:220px"><div style="border-radius:16px;padding:10px 12px;background:linear-gradient(165deg,#f5f7ff 0,#e0e7ff 45%,#c7d2fe 100%);box-shadow:0 5px 0 #c7d2fe;font-size:11px;color:#3730a3">Full name<br><b>Trần Minh</b></div><div style="margin-top:10px;border-radius:99px;padding:9px;text-align:center;background:linear-gradient(180deg,#a5b4fc,#6366f1);color:#fff;font-weight:700;font-size:11px;box-shadow:0 5px 0 #a5b4fc">Continue</div></div>',
            '<div class="ui" style="width:220px"><div class="row" style="gap:10px;align-items:center;margin-bottom:10px"><div style="width:46px;height:46px;border-radius:14px;background:radial-gradient(circle at 30% 30%,#c7d2fe,#6366f1 70%,#4f46e5)"></div><span class="w7" style="font-size:12px">Create your profile</span></div>' + field("Full name", "Trần Minh", mb=8) + '<span class="btn btn-p btn-sm">Continue</span></div>',
            "Clay on every control", "Clay as one decorative mark"),
    INCODE(("CSS", """/* Decorative layer: isolated, ignorable, optional */
.hero-art {
  pointer-events: none;
  background: radial-gradient(circle at 30% 30%,
              var(--brand-200), var(--brand-600));
  box-shadow: inset -6px -6px 12px oklch(30% .12 277 / .35),
              8px 12px 24px oklch(45% .18 277 / .3);
}
@media (prefers-reduced-motion: reduce) {
  .hero-art { animation: none; }
}"""),
           ("HTML", """<!-- aria-hidden: skipped by screen readers -->\n<div class="hero-art" aria-hidden="true"></div>""", "html")),
    QUICK("Is every expressive material outside the controls people operate?",
          "Is decoration hidden from assistive technology?",
          "Could you remove the decoration without breaking any task?"),
],
}
