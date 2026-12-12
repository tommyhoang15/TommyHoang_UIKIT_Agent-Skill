from lib import *

def _contact(flat=True):
    if flat:
        return '''<div class="card e2 ui" style="width:250px"><div class="row" style="gap:12px"><span class="avatar av2">LT</span><div>
<div class="t-lg w7 c9">Linh Tran</div><div class="t-lg w7 c9">Sales Manager</div><div class="t-lg w7 c9">linh@sunrise.vn</div><div class="t-lg w7 c9">+84 90 123 4567</div></div></div></div>'''
    return '''<div class="card e2 ui" style="width:250px"><div class="row top" style="gap:12px"><span class="avatar av2">LT</span><div>
<div class="t-lg w7 c9">Linh Tran</div><div class="t-sm c6" style="margin-bottom:8px">Sales Manager</div><div class="t-sm c5">linh@sunrise.vn</div><div class="t-sm c5">+84 90 123 4567</div></div></div></div>'''

CHAPTER = {
    "n": 2, "title": "Hierarchy", "color": "#0f766e",
    "lead": "When everything on a screen asks for attention, nothing gets it. Hierarchy is the craft of deciding what comes first, second and third, and then making the screen say so.",
    "principles": [
        {"title": "Not everything can be important", "blocks": [
            P("Look at an interface that feels messy and you'll usually find the same root cause: every element is competing at the same volume. Names, labels, metadata, buttons and links are all dark, all bold, all similarly sized. The eye has nowhere to land, so it wanders.",
              "Good hierarchy is not about making the important thing loud. It's about making a deliberate *ranking*: one primary element, a few secondary ones, and everything else clearly tertiary. Once you have that ranking written down, the visual decisions mostly follow."),
            compare(_contact(True), _contact(False), "Everything bold", "A clear ranking",
                    caption="The data is identical. Only the ranking changed: name first, role second, contact details third."),
            H("Rank before you style"),
            P("Before you adjust a single font weight, write the screen's content as a list in order of importance. For a property card that might be: price, location, size, then agent and listing date. Disagreements about this list are product questions, and it's much cheaper to settle them in a list than in pixels."),
        ]},
        {"title": "Size is only one lever", "blocks": [
            P("The obvious way to make something more important is to make it bigger. It works, but used alone it goes wrong quickly: primary text grows until it's shouting and secondary text shrinks until it's unreadable. You have two other levers that are often better: **font weight** and **color**."),
            TABLE(["Role", "Weight", "Color (light theme)", "Size"], [
                ["Primary", "600–700", "Near-black (slate-900)", "Base or larger"],
                ["Secondary", "400–500", "Dark grey (slate-600)", "Base or one step down"],
                ["Tertiary", "400", "Mid grey (slate-500)", "One step down"],
            ]),
            compare(
                '<div class="ui" style="width:250px"><div style="font-size:24px;font-weight:700">$412,000</div><div style="font-size:11px">3 bed · 2 bath · 96 m²</div><div style="font-size:9px">Listed 3 days ago</div></div>',
                '<div class="ui" style="width:250px"><div class="t-2xl w7 c9">$412,000</div><div class="t-base w5 c6">3 bed · 2 bath · 96 m²</div><div class="t-sm c5">Listed 3 days ago</div></div>',
                "Size only", "Size, weight and color", caption="Mixing levers keeps secondary text readable while still clearly secondary."),
            P("Two weights are enough for most interfaces: a normal weight around 400–500 for body text and a bold weight around 600–700 for emphasis. Avoid weights under 400 for interface text; thin type at small sizes looks washed out and is harder to read on low-density screens."),
            TIP("Three text colors cover nearly every situation: one for primary content, one for secondary, one for tertiary. If you find yourself adding a fourth grey, check whether two of your roles are really the same."),
        ]},
        {"title": "Keep grey text off colored backgrounds", "blocks": [
            P("On a white background, grey text works because it *reduces contrast*: it sits closer to the background, so it reads as less important. On a colored background the same trick fails. Grey on blue doesn't look secondary; it looks dirty, because grey isn't part of that color family at all.",
              "The tempting fix is white text with reduced opacity. It's better, but it still looks washed out, and over an image or a pattern the background shows through the letters."),
            compare(
                '<div class="ui" style="width:250px;background:#4338ca;border-radius:10px;padding:18px"><div class="t-xl w7 cw">Pro plan</div><div class="t-sm" style="color:#94a3b8;margin-top:4px">Unlimited tours, priority support and team seats.</div></div>',
                '<div class="ui" style="width:250px;background:#4338ca;border-radius:10px;padding:18px"><div class="t-xl w7 cw">Pro plan</div><div class="t-sm" style="color:#c7d2fe;margin-top:4px">Unlimited tours, priority support and team seats.</div></div>',
                "Grey on indigo", "Indigo-tinted text", caption="Pick a lighter shade of the background's own hue instead of grey."),
            P("Instead, choose a color with the **same hue** as the background and adjust its lightness until the contrast is right: lighter on dark backgrounds, darker on light ones. In OKLCH this is trivial: keep the hue, raise or lower L."),
            CODE("""/* Secondary text on a brand-700 panel */
.panel        { background: oklch(46% 0.21 277); }
.panel .muted { color: oklch(86% 0.07 277); }  /* same hue, light */"""),
            TIP("Then measure it. Tinted secondary text still has to reach 4.5:1 for normal-size text (Chapter 5)."),
        ]},
        {"title": "Promote by demoting", "blocks": [
            P("Sometimes the main element doesn't stand out and every instinct says to make it bigger, bolder or brighter. Often the better move is the opposite: leave it alone and *turn down* the things competing with it."),
            compare(
                '<div class="ui row top" style="width:280px;gap:10px"><div class="col" style="gap:4px;width:92px"><div class="nav-item" style="background:#4338ca;color:#fff">Overview</div><div class="nav-item" style="background:#6366f1;color:#fff">Units</div><div class="nav-item" style="background:#6366f1;color:#fff">Leads</div><div class="nav-item" style="background:#6366f1;color:#fff">Reports</div></div><div class="grow"><div class="t-lg w7">Overview</div><div class="sk" style="height:60px;margin-top:8px"></div></div></div>',
                '<div class="ui row top" style="width:280px;gap:10px"><div class="col" style="gap:4px;width:92px"><div class="nav-item on">Overview</div><div class="nav-item">Units</div><div class="nav-item">Leads</div><div class="nav-item">Reports</div></div><div class="grow"><div class="t-lg w7">Overview</div><div class="sk" style="height:60px;margin-top:8px"></div></div></div>',
                "Everything loud", "Inactive items demoted", caption="The active item didn't change much. The inactive ones stopped competing."),
            P("The same idea applies to whole regions. A sidebar with a strong background color fights the main content for attention. Give it the same background as the page, or a very subtle tint, and let spacing or a hairline separate the two."),
            L("Inactive tabs and navigation items: lighter color, no background.",
              "Secondary panels: same background as the page.",
              "Icons next to text: a lighter shade than the text."),
        ]},
        {"title": "Let the data speak before the labels", "blocks": [
            P("The default way to display data is the form layout: `Label: value`, repeated. It's easy to build and it makes every row look the same, which is the problem. The labels are as prominent as the data, so the eye reads everything twice.",
              "Often you don't need the label at all. An email address looks like an email address; a phone number looks like a phone number; `$412,000` on a listing card is obviously the price."),
            compare(
                '<div class="ui card e2" style="width:250px"><div><span class="w6">Status:</span> Available</div><div><span class="w6">Units left:</span> 12</div><div><span class="w6">Handover:</span> Q3 2027</div><div><span class="w6">Price from:</span> $210,000</div></div>',
                '<div class="ui card e2" style="width:250px"><div class="row between"><span class="badge b-green">Available</span><span class="t-sm c5">Handover Q3 2027</span></div><div class="t-2xl w7 c9" style="margin-top:8px">$210,000<span class="t-sm w5 c5"> from</span></div><div class="t-sm c6">12 units left</div></div>',
                "Label: value", "Labels folded in", caption="Folding labels into the value ('12 units left') reads faster than 'Units left: 12'."),
            H("When you do need labels"),
            P("Some data is ambiguous: dashboards with several numbers, specification tables, anything where `24` could mean many things. Keep the labels, but treat them as supporting content: smaller, lighter, sometimes uppercase with extra letter-spacing. The value should still be the first thing the eye finds."),
            P("The exception is a screen where people *scan for the label*, like a technical spec sheet. There, emphasising the label is correct, because the label is what they're looking for."),
        ]},
        {"title": "Visual order is not document order", "blocks": [
            P("HTML gives us `h1` to `h6`, and it's natural to assume an `h1` should be the biggest thing on the page. It shouldn't necessarily. Semantic markup describes the *structure* of a document for assistive technology and search engines; it says nothing about how important something looks."),
            P("Section titles are a good example. In many apps the title above a panel (`Recent leads`, `Payment details`) is a label for the content, not the content itself. Making it large pulls attention away from what people came to see. It can be small, even smaller than the content under it, as long as it's clearly a heading."),
            compare(
                '<div class="ui" style="width:250px"><div style="font-size:24px;font-weight:800">Recent leads</div><div class="row" style="margin-top:10px"><span class="avatar av1">HN</span><div><div class="w6">Hanh Nguyen</div><div class="t-sm c5">2 units · today</div></div></div></div>',
                '<div class="ui" style="width:250px"><div class="t-xs w7 c5 up">Recent leads</div><div class="row" style="margin-top:10px"><span class="avatar av1">HN</span><div><div class="t-lg w7">Hanh Nguyen</div><div class="t-sm c5">2 units · today</div></div></div></div>',
                "Heading dominates", "Heading as a label"),
            TIP("Keep both concerns separate in code: use the right element (`h2`) and a utility or token for its look (`text-xs`, `text-muted`). Don't change the element to change the size."),
        ]},
        {"title": "Balance weight against contrast", "blocks": [
            P("Some elements look heavier than their size suggests. A solid icon covers more pixels than the text next to it, so even at the same color it looks bolder and pulls attention. The fix is to give it *less contrast*: a softer color balances the extra weight."),
            compare(
                '<div class="ui col" style="width:220px;gap:8px">' + "".join(f'<div class="row">{icon(n, 20, "#0f172a")}<span class="w5">{t}</span></div>' for n, t in [("home", "Dashboard"), ("chart", "Analytics"), ("user", "Customers")]) + '</div>',
                '<div class="ui col" style="width:220px;gap:8px">' + "".join(f'<div class="row">{icon(n, 20, "#94a3b8")}<span class="w5">{t}</span></div>' for n, t in [("home", "Dashboard"), ("chart", "Analytics"), ("user", "Customers")]) + '</div>',
                "Icons out-shout labels", "Icons softened"),
            P("It works the other way too. A 1px border in a light grey can look too faint, but darkening it makes it look harsh. Try making it *thicker* in the same soft color. A 2px light border carries more presence than a 1px dark one, without looking heavy."),
            L("Heavy element looks too strong → reduce contrast.", "Light element looks too weak → increase size or weight, keep the color soft."),
        ]},
        {"title": "Give every view one primary action", "blocks": [
            P("Pages with several actions often style them all as big, colorful buttons, because each one is important to someone. The result is a row of equals and a user who has to read every label to find the one they want.",
              "Rank actions the same way you rank content. There should be **one primary** action per view, a few **secondary** ones, and the rest **tertiary**."),
            TABLE(["Level", "Style", "Example"], [
                ["Primary", "Solid fill, high contrast", "Save changes, Book visit"],
                ["Secondary", "Outline or soft tint", "Preview, Export"],
                ["Tertiary", "Text-only link style", "Cancel, Learn more"],
            ]),
            compare(
                '<div class="ui row" style="gap:6px;justify-content:center"><span class="btn btn-d" style="padding:7px 11px">Delete</span><span class="btn btn-p" style="padding:7px 11px">Preview</span><span class="btn btn-p" style="background:#16a34a;padding:7px 11px">Publish</span></div>',
                '<div class="ui row" style="gap:6px;justify-content:center"><span class="btn btn-dt">Delete</span><span class="btn btn-s" style="padding:7px 11px">Preview</span><span class="btn btn-p" style="padding:7px 11px">Publish</span></div>',
                "Three equals", "Ranked actions"),
            H("Destructive doesn't mean big and red"),
            P("A delete action isn't automatically the most important one on the page. If it's not the main thing people come to do, give it a secondary or tertiary style. Save the bold red button for the confirmation step, where deleting *is* the primary action."),
        ]},
        {"title": "Show who did what: people versus AI", "new": True, "blocks": [
            P("Interfaces with an AI assistant add a dimension that classic hierarchy never had to handle: **authorship**. On the same screen you may have content the person wrote, content the AI suggests but hasn't applied, and changes the AI already made on their behalf. If those three look the same, people lose track of what they actually decided."),
            single('''<div class="ui card e3" style="width:420px"><div class="t-sm w6 c5 up" style="margin-bottom:6px">Listing description</div>
<div class="c8">Bright two-bedroom corner unit with a south-facing balcony and river view.</div>
<div style="margin-top:8px;padding:8px 10px;border:1.5px dashed var(--brand-300);border-radius:8px;background:var(--brand-50)"><div class="row t-xs w7 cb" style="gap:4px">''' + icon("sparkle", 14, "#4338ca") + '''SUGGESTED</div><div class="c7 t-sm" style="margin:3px 0 6px">Add: "Walking distance to the metro and the international school."</div><span class="btn btn-sm btn-p">Accept</span> <span class="btn btn-sm btn-t">Dismiss</span></div>
<div class="row t-xs c5" style="margin-top:8px;gap:4px">''' + icon("check", 13, "#15803d") + '''AI fixed 2 spelling mistakes · <span class="cb w6">Undo</span></div></div>''', "Three kinds of authorship", caption="The person's text is plain. A pending suggestion is dashed and tinted. Applied AI changes are reported quietly, with Undo."),
            L("**Human content** uses the normal text styles.",
              "**Pending suggestions** look provisional: dashed outline, tint, a sparkle or similar marker, and explicit Accept or Dismiss.",
              "**Actions already taken** are summarised in a low-key line with a way to review or undo."),
        ]},
        {"title": "Sharpen hierarchy as density grows", "new": True, "blocks": [
            P("Data-dense interfaces are back. Internal tools, trading screens, CRMs and analytics products serve experts who want to see more at once, and the airy, card-heavy look of the late 2010s wastes their time. Many products now ship a **compact** and a **comfortable** density setting."),
            P("Density changes which levers you have. When whitespace is scarce, you can't separate groups with big gaps, so hierarchy has to come from color, weight, alignment and hairlines instead."),
            L("Align numbers to the right and use tabular figures so columns scan vertically.",
              "Use weight and color for the one column that matters most; keep the rest at secondary color.",
              "Replace boxes with alignment: a shared left edge groups things without adding borders.",
              "Keep a clear row hover and selection state: in dense tables it's the main navigation aid."),
            TIP("Design both densities from the same tokens. Compact mode should change spacing and font-size tokens, not introduce new components."),
        ]},
    ],
}
