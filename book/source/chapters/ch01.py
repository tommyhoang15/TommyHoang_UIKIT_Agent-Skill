from lib import *

def _visit_form(color=True):
    acc = "var(--brand-700)" if color else "var(--g800)"
    soft = "var(--brand-50)" if color else "var(--g100)"
    return f'''<div class="card e3 ui" style="width:270px">
<div class="t-lg w7">Book a site visit</div><div class="t-sm c5" style="margin-bottom:12px">Sunrise Residences · Tower B</div>
<span class="label">Preferred date</span><div class="input" style="margin-bottom:10px">Sat, 14 Dec</div>
<span class="label">Time</span>
<div class="row" style="gap:6px;margin-bottom:12px"><span class="chip" style="flex:1;text-align:center;padding:4px 0">9:00</span><span class="chip" style="flex:1;text-align:center;padding:4px 0;background:{soft};color:{acc};font-weight:700">10:30</span><span class="chip" style="flex:1;text-align:center;padding:4px 0">14:00</span><span class="chip" style="flex:1;text-align:center;padding:4px 0">16:30</span></div>
<span class="btn" style="background:{acc};color:#fff;display:block">Request visit</span></div>'''

def _shell():
    return '''<div class="ui" style="width:270px;border:1px solid var(--g300);border-radius:8px;background:#fff">
<div class="row between" style="padding:8px 10px;border-bottom:1px solid var(--g200)"><div class="box" style="padding:4px 18px">LOGO</div><div class="row" style="gap:6px"><div class="sk" style="width:34px;height:8px"></div><div class="sk" style="width:34px;height:8px"></div><div class="sk" style="width:34px;height:8px"></div></div></div>
<div class="row top" style="gap:0"><div style="width:70px;border-right:1px solid var(--g200);padding:10px 8px;height:190px"><div class="sk" style="height:8px;margin-bottom:8px"></div><div class="sk" style="height:8px;margin-bottom:8px"></div><div class="sk" style="height:8px"></div></div>
<div class="grow" style="padding:12px"><div class="box" style="height:166px;padding-top:70px">content goes here?</div></div></div></div>'''

