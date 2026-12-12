from lib import *
from kit import *


def _row(ic, t, s, right=""):
    return (f'<div class="row between" style="padding:7px 0;border-top:1px solid var(--g100)"><div class="row" style="gap:8px">{ic}'
            f'<div><div class="w6" style="font-size:11px">{t}</div><div class="c5" style="font-size:9.5px">{s}</div></div></div>{right}</div>')


def _bullet_default(items):
    return "".join(f'<li style="font-size:11px;margin:3px 0">{t}</li>' for t in items)


def _bullet_check(items):
    return "".join(f'<div class="row" style="gap:7px;font-size:11px;margin:4px 0;align-items:flex-start"><span style="flex:none;width:15px;height:15px;border-radius:50%;background:var(--green-100);display:flex;align-items:center;justify-content:center">{icon("check", 10, "#15803d")}</span>{t}</div>' for t in items)


FEAT = ["Unlimited listings", "Lead inbox with Zalo sync", "Viewing calendar for 5 agents"]

EXTRA = {
"Upgrade the defaults": [
    H("Lists, quotes and selects, upgraded"),
    P("Most polish comes from replacing defaults that already exist on the screen. Three common ones: the bullet list in a pricing card, the blockquote in a testimonial, and the plain select in a filter bar."),
    compare('<div class="ui" style="width:220px"><div class="w7" style="font-size:12px">Agency plan</div><ul style="margin:4px 0 0 16px;padding:0">' + _bullet_default(FEAT) + '</ul></div>',
            '<div class="ui" style="width:220px"><div class="w7" style="font-size:12px;margin-bottom:4px">Agency plan</div>' + _bullet_check(FEAT) + '</div>',
            "Default bullets", "Icons that carry meaning"),
    compare('<div class="ui" style="width:220px;font-size:11px;font-style:italic;border-left:3px solid #cbd5e1;padding-left:8px">"We closed four units in the first month." — Lan, Sunrise Realty</div>',
            '<div class="ui card" style="width:210px;padding:12px">' + icon("quote", 20, "#a5b4fc") + '<div class="serif" style="font-size:13px;line-height:1.4;margin:4px 0 8px">We closed four units in the first month.</div>' + person("LN", "Lan Nguyễn", "Sales lead, Sunrise Realty", 3, size=24) + '</div>',
            "Browser blockquote", "Quote mark, serif, real person"),
    INCODE(("CSS", """.checklist { list-style: none; padding: 0; display: grid; gap: .5rem; }
.checklist li {
  display: grid; grid-template-columns: 1.25rem 1fr; gap: .5rem;
}
.checklist li::before {
  content: ""; inline-size: 1.25rem; aspect-ratio: 1; border-radius: 50%;
  background: var(--green-100) url(/icons/check-green.svg) center / .75rem
              no-repeat;
}
.testimonial blockquote {
  font: 500 1.125rem/1.45 var(--font-serif); text-wrap: pretty;
}
select { appearance: base-select; }   /* customizable select (Chromium 2025+) */"""),),
    QUICK("Have default bullets been replaced where the list carries meaning?",
          "Do quotes name a real person with a role and photo or initials?",
          "Are native controls styled, or swapped for an accessible custom version?"),
],
"Add color with accent borders": [
    H("Four places an accent border earns its keep"),
    P("A 3–4px strip of color is the cheapest way to add personality without adding noise. It works best where it also carries information."),
    single('<div class="ui" style="display:grid;grid-template-columns:1fr 1fr;gap:10px;width:440px">'
           + '<div class="card" style="padding:12px 10px 10px;background:#fff linear-gradient(var(--brand-600) 0,var(--brand-600) 3px,#fff 3px) no-repeat"><div class="t-xs c5">Top of a card</div><div class="w7" style="font-size:12px">Pro plan</div></div>'
           + '<div class="card" style="padding:10px 10px 10px 13px;background:#fff linear-gradient(90deg,var(--amber-500) 0,var(--amber-500) 3px,#fff 3px) no-repeat"><div class="t-xs c5">Side of an alert</div><div class="w7" style="font-size:12px">Deposit due 18 Dec</div></div>'
           + '<div class="card" style="padding:10px"><div class="row" style="gap:12px;font-size:11px"><span style="border-bottom:2px solid var(--brand-600);padding-bottom:3px" class="w6">Active</span><span class="c5">Sold</span><span class="c5">Draft</span></div><div class="t-xs c5" style="margin-top:4px">Under the active tab</div></div>'
           + '<div class="card" style="padding:10px"><div class="t-xs c5">Under a section heading</div><div class="w7" style="font-size:12px">Payment schedule</div><div style="width:28px;height:3px;border-radius:2px;background:var(--brand-600);margin-top:4px"></div></div>'
           + '</div>', "Accent borders with a job"),
    INCODE(("CSS", """.card-featured { border-top: 3px solid var(--brand-600); }
.alert          { border-inline-start: 4px solid var(--alert-accent); }
.alert-warning  { --alert-accent: var(--amber-500); }
.tab[aria-selected="true"] {
  box-shadow: inset 0 -2px 0 var(--brand-600);   /* no layout shift */
}
.section-title::after {
  content: ""; display: block; inline-size: 1.75rem; block-size: 3px;
  margin-block-start: .35rem; border-radius: 2px; background: var(--brand-600);
}"""),),
    QUICK("Does each accent border also mark state or importance?",
          "Are selected tabs marked with an inset shadow to avoid layout shift?",
          "Is there only one accent color per screen?"),
],
"Decorate backgrounds with restraint": [
    H("Pattern strength: pick the quiet one"),
    P("A background pattern should be noticed on the second look, not the first. The same dot grid at three strengths behind a sign-in card:"),
    trio([(lab, tone, f'<div class="ui" style="width:136px;height:100px;border-radius:10px;background-color:#f8fafc;background-image:radial-gradient({col} 1.2px,transparent 1.3px);background-size:12px 12px;display:flex;align-items:center;justify-content:center"><div class="card" style="width:92px;padding:8px;font-size:10px"><b>Sign in</b><div class="input" style="height:14px;margin-top:5px;padding:0"></div></div></div>')
          for lab, tone, col in [("Loud: 40%", "bad", "#64748b"), ("Visible: 20%", "mid", "#94a3b8"), ("Quiet: 8%", "good", "#e2e8f0")]],
         caption="The quiet version still adds texture, and the card stays the focus."),
    INCODE(("CSS", """.auth-page {
  background-color: var(--neutral-50);
  background-image:
    radial-gradient(var(--neutral-200) 1px, transparent 1.2px),   /* dots */
    radial-gradient(60rem 30rem at 80% -10%,                     /* glow */
                    oklch(from var(--brand-500) l c h / .12), transparent);
  background-size: 12px 12px, auto;
}
@media (prefers-contrast: more) {
  .auth-page { background-image: none; }
}"""),),
    QUICK("Could you remove the background decoration without losing information?",
          "Is the pattern low enough in contrast that text never sits on it unprotected?",
          "Is decoration switched off for high-contrast mode?"),
],
"Empty states are first impressions": [
    H("Three kinds of empty"),
    P("Not every empty screen is the same, and the right content depends on why it is empty. A first-use state teaches, a no-results state helps recover, and a cleared state celebrates."),
    trio([("First use", "neutral", '<div class="ui" style="width:136px;text-align:center;padding:6px 0"><div style="width:40px;height:40px;border-radius:12px;background:var(--brand-50);margin:0 auto;display:flex;align-items:center;justify-content:center">' + icon("home", 20, "#4338ca") + '</div><div class="w7" style="font-size:11px;margin-top:6px">Add your first listing</div><div class="c5" style="font-size:9px;margin:2px 0 6px">It takes about 3 minutes</div><span class="btn btn-p btn-sm">New listing</span></div>'),
          ("No results", "neutral", '<div class="ui" style="width:136px;text-align:center;padding:6px 0"><div style="width:40px;height:40px;border-radius:12px;background:#f1f5f9;margin:0 auto;display:flex;align-items:center;justify-content:center">' + icon("search", 20, "#64748b") + '</div><div class="w7" style="font-size:11px;margin-top:6px">No 3BR under ₫4B in D1</div><div class="c5" style="font-size:9px;margin:2px 0 6px">12 match in D2 and D7</div><span class="btn btn-s btn-sm">Widen area</span></div>'),
          ("All done", "neutral", '<div class="ui" style="width:136px;text-align:center;padding:6px 0"><div style="width:40px;height:40px;border-radius:12px;background:var(--green-50);margin:0 auto;display:flex;align-items:center;justify-content:center">' + icon("check", 20, "#15803d") + '</div><div class="w7" style="font-size:11px;margin-top:6px">Inbox zero</div><div class="c5" style="font-size:9px;margin:2px 0 6px">All 14 leads answered today</div><span class="btn btn-t btn-sm">View archive</span></div>')],
         caption="Each state says why it's empty and offers the one next step that fits."),
    INCODE(("HTML", """<section class="empty" aria-labelledby="empty-title">
  <div class="empty-icon" aria-hidden="true">…</div>
  <h2 id="empty-title">No 3BR under ₫4B in District 1</h2>
  <p>12 listings match in District 2 and District 7.</p>
  <button type="button" data-action="widen-area">Widen area</button>
</section>""", "html"),
           ("CSS", """.empty { display: grid; justify-items: center; gap: .5rem;
         padding-block: 3rem; text-align: center; max-inline-size: 24rem;
         margin-inline: auto; }
.empty p { color: var(--text-muted); text-wrap: balance; }""")),
    QUICK("Does each empty state say why it's empty?",
          "Is there one clear next action, matching the reason?",
          "Do no-results states suggest a nearby query that has results?"),
],
"Use fewer borders": [
    H("A settings list without a single box"),
    P("Most lists that use a border around every row can drop all of them. Spacing groups the rows, a background marks the section, and one hairline between rows is enough for scanning."),
    compare('<div class="ui" style="width:220px">' + "".join(f'<div style="border:1px solid #cbd5e1;border-radius:6px;padding:6px 8px;margin-bottom:5px;font-size:11px" class="row between"><span>{t}</span>{switch(o)}</div>' for t, o in [("Email alerts", True), ("Zalo alerts", True), ("Weekly digest", False)]) + '</div>',
            '<div class="ui" style="width:220px;background:#f8fafc;border-radius:10px;padding:4px 10px">' + "".join(f'<div style="padding:7px 0;{"border-top:1px solid #e2e8f0;" if i else ""}font-size:11px" class="row between"><span>{t}</span>{switch(o)}</div>' for i, (t, o) in enumerate([("Email alerts", True), ("Zalo alerts", True), ("Weekly digest", False)])) + '</div>',
            "A box around every row", "One tint, hairlines between"),
    INCODE(("CSS", """.settings-group {
  background: var(--surface-2); border-radius: 12px;
  padding-inline: 1rem;
}
.settings-row { display: flex; justify-content: space-between;
                align-items: center; padding-block: .75rem; }
.settings-row + .settings-row {                  /* only between rows */
  border-block-start: 1px solid var(--border-subtle);
}"""),),
    QUICK("Can any border be replaced with spacing or a background?",
          "Are dividers only between items, never around the outside too?",
          "Does any element have both a border and a shadow without reason?"),
],
"Rethink familiar components": [
    H("Radio buttons as cards, tables as lists"),
    P("A radio group for payment plans works, but the choice is about money and time, so it deserves more room. Selectable cards show the trade-off at a glance and still behave as a radio group."),
    compare('<div class="ui" style="width:220px;font-size:11px">' + "".join(f'<label class="row" style="gap:7px;margin:5px 0"><span style="width:13px;height:13px;border-radius:50%;border:1.5px solid {"#4338ca" if o else "#94a3b8"};{"box-shadow:inset 0 0 0 3px #fff;background:#4338ca" if o else ""}"></span>{t}</label>' for t, o in [("Pay in full (−3%)", False), ("12 months", True), ("24 months", False)]) + '</div>',
            '<div class="ui row" style="gap:6px;width:230px">' + "".join(f'<div style="flex:1;border:{"2px solid #4338ca;background:#eef2ff" if o else "1px solid #e2e8f0"};border-radius:9px;padding:7px 6px;font-size:10px"><div class="w7" style="font-size:11px">{a}</div><div class="c5" style="font-size:9px">{b}</div><div class="w6" style="margin-top:4px">{c}</div></div>' for a, b, c, o in [("Full", "3% off", "₫5.63B", False), ("12 mo", "0% interest", "₫484M/mo", True), ("24 mo", "4.5% interest", "₫253M/mo", False)]) + '</div>',
            "Radio list", "Selectable cards with the numbers"),
    INCODE(("HTML", """<fieldset class="plan-cards">
  <legend>Payment plan</legend>
  <label class="plan-card">
    <input type="radio" name="plan" value="12" checked>
    <strong>12 months</strong> <span>0% interest</span> <b>₫484M/mo</b>
  </label>
  …
</fieldset>""", "html"),
           ("CSS", """.plan-card { border: 1px solid var(--border-subtle); border-radius: 12px;
             padding: .75rem; cursor: pointer; }
.plan-card:has(input:checked) {
  border: 2px solid var(--brand-600); background: var(--brand-50);
}
.plan-card input { position: absolute; opacity: 0; }   /* still focusable */
.plan-card:has(input:focus-visible) { outline: 2px solid var(--focus-ring); }""")),
    QUICK("Would a richer control show the trade-off better than a list?",
          "Does the custom control keep native keyboard and screen-reader behavior?",
          "Is the selected state visible without relying on color alone?"),
],
"Design every state, not just the happy path": [
    H("A file upload, in all six states"),
    P("Upload is a good test because it has every state in a few seconds: idle, dragging over, uploading, success, partial failure and total failure. Draw all six before building one."),
    single('<div class="ui" style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;width:450px">' + "".join(
        f'<div style="border:{b};border-radius:9px;padding:8px;background:{bg};min-height:66px"><div class="row" style="gap:5px;font-size:10px" class="w6">{icon(ic, 13, col)}<b>{t}</b></div><div class="c5" style="font-size:9px;margin-top:3px">{s}</div>{extra}</div>'
        for ic, col, t, s, b, bg, extra in [
            ("upload", "#64748b", "Idle", "PDF or JPG, up to 20&nbsp;MB", "1.5px dashed #cbd5e1", "#fff", ""),
            ("upload", "#4338ca", "Drag over", "Release to upload 3 files", "1.5px dashed #4338ca", "#eef2ff", ""),
            ("file", "#4338ca", "Uploading", "contract.pdf · 2.1 of 4.8 MB", "1px solid #e2e8f0", "#fff", '<div style="margin-top:6px">' + bar(44, h=4) + '</div>'),
            ("check", "#15803d", "Done", "3 files attached", "1px solid #bbf7d0", "#f0fdf4", ""),
            ("alert", "#b45309", "Partly failed", "2 of 3 uploaded. HEIC files aren't supported.", "1px solid #fde68a", "#fffbeb", '<div style="font-size:9px;margin-top:4px;color:#4338ca" class="w6">Convert and retry</div>'),
            ("x", "#b91c1c", "Failed", "Connection lost. Nothing was saved.", "1px solid #fecaca", "#fef2f2", '<div style="font-size:9px;margin-top:4px;color:#4338ca" class="w6">Try again</div>')]) + '</div>',
           "Upload states"),
    INCODE(("JS", """// One state machine, so no state can be forgotten
const states = ["idle", "dragover", "uploading", "done", "partial", "failed"];
function render(state, ctx) {
  zone.dataset.state = state;                 // CSS styles each state
  status.textContent = {
    idle:      "Drop PDFs or JPGs, up to 20 MB",
    dragover:  `Release to upload ${ctx.count} files`,
    uploading: `${ctx.name} · ${mb(ctx.sent)} of ${mb(ctx.total)}`,
    done:      `${ctx.count} files attached`,
    partial:   `${ctx.ok} of ${ctx.count} uploaded`,
    failed:    "Connection lost. Nothing was saved.",
  }[state];
}""", "js"),
           ("CSS", """.dropzone[data-state="dragover"] { border-color: var(--brand-600);
                                   background: var(--brand-50); }
.dropzone[data-state="failed"]   { border-color: var(--red-300);
                                   background: var(--red-50); }""")),
    QUICK("Has every state been drawn: empty, loading, partial, error, success?",
          "Does each error say what happened and what was saved?",
          "Is there a retry path that keeps what already succeeded?"),
],
"Let the platform do the plumbing": [
    H("A confirm dialog with no library"),
    P("`<dialog>` gives focus trapping, Escape to close, a backdrop and correct screen-reader semantics for free. Pair it with `@starting-style` for an entry animation that needs no JavaScript timing."),
    single('<div class="ui" style="width:300px;height:160px;border-radius:12px;background:rgba(15,23,42,.45);display:flex;align-items:center;justify-content:center"><div class="card" style="width:220px;padding:14px"><div class="w7" style="font-size:13px">Withdraw this offer?</div><div class="c5" style="font-size:10.5px;margin:4px 0 12px">The seller will be told. You can make a new offer later.</div><div class="row" style="gap:6px;justify-content:flex-end"><span class="btn btn-t btn-sm">Keep offer</span><span class="btn btn-d btn-sm">Withdraw</span></div></div></div>',
           "Native dialog with backdrop"),
    INCODE(("HTML", """<dialog id="withdraw" aria-labelledby="w-title" closedby="any">
  <form method="dialog">
    <h2 id="w-title">Withdraw this offer?</h2>
    <p>The seller will be told. You can make a new offer later.</p>
    <button value="cancel" autofocus>Keep offer</button>
    <button value="confirm" class="danger">Withdraw</button>
  </form>
</dialog>
<button command="show-modal" commandfor="withdraw">Withdraw offer</button>""", "html"),
           ("CSS", """dialog { opacity: 1; scale: 1;
         transition: opacity .2s, scale .2s, display .2s allow-discrete,
                     overlay .2s allow-discrete; }
@starting-style { dialog[open] { opacity: 0; scale: .96; } }
dialog::backdrop { background: oklch(20% .02 255 / .45); }""")),
    QUICK("Are dialogs, popovers and menus built on native elements?",
          "Does focus return to the trigger when the dialog closes?",
          "Is the safe action the default focus in destructive dialogs?"),
],
}
