from lib import *
from kit import *

_SPEC = [("Display", 40, 800, "1.05", "-.025em"), ("Page title", 30, 700, "1.15", "-.02em"), ("Section", 22, 700, "1.25", "-.01em"),
         ("Card title", 18, 600, "1.35", "0"), ("Body", 15, 400, "1.6", "0"), ("Small", 13, 400, "1.5", "0"), ("Caption", 11, 500, "1.45", ".01em")]


def _spec_row(name, px, w, lh, ls):
    return (f'<div class="row" style="gap:12px;padding:5px 0;border-bottom:1px solid var(--g100);align-items:baseline">'
            f'<span class="mono c5" style="width:150px;font-size:8.5px;white-space:nowrap;flex:none">{name} {px}/{lh} w{w}</span>'
            f'<span style="font-size:{px * .82:.0f}px;font-weight:{w};line-height:{lh};letter-spacing:{ls};white-space:nowrap" class="c9">Riverside</span></div>')


EXTRA = {
"Build a type scale by hand": [
    H("The scale, rendered"),
    P("Seeing the scale at once is the fastest way to judge it. Each row pairs a size with its weight, line-height and tracking, because a size is never used alone. The jumps are large at the top and small near body text, where most of the interface lives."),
    single('<div class="ui" style="width:440px">' + "".join(_spec_row(*r) for r in _SPEC) + '</div>', "Seven roles, one spec each", caption="Shown at 82% for the page; the labels give real values."),
    P("Name the tokens by role, not by size, once the scale is stable. `text-card-title` survives a redesign that changes 18px to 19px; `text-18` doesn't."),
    INCODE(("CSS", """:root {
  /* size / line-height / weight / tracking travel together */
  --type-display:    800 2.5rem/1.05  var(--font-ui);
  --type-page-title: 700 1.875rem/1.15 var(--font-ui);
  --type-section:    700 1.375rem/1.25 var(--font-ui);
  --type-card-title: 600 1.125rem/1.35 var(--font-ui);
  --type-body:       400 0.9375rem/1.6 var(--font-ui);
  --type-small:      400 0.8125rem/1.5 var(--font-ui);
  --type-caption:    500 0.6875rem/1.45 var(--font-ui);
}
.page-title { font: var(--type-page-title); letter-spacing: -.02em; }
.card-title { font: var(--type-card-title); }"""),
           ("Tailwind v4", """@theme {
  --text-card-title: 1.125rem;
  --text-card-title--line-height: 1.35;
  --text-card-title--font-weight: 600;
  --text-page-title: 1.875rem;
  --text-page-title--line-height: 1.15;
  --text-page-title--letter-spacing: -0.02em;
}
/* usage: <h2 class="text-card-title"> */""")),
    QUICK("Are there between 7 and 10 sizes, no more?",
          "Is every size paired with a line-height, weight and tracking?",
          "Do token names describe a role rather than a pixel value?"),
],
"Choose fonts that earn their place": [
    H("Four common pairings, tested at UI sizes"),
    P("A font choice should be judged at 13–15px inside a real component, not in a specimen at 72px. Here is the same listing card set in four families. The two on the right read best at small sizes because of their tall x-height and open shapes."),
    single('<div class="ui row" style="gap:8px;align-items:stretch">' + "".join(
        f'<div class="card e1" style="width:122px;height:132px;padding:9px;font-family:{ff};position:relative"><div><div class="mono c5" style="font-size:8px;margin-bottom:4px">{nm}</div><div style="font-size:13px;font-weight:{tw};line-height:1.2" class="c9">Riverside B-1204</div><div style="font-size:10.5px;line-height:1.45" class="c6">3 bedrooms, 112&nbsp;m², river view, handover Q3.</div></div><div style="position:absolute;left:9px;bottom:9px;font-size:13px;font-weight:700" class="cb">₫4.6B</div></div>'
        for nm, ff, tw in [("Playfair Display", "'Playfair Display'", 700), ("Lora", "Lora", 600), ("Inter", "Inter", 600), ("Be Vietnam Pro", "'Be Vietnam Pro'", 600)]) + '</div>', "Same card, four families",
        caption="Serif families carry a brand voice in headlines; the sans families stay clear in dense UI."),
    TABLE(["Pairing", "Headline", "UI and body", "Good for"],
          [["Single sans", "Inter 700", "Inter 400–600", "SaaS, dashboards, tools"],
           ["Serif + sans", "Playfair 700", "Inter 400–600", "Real estate, hospitality, editorial"],
           ["Rounded + sans", "Nunito 800", "Inter 400–600", "Consumer, education, kids"],
           ["Local-first", "Be Vietnam Pro 700", "Be Vietnam Pro 400", "Vietnamese-heavy content"]]),
    INCODE(("CSS", """@font-face {
  font-family: "Inter Variable";
  src: url("/fonts/InterVariable.woff2") format("woff2");
  font-weight: 100 900;
  font-display: swap;
  unicode-range: U+0000-00FF, U+0102-0103, U+0110-0111, U+01A0-01B0,
                 U+1EA0-1EF9, U+20AB;                    /* + Vietnamese */
}
:root {
  --font-ui:      "Inter Variable", "Be Vietnam Pro", system-ui, sans-serif;
  --font-display: "Playfair Display", Georgia, serif;
}"""),
           ("HTML", """<!-- Preload only the one file the first screen needs -->
<link rel="preload" href="/fonts/InterVariable.woff2"
      as="font" type="font/woff2" crossorigin>""", "html")),
    SEE("Check every font with Vietnamese before you commit: type 'Nguyễn Thị Ánh Tuyết, Hưng Yên' at 14px. Missing glyphs fall back to another font mid-word and look broken."),
    QUICK("Did you test the font inside a component at 13–15px?",
          "Does it cover every language and symbol you need (₫, Vietnamese tones)?",
          "Is there at most one display face, used only for headlines?"),
],
"Keep lines a readable length": [
    H("Measure inside real layouts"),
    P("Long lines appear in places nobody thinks of as 'text': modal descriptions, onboarding steps, error messages, and help panels in wide settings pages. The fix is the same everywhere: cap the text, not the container."),
    compare(window('<div style="padding:12px"><div class="w7 c9 t-sm">Delete project?</div><div class="c6" style="font-size:10px;line-height:1.5;margin-top:4px">This removes Riverside Tower, its 214 units, every visit booking and all uploaded floor plans. Agents assigned to it will lose access immediately and this cannot be undone.</div><div class="row" style="gap:6px;margin-top:10px;justify-content:flex-end"><span class="btn btn-t btn-sm">Cancel</span><span class="btn btn-d btn-sm">Delete</span></div></div>', w=230, title="Modal: 640px"),
            window('<div style="padding:12px"><div class="w7 c9 t-sm">Delete Riverside Tower?</div><div class="c6" style="font-size:10px;line-height:1.55;margin-top:4px;max-width:170px">214 units, all bookings and floor plans will be removed. Agents lose access now.</div><div class="row" style="gap:6px;margin-top:10px;justify-content:flex-end"><span class="btn btn-t btn-sm">Cancel</span><span class="btn btn-d btn-sm">Delete project</span></div></div>', w=230, title="Modal: 440px"),
            "Text set by the modal width", "Shorter copy, capped measure"),
    TABLE(["Text type", "Target measure", "CSS"],
          [["Article body", "60–75 characters", "max-width: 68ch"], ["UI descriptions", "45–60 characters", "max-width: 52ch"],
           ["Toast or error", "≤ 2 lines", "max-width: 36ch"], ["Hero sub-headline", "40–55 characters", "max-width: 32rem"]]),
    INCODE(("CSS", """.prose p,
.prose li        { max-width: 68ch; text-wrap: pretty; }
.dialog p        { max-width: 52ch; }
.toast           { max-width: min(36ch, 100% - 2rem); }
.hero p          { max-width: 32rem; margin-inline: auto; }

/* ch is the width of '0': in Inter, 68ch ≈ 72 average characters */"""),
           ("Tailwind", """<p class="max-w-[68ch] text-pretty">…</p>
<p class="max-w-[52ch] text-sm text-text-muted">…</p>""", "html")),
    QUICK("Does any paragraph run wider than about 75 characters?",
          "Are dialog and help texts capped, not just articles?",
          "Did you shorten the copy before shrinking the type?"),
],
"Align mixed sizes on the baseline": [
    H("Where baseline alignment shows up"),
    P("Baseline alignment matters wherever a big number sits next to a small unit or label. Prices, stats and section headers are the usual suspects."),
    trio([
        ("Price + unit", "good", '<div class="ui row base" style="gap:3px;width:136px"><span class="w8 c9" style="font-size:24px">₫390k</span><span class="t-xs c5">/ seat / mo</span></div>'),
        ("Stat + delta", "good", '<div class="ui row base" style="gap:6px;width:136px"><span class="w8 c9" style="font-size:24px">1,284</span><span class="t-xs w6 cg">+32%</span></div>'),
        ("Header + link", "good", '<div class="ui row between base" style="width:136px;border-bottom:1px solid var(--g200);padding-bottom:4px"><span class="w7 c9" style="font-size:15px">Saved</span><span class="t-xs w6 cb">View all</span></div>'),
    ], caption="All three use align-items: baseline; the small text sits on the same line as the large one."),
    compare('<div class="ui row" style="gap:4px;align-items:center"><span class="w8 c9" style="font-size:34px">₫390k</span><span class="t-sm c5">/ month</span></div>',
            '<div class="ui row base" style="gap:4px"><span class="w8 c9" style="font-size:34px">₫390k</span><span class="t-sm c5">/ month</span></div>',
            "Centered: unit floats", "Baseline: unit sits on the line"),
    INCODE(("CSS", """.price {
  display: flex;
  align-items: baseline;        /* first baselines line up */
  gap: .25rem;
}
.price .amount { font: 800 2rem/1 var(--font-ui);
                 font-variant-numeric: tabular-nums; }
.price .unit   { font: 400 .875rem/1 var(--font-ui);
                 color: var(--text-muted); }
/* Grids can do it too */
.stat-row { display: grid; grid-auto-flow: column; align-items: last baseline; }"""),
           ("Tailwind", """<p class="flex items-baseline gap-1">
  <span class="text-3xl font-extrabold tabular-nums">₫390k</span>
  <span class="text-sm text-text-muted">/ month</span>
</p>""", "html")),
    QUICK("Are numbers and their units aligned on the baseline?",
          "Do section headers with a link use baseline, not center?",
          "Are icons, which have no baseline, centered on the text's x-height instead?"),
],
"Tune line-height to size and measure": [
    H("One paragraph, three line-heights"),
    P("Line-height is the easiest typographic setting to get almost right. Here the same 14px paragraph is set at three values in a 260px column. 1.2 is cramped, 2.0 falls apart into separate lines, 1.6 reads as a block."),
    trio([
        ("1.2", "bad", '<div class="ui c7" style="width:136px;font-size:11px;line-height:1.2">Visits can be booked up to 30 days ahead. An agent confirms each request within two hours.</div>'),
        ("1.6", "good", '<div class="ui c7" style="width:136px;font-size:11px;line-height:1.6">Visits can be booked up to 30 days ahead. An agent confirms each request within two hours.</div>'),
        ("2.0", "bad", '<div class="ui c7" style="width:136px;font-size:11px;line-height:2.0">Visits can be booked up to 30 days ahead. An agent confirms each request within two hours.</div>'),
    ]),
    P("Vietnamese needs a little extra headroom in tight headlines because tone marks stack above and below the letters. The left headline below clips its marks into the line above."),
    compare('<div class="ui" style="width:220px"><div class="w8 c9" style="font-size:24px;line-height:.98;letter-spacing:-.02em">Sống bên sông, làm việc giữa phố</div></div>',
            '<div class="ui" style="width:220px"><div class="w8 c9" style="font-size:24px;line-height:1.18;letter-spacing:-.02em">Sống bên sông, làm việc giữa phố</div></div>',
            "0.98: marks collide", "1.18: room for diacritics"),
    INCODE(("CSS", """:root { --lh-tight: 1.1; --lh-snug: 1.3; --lh-normal: 1.5;
        --lh-relaxed: 1.65; }
h1, .display { line-height: var(--lh-tight); }
h2, h3       { line-height: var(--lh-snug); }
p, li        { line-height: var(--lh-relaxed); }
.table td    { line-height: var(--lh-normal); }

/* Vietnamese headlines: add ~0.1 */
:lang(vi) :is(h1, .display) { line-height: calc(var(--lh-tight) + .1); }"""),
           ("HTML", """<html lang="vi">   <!-- needed for :lang(vi) and hyphenation -->""", "html")),
    QUICK("Does line-height go down as font size goes up?",
          "Do wide paragraphs get more line-height than narrow ones?",
          "Did you check headline diacritics in Vietnamese at the tightest setting?"),
],
"Not every link needs to be blue": [
    H("Links in three contexts"),
    P("The right link style depends on where the link lives. Paragraph links must be obvious. Navigation and card links are already understood as clickable by their position, so a quieter style is fine."),
    trio([
        ("In a paragraph", "good", '<div class="ui t-xs c7" style="width:136px;line-height:1.55">Read the <span class="cb" style="text-decoration:underline;text-underline-offset:2px">handover checklist</span> before your visit.</div>'),
        ("In a card", "good", '<div class="ui card e1" style="width:136px;padding:8px"><div class="w7 c9 t-sm">Riverside B-1204</div><div class="t-xs c5">₫4.6B · 3 bed</div><div class="t-xs w6 cb" style="margin-top:4px">View unit ' + icon("chev", 10, "var(--brand-700)") + '</div></div>'),
        ("In a footer", "good", '<div class="ui t-xs c6" style="width:136px;line-height:1.9;background:var(--g50);padding:6px 8px;border-radius:8px">Pricing<br>Help centre<br><span class="c9" style="text-decoration:underline">Contact sales</span></div>'),
    ], caption="Color + underline in prose, color + chevron in cards, plain text with hover in footers."),
    INCODE(("CSS", """/* Prose links: always identifiable without color */
.prose a {
  color: var(--color-link);
  text-decoration: underline;
  text-decoration-thickness: from-font;
  text-underline-offset: .2em;
}
/* UI links: quiet until hover or focus */
.nav a, .footer a { color: inherit; text-decoration: none; }
.nav a:hover, .footer a:hover { text-decoration: underline; }
a:focus-visible { outline: 2px solid var(--color-focus);
                  outline-offset: 2px; border-radius: 2px; }"""),
           ("Tailwind", """<a class="text-link underline underline-offset-[.2em]
          decoration-from-font">handover checklist</a>
<a class="hover:underline focus-visible:outline-2">Pricing</a>""", "html")),
    SEE("WCAG asks that links in a paragraph be distinguishable without color. An underline is the simplest way; a 3:1 contrast against the surrounding text plus a hover underline is the minimum."),
    QUICK("Can you find every paragraph link in greyscale?",
          "Do UI links rely on position or an icon instead of blue everywhere?",
          "Does every link have a visible focus style?"),
],
"Align text for reading, not for symmetry": [
    H("A numbers table done right"),
    P("Tables mix text and numbers, so they need both alignments. Text columns stay left; numeric columns go right with tabular figures so the digits line up by place value. Headers follow their column's alignment."),
    compare('<div class="ui" style="width:230px;font-size:10.5px"><table class="tbl" style="width:100%"><tr class="c5"><td>Unit</td><td style="text-align:center">Area</td><td style="text-align:center">Price</td></tr>' + "".join(f'<tr><td>{u}</td><td style="text-align:center">{a}</td><td style="text-align:center">{p}</td></tr>' for u, a, p in [("A-0807", "78 m²", "₫3,950M"), ("B-1204", "112 m²", "₫4,600M"), ("C-0311", "64.5 m²", "₫2,810M")]) + '</table></div>',
            '<div class="ui" style="width:230px;font-size:10.5px"><table class="tbl" style="width:100%"><tr class="c5"><td>Unit</td><td style="text-align:right">Area</td><td style="text-align:right">Price</td></tr>' + "".join(f'<tr><td class="w6 c9">{u}</td><td style="text-align:right;font-variant-numeric:tabular-nums">{a}</td><td style="text-align:right;font-variant-numeric:tabular-nums">{p}</td></tr>' for u, a, p in [("A-0807", "78.0 m²", "₫3,950M"), ("B-1204", "112.0 m²", "₫4,600M"), ("C-0311", "64.5 m²", "₫2,810M")]) + '</table></div>',
            "Everything centered", "Text left, numbers right"),
    P("Centered text is fine when the block is short and stands alone. An empty state is the classic example."),
    single('<div class="ui" style="width:300px;text-align:center;padding:10px 0">' + ibox("search", "var(--brand-50)", "var(--brand-700)", 40, 20, 99).replace('class="icon-box"', 'class="icon-box" style="margin:0 auto"') + '<div class="w7 c9" style="margin-top:8px">No units match these filters</div><div class="t-sm c6" style="max-width:240px;margin:4px auto 0">Try a wider price range or remove the district filter.</div><span class="btn btn-t btn-sm" style="margin-top:10px">Clear filters</span></div>', "Short and centered"),
    INCODE(("CSS", """.table th, .table td    { text-align: start; }
.table .num             { text-align: end;
                          font-variant-numeric: tabular-nums lining-nums; }
.table th.num           { text-align: end; }   /* header follows data */

.empty-state            { text-align: center; max-width: 36ch;
                          margin-inline: auto; text-wrap: balance; }

/* Justify only with hyphenation, and only in long-form */
.article[lang] p        { text-align: justify; hyphens: auto; }"""),
           ("HTML", """<td class="num">₫4,600M</td>
<td class="num">112.0 m²</td>""", "html")),
    QUICK("Are numeric columns right-aligned with tabular figures?",
          "Is any centered block longer than three lines?",
          "Do table headers align with their own column's data?"),
],
"Tighten big type, loosen small caps": [
    H("Tracking as a function of size"),
    P("A simple rule of thumb: the larger the text, the tighter the tracking. Small text and uppercase text need the opposite. Here is one practical table for an interface font like Inter."),
    single('<div class="ui" style="width:440px">' + "".join(
        f'<div class="row" style="gap:12px;padding:5px 0;border-bottom:1px solid var(--g100);align-items:baseline"><span class="mono c5" style="width:110px;font-size:9px;white-space:nowrap;flex:none">{px}px · {ls}</span><span class="c9" style="font-size:{px}px;font-weight:{w};letter-spacing:{ls};white-space:nowrap;{tt}">{txt}</span></div>'
        for px, w, ls, tt, txt in [(36, 800, "-0.03em", "", "Riverside Tower"), (24, 700, "-0.02em", "", "Riverside Tower"), (16, 600, "-0.01em", "", "Riverside Tower"), (13, 400, "0", "", "Riverside Tower, District 2"), (11, 700, "0.08em", "text-transform:uppercase", "Featured project")]) + '</div>', "Tracking scale"),
    P("Small caps labels are common in dashboards and pricing tables. Without extra tracking they look cramped and become harder to scan."),
    compare('<div class="ui" style="width:220px">' + "".join(f'<div class="row between" style="padding:4px 0;border-bottom:1px solid var(--g100)"><span class="w7 c5" style="font-size:9.5px;text-transform:uppercase">{k}</span><span class="w6 c9 t-sm">{v}</span></div>' for k, v in [("Handover", "Q3 2027"), ("Ownership", "Pink book"), ("Payment", "6 stages")]) + '</div>',
            '<div class="ui" style="width:220px">' + "".join(f'<div class="row between" style="padding:4px 0;border-bottom:1px solid var(--g100)"><span class="w7 c5" style="font-size:9.5px;text-transform:uppercase;letter-spacing:.1em">{k}</span><span class="w6 c9 t-sm">{v}</span></div>' for k, v in [("Handover", "Q3 2027"), ("Ownership", "Pink book"), ("Payment", "6 stages")]) + '</div>',
            "Caps at default spacing", "Caps with +0.1em"),
    INCODE(("CSS", """h1, .display { letter-spacing: -0.03em; }
h2           { letter-spacing: -0.02em; }
h3, h4       { letter-spacing: -0.01em; }
.eyebrow,
.label-caps  { text-transform: uppercase; letter-spacing: .08em;
               font-size: .6875rem; font-weight: 700; }

/* Fluid tracking that follows fluid size */
.hero h1 { font-size: clamp(2rem, 1rem + 4vw, 4rem);
           letter-spacing: clamp(-0.035em, -0.01em - .3vw, -0.015em); }"""),
           ("Tailwind", """<p class="text-[11px] font-bold uppercase tracking-[.08em]">
  Featured project</p>
<h1 class="text-5xl font-extrabold tracking-[-0.03em]">Riverside</h1>""", "html")),
    QUICK("Are headings above 24px tracked tighter than body text?",
          "Does every all-caps label have positive letter-spacing?",
          "Is body text left at the font's default tracking?"),
],
"Use the modern type toolkit": [
    H("Before and after the toolkit"),
    P("Two small properties fix the most common typographic flaws on the web: a single orphaned word at the end of a paragraph, and headlines that break into one long line and one short one."),
    compare('<div class="ui" style="width:220px"><div class="w8 c9" style="font-size:19px;line-height:1.15">Riverside Tower opens its sales gallery this</div><div class="w8 c9" style="font-size:19px;line-height:1.15">weekend</div><div class="t-xs c6" style="margin-top:6px;line-height:1.5">Visit the gallery on Saturday or Sunday between 9am and 6pm with your</div><div class="t-xs c6" style="line-height:1.5">family.</div></div>',
            '<div class="ui" style="width:220px"><div class="w8 c9" style="font-size:19px;line-height:1.15"><span style="display:block;white-space:nowrap">Riverside Tower</span><span style="display:block;white-space:nowrap">opens its sales</span><span style="display:block;white-space:nowrap">gallery this weekend</span></div><div class="t-xs c6" style="margin-top:6px;line-height:1.5"><span style="display:block;white-space:nowrap">Visit the gallery on Saturday or</span><span style="display:block;white-space:nowrap">Sunday between 9am and 6pm</span><span style="display:block;white-space:nowrap">with your family.</span></div></div>',
            "Default wrapping", "balance + pretty"),
    P("Variable fonts add the other big change: weights between the usual steps. When 500 is too light for a button label and 600 too heavy, 550 is one line of CSS."),
    single('<div class="ui row" style="gap:10px;justify-content:center">' + "".join(f'<span class="btn btn-p" style="font-weight:{w}">{w}</span>' for w in [500, 550, 600, 650, 700]) + '</div>', "Variable weight steps", caption="With a variable font every number is a real weight, not a synthetic bold. (Static fonts in this book round to 500/600/700.)"),
    INCODE(("CSS", """:root {
  font-family: "Inter Variable", system-ui, sans-serif;
  font-optical-sizing: auto;
  font-feature-settings: "cv11", "ss01";    /* single-storey a, open digits */
  font-size-adjust: from-font;              /* steadier fallback */
}
h1, h2, h3, .card-title { text-wrap: balance; }
p, li, figcaption       { text-wrap: pretty; }
.btn                    { font-weight: 550; }
.num, td.num            { font-variant-numeric: tabular-nums slashed-zero; }"""),
           ("Tailwind", """<h2 class="text-balance">Riverside Tower opens …</h2>
<p class="text-pretty">Visit the gallery …</p>
<button class="font-[550]">Book a visit</button>""", "html")),
    QUICK("Are `text-wrap: balance` and `pretty` on headings and paragraphs?",
          "Do you serve one variable font file instead of five static ones?",
          "Do numbers that change or compare use tabular figures?"),
],
"Expressive type, used where it belongs": [
    H("One brand, two registers"),
    P("The same real-estate brand uses expressive type on its marketing page and restrained type inside the booking app. The typefaces are shared; what changes is scale, contrast and how much room the type gets."),
    compare('<div class="ui" style="width:230px;background:#0f172a;border-radius:10px;padding:14px"><div class="t-xs up w7" style="color:#94a3b8;letter-spacing:.16em">Riverside Collection</div><div class="display" style="font-size:30px;line-height:1.02;color:#fff;margin:6px 0">Quiet <i>luxury</i> by the river</div><div class="t-xs" style="color:#cbd5e1">Sixty residences. Visits by appointment.</div></div>',
            '<div class="ui card e2" style="width:230px;padding:12px"><div class="display w7 c9" style="font-size:16px">Book a private visit</div><div class="t-xs c5" style="margin-bottom:8px">Riverside Collection</div>' + field("Preferred date", "Sat, 14 Dec · 10:00", mb=8) + '<span class="btn btn-p btn-sm" style="display:block;text-align:center">Request visit</span></div>',
            "Marketing: expressive", "Product: restrained"),
    TABLE(["Use expressive type for", "Keep restrained type for"],
          [["Hero headlines and campaign pages", "Forms, filters and checkout"], ["Section openers on brand sites", "Tables, lists and dashboards"],
           ["Editorial quotes and stories", "Settings, errors and system messages"], ["Empty states with personality", "Anything users read many times a day"]]),
    INCODE(("CSS", """.hero-title {
  font-family: var(--font-display);
  font-size: clamp(2.5rem, 1rem + 6vw, 5.5rem);
  line-height: 1;
  letter-spacing: -0.03em;
  text-wrap: balance;
}
.hero-title em { font-style: italic; font-weight: 400; }

/* Product surfaces opt out of the display face entirely */
.app :is(h1, h2, h3) { font-family: var(--font-ui); }"""),
           ("HTML", """<h1 class="hero-title">Quiet <em>luxury</em> by the river</h1>""", "html")),
    QUICK("Is the display face kept out of forms, tables and settings?",
          "Does the expressive headline still work at 360px wide?",
          "Is the expressive moment one per page, not every section?"),
],
}