CHAPTER = {
    "n": 1, "title": "Starting from Zero", "color": "#4338ca",
    "lead": "Most bad interfaces are decided in the first hour: the shell gets drawn before the feature, details get polished before the idea works. Start smaller and in the right order.",
    "principles": [
        {"title": "Design the feature, not the frame", "blocks": [
            P("When you open a blank canvas for a new product, the instinct is to draw the frame: a top bar with a logo, a sidebar, a footer. It feels like progress. But the frame is the part you know least about, because the frame exists to serve features you haven't designed yet.",
              "An app *is* its features. A property platform is a way to find a unit, compare it and book a visit. Start with the actual thing a person does, here a visit request, and design that well. Navigation becomes obvious once you have three or four real features and can see how people move between them."),
            compare(_shell(), _visit_form(), "Frame first", "Feature first",
                    caption="Left: an hour spent on a shell with nothing to put in it. Right: the same hour spent on the one task the product exists for."),
            P("Designing the feature first also gives you something to test. A navigation bar can't be validated; a booking form can be put in front of a salesperson tomorrow."),
            TIP("When you're stuck on a layout, ask: *what is the single most important thing a person does on this screen?* Design only that, at full fidelity, and let everything else wait."),
        ]},
        {"title": "Keep the details out for as long as possible", "blocks": [
            P("Typefaces, shadows and icons are fun, and that's the problem: they're the most enjoyable decisions and the least important ones early on. Spend twenty minutes picking a font and you've learned nothing about whether the flow works.",
              "In the first round, work with a thick marker or a plain wireframe in one grey. A fat pen physically prevents you from fussing over 13px versus 14px. You're deciding *what* goes on the screen and in what order, not how it looks."),
            H("A useful order of fidelity"),
            OL("**Words and order.** List what the screen must say and do, most important first.",
               "**Boxes.** Arrange those items with rough sizes. No color, one font.",
               "**Hierarchy.** Size, weight and greys only (see the next principle).",
               "**Style.** Color, depth, imagery, motion, in that order."),
            P("Each step is cheap to throw away, which is the point. Throwing away step four is expensive, and you'll defend work you shouldn't."),
            NOW("AI tools can now jump straight to a polished mockup from a sentence. That makes this principle *more* important, not less: a beautiful draft hides structural problems. Use generated screens as a source of ideas at step two, then rebuild the structure yourself."),
        ]},
        {"title": "Work in greyscale first", "blocks": [
            P("Color is the most powerful tool for hierarchy, which is exactly why you should take it away at the start. Without it, you're forced to make the important things important using spacing, size, weight and contrast. When those are right, color adds polish. When they're wrong, color becomes a patch that hides the problem until someone sees the screen in dark mode, in sunlight or with low vision."),
            compare(_visit_form(False), _visit_form(True), "Greyscale pass", "Color added last",
                    caption="If the greyscale version already reads clearly, color only needs to reinforce it."),
            P("A practical test: take a screenshot of your design and desaturate it. If the primary action no longer stands out, the hierarchy depends on color alone, and roughly one in twelve men will never see it the way you do."),
            TIP("In Figma, keep a greyscale variable mode in your color collection. Switching the whole file to it is a one-click hierarchy check."),
        ]},
        {"title": "Design the smallest thing that ships", "blocks": [
            P("Every feature has a version you can build this sprint and a version that needs three more. Design the first one. Comment threads don't need attachments, reactions and @-mentions on day one; a text box and a Post button prove whether people comment at all.",
              "This isn't about lowering ambition. It's about not designing in a vacuum. Once the simple version is live, you have real usage to tell you which of the nice-to-haves matter, and you'll find edge cases you'd never have imagined from a blank canvas."),
            H("Work in short loops"),
            L("Design a simple version of one feature.", "Build it (or have it built) for real.", "Use it, find what's awkward, fix it.", "Only then move to the next feature."),
            P("Edge cases are far easier to solve in a working product than in your head, because the product tells you which ones actually happen."),
            NOW("If you also own the roadmap, this maps directly onto release planning: every feature should have a v1 design that is complete without its nice-to-haves. Mark the rest explicitly as *later* in the file, so nobody builds them by accident."),
        ]},
        {"title": "Choose a personality on purpose", "blocks": [
            P("Every interface has a personality whether you choose one or not. A banking app and a children's reading app can use the same components and still feel completely different. The difference comes from a handful of levers you can set deliberately:"),
            TABLE(["Lever", "More serious", "More friendly"], [
                ["Typeface", "Neutral sans or a refined serif", "Rounded sans, generous x-height"],
                ["Color", "Deep blues, inks, restrained accents", "Warmer hues, brighter accents"],
                ["Corner radius", "0–4px, consistent", "12px and up, pills for buttons"],
                ["Spacing", "Denser, tighter rhythm", "Airy, larger padding"],
                ["Voice", "Precise, formal, short", "Conversational, warm, playful"],
            ]),
            compare(
                '<div class="ui" style="width:250px;border:1px solid var(--g300);background:#fff;padding:16px"><div class="serif w7 t-xl c9">Portfolio review</div><div class="t-sm c6" style="margin:6px 0 14px">Quarterly statement ready for your approval.</div><span class="btn r0" style="background:#0f172a;color:#fff">Review statement</span></div>',
                '<div class="ui card e3 r14" style="width:250px;padding:18px"><div class="round w8 t-xl c9 row" style="gap:6px">You did it! ' + icon("sparkle", 18, "#f59e0b") + '</div><div class="round t-sm c6" style="margin:6px 0 14px">Seven days in a row. Ready for chapter 4?</div><span class="btn r99 round" style="background:#f59e0b;color:#fff;font-weight:800">Keep reading</span></div>',
                "Serious", "Friendly", caption="Same structure, two personalities: type, radius, color and voice do all the work."),
            P("The most common mistake isn't picking the wrong personality, it's mixing them: square inputs next to pill buttons, a playful empty state on top of a formal form. Pick once, then apply it everywhere."),
        ]},
        {"title": "Limit your choices with tokens", "new": True, "blocks": [
            P("Designing interfaces involves hundreds of tiny numeric choices. If every one is made fresh (is this gap 18px or 20px? is this grey #6b7280 or #64748b?), you'll be slow and inconsistent. The fix is to decide the options in advance and then only choose among them.",
              "In 2018 this was advice; in 2026 it has a name and a toolchain. **Design tokens** are those predefined options stored as named values: `space-4`, `text-lg`, `brand-700`, `shadow-2`, `duration-fast`. They live in Figma Variables and in code as CSS custom properties or a Tailwind `@theme`, so designers and developers draw from one source."),
            compare(
                '<div class="ui mono" style="width:240px;line-height:1.9"><div>padding: 13px</div><div>padding: 18px</div><div>margin: 22px</div><div>color: #667085</div><div>color: #6b7280</div><div>color: #64748b</div><div>font-size: 15px · 15.5px</div></div>',
                '<div class="ui mono" style="width:240px;line-height:1.9"><div>--space-3: 12px</div><div>--space-4: 16px</div><div>--space-6: 24px</div><div>--text-muted: var(--slate-500)</div><div>--text-base: 16px</div><div class="c5">(nothing else allowed)</div></div>',
                "One-off values", "A small token set", caption="Three near-identical greys are a bug, not a palette."),
            P("Tokens have a second layer: **semantic names** that point at the raw scale. `--color-action-primary: var(--brand-700)` means the button doesn't care which brand color you pick next year; you change one line."),
            CODE("""@theme {
  --spacing: 4px;   /* every space-* is a multiple */
  --color-brand-700: oklch(48.5% 0.083 205);
  --radius-md: 8px;
}
:root { --color-action-primary: var(--color-brand-700); }"""),
        ]},
        {"title": "Feed AI your system, not a blank page", "new": True, "blocks": [
            P("Generating interfaces with AI is now part of real workflows. The best tools don't invent a new design for every prompt; they compose screens from *your* components and tokens. That changes what a design system is for: it's no longer only documentation for people, it's the vocabulary a model is allowed to use.",
              "The consequence is simple. A tight system gets you usable output. A loose system with five button styles and a dozen greys gets you five button styles and a dozen greys, faster."),
            H("Make your system machine-readable"),
            L("**Name tokens by role**, not by appearance: `text-muted`, not `grey-light-2`.",
              "**Document when to use each component variant** in one sentence. Models follow short rules well.",
              "**Map Figma components to code** (Code Connect or equivalent) so generated designs reference real components.",
              "**Ship an agent skill** with your rules, like the one in this book's companion repository, so coding agents apply the playbook when they touch UI."),
            TIP("Review AI-generated screens with the checklist at the end of this book. Models are good at plausible layouts and weak at the boring parts: contrast, empty states, focus rings and reduced motion."),
        ]},
    ],
}
