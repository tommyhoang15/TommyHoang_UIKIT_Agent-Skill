from lib import *

PAL1 = [("cyan-050", "#E0FCFF", "Badge backgrounds, highlights"), ("cyan-200", "#87EAF2", "Light borders"),
        ("cyan-500", "#2CB1BC", "Icons, accents on dark"), ("cyan-600", "#14919B", "Large bold text only"),
        ("cyan-700", "#0E7C86", "Primary button background"), ("cyan-900", "#044E54", "Text on cyan-050"),
        ("bluegrey-500", "#627D98", "Placeholders, quiet icons"), ("bluegrey-600", "#486581", "Secondary text on white"),
        ("bluegrey-900", "#102A43", "Primary text")]


def _verdict(r):
    if r >= 7: return f"{r:.2f} AAA"
    if r >= 4.5: return f"{r:.2f} AA"
    if r >= 3: return f"{r:.2f} large text only"
    return f"{r:.2f} fails"


def ramp(hue, chroma_peak, steps=(50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950)):
    Ls = {50: .975, 100: .94, 200: .885, 300: .81, 400: .72, 500: .635, 600: .555, 700: .485, 800: .42, 900: .36, 950: .28}
    out = []
    for s in steps:
        L = Ls[s]
        c = chroma_peak * (1 - abs(L - .62) / .55) ** 1.4
        c = max(c, .012)
        out.append((s, L, c, oklch_to_hex(L, c, hue)))
    return out


def ramp_html(hue, peak):
    cells = []
    for s, L, c, hx in ramp(hue, peak):
        tc = "#fff" if L < .62 else "#0f172a"
        cells.append(f'<div style="flex:1;text-align:center"><div style="height:52px;border-radius:7px;background:{hx};color:{tc};font-size:10px;font-weight:700;padding-top:18px">{s}</div><div class="mono" style="font-size:8px;color:#475569;margin-top:3px">L {L*100:.0f}<br>C {c:.3f}</div></div>')
    return '<div class="ui row" style="gap:4px;width:100%">' + "".join(cells) + "</div>"


def _sw(hx, label, w=52):
    return f'<div style="text-align:center"><div style="width:{w}px;height:{w}px;border-radius:8px;background:{hx};box-shadow:inset 0 0 0 1px rgba(15,23,42,.08)"></div><div class="mono c6" style="font-size:9px;margin-top:3px">{label}</div></div>'


