from lib import *
from kit import *


def _txn(name, sub, amt, neg=True, loud=False):
    if loud:
        return f'<div class="row between" style="padding:6px 0;border-top:1px solid var(--g200)"><div><div class="w7 c9" style="font-size:13px">{name}</div><div class="w7 c9" style="font-size:12px;white-space:nowrap">{sub}</div></div><span class="w7 c9" style="font-size:13px;white-space:nowrap;margin-left:8px">{amt}</span></div>'
    col = "var(--g900)" if neg else "var(--green-700)"
    return f'<div class="row between" style="padding:6px 0;border-top:1px solid var(--g100)"><div><div class="w6 c9 t-sm">{name}</div><div class="t-xs c5">{sub}</div></div><span class="w6 t-sm" style="color:{col};font-variant-numeric:tabular-nums;white-space:nowrap;margin-left:8px">{amt}</span></div>'


TX = [("Highlands Coffee", "Today · Card •• 4021", "−₫65,000"), ("Sunrise JSC", "Yesterday · Salary", "+₫8,500,000"), ("Grab ride", "Yesterday · Wallet", "−₫84,000")]

EXTRA = {
"Not everything can be important": [
    H("Rank, then style: a worked example"),
    P("A transaction list is a good test because every row repeats the same four pieces of data. Write the ranking down first: *merchant, amount, date, payment method*. Then let each rank take one visual level."),
    compare(card('<div class="w8 c9" style="font-size:14px;margin-bottom:4px">TRANSACTIONS</div>' + "".join(_txn(a, b, c, loud=True) for a, b, c in TX), w=226),
            card('<div class="t-sm w7 c9" style="margin-bottom:4px">Recent activity</div>' + "".join(_txn(a, b, c, neg=c.startswith("−")) for a, b, c in TX), w=226),
            "Four facts, one volume", "Merchant and amount lead",
            caption="Nothing was removed. The date and card became secondary, and the incoming salary got the only color."),
    anatomy(card('<div class="row between">' + person("LT", '<span style="white-space:nowrap">Linh Tran ' + mk(1) + '</span>', '<span style="white-space:nowrap">Sales Manager ' + mk(2) + '</span>', 2, size=36) + '<span class="badge b-green">Online</span></div><div class="divider"></div><div class="t-xs c5">linh@sunrise.vn ' + mk(3) + '</div><div class="t-xs c5">+84 90 123 4567</div><div class="row" style="gap:6px;margin-top:10px"><span class="btn btn-p btn-sm">Message</span><span class="btn btn-t btn-sm">View profile</span>' + mk(4) + '</div>', w=300),
            ["**Primary:** name, the largest and darkest text.", "**Secondary:** role, smaller and mid-grey.", "**Tertiary:** contact details, small and light; still 4.5:1.", "**Action:** one filled button, one quiet link."],
            "Four levels, one card"),
    INCODE(("CSS", """/* Three text roles cover almost everything */
:root {
  --text:        oklch(21% 0.03 265);   /* primary   */
  --text-muted:  oklch(45% 0.03 265);   /* secondary */
  --text-subtle: oklch(55% 0.02 265);   /* tertiary: check 4.5:1 per surface */
}
.contact-name { font: 600 1rem/1.3 var(--font-ui);     color: var(--text); }
.contact-role { font: 400 .875rem/1.4 var(--font-ui);  color: var(--text-muted); }
.contact-meta { font: 400 .8125rem/1.4 var(--font-ui); color: var(--text-subtle); }"""),
           ("Tailwind", """<p class="font-semibold text-text">Linh Tran</p>
<p class="text-sm text-text-muted">Sales Manager</p>
<p class="text-[13px] text-text-subtle">linh@sunrise.vn</p>""")),
    QUICK("Can you write the screen's content as a ranked list?",
          "Does each rank map to exactly one text style?",
          "Is there anything at the top rank that a user wouldn't look for first?"),
],
"Size is only one lever": [
    H("Same size, three levers"),
    P("In each row below the font size never changes. Only weight, color and letter-spacing do the work. This is how dense UIs (tables, sidebars, settings) keep hierarchy without wasting space."),
    single('<div class="ui" style="width:460px">' + "".join(
        f'<div class="row" style="padding:8px 0;border-bottom:1px solid var(--g100);gap:16px"><span class="mono c5" style="width:150px;font-size:9.5px;white-space:nowrap">{lab}</span><span style="font-size:14px;{st}">Monthly rent · ₫18,500,000</span></div>'
        for lab, st in [("size 14 · 400 · g900", "color:var(--g900)"), ("size 14 · 600 · g900", "font-weight:600;color:var(--g900)"), ("size 14 · 400 · g500", "color:var(--g500)"), ("size 14 · 700 · brand", "font-weight:700;color:var(--brand-700)"), ("size 14 · 600 · caps", "font-weight:600;color:var(--g500);text-transform:uppercase;letter-spacing:.06em;font-size:11.5px")]) + '</div>', "One size, five levels"),
    compare(card('<div class="t-3xl w4 c9">1,284</div><div class="t-lg c9">Tour visits this month</div><div class="t-lg c9">+32% vs last month</div>', w=210),
            card('<div class="t-xs w6 c5 up">Tour visits</div><div class="t-3xl w8 c9" style="margin:2px 0">1,284</div><div class="t-sm w6 cg">+32% vs last month</div>', w=210),
            "Hierarchy from size alone", "Size, weight and color together"),
    INCODE(("CSS", """.stat-label { font: 600 .75rem/1.2 var(--font-ui); letter-spacing: .06em;
              text-transform: uppercase; color: var(--text-muted); }
.stat-value { font: 800 1.875rem/1.1 var(--font-ui); color: var(--text);
              font-variant-numeric: tabular-nums; }
.stat-delta { font: 600 .875rem/1.3 var(--font-ui); color: var(--color-success); }"""),
           ("Tailwind", """<p class="text-xs font-semibold uppercase tracking-wide text-text-muted">
  Tour visits</p>
<p class="text-3xl font-extrabold tabular-nums">1,284</p>
<p class="text-sm font-semibold text-success">+32% vs last month</p>""")),
    QUICK("Is any text below 400 weight at 14px or smaller?",
          "Can you remove one font size by using weight or color instead?",
          "Do labels and values use different levers, not just different sizes?"),
],
"Keep grey text off colored backgrounds": [
    H("It happens on every colored surface"),
    P("Banners, colored cards, hero sections and dark sidebars all have the same trap. Here is the fix applied to three surfaces at once: secondary text takes the surface's own hue, raised or lowered in lightness."),
    trio([
        ("Success banner", "good", '<div class="ui" style="width:140px;background:var(--green-50);border-radius:9px;padding:10px"><div class="w7 t-sm" style="color:var(--green-900)">Payment received</div><div class="t-xs" style="color:#3f7d58">₫18.5M for unit B-1204, 2 min ago</div></div>'),
        ("Dark sidebar", "good", '<div class="ui" style="width:140px;background:#1e1b4b;border-radius:9px;padding:10px"><div class="w7 t-sm cw">Workspace</div><div class="t-xs" style="color:#a5b4fc">Sunrise · 12 members</div><div class="t-xs" style="color:#818cf8;margin-top:6px">Settings</div></div>'),
        ("Brand hero", "good", '<div class="ui" style="width:140px;background:linear-gradient(135deg,#0e7490,#155e75);border-radius:9px;padding:10px"><div class="w8 t-sm cw">Tower B opens</div><div class="t-xs" style="color:#a5f3fc">Visits from 14 Dec</div></div>'),
    ], caption="Each secondary line is the background's hue at a different lightness, checked to 4.5:1."),
    P("In OKLCH the recipe is mechanical: copy the background's hue, keep a little chroma, and move L toward white (dark surfaces) or toward black (light surfaces) until contrast passes."),
    INCODE(("CSS", """.surface-brand {
  --bg: oklch(45% 0.09 215);
  background: var(--bg);
  color: oklch(98% 0.01 215);                       /* primary  */
}
.surface-brand .muted {
  color: oklch(from var(--bg) 88% calc(c * .6) h);  /* same hue, lighter */
}
.surface-success { --bg: oklch(97% 0.03 150); background: var(--bg); }
.surface-success .muted {
  color: oklch(from var(--bg) 45% 0.09 h);          /* same hue, darker */
}""")),
    QUICK("Is there any #64748b-style grey sitting on a colored fill?",
          "Does every secondary text color share the surface's hue?",
          "Have you measured contrast, not just looked at it?"),
],
"Promote by demoting": [
    H("Demote, don't decorate"),
    P("A pricing table is a classic case. The instinct is to make the recommended plan louder: bigger, brighter, a badge, a glow. Often it's enough to quiet the other two."),
    compare('<div class="ui row" style="gap:6px;width:236px">' + "".join(f'<div class="card e2" style="flex:1;padding:8px;{st}"><div class="t-xs w7" style="color:{c}">{n}</div><div class="w8" style="font-size:15px;color:{c}">{p}</div><span class="btn btn-sm" style="display:block;margin-top:6px;background:{b};color:#fff;font-size:10px;padding:3px">Choose</span></div>' for n, p, c, b, st in (("Starter", "$9", "#1d4ed8", "#2563eb", "border:2px solid #60a5fa"), ("Pro", "$29", "#7c3aed", "#7c3aed", "border:2px solid #a78bfa"), ("Team", "$79", "#047857", "#059669", "border:2px solid #34d399"))) + '</div>',
            '<div class="ui row" style="gap:6px;width:236px">' + "".join(f'<div class="card {e}" style="flex:1;padding:8px;{st}"><div class="t-xs w6 {tc}">{n}</div><div class="w8 c9" style="font-size:15px">{p}</div><span class="btn btn-sm {b}" style="display:block;margin-top:6px;font-size:10px;padding:3px">Choose</span></div>' for n, p, tc, b, st, e in (("Starter", "$9", "c5", "btn-s", "background:var(--g50)", "e1"), ("Pro", "$29", "cb", "btn-p", "", "e3"), ("Team", "$79", "c5", "btn-s", "background:var(--g50)", "e1"))) + '</div>',
            "Three loud plans", "Two quiet, one clear",
            caption="The middle plan didn't get louder. The others lost their color and elevation."),
    INCODE(("CSS", """.plan {
  background: var(--color-surface-sunken);
  box-shadow: var(--shadow-1);
}
.plan .btn {
  background: var(--color-surface);
  color: var(--text);
  border: 1px solid var(--color-border);
}
.plan.is-featured { background: var(--color-surface); box-shadow: var(--shadow-3); }
.plan.is-featured .btn {
  background: var(--color-action-primary);
  color: var(--color-on-action);
  border-color: transparent;
}"""),
           ("Tailwind", """<article class="bg-surface-sunken shadow-e1 ...">…</article>
<article class="bg-surface shadow-e3 ...">  <!-- featured -->
  <button class="bg-action-primary text-on-action">Choose</button>
</article>""")),
    QUICK("Before making something louder, did you try making its neighbours quieter?",
          "Is there only one element on the screen with the strongest treatment?",
          "Do inactive nav items and secondary panels share the page background?"),
],
"Let the data speak before the labels": [
    H("More ways to fold labels into data"),
    L("**Units carry meaning:** `96 m²`, `3 bed`, `12 units left` need no label.",
      "**Icons can replace short labels** when the icon is unambiguous: a bed, a bath, a calendar.",
      "**Sentences beat key–value pairs** for status: *Handover in Q3 2027* reads faster than *Handover: Q3 2027*."),
    compare(card("".join(f'<div class="row between t-sm" style="padding:3px 0"><span class="c5">{a}:</span><span class="c9 w6">{b}</span></div>' for a, b in (("Bedrooms", "3"), ("Bathrooms", "2"), ("Area", "96 m²"), ("Floor", "12"), ("Direction", "South"))), w=200),
            card('<div class="row" style="gap:12px;flex-wrap:nowrap">' + "".join(f'<span class="row t-sm w6 c9" style="gap:4px;white-space:nowrap">{icon(i, 14, "var(--g500)")}{t}</span>' for i, t in (("bed", "3"), ("bath", "2"), ("area", "96 m²"))) + '</div><div class="t-sm c6" style="margin-top:8px">12th floor, facing south</div>', w=200),
            "Five labels", "Icons and a sentence"),
    INCODE(("HTML", """<!-- Keep a text alternative when an icon replaces the label -->
<ul class="facts">
  <li><svg aria-hidden="true">…</svg><span class="sr-only">Bedrooms:</span> 3</li>
  <li><svg aria-hidden="true">…</svg>
      <span class="sr-only">Bathrooms:</span> 2</li>
  <li><svg aria-hidden="true">…</svg><span class="sr-only">Area:</span> 96 m²</li>
</ul>""", "html"),
           ("CSS", """.facts { display: flex; gap: 12px; font-weight: 600; }
.facts li { display: inline-flex; align-items: center; gap: 4px; }
.facts svg { width: 14px; height: 14px; color: var(--text-muted); }
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden;
           clip-path: inset(50%); white-space: nowrap; }""")),
    QUICK("Could any label be dropped because the value's format explains it?",
          "Where an icon replaces a label, is there a text alternative for screen readers?",
          "On a spec-sheet style screen, did you deliberately keep the labels strong?"),
],
"Visual order is not document order": [
    H("Section titles as labels"),
    P("A settings page shows the pattern well. The page title is a real heading; section titles are small, quiet labels that help people scan without competing with the settings themselves."),
    compare(card('<div class="t-xl w8 c9">Account</div><div class="t-lg w8 c9" style="margin:6px 0 2px">Profile</div><div class="t-sm c6">Name, photo and bio</div><div class="t-lg w8 c9" style="margin:8px 0 2px">Security</div><div class="t-sm c6">Password and 2-step sign-in</div>', w=210),
            card('<div class="t-xl w8 c9">Account</div><div class="t-xs w7 c5 up" style="margin:10px 0 3px">Profile</div><div class="t-sm w6 c9">Name, photo and bio</div><div class="t-xs w7 c5 up" style="margin:10px 0 3px">Security</div><div class="t-sm w6 c9">Password and 2-step sign-in</div>', w=210),
            "Every heading shouts", "Headings as labels"),
    INCODE(("HTML", """<section aria-labelledby="sec-security">
  <h2 id="sec-security" class="section-label">Security</h2>
  …
</section>""", "html"),
           ("CSS", """/* The element stays h2 for structure; the class decides the look */
.section-label { font: 700 .75rem/1.2 var(--font-ui); letter-spacing: .08em;
                 text-transform: uppercase; color: var(--text-muted); margin: 0 0 4px; }""")),
    QUICK("Does every page still have one h1 and a logical heading outline?",
          "Is any heading visually louder than the content it introduces?"),
],
"Balance weight against contrast": [
    H("Borders, icons and fills"),
    trio([
        ("Thin and dark: harsh", "bad", '<div class="ui" style="width:138px"><div class="input" style="border:1px solid #334155">Search units</div><div class="row" style="gap:10px;margin-top:8px">' + icon("home", 18, "#0f172a") + icon("chart", 18, "#0f172a") + icon("users", 18, "#0f172a") + '</div></div>'),
        ("Thin and light: lost", "mid", '<div class="ui" style="width:138px"><div class="input" style="border:1px solid #eef2f7">Search units</div><div class="row" style="gap:10px;margin-top:8px">' + icon("home", 18, "#e2e8f0") + icon("chart", 18, "#e2e8f0") + icon("users", 18, "#e2e8f0") + '</div></div>'),
        ("Thicker, softer: right", "good", '<div class="ui" style="width:138px"><div class="input" style="border:1.5px solid #cbd5e1">Search units</div><div class="row" style="gap:10px;margin-top:8px">' + icon("home", 18, "#94a3b8") + icon("chart", 18, "#94a3b8") + icon("users", 18, "#94a3b8") + '</div></div>'),
    ]),
    P("Contrast rules still apply to the softened version. Input borders and meaningful icons need **3:1** against their background under WCAG 2.2 (non-text contrast); decorative icons next to a text label don't."),
    INCODE(("CSS", """.nav-item svg       { color: var(--text-subtle); }      /* softer than the label */
.nav-item[aria-current="page"] svg { color: var(--color-action-primary); }
.input              { border: 1.5px solid var(--color-border-strong); } /* ≥ 3:1 */""")),
    QUICK("Do solid icons next to text use a lighter color than the text?",
          "Do input borders reach 3:1 against the surface?"),
],
"Give every view one primary action": [
    H("One primary per view, not per component"),
    P("A screen is often made of components that were each designed alone, each with its own filled button. Put them together and nothing leads. Decide the primary at the level of the *view*."),
    compare(window('<div class="ui"><div class="row between"><span class="w7">Unit B-1204</span><span class="btn btn-p btn-sm">Edit</span></div><div class="row between" style="margin-top:8px"><span class="t-sm c6">3 visits booked</span><span class="btn btn-p btn-sm">Add visit</span></div><div class="row between" style="margin-top:8px"><span class="t-sm c6">Price ₫9.6B</span><span class="btn btn-p btn-sm">Share</span></div></div>', title="unit/B-1204"),
            window('<div class="ui"><div class="row between"><span class="w7">Unit B-1204</span><span class="btn btn-t btn-sm">Edit</span></div><div class="row between" style="margin-top:8px"><span class="t-sm c6">3 visits booked</span><span class="btn btn-p btn-sm">Add visit</span></div><div class="row between" style="margin-top:8px"><span class="t-sm c6">Price ₫9.6B</span><span class="btn btn-s btn-sm">Share</span></div></div>', title="unit/B-1204"),
            "Three primaries", "One leads"),
    H("The four button variants"),
    single('<div class="ui row" style="gap:14px;justify-content:center"><span class="btn btn-p">Publish</span><span class="btn btn-s">Preview</span><span class="btn btn-t">Cancel</span><span class="btn btn-dt">Delete draft</span></div>', "Primary · Secondary · Tertiary · Destructive (quiet)"),
    INCODE(("CSS", """.btn            { font: 600 .875rem/1.4 var(--font-ui); padding: 8px 14px;
                  border-radius: var(--radius-control); border: 1px solid transparent; }
.btn-primary    { background: var(--color-action-primary); color: var(--color-on-action); }
.btn-secondary  { background: var(--color-surface); color: var(--text);
                  border-color: var(--color-border-strong); }
.btn-tertiary   { background: transparent; color: var(--color-link); padding-inline: 4px; }
.btn-danger-text{ background: transparent; color: var(--color-danger); padding-inline: 4px; }
.btn-danger     { background: var(--color-danger); color: #fff; } /* confirm step only */"""),
           ("Tailwind", """<button class="btn btn-primary">Publish</button>
<button class="btn btn-secondary">Preview</button>
<button class="btn btn-tertiary">Cancel</button>""")),
    QUICK("Is there exactly one filled button in the visible viewport?",
          "Is the red filled button reserved for the confirmation step?",
          "Are tertiary actions styled as links, not as ghost buttons with borders?"),
],
"Show who did what: people versus AI": [
    H("Authorship in a chat thread"),
    P("In conversational products the same three states appear: what the person wrote, what the assistant answered, and what the assistant *did*. Actions need the strongest visual distinction, because they have consequences."),
    single('<div class="ui" style="width:360px;background:#fff;border:1px solid var(--g200);border-radius:12px;padding:12px" >' + chat("Find me 2-bed units under ₫7B with a river view", me=True) + '<div style="height:8px"></div>' + chat("I found 4 units. The best match is A-0807 on the 8th floor.", ai=True) + '<div style="margin:10px 0 0 32px;border:1px solid var(--brand-200);background:var(--brand-50);border-radius:10px;padding:8px 10px"><div class="row" style="gap:6px">' + icon("check", 13, "var(--brand-700)") + '<span class="t-xs w7" style="color:var(--brand-800)">Action taken</span></div><div class="t-xs c7" style="margin-top:2px">Saved 4 units to "River view shortlist"</div><div class="t-xs w6 cb" style="margin-top:4px">Undo · Open list</div></div></div>', "Message, answer, action"),
    INCODE(("CSS", """.msg-user      { background: var(--color-action-primary); color: var(--color-on-action);
                 border-radius: 14px 14px 4px 14px; margin-inline-start: auto; }
.msg-assistant { background: var(--color-surface-sunken); border-radius: 14px 14px 14px 4px; }
.ai-action     { border: 1px solid var(--color-ai-border); background: var(--color-ai-surface);
                 border-radius: 10px; padding: 8px 10px; }
.ai-suggestion { border: 1.5px dashed var(--color-ai-border); }   /* not applied yet */""")),
    QUICK("Can a person tell at a glance what they wrote versus what the AI wrote?",
          "Does every AI action show what changed and offer Undo?",
          "Are pending suggestions visually provisional (dashed, tinted, labelled)?"),
],
"Sharpen hierarchy as density grows": [
    H("A compact table that still has a hierarchy"),
    single('<div class="ui" style="width:480px"><table class="tbl"><thead><tr><th>Unit</th><th>Status</th><th>Agent</th><th class="num">Price</th><th class="num">Views</th></tr></thead><tbody>' + "".join(
        f'<tr><td><span class="w6 c9">{u}</span> <span class="c5 t-xs">{t}</span></td><td><span class="badge {bc}">{s}</span></td><td class="c6">{a}</td><td class="num w6 c9" style="font-variant-numeric:tabular-nums">{p}</td><td class="num c6" style="font-variant-numeric:tabular-nums">{v}</td></tr>'
        for u, t, s, bc, a, p, v in [("B-1204", "3 bed", "Available", "b-green", "Linh T.", "₫9,600M", "1,204"), ("A-0807", "2 bed", "Reserved", "b-amber", "Minh L.", "₫6,850M", "873"), ("C-0301", "Studio", "Sold", "b-gray", "Anh T.", "₫3,120M", "412"), ("B-0905", "2 bed", "Available", "b-green", "Linh T.", "₫7,240M", "655")]) + '</tbody></table></div>', "Weight for the key column, tabular numbers, quiet everything else"),
    INCODE(("CSS", """[data-density="compact"] {
  --row-pad-y: 6px;  --row-pad-x: 8px;  --text-row: .8125rem;
}
[data-density="comfortable"] {
  --row-pad-y: 12px; --row-pad-x: 12px; --text-row: .875rem;
}
.table td { padding: var(--row-pad-y) var(--row-pad-x); font-size: var(--text-row); }
.table td.num { text-align: right; font-variant-numeric: tabular-nums; }
.table tbody tr:hover { background: var(--color-surface-hover); }
.table tbody tr[aria-selected="true"] { background: var(--color-surface-selected); }""")),
    QUICK("Are numbers right-aligned with tabular figures?",
          "Is only one column (the identifier) in a heavier weight?",
          "Does compact mode change tokens only, not components?"),
],
}
