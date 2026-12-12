from lib import *

SCALE = [("text-xs", "12", "Captions, metadata", "1.5"), ("text-sm", "14", "Secondary UI text, tables", "1.5"),
         ("text-base", "16", "Body text", "1.5–1.6"), ("text-lg", "18", "Lead paragraphs, long reading", "1.6"),
         ("text-xl", "20", "Card titles", "1.4"), ("text-2xl", "24", "Section titles", "1.3"),
         ("text-3xl", "30", "Page titles", "1.2"), ("text-4xl", "36", "Small hero", "1.1"),
         ("text-5xl", "48", "Hero", "1.05"), ("text-6xl", "60–72", "Display", "1.0")]

CHAPTER = {
    "n": 4, "title": "Typography", "color": "#7c3aed",
    "lead": "Most of an interface is text. Get the scale, the font, the line length and the spacing right, and the screen will look designed before you've added a single color.",
    "principles": [
        {"title": "Build a type scale by hand", "blocks": [
            P("Just like spacing, font sizes should come from a short, fixed list. Eight to ten sizes cover almost every product. Without a scale, sizes drift: 15px here, 15.5px there, 17px in a modal someone built in a hurry."),
            TABLE(["Token", "Size (px)", "Use for", "Line-height"], [list(r) for r in SCALE], "mono"),
            P("You might expect a mathematical ratio (1.25, a 'perfect fourth', the golden ratio) to produce this list. In practice, ratios give awkward fractional sizes and too few steps where interfaces need them most, between 12 and 20px. Pick the values by hand and adjust them by eye."),
            TIP("Avoid `em` units for the scale itself. Nested elements multiply each other, so an `em`-based size inside another `em`-based size quietly lands off-scale. Use `px` or `rem`."),
        ]},
        {"title": "Choose fonts that earn their place", "blocks": [
            P("You don't need a rare font to make a good interface. You need one that's comfortable at small sizes and has enough weights to build hierarchy."),
            L("**Safe default:** the system font stack, or a neutral sans with at least five weights (Inter, Be Vietnam Pro, Geist, IBM Plex Sans).",
              "**Filter by weights:** fonts with many weights are usually crafted more carefully, and you'll need 400, 500, 600 and 700 anyway.",
              "**Interface fonts** have a tall x-height and slightly open letter-spacing, so they stay legible at 12–14px.",
              "**Display fonts** have a small x-height and tight spacing. They're beautiful at 48px and tiring at 14px; keep them for headlines."),
            compare('<div class="ui" style="width:240px"><div class="display" style="font-size:14px;line-height:1.5">The unit includes two bedrooms, a balcony facing the river and access to the residents\' pool and gym.</div></div>',
                    '<div class="ui" style="width:240px"><div style="font-size:14px;line-height:1.5;font-family:Inter">The unit includes two bedrooms, a balcony facing the river and access to the residents\' pool and gym.</div></div>',
                    "Display font as body", "Interface font as body"),
            TIP("Popular fonts are popular for a reason. When in doubt, borrow the choice of a product you admire; inspecting their CSS takes thirty seconds."),
        ]},
        {"title": "Keep lines a readable length", "blocks": [
            P("Lines that are too long make the eye lose its place when jumping back to the start of the next line. Lines that are too short break the reading rhythm every few words. For paragraphs, aim for **45 to 75 characters per line**, roughly `20em` to `35em`."),
            compare('<div class="ui" style="width:290px;font-size:9.5px;line-height:1.6">Every listing on the platform is reviewed by our team before it goes live. We check the ownership documents, compare the asking price with recent sales in the same building and visit the unit in person to verify the photos.</div>',
                    '<div class="ui" style="width:290px"><div style="max-width:200px;font-size:11px;line-height:1.6">Every listing is reviewed by our team before it goes live. We check the ownership documents, compare the price with recent sales and visit the unit to verify the photos.</div></div>',
                    "Edge to edge", "Limited measure"),
            P("This applies even inside wide layouts. A hero section can be full-width while its paragraph is limited with `max-width: 65ch`. Images, tables and code can still use the full width around it."),
            NOW("`text-wrap: pretty` improves paragraph endings by avoiding single words on the last line, and `text-wrap: balance` evens out the line lengths of short headings. Both are safe progressive enhancements: browsers without support simply wrap normally."),
        ]},
        {"title": "Align mixed sizes on the baseline", "blocks": [
            P("When a large title and a small link share a row, the default instinct is to center them vertically. Centered text of different sizes looks slightly off, because our eyes read along the invisible line the letters sit on, the **baseline**, not along their centers."),
            compare('<div class="ui row between" style="width:260px;align-items:center;border-bottom:1px solid var(--g200);padding-bottom:6px"><span class="t-2xl w7">Saved homes</span><span class="t-sm w6 cb">View all</span></div>',
                    '<div class="ui row between base" style="width:260px;border-bottom:1px solid var(--g200);padding-bottom:6px"><span class="t-2xl w7">Saved homes</span><span class="t-sm w6 cb">View all</span></div>',
                    "Centered", "Baseline-aligned"),
            CODE(""".section-header { display: flex; justify-content: space-between;
                  align-items: baseline; }   /* not center */"""),
        ]},
        {"title": "Tune line-height to size and measure", "blocks": [
            P("There is no single correct line-height. Two factors decide it:"),
            L("**Line length:** longer lines need more line-height so the eye can find the next line. A wide paragraph may want 1.8–2.0; a narrow column is fine at 1.5.",
              "**Font size:** larger text needs less. Body text at 16px reads well around 1.5–1.6, a 48px headline around 1.0–1.1."),
            compare('<div class="ui" style="width:250px"><div class="t-3xl w8" style="line-height:1.6">Live by the river, work in the city</div></div>',
                    '<div class="ui" style="width:250px"><div class="t-3xl w8" style="line-height:1.08;letter-spacing:-.02em">Live by the river, work in the city</div></div>',
                    "Body line-height on a headline", "Tightened for size"),
            NOW("**Vietnamese and other stacked-diacritic languages** need a little more room. Letters like ặ, ự and ệ carry marks above and below, and at line-height 1.0 they collide with the line above. Add about 0.1 to headline line-heights for Vietnamese, and always test your heading font at every weight with real Vietnamese copy."),
        ]},
        {"title": "Not every link needs to be blue", "blocks": [
            P("In running text, links need to stand out from the words around them, so color plus an underline is right. But in interfaces where nearly everything is clickable (navigation, tables, card titles) coloring every link creates a noisy, rainbow page."),
            L("Make primary links stand out with a heavier weight or a darker color instead of brand color.",
              "Let secondary links look like regular text until hover, then show an underline or color.",
              "Keep the classic treatment (color + underline) for links inside paragraphs, where people actually need to spot them."),
            compare('<div class="ui" style="width:250px"><table class="tbl"><tr><td class="cb" style="text-decoration:underline">Hanh Nguyen</td><td class="cb" style="text-decoration:underline">B-1204</td><td class="cb" style="text-decoration:underline">View</td></tr><tr><td class="cb" style="text-decoration:underline">Minh Le</td><td class="cb" style="text-decoration:underline">A-0802</td><td class="cb" style="text-decoration:underline">View</td></tr></table></div>',
                    '<div class="ui" style="width:250px"><table class="tbl"><tr><td class="w6 c9">Hanh Nguyen</td><td class="c6">B-1204</td><td class="cb w6">View</td></tr><tr><td class="w6 c9">Minh Le</td><td class="c6">A-0802</td><td class="cb w6">View</td></tr></table></div>',
                    "Every link styled", "Only the action stands out"),
        ]},
        {"title": "Align text for reading, not for symmetry", "blocks": [
            P("Left alignment (in left-to-right languages) is the default for a reason: every line starts at the same edge, so the eye always knows where to return."),
            TABLE(["Alignment", "Use it for"], [
                ["Left", "Almost everything: paragraphs, forms, lists, cards."],
                ["Center", "Short, standalone blocks of one to three lines: hero headlines, empty states, short promos."],
                ["Right", "Numbers in tables, so the digits line up and can be compared."],
                ["Justified", "Only with hyphenation enabled (`hyphens: auto`); otherwise it creates rivers of space."],
            ]),
            P("If a centered block grows beyond three lines, don't keep it centered. Rewrite it shorter, or switch it to left alignment. Ragged edges on both sides are tiring to read."),
            TIP("Use `font-variant-numeric: tabular-nums` for any column of numbers so each digit takes the same width and decimal points line up."),
        ]},
        {"title": "Tighten big type, loosen small caps", "blocks": [
            P("Type designers set letter-spacing for the sizes a font is meant for. When you use a font far from those sizes, adjust it:"),
            L("**Large headlines** usually look better slightly tightened, around `-0.01em` to `-0.025em`, especially in fonts designed for small text.",
              "**All-caps labels** need the opposite. Capitals are designed to sit next to lowercase letters, so in a word made only of capitals they feel cramped. Add `+0.05em` to `+0.12em`."),
            compare('<div class="ui"><div class="t-xs w7 c5" style="text-transform:uppercase">Featured project</div><div class="w8" style="font-size:26px;white-space:nowrap">Riverside Tower</div></div>',
                    '<div class="ui"><div class="t-xs w7 c5" style="text-transform:uppercase;letter-spacing:.12em">Featured project</div><div class="w8" style="font-size:26px;white-space:nowrap;letter-spacing:-.025em">Riverside Tower</div></div>',
                    "Default spacing", "Adjusted for size and case"),
        ]},
        {"title": "Use the modern type toolkit", "new": True, "blocks": [
            P("Typography on the web improved more between 2020 and 2026 than in the decade before. These are now safe defaults:"),
            TABLE(["Feature", "What it does"], [
                ["Variable fonts", "One file with every weight (and sometimes width or optical size). Smaller downloads, and in-between weights like 550 when 500 is too light and 600 too heavy."],
                ["`font-optical-sizing: auto`", "Fonts with an optical-size axis automatically adjust detail and spacing for small and large sizes."],
                ["`text-wrap: balance`", "Evens out line lengths in short headings."],
                ["`text-wrap: pretty`", "Avoids orphaned words at the end of paragraphs."],
                ["`clamp()` for font-size", "Fluid type between a minimum and maximum, replacing several breakpoints."],
                ["`font-size-adjust`", "Keeps fallback fonts at a similar x-height, reducing layout shift while web fonts load."],
            ]),
            CODE(""":root { font-family: "Inter Variable", system-ui, sans-serif;
        font-optical-sizing: auto; }
h1, h2, h3 { text-wrap: balance; letter-spacing: -0.02em; }
p          { text-wrap: pretty; max-width: 65ch; }
.hero h1   { font-size: clamp(2rem, 1.2rem + 3vw, 3.75rem); line-height: 1.05; }"""),
        ]},
        {"title": "Expressive type, used where it belongs", "new": True, "blocks": [
            P("One of the clearest visual trends of 2025–2026 is editorial, expressive typography: huge headlines, mixed serif and sans, magazine-like layouts that let words carry the design instead of decoration. Done well, it's distinctive and fast, because type costs almost nothing to load compared with imagery."),
            single('<div class="ui" style="width:420px;padding:6px 0"><div class="t-xs up w7 c5" style="letter-spacing:.16em">The Riverside Collection</div><div class="display" style="font-size:42px;line-height:1.0;color:#0f172a;margin:6px 0">Quiet luxury,<br><em>by the water.</em></div><div class="t-sm c6" style="max-width:300px">Forty-two residences designed around light, air and the river that shapes the city.</div></div>', "Editorial landing typography"),
            L("Use it for **landing pages, brand sites, portfolios and premium real-estate**, where the page is read once and needs a mood.",
              "Keep it out of **forms, tables and settings**. Product UI still runs on a restrained scale.",
              "Make sure the headline still works on a 360px phone: expressive type often depends on width it won't have."),
        ]},
    ],
}