CHAPTER = {
    "n": 5, "title": "Color", "color": "#0e7c86",
    "lead": "A good palette is a system of shades, not a handful of hex codes. In 2026 that system is built in OKLCH and verified with real contrast numbers, in light mode and dark.",
    "principles": [
        {"title": "You need more colors than you think", "blocks": [
            P("A brand guide usually lists four or five colors. A working interface needs closer to fifty. Every color has to exist in light shades for backgrounds and tints, middle shades for fills and icons, and dark shades for text. A realistic product palette has three groups:"),
            TABLE(["Group", "Shades", "Used for"], [
                ["Neutrals (greys)", "8–10", "Text, backgrounds, borders, panels: most of the interface"],
                ["Primary (brand)", "8–10", "Actions, active states, links, highlights"],
                ["Accents / semantic", "5–10 each", "Errors (red), warnings (amber), success (green), info, plus one or two highlight hues"],
            ]),
            single('<div class="ui"><div class="row center" style="gap:6px">' + "".join(_sw(oklch_to_hex(L, .02, 250), "", 44) for L in (.98, .93, .87, .78, .66, .55, .45, .37, .28)) + '</div><div class="row center" style="gap:6px;margin-top:6px">' + "".join(_sw(oklch_to_hex(L, c, 205), "", 44) for L, c in ((.97, .03), (.9, .07), (.8, .1), (.7, .11), (.6, .1), (.53, .09), (.45, .075), (.38, .065), (.3, .05))) + '</div></div>', "Neutrals and primary, nine shades each"),
            P("This is exactly the structure of most good palette collections: a primary color, a neutral, and supporting hues, each in ten steps. Pick a collection as a starting point and tune it rather than inventing shades one at a time."),
        ]},
        {"title": "Define every shade up front", "blocks": [
            P("Preprocessor functions like `lighten()` and `darken()` make it easy to generate a shade the moment you need it. The result is a palette nobody designed: thirty nearly identical blues, each made for one component."),
            P("Instead, define the full ramp once, in advance:"),
            OL("**Pick the base.** The shade you'd use for a primary button background. It's usually not the brightest version of the brand color.",
               "**Pick the extremes.** The darkest shade, used for text, and the lightest, used for tinted backgrounds. Test them in real components: a dark-on-light alert, a tinted badge.",
               "**Fill the gaps.** With the base at 500 and the extremes at 900 and 50, add 700 and 300 halfway, then the rest. Nine to eleven steps is plenty."),
            P("Then stop adding colors. If a design needs a shade that isn't in the ramp, the answer is almost always to use the nearest one."),
            TIP("Numbered shades (50–950) beat descriptive names. 'Light blue' and 'lighter blue' run out quickly; `blue-200` and `blue-300` never do."),
        ]},
        {"title": "Keep saturation alive at the extremes", "blocks": [
            P("If you build lighter and darker shades by only changing lightness, the ends of the ramp go grey: the light tints look chalky and the dark shades look muddy. Two techniques keep them alive."),
            H("Increase saturation away from the middle"),
            P("As a shade gets very light or very dark, its color becomes harder to see. Compensate by raising saturation toward the ends of the ramp in HSL. (In OKLCH it's slightly different: chroma usually peaks in the middle and must come *down* at the extremes to stay in gamut, but you'll still want more than a naive formula gives.)"),
            H("Rotate the hue slightly"),
            P("Colors have different natural brightness: yellow, cyan and green look light; red, blue and violet look dark. You can make a shade appear lighter by nudging its hue a few degrees toward the nearest bright hue, and darker by nudging toward the nearest dark one. A yellow ramp that slides toward orange as it darkens looks rich instead of brown."),
            single('<div class="ui"><div class="row" style="gap:4px;margin-bottom:6px">' + "".join(_sw(oklch_to_hex(L, .14 * (1 - abs(L - .75) / .5), 95), "", 44) for L in (.97, .9, .82, .72, .6, .48, .38)) + '<span class="t-xs c5" style="margin-left:8px;width:96px;line-height:1.3">Fixed hue 95°: muddy</span></div><div class="row" style="gap:4px">' + "".join(_sw(oklch_to_hex(L, .16 * (1 - abs(L - .75) / .55), 95 - (0.85 - L) * 80), "", 44) for L in (.97, .9, .82, .72, .6, .48, .38)) + '<span class="t-xs c5" style="margin-left:8px;width:96px;line-height:1.3">Hue rotates toward orange</span></div></div>', "Hue rotation in a yellow ramp"),
        ]},
        {"title": "Greys have a temperature", "blocks": [
            P("Pure grey (equal red, green and blue) almost never appears in polished interfaces. Most 'greys' you admire are tinted slightly. The tint sets the temperature of the whole product."),
            L("**Cool greys**, tinted toward blue, feel crisp, technical and professional. They suit SaaS, finance and productivity tools.",
              "**Warm greys**, tinted toward yellow or orange, feel softer and more human. They suit editorial, hospitality and lifestyle brands.",
              "**Brand-tinted greys** borrow a hint of the primary hue so neutrals and brand color feel like one family."),
            single('<div class="ui">' + "".join('<div class="row" style="gap:4px;margin-bottom:6px">' + "".join(_sw(oklch_to_hex(L, c, h), "", 40) for L in (.97, .9, .8, .68, .55, .43, .3)) + f'<span class="t-sm c6" style="margin-left:8px;width:80px">{name}</span></div>' for name, c, h in (("Cool", .025, 250), ("Neutral", 0, 0), ("Warm", .018, 70))) + '</div>', "Three grey temperatures"),
            TIP("Keep the tint subtle: a chroma of 0.01–0.03 in OKLCH. The goal is a mood, not a visible color."),
        ]},
        {"title": "Never rely on color alone", "blocks": [
            P("About 8% of men and 0.5% of women have some form of color vision deficiency, and everyone sees colors differently in sunlight, on cheap screens or in dark mode. If a state is communicated only by color, many people simply won't see it."),
            compare('<div class="ui card e2" style="width:240px"><div class="row between"><span>Payment</span><span style="color:#16a34a" class="w6">Received</span></div><div class="row between" style="margin-top:6px"><span>Contract</span><span style="color:#dc2626" class="w6">Missing</span></div></div>',
                    '<div class="ui card e2" style="width:240px"><div class="row between"><span>Payment</span><span class="badge b-green">' + icon("check", 11, "#14532d") + ' Received</span></div><div class="row between" style="margin-top:6px"><span>Contract</span><span class="badge b-red">' + icon("alert", 11, "#7f1d1d") + ' Missing</span></div></div>',
                    "Color only", "Color plus icon and shape"),
            L("Pair status colors with an **icon** and a clear **word**.",
              "In charts, vary **lightness** as well as hue so series stay distinct in greyscale, and label lines directly instead of relying on a legend.",
              "Underline links inside paragraphs; color alone is not enough to signal them."),
        ]},
        {"title": "Accessible doesn't have to mean dull", "blocks": [
            P("Contrast requirements sometimes seem to force ugly choices: the brand color is too light for white text, so the button turns a dark, heavy shade. Before giving up, flip the relationship."),
            P("Instead of light text on a dark fill, use **dark text in the same hue on a light tint** of the color. It keeps the brand presence, passes contrast easily and often looks more refined."),
            compare('<div class="ui row" style="gap:8px"><span class="badge" style="background:#2CB1BC;color:#fff;font-size:12px;padding:3px 10px">Verified</span><span class="badge" style="background:#f59e0b;color:#fff;font-size:12px;padding:3px 10px">Pending</span></div>',
                    '<div class="ui row" style="gap:8px"><span class="badge" style="background:#E0FCFF;color:#044E54;font-size:12px;padding:3px 10px">Verified</span><span class="badge" style="background:#fef3c7;color:#78350f;font-size:12px;padding:3px 10px">Pending</span></div>',
                    "White on mid-tone (2.6:1)", "Dark on tint (9:1+)"),
            P("When you do need a solid fill, such as a primary button, pick the shade of the ramp that passes with white text, which is usually 600 or 700, rather than the shade that looks most like the logo."),
        ]},
        {"title": "Move from HSL to OKLCH", "new": True, "blocks": [
            P("The 2018 advice was to stop thinking in HEX and start using HSL, because hue, saturation and lightness are easier to reason about than three hex pairs. That was a big step. The problem is that HSL's lightness isn't perceptual: `hsl(60 100% 50%)` (yellow) and `hsl(240 100% 50%)` (blue) share the same L, and the yellow looks dramatically brighter."),
            single('<div class="ui"><div class="row" style="gap:6px;margin-bottom:4px">' + "".join(_sw(h, "", 46) for h in ("#ffff00", "#00ff00", "#00ffff", "#0000ff", "#ff00ff", "#ff0000")) + '<span class="t-sm c6" style="margin-left:8px">HSL, L = 50%</span></div><div class="row" style="gap:6px">' + "".join(_sw(oklch_to_hex(.68, .14, h), "", 46) for h in (100, 145, 200, 265, 330, 25)) + '<span class="t-sm c6" style="margin-left:8px">OKLCH, L = 68%</span></div></div>', "Same lightness value, very different results"),
            P("**OKLCH** fixes this. L is perceived lightness, C is chroma (colorfulness) and H is hue. Two colors with the same L look equally light, so you can swap hues without breaking contrast, generate ramps that behave consistently and reason about accessibility from the numbers."),
            L("Supported in every major browser; Tailwind v4's default palette is defined in OKLCH.",
              "Can express **wide-gamut (Display P3)** colors, which are noticeably more vivid on modern phones and laptops, with sRGB fallback handled by the browser.",
              "Works with `color-mix(in oklch, …)` and relative color syntax for hover and disabled states."),
            CODE(""":root {
  --brand-700: oklch(53.6% 0.089 205);
  --brand-700-hover: oklch(from var(--brand-700) calc(l - 0.05) c h);
  --brand-700-disabled: color-mix(in oklch, var(--brand-700) 40%, white);
}"""),
        ]},
        {"title": "Build a ramp in OKLCH", "new": True, "blocks": [
            P("With a perceptual space, building a ramp becomes a recipe instead of an art project:"),
            OL("**Fix the hue.** Keep H constant, or rotate it ±5–10° at the ends for warmth or depth.",
               "**Space lightness evenly** from about 97% (shade 50) to 28% (shade 950). Equal steps in L look like equal steps to the eye.",
               "**Shape the chroma.** Peak in the middle shades (400–600) and taper toward both ends so the lightest and darkest shades stay inside the gamut.",
               "**Name it in two layers.** Raw ramp tokens (`--brand-700`) and semantic tokens on top (`--color-action-primary: var(--brand-700)`)."),
            FIG(ramp_html(205, .12) + '<div style="height:8px"></div>' + ramp_html(277, .2), "Two ramps generated with the same recipe: cyan (H 205) and indigo (H 277). L and C values are printed under each shade."),
            P("Because L is perceptual, the same shade number has similar contrast across every hue. If `cyan-700` passes with white text, `indigo-700` almost certainly does too, which makes multi-brand and theming work far more predictable."),
        ]},
        {"title": "Measure contrast, don't eyeball it", "new": True, "blocks": [
            P("Here is a real palette from a popular collection (a cyan primary with blue-grey neutrals), converted to OKLCH and measured against white using the WCAG 2.2 formula:"),
            TABLE(["Token", "HEX", "OKLCH", "On white", "Use for"],
                  [[n, h, oklch_str(h), _verdict(contrast("#ffffff", h)), u] for n, h, u in PAL1], "mono"),
            P("Two lessons stand out. The shade that *looks* most like the brand (500) fails as a button background with white text, so the primary button must be 700. And the grey that feels right for secondary text (500) narrowly fails on white, so it has to be 600 or darker. Put these checks in your tooling (a Figma plugin, axe or Storybook's a11y addon in CI), not your memory."),
        ]},
        {"title": "Which contrast standard to follow in 2026", "new": True, "blocks": [
            P("There has been a lot of noise about new contrast algorithms, so it's worth being precise about where things stand at the end of 2026:"),
            TABLE(["Standard", "Status", "What to do"], [
                ["WCAG 2.2", "Current W3C Recommendation and the basis of most laws and procurement rules.", "Comply with it: 4.5:1 for normal text, 3:1 for large text (≥24px, or ≥18.5px bold) and for UI components and focus indicators."],
                ["WCAG 3", "Still a working draft. The W3C says it won't replace WCAG 2 in the near term, and its contrast method is not final.", "Follow its progress; don't design against it."],
                ["APCA", "A perceptual contrast method that was explored for WCAG 3 and is not part of the current draft.", "Optional second opinion, especially for dark mode and thin fonts. Never a substitute for WCAG 2.2."],
            ]),
            P("In practice: pass WCAG 2.2 everywhere, then use your eyes. Thin weights, small sizes and dark themes can pass the formula and still feel hard to read, and that's where an extra perceptual check is useful."),
        ]},
        {"title": "Design dark mode, don't invert it", "new": True, "blocks": [
            P("Dark mode is now an expectation, not a bonus feature. Flipping the palette (swap 50 for 900 and so on) produces something technically dark and practically unpleasant: harsh pure-black backgrounds, neon brand colors and shadows that disappear."),
            compare('<div class="ui" style="width:240px;background:#000;border-radius:10px;padding:14px"><div class="w7" style="color:#fff">Unit B-1204</div><div class="t-sm" style="color:#94a3b8">3 bed · river view</div><span class="btn" style="background:#22d3ee;color:#000;margin-top:10px">Book visit</span></div>',
                    '<div class="ui" style="width:240px;background:#0f1a24;border-radius:10px;padding:14px"><div style="background:#17242f;border-radius:8px;padding:10px"><div class="w7" style="color:#e6edf3">Unit B-1204</div><div class="t-sm" style="color:#9fb0c0">3 bed · river view</div><span class="btn" style="background:#5fb7c0;color:#04262a;margin-top:10px">Book visit</span></div></div>',
                    "Inverted", "Designed"),
            L("**Backgrounds:** a very dark shade with a hint of hue (around L 15–22%), not pure black.",
              "**Elevation:** raised surfaces get *lighter*, because shadows are hard to see on dark backgrounds.",
              "**Brand colors:** lower the chroma slightly and raise lightness so they don't vibrate against the dark.",
              "**Text:** off-white (L 90–95%) for body text; pure white is tiring in long passages.",
              "**Check contrast again.** Every pair has to be measured in both themes."),
        ]},
    ],
}
