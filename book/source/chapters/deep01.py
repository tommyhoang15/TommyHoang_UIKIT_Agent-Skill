from lib import *
from kit import *

_wire = "font-family:'Inter';color:var(--g600)"


def _mini(n=2):
    return "".join(f'<div style="padding:6px 0;border-top:1px solid var(--g100)"><div class="row between"><span class="w6 t-xs c9">{t}</span><span class="w7 t-xs cb">{p}</span></div><div class="t-xs c5">{s}</div></div>'
                   for t, s, p in [("B-1204", "3 bed · river", "$412k"), ("A-0807", "2 bed · park", "$298k")][:n])


def _results(n=3, color=True):
    acc = "var(--brand-700)" if color else "var(--g700)"
    rows = "".join(
        f'<div class="row" style="gap:8px;padding:7px 0;border-top:1px solid var(--g100)">{photo(34, 46, grad=g, r=6)}<div class="grow"><div class="w6 t-sm">{t}</div><div class="t-xs c5">{s}</div></div><span class="w7 t-sm" style="color:{acc}">{p}</span></div>'
        for t, s, p, g in [("B-1204 · 3 bed", "River view · 96 m²", "$412k", OCEAN), ("A-0807 · 2 bed", "Park side · 72 m²", "$298k", LEAF), ("C-0301 · Studio", "Pool level · 38 m²", "$154k", WARM)][:n])
    return rows


