from lib import *

def _gap_bar(px, scale=1.0):
    return f'<div class="row" style="gap:8px;margin:2px 0"><span class="mono c5" style="width:34px;text-align:right">{px}</span><div style="height:12px;width:{px*scale}px;background:var(--brand-400);border-radius:3px"></div></div>'

CHAPTER = {
    "n": 3, "title": "Layout & Spacing", "color": "#1d4ed8",
    "lead": "Whitespace is not empty space. It's how people tell what belongs together, what comes next, and what matters. Use a system for it, and start with more than you think.",
    "principles": [
        {"title": "Start with too much space", "blocks": [
            P("Designers usually add space until something stops looking cramped. That approach almost always ends one step short: the result is *acceptable* but tight, and every element feels slightly crowded by its neighbours.",
              "Flip the process. Begin with clearly too much whitespace, more than you'd ever ship, then remove it until the layout feels right. Removing space is a calmer, more deliberate decision than adding it, and you'll stop at a more generous point."),
            compare(
                '<div class="ui card e2" style="width:240px;padding:8px"><div class="t-lg w7">Monthly report</div><div class="t-sm c6">Leads rose 18% after the new tour launched.</div><span class="btn btn-p btn-sm" style="margin-top:4px">Open report</span></div>',
                '<div class="ui card e2" style="width:240px;padding:20px"><div class="t-lg w7">Monthly report</div><div class="t-sm c6" style="margin-top:4px">Leads rose 18% after the new tour launched.</div><span class="btn btn-p btn-sm" style="margin-top:14px">Open report</span></div>',
                "Added until 'fine'", "Removed until right"),
            TIP("Dense UIs (Chapter 2) are the exception, and even there, start generous and compress deliberately. You can't tell whether something is cramped by design or by accident if you never saw it with room to breathe."),
        ]},
        {"title": "Use a spacing scale with real jumps", "blocks": [
            P("If any number of pixels is allowed, every gap becomes a small debate: 12 or 14? 30 or 32? The differences are too small to see and too many to keep consistent. A **spacing scale** ends the debate by offering only a handful of values, spaced far enough apart that the right one is usually obvious."),
            P("A good scale isn't linear. At the small end, 4px is a big relative jump; at the large end, the difference between 120 and 124 is invisible. So the steps should grow as values grow, roughly 25% or more between neighbours."),
            single('<div class="ui">' + "".join(_gap_bar(v, 1.0) for v in [4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192]) + '</div>', "A 4px-based spacing scale", caption="4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 · 128 · 192 (256 for heroes)."),
            CODE("""/* Tailwind v4: one base unit, every utility is a multiple */
@theme { --spacing: 4px; }   /* p-3 = 12px, gap-6 = 24px, mt-12 = 48px */

/* Plain CSS tokens */
:root { --space-1: 4px; --space-2: 8px; --space-3: 12px; --space-4: 16px;
        --space-6: 24px; --space-8: 32px; --space-12: 48px; --space-16: 64px; }"""),
            TIP("When a gap looks wrong, don't nudge it by 2px. Jump to the next value on the scale in either direction and compare. One of them is almost always clearly better."),
        ]},
        {"title": "Don't fill the screen just because it's there", "blocks": [
            P("A 1440px browser window does not mean a login form should be 1440px wide. Content should be as wide as it needs to be and no wider. A sign-in card at 400px in the middle of a large screen is correct, not wasted space."),
            compare(
                '<div class="ui" style="width:230px;border:1px solid var(--g200);border-radius:8px;padding:10px;background:#fff"><span class="label">Email</span><div class="input" style="margin-bottom:8px">tommy@studio.vn</div><span class="label">Password</span><div class="input" style="margin-bottom:8px">••••••••</div><span class="btn btn-p" style="display:block">Sign in</span></div>',
                '<div class="ui" style="width:230px;border:1px solid var(--g200);border-radius:8px;padding:16px 24px;background:var(--g50)"><div class="card e2" style="padding:12px"><span class="label">Email</span><div class="input" style="margin-bottom:8px">tommy@studio.vn</div><span class="label">Password</span><div class="input" style="margin-bottom:8px">••••••••</div><span class="btn btn-p" style="display:block">Sign in</span></div></div>',
                "Stretched to fit", "Sized to the content"),
            P("If a section feels too narrow on its own, split the screen into columns rather than stretching the content. A settings page can put the section description on the left and the form on the right, so each part stays at a comfortable width."),
            TIP("When you're stuck on a desktop layout, design it at about 400px first. A mobile-width version tells you what the content really needs; going wider is then a question of what to add, not how to fill."),
        ]},
        {"title": "Treat grids as tools, not laws", "blocks": [
            P("Twelve-column grids are useful for keeping a layout aligned, but they lead to a subtle mistake: making every element a *percentage* of the screen. Not everything should scale with the viewport."),
            L("**Sidebars** usually work best at a fixed width (say 260–280px) with the main area flexible. A sidebar that grows to 25% of a wide screen is wasted space; at 25% of a small screen it's too cramped.",
              "**Cards and forms** should have a max-width and only shrink when the screen is smaller than that, instead of always taking half the row.",
              "**Text columns** should be limited by reading length (Chapter 4), not by grid columns."),
            CODE(""".layout   { display: grid; grid-template-columns: 272px 1fr; }
.card     { width: 100%; max-width: 420px; }      /* shrink only when needed */
.gallery  { display: grid; gap: 24px;
            grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); }"""),
            P("`minmax()` with `auto-fill` is the modern way to express 'cards are about this wide, fit as many as you can', which is what most designers mean when they reach for a percentage grid."),
        ]},
        {"title": "Relative sizes don't scale together", "blocks": [
            P("It's tempting to define everything in proportion: headings are 2.5× body text, button padding is 1em, and shrinking for mobile is a matter of shrinking the base. In practice, elements don't scale at the same rate."),
            P("A 48px desktop headline should become roughly 26–30px on a phone, while body text barely changes from 16px. Large elements shrink faster than small ones. The same is true of padding: a large button needs much more horizontal padding than a small one, not the same ratio."),
            compare(
                '<div class="ui row" style="gap:8px;justify-content:center"><span class="btn" style="font-size:11px;padding:3px 6px;background:var(--brand-700);color:#fff">Small</span><span class="btn" style="font-size:13px;padding:5px 9px;background:var(--brand-700);color:#fff">Medium</span><span class="btn" style="font-size:16px;padding:7px 12px;background:var(--brand-700);color:#fff">Large</span></div>',
                '<div class="ui row" style="gap:8px;justify-content:center"><span class="btn btn-p btn-sm">Small</span><span class="btn btn-p">Medium</span><span class="btn btn-p btn-lg" style="padding:10px 20px">Large</span></div>',
                "Padding scaled by em", "Padding tuned per size"),
            NOW("Use `clamp()` for type and space that should change smoothly with the viewport, with a minimum and maximum you choose by hand: `font-size: clamp(1.75rem, 1rem + 3vw, 3rem)`. It replaces several breakpoints and still lets each element scale at its own rate."),
        ]},
        {"title": "Make grouping unambiguous", "blocks": [
            P("Spacing is how people know what belongs together. When the gap between a label and its input is the same as the gap between two fields, the form becomes a puzzle: does this label belong to the field below it or the one above?"),
            compare(
                '<div class="ui" style="width:220px">' + "".join(f'<span class="label" style="margin:12px 0 12px">{l}</span><div class="input">{v}</div>' for l, v in [("Full name", "Tran Minh Anh"), ("Phone", "+84 90 555 0101"), ("Unit", "B-1204")]) + '</div>',
                '<div class="ui" style="width:220px">' + "".join(f'<div style="margin-bottom:16px"><span class="label">{l}</span><div class="input">{v}</div></div>' for l, v in [("Full name", "Tran Minh Anh"), ("Phone", "+84 90 555 0101"), ("Unit", "B-1204")]) + '</div>',
                "Equal gaps everywhere", "Tight inside, loose between"),
            P("The rule is simple: **space inside a group must be clearly smaller than space between groups.** Not slightly smaller, clearly smaller. The same applies to headings, which should sit closer to the paragraph they introduce than to the one above, and to list items, which should be grouped tighter than the sections around them."),
            TIP("A quick test: blur the screen (or squint). The groups you see should be the groups you meant."),
        ]},
        {"title": "Let components respond to their container", "new": True, "blocks": [
            P("For a decade, responsive design meant media queries: change the layout when the *viewport* gets narrower. That breaks down for components. A property card can sit in a wide main column, a narrow sidebar and a two-up grid on the same page, with the same viewport width each time."),
            P("**Container queries** are supported in every major browser and solve this directly: a component asks how wide its *own container* is and adapts."),
            CODE(""".card-slot { container-type: inline-size; }

.listing { display: grid; gap: 12px; }
@container (min-width: 480px) {
  .listing { grid-template-columns: 180px 1fr; }  /* photo beside text */
}"""),
            single('<div class="ui row top" style="gap:14px"><div class="card e2" style="width:150px;padding:10px"><div class="photo" style="height:70px"></div><div class="w7 t-base" style="margin-top:6px">$412,000</div><div class="t-xs c5">District 2 · 96 m²</div></div><div class="card e2 row top" style="width:300px;padding:10px"><div class="photo" style="width:110px;height:78px;flex:none"></div><div><div class="w7 t-lg">$412,000</div><div class="t-sm c6">3 bed · 2 bath · 96 m²</div><div class="t-xs c5">District 2 · listed today</div></div></div></div>', "One component, two containers", caption="The same listing component stacks in a narrow slot and goes side-by-side in a wide one."),
            P("Pair them with `field-sizing: content` for inputs and textareas that grow with what's typed, and you remove most of the JavaScript that used to measure elements."),
        ]},
        {"title": "Bento grids need a lead cell", "new": True, "blocks": [
            P("Bento layouts, grids of tiles in different sizes, are everywhere on landing pages and summary dashboards. They work because people scan these pages rather than read them, and varied tile sizes create a natural order to scan in."),
            single('<div class="ui" style="width:440px;display:grid;grid-template-columns:2fr 1fr 1fr;grid-template-rows:80px 80px;gap:8px">'
                   '<div style="grid-row:span 2;background:var(--brand-700);border-radius:12px;padding:14px;color:#fff"><div class="t-xs up" style="color:#c7d2fe">This month</div><div class="t-3xl w8">1,284</div><div class="t-sm" style="color:#e0e7ff">tour visits, +32%</div></div>'
                   '<div class="card e1" style="padding:10px"><div class="t-xs c5">Leads</div><div class="t-xl w7">96</div></div><div class="card e1" style="padding:10px"><div class="t-xs c5">Bookings</div><div class="t-xl w7">21</div></div>'
                   '<div class="card e1" style="grid-column:span 2;padding:10px"><div class="t-xs c5">Top unit</div><div class="w6">B-1204 · 3 bed, river view</div></div></div>', "Bento with a clear lead"),
            L("The **largest tile holds the most important message**. If the biggest tile is decoration, the layout lies about priority.",
              "Keep gaps and corner radii identical across tiles; the variety should come from size, not from inconsistent styling.",
              "Collapse to a single column on small screens in priority order, not in source order by accident."),
        ]},
    ],
}
