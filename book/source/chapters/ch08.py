from lib import *

CHAPTER = {
    "n": 8, "title": "Finishing Touches & States", "color": "#be185d",
    "lead": "Polish rarely means adding more elements. It means upgrading the defaults you already have, and designing every state a screen can be in, not only the happy one.",
    "principles": [
        {"title": "Upgrade the defaults", "blocks": [
            P("Before reaching for illustrations or new components, look at what's already on the screen and give it a little more character."),
            compare('<div class="ui"><div class="w7" style="margin-bottom:6px">Included</div><ul style="margin:0;padding-left:18px;color:#334155"><li>Weekly cleaning</li><li>Parking space</li><li>24/7 security</li></ul></div>',
                    '<div class="ui"><div class="w7" style="margin-bottom:6px">Included</div>' + "".join(f'<div class="row" style="gap:8px;margin:4px 0">{ibox("check", "#dcfce7", "#15803d", 20, 12, 10)}<span class="c8">{t}</span></div>' for t in ("Weekly cleaning", "Parking space", "24/7 security")) + '</div>',
                    "Default bullets", "Icons that say something"),
            L("Replace **bullets** with icons: checks for features, arrows for steps, padlocks for security.",
              "Turn **quotes** into a visual element with a large, colored quotation mark.",
              "Give **links** a custom underline: thicker, offset, in a brand color (`text-decoration-thickness`, `text-underline-offset`).",
              "Style **checkboxes and radios** to match the brand with a single line: `accent-color: var(--brand-700)`."),
        ]},
        {"title": "Add color with accent borders", "blocks": [
            P("If you're not an illustrator, one of the easiest ways to add color and polish is a simple colored border in the right place."),
            single('<div class="ui row top" style="gap:14px"><div class="card e2" style="width:150px;background:#fff linear-gradient(#4338ca 0,#4338ca 4px,#fff 4px) no-repeat"><div class="w7">Pro plan</div><div class="t-sm c5">Most popular</div></div><div class="card e2" style="width:170px;background:#fff linear-gradient(90deg,#d97706 0,#d97706 4px,#fff 4px) no-repeat;padding-left:18px"><div class="w7">Payment due</div><div class="t-sm c5">Invoice #2026-114</div></div><div style="width:130px"><div class="row" style="gap:14px;border-bottom:1px solid var(--g200)"><span class="t-sm w7" style="padding:6px 0;border-bottom:3px solid #4338ca;color:#4338ca">Overview</span><span class="t-sm c5" style="padding:6px 0">Units</span></div></div></div>', "Top of a card, side of an alert, under an active tab"),
            P("Common places: across the top of a card, down the side of an alert, under the active navigation item, or across the very top of the whole page. A 3–4px stripe is enough to make a plain layout feel designed."),
        ]},
        {"title": "Decorate backgrounds with restraint", "blocks": [
            P("A page made of white sections separated by thin lines feels like a document. Small changes to the background add rhythm without adding content."),
            L("**Alternate section colors:** white, then a very light tint, then white.",
              "**Use a subtle gradient** between two hues no more than about 30° apart, so it reads as one color with light falling across it.",
              "**Add a low-contrast pattern** (dots, grid lines, topographic lines) at the edges where it won't sit behind text.",
              "**Place a single illustration or shape** in an otherwise empty corner."),
            single('<div class="ui row" style="gap:10px">' + "".join(f'<div style="width:120px;height:80px;border-radius:10px;{bg}"></div>' for bg in ("background:#f8fafc;border:1px solid #e2e8f0", "background:linear-gradient(135deg,#e0e7ff,#cffafe)", "background:#fff;border:1px solid #e2e8f0;background-image:radial-gradient(#cbd5e1 1.2px,transparent 1.3px);background-size:12px 12px", "background:#0f172a;background-image:radial-gradient(circle at 80% 20%,#6366f1 0,transparent 45%)")) + '</div>', "Tint, gradient, pattern, a single shape"),
        ]},
        {"title": "Empty states are first impressions", "blocks": [
            P("Empty states are usually designed last, if at all, and yet they're the first thing every new user sees. An empty list is an opportunity to explain what goes here and invite the first action."),
            compare('<div class="ui card e2" style="width:240px"><div class="row" style="gap:6px;margin-bottom:10px"><span class="chip">All</span><span class="chip">Open</span><span class="chip">Closed</span></div><div class="t-sm c5">No results.</div></div>',
                    '<div class="ui card e2" style="width:240px;text-align:center">' + ibox("box", "#e0e7ff", "#4338ca", 52, 24, 14) + '<div class="w7" style="margin-top:8px">No viewing requests yet</div><div class="t-sm c5" style="margin:4px 0 10px">Share a listing and requests will appear here.</div><span class="btn btn-p btn-sm">Share a listing</span></div>',
                    "Afterthought", "Designed"),
            L("An image or icon, **one sentence** of explanation and **one clear action**.",
              "**Hide controls that don't work yet:** filters, tabs and sort options are noise when there's nothing to filter."),
        ]},
        {"title": "Use fewer borders", "blocks": [
            P("Borders are the first tool people reach for when they need to separate two things, and using them everywhere makes an interface busy and cluttered. There are almost always quieter options:"),
            compare('<div class="ui" style="width:240px;border:1px solid var(--g300);border-radius:8px">' + "".join(f'<div class="row between" style="padding:8px 10px;border-bottom:1px solid var(--g300)"><span>{a}</span><span class="c6">{b}</span></div>' for a, b in (("Unit A-0807", "2 bed"), ("Unit B-1204", "3 bed"), ("Unit C-0301", "Studio"))) + '</div>',
                    '<div class="ui card e2" style="width:240px;padding:6px">' + "".join(f'<div class="row between" style="padding:8px 10px;border-radius:7px;{bg}"><span class="w6">{a}</span><span class="c5">{b}</span></div>' for a, b, bg in (("Unit A-0807", "2 bed", ""), ("Unit B-1204", "3 bed", "background:var(--g50)"), ("Unit C-0301", "Studio", ""))) + '</div>',
                    "Borders everywhere", "Shadow, tint and space"),
            L("**A box shadow** outlines an element more softly than a border.",
              "**Two different background colors** next to each other are usually enough.",
              "**Extra spacing** is the simplest separator of all."),
        ]},
        {"title": "Rethink familiar components", "blocks": [
            P("Most of us carry a default picture of each component: a dropdown is a white box with a list of words, a table is rows of plain text, radio buttons are little circles. Those defaults are a starting point, not a rule."),
            single('<div class="ui row top" style="gap:12px">' + "".join(f'<div class="card {e}" style="width:140px;padding:12px;{st}"><div class="row between">{ibox(i, "#f1f5f9", "#334155", 28, 15, 8)}<span style="width:14px;height:14px;border-radius:50%;border:{bd};display:inline-block"></span></div><div class="w7" style="margin-top:8px">{t}</div><div class="t-sm c5">{d}</div></div>' for i, t, d, e, st, bd in (("home", "Buy", "Own a unit outright", "e1", "border:1.5px solid var(--g200)", "1.5px solid #94a3b8"), ("calendar", "Rent", "12-month lease", "e2", "border:2px solid #4338ca", "5px solid #4338ca"), ("chart", "Invest", "Rental yield plan", "e1", "border:1.5px solid var(--g200)", "1.5px solid #94a3b8"))) + '</div>', "Radio buttons as selectable cards"),
            L("A **dropdown** can have sections, columns, icons and descriptions.",
              "A **table** can merge related columns, add avatars, badges and secondary text.",
              "**Radio buttons** for important choices can become selectable cards."),
        ]},
        {"title": "Design every state, not just the happy path", "new": True, "blocks": [
            P("A screen is only finished when all of its states are designed. In 2026, with AI features that stream answers and act on people's behalf, the list is longer than it used to be:"),
            TABLE(["State", "What to design", "Note for 2026"], [
                ["Empty", "Image, one sentence, one action", "Hide controls that can't be used yet"],
                ["Loading", "Skeleton that matches the real layout", "Spinners only for actions under ~1s or inside a button"],
                ["Partial / streaming", "Content that appears progressively", "Required for any AI response"],
                ["Error", "What happened and how to fix it", "Keep everything the person typed"],
                ["Success", "Short confirmation with Undo", "Toast + Undo beats an 'Are you sure?' dialog"],
                ["Offline / slow", "Is my work saved?", "Optimistic UI, then sync"],
                ["AI working", "Which step, how long, where it will stop", "Let people review and cancel"],
                ["Focus / keyboard", "Visible focus ring (`:focus-visible`)", "At least 2px, 3:1 contrast"],
            ]),
        ]},
        {"title": "Let the platform do the plumbing", "new": True, "blocks": [
            P("Popovers, tooltips, menus and modals used to require JavaScript libraries just to position and dismiss them. The web platform now handles most of it, which means fewer bugs and better accessibility for free."),
            L("**`popover` attribute:** top-layer rendering, light dismiss and keyboard handling without JavaScript. `popover=\"hint\"` is meant for tooltips.",
              "**`<dialog>`** with `showModal()` for modals, including focus trapping and the `::backdrop` layer.",
              "**CSS anchor positioning** to attach a popover to its trigger and flip it when it would overflow the viewport.",
              "**`corner-shape`** (Chromium) for squircle and bevelled corners. Use it as progressive enhancement and keep `border-radius` as the fallback."),
            CODE("""<button popovertarget="unit-menu" style="anchor-name: --unit">Options</button>
<div id="unit-menu" popover
     style="position-anchor: --unit; position-area: bottom span-right;
            position-try-fallbacks: flip-block;">
  …menu items…
</div>""", "html"),
        ]},
    ],
}