EXTRA = {
"Design the feature, not the frame": [
    H("Let the navigation emerge"),
    P("Here is how the same product grows when you work feature first. Each step adds one real task; the navigation is only drawn once there's something to navigate between."),
    trio([
        ("1 · One task", "neutral", card('<div class="t-sm w7">Find a unit</div><div class="input ph" style="margin:6px 0 4px;font-size:11px">Search units…</div>' + _mini(), w=140, pad=9)),
        ("2 · A second task", "neutral", card('<div class="t-sm w7">Compare</div><div class="row" style="gap:5px;margin-top:6px">' + "".join(f'<div style="flex:1">{photo(30, grad=g, r=5)}<div class="t-xs w6" style="margin-top:3px">{t}</div><div class="t-xs c5">{p}</div></div>' for t, p, g in (("B-1204", "$412k", OCEAN), ("A-0807", "$298k", LEAF))) + '</div><span class="btn btn-p btn-sm" style="display:block;margin-top:8px">Book visit</span>', w=140, pad=9)),
        ("3 · Now draw the frame", "good", '<div class="ui" style="width:140px;border:1px solid var(--g200);border-radius:8px;background:#fff;overflow:hidden"><div class="row" style="gap:6px;padding:6px 8px;border-bottom:1px solid var(--g200)"><span class="t-xs c9 w7">Find</span><span class="t-xs c5">Compare</span><span class="t-xs c5">Visits</span></div><div style="padding:4px 8px">' + _mini() + '</div></div>'),
    ], caption="Three features exist before the top bar does, so the top bar can name them."),
    INCODE(("HTML", """<!-- Start the file with the task, not the shell -->
<main class="visit-request">
  <h1>Book a site visit</h1>
  <form>
    <label>Preferred date <input type="date" name="date" required></label>
    <fieldset class="slots">
      <legend>Time</legend>
      <label><input type="radio" name="slot" value="09:00"> 9:00</label>
      <label><input type="radio" name="slot" value="10:30" checked> 10:30</label>
    </fieldset>
    <button type="submit">Request visit</button>
  </form>
</main>
<!-- <header>, <nav> and <footer> come later,
     once they have something to point at -->""", "html")),
    QUICK("Can you name the one task this screen exists for, in a single sentence?",
          "Is that task designed at full fidelity before anything around it?",
          "Does every navigation item point at a feature that already has a design?"),
],
"Keep the details out for as long as possible": [
    H("The four passes, drawn"),
    P("The same property card at each level of fidelity. Notice how much you can decide at steps one and two, before a single font or color has been picked."),
    FIG('<div class="trio" style="gap:8px">' + "".join(
        f'<div class="t-col" style="width:calc(25% - 6px)"><div class="tag {tone}">{lab}</div><div class="stage" style="min-height:150px">{h}</div></div>'
        for lab, tone, h in [
            ("1 · Words", "neutral", '<div class="ui mono" style="width:112px;font-size:9.5px;line-height:1.6;color:var(--g700)">1. price<br>2. beds · area<br>3. location<br>4. photo<br>5. save · book</div>'),
            ("2 · Boxes", "neutral", f'<div class="ui" style="width:112px;{_wire}"><div class="box" style="height:44px;padding-top:13px">photo</div><div class="sk" style="height:10px;width:70%;margin:7px 0 5px"></div><div class="sk" style="height:7px;width:90%;margin-bottom:4px"></div><div class="sk" style="height:7px;width:55%"></div><div class="box" style="margin-top:7px;padding:3px">button</div></div>'),
            ("3 · Hierarchy", "mid", '<div class="ui" style="width:112px">' + photo(44, grad="linear-gradient(135deg,#cbd5e1,#64748b)", r=5) + '<div class="w8 t-lg c9" style="margin-top:5px">$412,000</div><div class="t-xs c7">3 bed · 96 m²</div><div class="t-xs c5">District 2</div><span class="btn btn-sm" style="display:block;margin-top:6px;background:var(--g800);color:#fff">Book visit</span></div>'),
            ("4 · Style", "good", '<div class="ui card e2" style="width:112px;padding:7px">' + photo(44, grad=OCEAN, r=5) + '<div class="w8 t-lg c9" style="margin-top:5px">$412,000</div><div class="t-xs c7">3 bed · 96 m²</div><div class="t-xs c5">District 2</div><span class="btn btn-p btn-sm" style="display:block;margin-top:6px">Book visit</span></div>'),
        ]) + '</div>', "Order first, then boxes, then hierarchy, then style. Each step is cheaper to throw away than the next."),
    P("A practical way to stay disciplined in a design tool or in code is a **wireframe mode**: one switch that strips styling so reviews focus on structure."),
    INCODE(("CSS", """/* Add data-fidelity="wire" to <html> while you review structure */
[data-fidelity="wire"] * {
  font-family: system-ui, sans-serif !important;
  color: #475569 !important;
  background-image: none !important;
  box-shadow: none !important;
  border-radius: 4px !important;
}
[data-fidelity="wire"] img,
[data-fidelity="wire"] video { filter: grayscale(1) contrast(.6); }
[data-fidelity="wire"] :is(button, .btn) { background: #e2e8f0 !important; }""")),
    QUICK("Did you agree on the order of content before choosing fonts?",
          "Could you throw away today's styling without losing any decisions about structure?",
          "When a stakeholder comments on color in round one, can you say which step that belongs to?"),
],
"Work in greyscale first": [
    H("A second example: a dashboard tile"),
    P("The test matters most on dense screens, where several numbers compete. Below, the colored version looks fine until you remove the color: the alert and the healthy metric have the same weight."),
    compare(
        card('<div class="row between"><div class="t-xs c5 w6">Open tickets</div><span class="badge" style="background:#e5e7eb;color:#374151">+12</span></div><div class="t-2xl w6" style="color:#6b7280">48</div><div class="t-xs" style="color:#6b7280">SLA breaches: 6</div>', w=200, style="filter:grayscale(1)"),
        card('<div class="row between"><div class="t-xs c5 w6">Open tickets</div><span class="badge b-red">+12</span></div><div class="t-2xl w8 c9">48</div><div class="row" style="gap:5px;margin-top:2px">' + icon("alert", 13, "var(--red-700)") + '<span class="t-xs w7 cr">6 SLA breaches</span></div>', w=200),
        "Relies on red", "Reads in grey too",
        caption="Both shown desaturated on the left. The right tile uses size, weight and an icon, so color is a bonus, not a crutch."),
    INCODE(("CSS", """/* A one-line hierarchy check you can toggle in DevTools */
html.qa-grey { filter: grayscale(1); }

/* And a stricter one: simulate low contrast vision */
html.qa-blur { filter: grayscale(1) blur(1.5px) contrast(.8); }"""),
           ("JS", """// Toggle with a keyboard shortcut during reviews
addEventListener("keydown", (e) => {
  if (e.altKey && e.key === "g") {
    document.documentElement.classList.toggle("qa-grey");
  }
});""", "js")),
    QUICK("In greyscale, can you find the primary action in under three seconds?",
          "Does every status still differ in shape, icon or text, not only in hue?",
          "Does the screen still read with a 1.5px blur (a quick low-vision check)?"),
],
"Design the smallest thing that ships": [
    H("What version one looks like"),
    P("A comment feature, planned in three releases. Version one is complete on its own; it just does less."),
    trio([
        ("v1 · this sprint", "good", card('<div class="t-xs w7 c9">Comments</div><div style="margin:6px 0">' + person("LT", "Linh Tran", "Can we move the visit to 3pm?", 2, size=22) + '</div><div class="input ph" style="font-size:11px">Write a comment…</div><span class="btn btn-p btn-sm" style="margin-top:6px">Post</span>', w=140, pad=9)),
        ("v2 · if people use it", "mid", card('<div class="t-xs w7 c9">Comments</div><div style="margin:6px 0">' + person("LT", "Linh Tran", "@Minh can we move…", 2, size=22) + '</div><div class="row" style="gap:4px"><span class="chip" style="font-size:10px">' + icon('heart', 9, 'var(--red-600)') + ' 3</span><span class="chip" style="font-size:10px">@ mention</span></div>', w=140, pad=9)),
        ("later · if asked", "neutral", card('<div class="t-xs w7 c5">Attachments, threads, read receipts and rich text</div><div class="box" style="margin-top:8px;font-size:10px">Parked in the file, marked "later"</div>', w=140, pad=9)),
    ], caption="Each version is usable. None of them depends on the next one to make sense."),
    INCODE(("HTML", """<!-- v1 needs no JavaScript to measure the textarea -->
<form class="comment-form" method="post">
  <label for="c" class="sr-only">Comment</label>
  <textarea id="c" name="body" rows="1" required
            placeholder="Write a comment…"></textarea>
  <button>Post</button>
</form>""", "html"),
           ("CSS", """.comment-form textarea {
  field-sizing: content;   /* grows with the text (Chromium; Safari TP) */
  min-height: 2.5lh;
  max-height: 10lh;
}""")),
    QUICK("Is every part of version one useful without the parts planned for later?",
          "Are the 'later' items written down where the team can see them?",
          "Do you know which metric will tell you whether to build version two?"),
],
"Choose a personality on purpose": [
    H("Three personalities, one component"),
    P("The fastest way to feel the levers is to keep the content identical and change only type, radius, color and voice. Each column below is internally consistent; mixing them is where products start to feel cheap."),
    trio([
        ("Formal · finance", "neutral", '<div class="ui" style="width:138px;border:1px solid var(--g300);background:#fff;padding:10px"><div class="serif w7 c9" style="font-size:14px">Transfer complete</div><div class="t-xs c6" style="margin:4px 0 8px">₫ 25,000,000 sent to Nguyen Van A.</div><span class="btn btn-sm r0" style="background:#0f172a;color:#fff;display:block">View receipt</span></div>'),
        ("Neutral · SaaS", "neutral", '<div class="ui card e2" style="width:138px;padding:10px"><div class="w7 c9" style="font-size:13.5px">Transfer complete</div><div class="t-xs c6" style="margin:4px 0 8px">₫ 25,000,000 sent to Nguyen Van A.</div><span class="btn btn-p btn-sm" style="display:block">View receipt</span></div>'),
        ("Playful · consumer", "neutral", '<div class="ui card e3 r14" style="width:138px;padding:11px;background:#fffbeb"><div class="round w8 c9" style="font-size:14px">Money sent!</div><div class="round t-xs c6" style="margin:4px 0 8px">25 triệu đồng is on its way to A.</div><span class="btn btn-sm r99 round" style="background:#f59e0b;color:#fff;display:block;font-weight:800">See receipt</span></div>'),
    ]),
    P("Put the personality in tokens, not in individual components. Then a brand change, or a second brand on the same codebase, is a theme swap."),
    INCODE(("CSS", """:root {                       /* neutral default */
  --font-display: "Inter", system-ui, sans-serif;
  --radius-control: 8px;
  --radius-card: 12px;
  --color-action: oklch(48.5% 0.15 277);
}
[data-brand="formal"] {
  --font-display: "Lora", Georgia, serif;
  --radius-control: 0;
  --radius-card: 2px;
  --color-action: oklch(21% 0.03 265);
}
[data-brand="playful"] {
  --font-display: "Nunito", system-ui, sans-serif;
  --radius-control: 999px;
  --radius-card: 20px;
  --color-action: oklch(76% 0.17 70);
}
.btn  { border-radius: var(--radius-control); background: var(--color-action); }
.card { border-radius: var(--radius-card); }
h1, h2 { font-family: var(--font-display); }""")),
    QUICK("Can you describe the personality in three adjectives everyone on the team agrees with?",
          "Do buttons, inputs and cards share one radius family?",
          "Does the copy (voice) match the visual personality?"),
],
"Limit your choices with tokens": [
    H("Three layers of tokens"),
    P("Most mature systems end up with the same three layers. Raw values describe *what exists*, semantic tokens describe *what it's for*, and component tokens describe *where it's used*. Components only ever read from the last two."),
    FIG('<div class="solo"><div class="stage"><div class="ui row" style="gap:10px;align-items:stretch;width:520px">' + "".join(
        f'<div style="flex:1;border:1px solid var(--g200);border-radius:10px;background:#fff;padding:10px"><div class="t-xs up w7" style="color:{c}">{t}</div><div class="t-xs c5" style="margin:2px 0 8px">{d}</div>{body}</div>'
        for t, c, d, body in [
            ("Raw", "var(--g600)", "What exists", '<div class="mono" style="font-size:9.5px;line-height:1.8">brand-700<br>brand-50<br>neutral-950<br>space-4 · 16px<br>radius-md · 8px</div>'),
            ("Semantic", "var(--brand-700)", "What it's for", '<div class="mono" style="font-size:9.5px;line-height:1.8">action-primary<br>surface-tint<br>text<br>space-inset-md<br>radius-control</div>'),
            ("Component", "#be185d", "Where it's used", '<div class="mono" style="font-size:9.5px;line-height:1.8">button-bg<br>badge-bg<br>button-fg<br>button-pad-x<br>button-radius</div>'),
        ]) + '</div></div></div>', "Change a raw value and every semantic alias follows. Change a semantic alias and every component follows."),
    INCODE(("CSS", """/* 1. Raw scale: generated, never used directly in components */
:root {
  --brand-50:  oklch(97.5% 0.013 205);
  --brand-700: oklch(48.5% 0.083 205);
  --space-4: 16px;
  --radius-md: 8px;
}
/* 2. Semantic: what it's for (dark mode swaps these) */
:root {
  --color-action-primary: var(--brand-700);
  --color-surface-tint:   var(--brand-50);
  --space-inset-md:       var(--space-4);
  --radius-control:       var(--radius-md);
}
/* 3. Component: optional, for parts people tune often */
.btn {
  --btn-bg: var(--color-action-primary);
  --btn-pad-x: var(--space-inset-md);
  background: var(--btn-bg);
  padding-inline: var(--btn-pad-x);
  border-radius: var(--radius-control);
}"""),
           ("Tailwind", """<!-- Tailwind v4 reads the same tokens from @theme -->
<button class="bg-action-primary text-on-action px-4 rounded-md">
  Book visit
</button>""", "html")),
    QUICK("Can you find any raw hex value or px number inside a component stylesheet?",
          "Is every semantic token named for a role, not a color?",
          "Does dark mode only change semantic tokens?"),
],
"Feed AI your system, not a blank page": [
    H("Same prompt, two systems"),
    P("Both screens below came from the same request: *a settings page for notification preferences*. The difference is what the model was allowed to use."),
    compare(
        card('<div class="w8" style="font-size:15px;color:#1e40af">Notifications</div><div style="margin:8px 0;padding:8px;border:2px solid #93c5fd;border-radius:14px"><div class="row between"><span style="font-size:12.5px;color:#374151">Email alerts</span><span style="display:inline-block;width:30px;height:16px;border-radius:4px;background:#22c55e"></span></div></div><div style="padding:8px;background:#fef3c7;border-radius:4px"><div class="row between"><span style="font-size:12px;color:#92400e">Push</span><span style="display:inline-block;width:13px;height:13px;border:1.5px solid #92400e;border-radius:2px;background:#fff"></span></div></div><span class="btn" style="margin-top:10px;background:linear-gradient(90deg,#8b5cf6,#ec4899);color:#fff;border-radius:99px">SAVE!</span>', w=220),
        card('<div class="t-lg w7 c9">Notifications</div><div class="t-xs c5" style="margin-bottom:8px">Choose how we reach you.</div>' + "".join(f'<div class="row between" style="padding:7px 0;border-top:1px solid var(--g100)"><div><div class="t-sm w6">{a}</div><div class="t-xs c5">{b}</div></div>{switch(o)}</div>' for a, b, o in (("Email", "Visit confirmations", True), ("Push", "New matching units", True), ("SMS", "Only urgent changes", False))) + '<span class="btn btn-p btn-sm" style="margin-top:8px">Save changes</span>', w=220),
        "No system given", "Components and tokens given",
        caption="Left: three invented toggle styles and a gradient button. Right: the product's own switch, list row and primary button."),
    P("The cheapest way to give a model your system is a short, strict rules file next to the code. Keep it under a page; long style guides get skimmed by people and models alike."),
    INCODE(("SKILL.md", """---
name: product-ui
description: Use when creating or editing any screen in this repo.
---
- Use only components from `src/ui`. Never write a raw <button> or <input>.
- Colors: semantic tokens only (`text`, `text-muted`, `action-primary`,
  `surface`, `border`). No hex values, no Tailwind palette classes.
- Spacing: multiples of 4px from the scale. Cards use `p-4` or `p-6`.
- One primary button per view. Destructive actions use `variant="danger-text"`
  until the confirmation step.
- Every list needs empty, loading and error states (see `src/ui/states`).
- Respect `prefers-reduced-motion`; durations come from `--duration-*`.""", "md"),
           ("components.json", """{
  "Button":  { "variants": ["primary", "secondary", "tertiary", "danger-text"],
               "rule": "one primary per view" },
  "Switch":  { "use": "on/off settings that apply immediately" },
  "Checkbox":{ "use": "choices that apply after Save" },
  "ListRow": { "slots": ["title", "description", "trailing"] }
}""", "js")),
    QUICK("Is there one short rules file a model can read before generating UI?",
          "Do generated screens import your components instead of re-creating them?",
          "Do you review AI output with the same checklist as human work?"),
],
}
