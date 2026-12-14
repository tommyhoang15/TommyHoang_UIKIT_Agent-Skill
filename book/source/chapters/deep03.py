from lib import *
from kit import *


def _setrow(title, desc, ctrl, pad=10):
    return (f'<div class="row between" style="padding:{pad}px 0;border-top:1px solid var(--g100);gap:10px">'
            f'<div><div class="w6 c9 t-sm">{title}</div><div class="t-xs c5">{desc}</div></div>{ctrl}</div>')


def _tile(label, value, sub="", bg="#fff", fg="var(--g900)", span="", pad=10):
    return (f'<div style="{span}background:{bg};border-radius:10px;padding:{pad}px;border:1px solid var(--g200)">'
            f'<div class="t-xs" style="color:{fg};opacity:.75">{label}</div><div class="w8" style="color:{fg};font-size:17px;line-height:1.2">{value}</div>'
            f'<div class="t-xs" style="color:{fg};opacity:.7">{sub}</div></div>')


EXTRA = {
"Start with too much space": [
    H("Three passes on one pricing card"),
    P("Here is the same card at three densities. The middle one is where most first drafts land: nothing is wrong with it, but each element is a little too close to the next. The right-hand version started at the far end, with far too much room, and gave space back until it felt calm."),
    trio([
        ("Draft: 8px", "bad", card('<div class="w7 c9 t-sm">Pro</div><div class="w8 c9" style="font-size:20px">₫390k</div><div class="t-xs c5">per seat / month</div><span class="btn btn-p btn-sm" style="margin-top:4px;display:block;text-align:center">Upgrade</span>', w=128, pad=8)),
        ("'Fine': 12px", "mid", card('<div class="w7 c9 t-sm">Pro</div><div class="w8 c9" style="font-size:20px;margin-top:2px">₫390k</div><div class="t-xs c5">per seat / month</div><span class="btn btn-p btn-sm" style="margin-top:8px;display:block;text-align:center">Upgrade</span>', w=128, pad=12)),
        ("Shipped: 20px", "good", card('<div class="w7 c9 t-sm">Pro</div><div class="w8 c9" style="font-size:20px;margin-top:6px">₫390k</div><div class="t-xs c5">per seat / month</div><span class="btn btn-p btn-sm" style="margin-top:16px;display:block;text-align:center">Upgrade</span>', w=128, pad=18)),
    ], caption="Content, type and colors are identical. Only padding and the two inner gaps change."),
    P("The redlines below show where the space went. Notice it isn't spread evenly: the gap before the button grew the most, because that is the boundary between *information* and *action*."),
    anatomy('<div class="ui card e2" style="width:250px;padding:0 20px;background:#fbe3ef">' + '<div class="red" style="height:20px;background:none">20</div>' + '<div style="background:#fff"><div class="w7 c9">Pro plan</div>' + gap(6, "") + '<div class="w8 c9" style="font-size:24px">₫390,000</div><div class="t-xs c5">per seat, billed monthly</div>' + gap(16, "16") + '<span class="btn btn-p" style="display:block;text-align:center">Upgrade to Pro</span></div>' + '<div class="red" style="height:20px;background:none">20</div>' + '</div>',
            ["**20px** frame: outer padding, equal on all sides.", "**6px** between a name and the value it names.", "**16px** before the action, the largest inner gap.", "Text never touches the frame, even at the narrowest width."],
            "Where the space went"),
    INCODE(("CSS", """/* Start generous: these are the values to remove from, not add to */
.card {
  padding: var(--space-5, 20px);
  display: grid;
  gap: var(--space-1-5, 6px);          /* tight: label ↔ value */
}
.card > .card-actions {
  margin-top: var(--space-4, 16px);    /* loose: info ↔ action */
}
/* Compact density is a deliberate opt-in, never the default */
.card[data-density="compact"] { padding: var(--space-3, 12px); }"""),
           ("Tailwind", """<article class="grid gap-1.5 rounded-xl bg-surface p-5 shadow-sm">
  <h3 class="font-semibold">Pro plan</h3>
  <p class="text-2xl font-extrabold tabular-nums">₫390,000</p>
  <p class="text-xs text-text-muted">per seat, billed monthly</p>
  <button class="mt-4 btn-primary">Upgrade to Pro</button>
</article>""", "html")),
    QUICK("Did you start from a value you thought was too big?",
          "Is the gap before an action larger than the gaps between facts?",
          "Does the dense version exist because users need density, not because space ran out?"),
],
"Use a spacing scale with real jumps": [
    H("Every gap on a screen, mapped to the scale"),
    P("A scale only helps if you can name every gap with it. Below is a settings row with each space labelled by its token. There are four values in play, and each has a job."),
    anatomy('<div class="ui card e2" style="width:300px;padding:0"><div style="padding:16px 16px 0"><div class="w7 c9">Notifications</div><div class="t-xs c5">Choose what reaches your phone.</div></div>' + gap(12, '12<span class="mk" style="width:12px;height:12px;font:700 7.5px/12px Inter;margin-left:4px">2</span>') +
            '<div style="padding:0 16px">' + _setrow("New leads " + mk(1), "When a buyer books a tour " + mk(4), switch(True), 12) + _setrow("Price changes", "Units you follow", switch(False), 12) + '</div>' + gap(16, '16<span class="mk" style="width:12px;height:12px;font:700 7.5px/12px Inter;margin-left:4px">3</span>') + '</div>',
            ["**space-3 (12px)**: padding inside each row.", "**space-3 (12px)**: header to list.", "**space-4 (16px)**: card padding, all sides.", "**space-1 (4px)**: title to its description (in the row)."],
            "Four tokens, every gap named"),
    P("Compare the two scales below. The linear one offers so many nearly identical values that two designers will pick differently every time. The geometric one makes neighbours clearly different, so the choice is quick and repeatable."),
    compare('<div class="ui">' + "".join(f'<div class="row" style="gap:6px;margin:1px 0"><span class="mono c5" style="width:22px;text-align:right;font-size:9px">{v}</span><div style="height:7px;width:{v*2.2}px;background:var(--red-500);border-radius:2px;opacity:.7"></div></div>' for v in range(10, 50, 4)) + '</div>',
            '<div class="ui">' + "".join(f'<div class="row" style="gap:6px;margin:1px 0"><span class="mono c5" style="width:22px;text-align:right;font-size:9px">{v}</span><div style="height:7px;width:{min(v*2.2,190)}px;background:var(--brand-500);border-radius:2px"></div></div>' for v in [4, 8, 12, 16, 24, 32, 48, 64, 96]) + '</div>',
            "Linear: 10 near-twins", "Geometric: 9 clear steps"),
    INCODE(("CSS", """:root {
  --space-0-5: 2px;  --space-1: 4px;   --space-1-5: 6px;
  --space-2: 8px;    --space-3: 12px;  --space-4: 16px;
  --space-5: 20px;   --space-6: 24px;  --space-8: 32px;
  --space-12: 48px;  --space-16: 64px; --space-24: 96px;
}
/* Semantic aliases keep components readable */
:root {
  --inset-control: var(--space-3);   /* inside inputs and buttons */
  --inset-card:    var(--space-5);
  --stack-tight:   var(--space-1);   /* label to value */
  --stack-group:   var(--space-6);   /* between form groups */
  --section-gap:   var(--space-16);  /* between page sections */
}"""),
           ("Lint", """// stylelint: forbid raw px in spacing properties
{
  "rules": {
    "declaration-property-value-disallowed-list": {
      "/^(margin|padding|gap)/": ["/\\\\d+px/"]
    }
  }
}""", "js")),
    QUICK("Can you name every gap on the screen with a token?",
          "Are neighbouring steps at least ~25% apart?",
          "Do components use semantic aliases rather than raw scale numbers?"),
],
"Don't fill the screen just because it's there": [
    H("Settings: description left, form right"),
    P("Settings pages are where screens get stretched the most. Instead of making each field full width, split the row: a fixed-width description column explains the section, and the form stays at a comfortable 360–420px."),
    compare(window('<div style="padding:10px">' + field("Company name", "Sunrise Realty JSC", mb=8) + field("Tax code", "0312 456 789", mb=8) + field("Billing email", "billing@sunrise.vn", mb=0) + '</div>', w=230, title="Settings"),
            window('<table style="width:100%;border-collapse:collapse;margin:0"><tr><td style="width:56px;vertical-align:top;padding:12px 8px 0 4px"><div class="w6 c9 t-xs">Company</div><div class="c5" style="font-size:9.5px;line-height:1.4;margin-top:2px">Shown on invoices and receipts.</div></td><td class="fit-in" style="vertical-align:top;padding:10px 4px 10px 0">' + field("Legal name", "Sunrise Realty", mb=8) + field("Tax code", "0312 456 789", mb=8) + field("Billing email", "billing@sunrise.vn", mb=0) + '</td></tr></table>', w=230, title="Settings"),
            "Every field full width", "Explain left, fill right"),
    P("The same idea scales up to marketing pages. A wide hero doesn't need a wide paragraph: keep the copy around 560px and let the image or the space do the rest."),
    single(window('<div class="row" style="padding:18px 20px;gap:20px;background:var(--g50)"><div style="width:220px"><div class="badge b-brand">New · Tower B</div><div class="w8 c9" style="font-size:20px;line-height:1.15;margin:8px 0 6px">River views from ₫4.2B</div><div class="t-sm c6">Two- and three-bedroom units with handover in Q3 2027.</div><span class="btn btn-p btn-sm" style="margin-top:10px">Book a visit</span></div>' + photo(140, 220, OCEAN, 12) + '</div>', w=500, title="sunrise.vn"), "A wide hero, a narrow message", caption="The copy column stays readable; the layout uses the extra width for the image, not for longer lines."),
    INCODE(("CSS", """.settings-section {
  display: grid;
  grid-template-columns: minmax(200px, 280px) minmax(0, 420px);
  gap: var(--space-8);
  padding-block: var(--space-8);
  border-top: 1px solid var(--border);
}
@media (width < 768px) {
  .settings-section { grid-template-columns: 1fr; gap: var(--space-4); }
}
.hero-copy { max-width: 35rem; }   /* ~560px, independent of the hero */"""),
           ("Tailwind", """<section class="grid gap-8 border-t py-8
                md:grid-cols-[minmax(200px,280px)_minmax(0,420px)]">
  <header>
    <h2 class="font-semibold">Company</h2>
    <p class="text-sm text-text-muted">Shown on invoices.</p>
  </header>
  <form class="grid gap-4">…</form>
</section>""", "html")),
    QUICK("Does any input stretch wider than ~480px on desktop?",
          "Is there a max-width on every block of running text?",
          "When there's spare width, is it given to images or columns, not to line length?"),
],
"Treat grids as tools, not laws": [
    H("Fixed where it should be, fluid where it can be"),
    P("A dashboard shell shows the idea best. The navigation has a fixed width because its labels don't get longer on bigger screens. The main area flexes, and inside it the card grid decides for itself how many columns fit."),
    single(window('<div class="row top" style="gap:0"><div style="width:96px;background:var(--g50);border-right:1px solid var(--g200);padding:10px 8px 14px;align-self:stretch">' +
                  "".join(f'<div class="row" style="gap:6px;padding:4px 6px;border-radius:6px;{"background:var(--brand-100);color:var(--brand-800)" if i == 0 else "color:var(--g600)"};font-size:10.5px"><span style="display:inline-block;width:12px;height:12px;flex:none">{icon(ic, 12)}</span><span>{t}</span></div>' for i, (ic, t) in enumerate([("grid", "Overview"), ("home", "Units"), ("users", "Leads"), ("chart", "Reports")])) +
                  '<div class="mono c5" style="font-size:8.5px;margin-top:30px">272px fixed</div></div><div class="grow" style="padding:10px"><div class="w7 c9 t-sm" style="margin-bottom:8px">Units</div><div class="row top" style="gap:8px">' +
                  "".join(f'<div class="card e1" style="padding:6px;width:100px;flex:none">{photo(40, 88, g, 5)}<div class="w6 c9" style="font-size:10px;margin-top:4px">{u}</div><div class="c5" style="font-size:9px">{p}</div></div>' for u, p, g in [("A-0807", "₫3.9B", SKY), ("B-1204", "₫4.6B", OCEAN), ("B-1502", "₫5.1B", DUSK)]) +
                  '</div><div class="mono c5" style="font-size:8.5px;margin-top:8px">auto-fill, minmax(240px, 1fr)</div></div></div>', w=480, title="Sunrise admin"), "Fixed nav, fluid grid"),
    TABLE(["Element", "Sizing rule", "Why"],
          [["Sidebar", "Fixed: 240–280px", "Labels don't grow with the screen"],
           ["Main column", "1fr with min 0", "Takes the remaining space"],
           ["Card grid", "auto-fill, minmax(240px,1fr)", "Column count follows the space"],
           ["Form", "max-width 420px", "Fields stay a typing length"],
           ["Article", "max-width 68ch", "Lines stay a reading length"]]),
    INCODE(("CSS", """.app {
  display: grid;
  grid-template-columns: 272px minmax(0, 1fr);  /* min 0 stops overflow */
  min-height: 100dvh;
}
.cards {
  display: grid;
  gap: var(--space-4);
  grid-template-columns: repeat(auto-fill, minmax(min(240px, 100%), 1fr));
}
/* Subgrid lines up card internals across a row */
.cards > .unit-card {
  display: grid;
  grid-row: span 3;
  grid-template-rows: subgrid;   /* photo / title / price share tracks */
}"""),
           ("Tailwind", """<div class="grid min-h-dvh grid-cols-[272px_minmax(0,1fr)]">
  <nav>…</nav>
  <main class="grid gap-4
     grid-cols-[repeat(auto-fill,minmax(min(240px,100%),1fr))]">
    …
  </main>
</div>""", "html")),
    SEE("`minmax(0, 1fr)` instead of plain `1fr` is the fix for the classic bug where a long URL or a wide table pushes the whole layout sideways."),
    QUICK("Which elements on the screen should *not* grow with the viewport?",
          "Does any grid track use `1fr` where it needs `minmax(0, 1fr)`?",
          "Do cards in a row line up their titles and prices (subgrid)?"),
],
"Relative sizes don't scale together": [
    H("Desktop and mobile, side by side"),
    P("Shrinking a design proportionally makes small text unreadable while big headings still dominate the phone. Look at what actually changed between these two versions of the same listing header."),
    compare(phone(h=300, inner='<div style="padding:4px 4px 0"><div style="height:78px;border-radius:12px 12px 6px 6px;background:linear-gradient(135deg,#a5f3fc,#0891b2 60%,#1e3a8a);margin:-4px -4px 8px"></div><div class="w8 c9" style="font-size:14px;line-height:1.1">Riverside Tower, unit B-1204</div><div class="c5" style="font-size:7px">3 bedrooms · 112 m² · District 2</div><div class="w8 cb" style="font-size:12px;margin-top:4px">₫4,600,000,000</div><span class="btn btn-p" style="font-size:7px;padding:3px 6px;margin-top:6px">Book visit</span><div style="margin-top:10px;border-top:1px solid var(--g100)"><div class="row between" style="padding:4px 0;border-bottom:1px solid var(--g100);font-size:7px"><span class="c5">Handover</span><span class="w6 c9">Q3 2027</span></div><div class="row between" style="padding:4px 0;border-bottom:1px solid var(--g100);font-size:7px"><span class="c5">Floor</span><span class="w6 c9">12 of 30</span></div><div class="row between" style="padding:4px 0;border-bottom:1px solid var(--g100);font-size:7px"><span class="c5">Facing</span><span class="w6 c9">South</span></div></div></div>'),
            phone(h=300, inner='<div style="padding:4px 4px 0"><div style="height:78px;border-radius:12px 12px 6px 6px;background:linear-gradient(135deg,#a5f3fc,#0891b2 60%,#1e3a8a);margin:-4px -4px 8px"></div><div class="w8 c9" style="font-size:16px;line-height:1.15">Riverside Tower, B-1204</div><div class="c5" style="font-size:11px;margin-top:2px">3 bed · 112 m² · District 2</div><div class="w8 cb" style="font-size:15px;margin-top:6px">₫4.6B</div><span class="btn btn-p btn-sm" style="margin-top:8px;display:block;text-align:center">Book a visit</span><div style="margin-top:12px;border-top:1px solid var(--g100)"><div class="row between" style="padding:7px 0;border-bottom:1px solid var(--g100);font-size:11px"><span class="c5">Handover</span><span class="w6 c9">Q3 2027</span></div><div class="row between" style="padding:7px 0;border-bottom:1px solid var(--g100);font-size:11px"><span class="c5">Floor</span><span class="w6 c9">12 of 30</span></div><div class="row between" style="padding:7px 0;border-bottom:1px solid var(--g100);font-size:11px"><span class="c5">Facing</span><span class="w6 c9">South</span></div></div></div>'),
            "Everything × 0.5", "Each element tuned"),
    TABLE(["Element", "Desktop", "Mobile", "Change"],
          [["Page title", "40px", "26px", "−35%"], ["Price", "24px", "20px", "−17%"], ["Body / meta", "14px", "14px", "0%"],
           ["Button padding", "12 × 24px", "12 × 16px", "width only"], ["Section gap", "96px", "48px", "−50%"]]),
    P("Big things shrink a lot, small things barely move. `clamp()` lets you encode that per element instead of with one global multiplier."),
    INCODE(("CSS", """:root {
  /* min, preferred (fluid), max: each element picks its own rate */
  --fs-display: clamp(1.625rem, 1rem + 2.6vw, 2.5rem); /* 26 → 40 */
  --fs-price:   clamp(1.25rem, 1.1rem + .6vw, 1.5rem); /* 20 → 24 */
  --fs-body:    0.875rem;                             /* fixed  */
  --section-gap: clamp(3rem, 1.5rem + 6vw, 6rem);     /* 48 → 96 */
}
.btn-lg {
  padding-block: 12px;
  padding-inline: clamp(16px, 1rem + 1vw, 24px);
}"""),
           ("Tailwind", """<h1 class="text-[clamp(1.625rem,1rem+2.6vw,2.5rem)] font-extrabold">
  Riverside Tower
</h1>
<p class="text-sm text-text-muted">3 bed · 112 m²</p>""", "html")),
    QUICK("Is body text the same size (or nearly) on phone and desktop?",
          "Do large headings and section gaps shrink faster than everything else?",
          "Does any `em`-based padding make small buttons cramped or large ones bloated?"),
],
"Make grouping unambiguous": [
    H("Three places grouping breaks"),
    P("Forms are the obvious case, but the same rule fixes article headings, card lists and toolbars. In each pair below the elements are identical; only the spacing changed."),
    trio([
        ("Heading floats", "bad", '<div class="ui" style="width:136px"><div class="t-xs c6">…the deposit is paid within 7 days.</div><div class="w7 c9 t-sm" style="margin:10px 0">Handover</div><div class="t-xs c6">Keys are released after the final check.</div></div>'),
        ("Heading belongs below", "good", '<div class="ui" style="width:136px"><div class="t-xs c6">…the deposit is paid within 7 days.</div><div class="w7 c9 t-sm" style="margin:16px 0 3px">Handover</div><div class="t-xs c6">Keys are released after the final check.</div></div>'),
        ("Toolbar in groups", "good", '<div class="ui row" style="width:auto;gap:2px;flex-wrap:nowrap">' + "".join(f'<span style="padding:4px;border-radius:5px;background:var(--g100)">{icon(i, 14, "var(--g700)")}</span>' for i in ["bold", "italic"]) + '<span style="width:10px"></span>' + "".join(f'<span style="padding:4px;border-radius:5px;background:var(--g100)">{icon(i, 14, "var(--g700)")}</span>' for i in ["list", "link"]) + '<span style="width:10px"></span><span style="padding:4px;border-radius:5px;background:var(--g100)">' + icon("image", 14, "var(--g700)") + '</span></div>'),
    ], caption="Margins carry meaning: small inside a group, large between groups."),
    P("A useful number to remember: the space *between* groups should be at least **double** the space *inside* them. Less than that and people start guessing."),
    anatomy('<div class="ui" style="width:250px">' + '<span class="label">Full name</span><div class="input">Tran Minh Anh</div>' + gap(6, "", w=250) + '<div class="help">As on your ID card ' + mk(1) + '</div>' + gap(20, "20", w=250) + '<span class="label">Phone ' + mk(2) + '</span><div class="input">+84 90 555 0101</div></div>',
            ["**4–6px**: label, input and help text form one unit.", "**20–24px**: the next field starts a new unit, at least 2× the inner gap."],
            "The 2× rule"),
    INCODE(("CSS", """.field          { display: grid; gap: var(--space-1-5); }  /* inside */
.form           { display: grid; gap: var(--space-6); }    /* between */
.form fieldset  { display: grid; gap: var(--space-6);
                  padding-top: var(--space-8);             /* sections */
                  border-top: 1px solid var(--border); }
/* Prose: headings hug what follows them */
.prose :is(h2, h3) { margin-block: 2em .5em; }
.prose :is(h2, h3) + * { margin-top: 0; }"""),
           ("HTML", """<form class="form">
  <div class="field">
    <label for="name">Full name</label>
    <input id="name" autocomplete="name">
    <p class="help" id="name-help">As on your ID card</p>
  </div>
  <div class="field">…</div>
</form>""", "html")),
    QUICK("Is the gap between groups at least twice the gap inside them?",
          "Is every heading closer to the content below than above?",
          "Do toolbar buttons that belong together sit visibly together?"),
],
"Let components respond to their container": [
    H("One component, three containers"),
    P("The same property card, written once, placed in three slots. Nothing about the viewport changed; each card reads its own container's width and chooses a layout."),
    single('<div class="ui row top" style="gap:10px">'
           '<div style="width:110px"><div class="mono c5" style="font-size:8.5px;margin-bottom:3px">&lt; 240px</div><div class="card e1" style="padding:6px"><div class="w6 c9" style="font-size:10.5px">B-1204</div><div class="c5" style="font-size:9px">₫4.6B · 3 bed</div></div></div>'
           '<div style="width:140px"><div class="mono c5" style="font-size:8.5px;margin-bottom:3px">240–480px</div><div class="card e1" style="padding:6px">' + photo(56, None, OCEAN, 5) + '<div class="w6 c9" style="font-size:10.5px;margin-top:4px">B-1204 · River view</div><div class="c5" style="font-size:9px">₫4.6B · 3 bed · 112 m²</div></div></div>'
           '<div style="width:230px"><div class="mono c5" style="font-size:8.5px;margin-bottom:3px">&gt; 480px</div><div class="card e1 row top" style="padding:6px;gap:8px">' + photo(70, 84, OCEAN, 5, "flex:none") + '<div><div class="w6 c9" style="font-size:10.5px">B-1204 · River view</div><div class="c5" style="font-size:9px">₫4.6B · 3 bed · 112 m²</div><div class="row" style="gap:4px;margin-top:6px"><span class="badge b-green" style="font-size:8.5px">Available</span><span class="badge b-gray" style="font-size:8.5px;white-space:nowrap">Q3 2027</span></div></div></div></div>'
           '</div>', "Sidebar · grid · main column", caption="Compact, stacked and side-by-side layouts, chosen by the container, not the screen."),
    INCODE(("CSS", """.unit-slot { container: unit / inline-size; }

.unit-card            { display: grid; gap: var(--space-2); }
.unit-card .photo,
.unit-card .badges    { display: none; }

@container unit (width >= 240px) {
  .unit-card .photo   { display: block; aspect-ratio: 16 / 10; }
}
@container unit (width >= 480px) {
  .unit-card          { grid-template-columns: 180px 1fr; }
  .unit-card .badges  { display: flex; }
}
/* Container units size type to the slot, not the screen */
.unit-card h3 { font-size: clamp(.875rem, 3.5cqi, 1.125rem); }"""),
           ("Tailwind", """<div class="@container">
  <article class="grid gap-2 @lg:grid-cols-[180px_1fr]">
    <img class="hidden @xs:block aspect-[16/10]" …>
    <div>
      <h3 class="font-semibold">B-1204 · River view</h3>
      <div class="hidden @lg:flex gap-1">…</div>
    </div>
  </article>
</div>""", "html")),
    QUICK("Does any component use a media query to adapt to its slot?",
          "Is `container-type` set on the slot, not the component itself?",
          "Do the small layouts keep the most important fact (price) visible?"),
],
"Bento grids need a lead cell": [
    H("When the bento lies"),
    P("The left grid looks balanced, but the biggest tile is a decorative illustration and the number that matters sits in a small corner. The right grid gives the largest cell to the headline metric and orders the rest by importance."),
    compare('<div class="ui" style="width:230px;display:grid;grid-template-columns:1.4fr 1fr;grid-template-rows:56px 56px 64px;gap:6px">'
            '<div style="grid-row:span 2;border-radius:10px;background:' + GRAPE + '"></div>' + _tile("Leads", "96", "", pad=7) + _tile("Bookings", "21", "", pad=7) + _tile("Revenue", "₫12.4B", "+18%", span="grid-column:span 2;", pad=7) + '</div>',
            '<div class="ui" style="width:230px;display:grid;grid-template-columns:1.4fr 1fr;grid-template-rows:56px 56px 64px;gap:6px">'
            + _tile("Revenue · Dec", "₫12.4B", "+18% vs Nov", bg="var(--brand-700)", fg="#fff", span="grid-row:span 2;") + _tile("Bookings", "21", "", pad=7) + _tile("Leads", "96", "", pad=7)
            + '<div style="grid-column:span 2;border-radius:10px;padding:7px;border:1px solid var(--g200)" class="row between"><span class="t-xs c5">Top unit</span><span class="w6 c9 t-xs">B-1204 · 3 bed</span></div></div>',
            "Lead cell is decoration", "Lead cell is the message"),
    P("On small screens the bento collapses. Decide the order explicitly; the grid's visual order and the source order are often different."),
    single('<div class="ui row top" style="gap:16px">' + phone(h=200, inner='<div style="padding:8px;display:grid;gap:8px">' + pin(_tile("Revenue · Dec", "₫12.4B", "+18%", bg="var(--brand-700)", fg="#fff", pad=8), 1) + pin('<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px">' + _tile("Bookings", "21", pad=7) + _tile("Leads", "96", pad=7) + '</div>', 2) + pin(_tile("Top unit", "B-1204", "3 bed", pad=7), 3) + '</div>') +
           '<div style="width:220px;padding-top:6px">' + legend("Lead tile first, full width.", "Two small KPIs stay paired.", "Supporting detail last. Radius and gap match desktop.", cols=1) + '</div></div>', "Collapsed in priority order"),
    INCODE(("CSS", """.bento {
  display: grid;
  gap: var(--space-3);
  grid-template-columns: repeat(4, 1fr);
  grid-auto-rows: minmax(120px, auto);
  grid-template-areas:
    "lead lead kpi1 kpi2"
    "lead lead top  top";
}
.bento > .lead { grid-area: lead; }
.bento > *     { border-radius: var(--radius-lg); } /* one radius */

@media (width < 640px) {
  .bento {
    grid-template-columns: 1fr 1fr;
    grid-template-areas: "lead lead" "kpi1 kpi2" "top top";
  }
}"""),
           ("HTML", """<section class="bento" aria-label="December summary">
  <article class="lead">Revenue …</article>  <!-- source order = priority -->
  <article style="grid-area:kpi1">Bookings …</article>
  <article style="grid-area:kpi2">Leads …</article>
  <article style="grid-area:top">Top unit …</article>
</section>""", "html")),
    QUICK("Is the biggest tile the most important message?",
          "Do all tiles share one radius, one gap and one border style?",
          "Is the source order the same as the priority order on mobile?"),
],
}
