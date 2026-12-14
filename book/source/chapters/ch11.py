from lib import *

CHAPTER = {
    "n": 11, "title": "From Principles to a System", "color": "#1e293b", "tag": "All new",
    "lead": "Principles only scale when they are built into tokens and components that everyone, including AI tools, uses by default. This chapter turns the book into a working system.",
    "principles": [
        {"title": "Tokens come first", "new": True, "blocks": [
            P("Every earlier chapter ended up in the same place: define a limited set of values and choose only from them. Those values are your **design tokens**, and they're the first thing to build, before any component."),
            TABLE(["Category", "What to define", "Where it lives"], [
                ["Color", "OKLCH ramps (brand, neutral, semantic) + semantic aliases", "Figma Variables · CSS custom properties"],
                ["Spacing", "4-based scale: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128", "Figma Variables · Tailwind `@theme`"],
                ["Type", "Hand-picked scale, 2–3 weights, line heights", "Text styles · CSS"],
                ["Radius", "3–4 steps that match the brand personality", "Variables"],
                ["Elevation", "5 two-layer shadows", "Effect styles · CSS"],
                ["Motion", "Durations, easings, spring presets", "Variables · CSS"],
            ]),
            P("Name them in two layers: **raw** tokens (`--brand-700`, `--space-4`) and **semantic** tokens that say what they're for (`--color-action-primary`, `--space-card-padding`). Components use only semantic tokens, which is what makes theming and dark mode possible."),
            TIP("The companion repository ships these tokens as CSS custom properties, a Tailwind v4 `@theme` file and a W3C Design Tokens (DTCG) JSON file."),
        ]},
        {"title": "Build components on accessible primitives", "new": True, "blocks": [
            P("Don't hand-build menus, dialogs and comboboxes from scratch: keyboard handling, focus management and screen-reader support are a lot of invisible work. Start from **accessible primitives** and apply your tokens."),
            L("**shadcn/ui** is a good default for React teams: components are copied into your codebase, built on Radix or Base UI primitives, and easy to restyle with your own tokens.",
              "On other stacks, use the equivalent headless library, or the native platform elements (`<dialog>`, `popover`) wherever they're enough."),
            P("Build in order of how often you'll use them:"),
            single('<div class="ui row" style="gap:6px;flex-wrap:wrap;width:560px">' + "".join(f'<span class="chip" style="background:{"#e0e7ff" if i < 4 else "#f1f5f9"};color:{"#3730a3" if i < 4 else "#334155"};font-size:12px;padding:5px 12px">{i+1}. {t}</span>' for i, t in enumerate(("Button", "Input, label, error", "Select / combobox", "Card", "Badge", "Alert / toast", "Dialog / sheet", "Tabs", "Table", "Empty state", "Skeleton", "Avatar"))) + '</div>', "Priority order for a first component set"),
            P("Buttons come in four variants from the start: primary, secondary, tertiary and destructive, following the hierarchy chapter."),
        ]},
        {"title": "Document every state in Storybook", "new": True, "blocks": [
            P("A component library is only as good as its documentation. Storybook (version 9 or later) remains the standard workshop for building and reviewing components in isolation."),
            L("**One story per state** from the states table in chapter 8: default, hover, focus, disabled, loading, error, empty.",
              "**Light and dark** stories for every component, side by side.",
              "**A reduced-motion story** for anything that animates.",
              "**The accessibility addon** running automatically on every story, and in CI, so contrast and labelling regressions are caught before review."),
            single(window('<div class="ui row top" style="gap:14px"><div class="col" style="gap:4px;width:120px">' + "".join(f'<div class="nav-item {"on" if t == "Loading" else ""}" style="font-size:12px;padding:4px 8px">{t}</div>' for t in ("Default", "Hover", "Focus", "Disabled", "Loading", "Error")) + '</div><div style="flex:1"><table style="border-collapse:separate;border-spacing:8px 0;margin-left:-8px"><tr><td style="background:#fff;box-shadow:inset 0 0 0 1px #e2e8f0;border-radius:8px;padding:14px 14px;text-align:center"><span class="btn btn-p" style="opacity:.85">' + icon("refresh", 12, "#fff") + ' Saving…</span></td><td style="background:#0f172a;border-radius:8px;padding:14px 14px;text-align:center"><span class="btn btn-p" style="background:#818cf8;color:#0f172a;opacity:.9">' + icon("refresh", 12, "#0f172a") + ' Saving…</span></td></tr><tr><td class="t-xs c5" style="text-align:center;padding-top:6px">Light</td><td class="t-xs c5" style="text-align:center;padding-top:6px">Dark</td></tr></table><div class="row" style="gap:6px;margin-top:10px"><span class="badge b-green">a11y: 0 violations</span><span class="badge b-brand">reduced motion: fade</span></div></div></div>', title="Button / Loading"), "One component, every state, both themes"),
        ]},
        {"title": "Connect design and code", "new": True, "blocks": [
            P("The gap between a Figma component and its coded twin is where systems drift. Close it explicitly."),
            L("**Figma Variables** hold the same tokens as the codebase, ideally synced from one source.",
              "**Code Connect** links each Figma component to the real code component, so developers see the right import and props in Dev Mode.",
              "**AI design and coding tools** read the same connection. When they generate screens, they use your actual components instead of inventing new ones."),
            P("This is why the system matters more in 2026 than it did before: AI tools multiply whatever you give them. A tight token and component system produces consistent screens at speed; a loose one produces inconsistency at speed."),
            TIP("Keep a short written guide next to the components (for people and for AI agents) that says when to use each one and which combinations to avoid. The companion repository's SKILL.md is an example of exactly that."),
        ]},
        {"title": "A checklist for every screen", "new": True, "blocks": [
            P("Run this from top to bottom whenever you review a screen. Each line is a yes-or-no question."),
            RAW('<div class="cols2"><div><h3>Structure &amp; hierarchy</h3><ul class="check"><li>In greyscale, is it clear within three seconds what matters most?</li><li>Is there only one primary action?</li><li>Can any label be removed or merged into its value?</li><li>No grey text on colored backgrounds?</li><li>Are AI suggestions distinct from user content and AI actions?</li></ul><h3>Spacing &amp; layout</h3><ul class="check"><li>Does every gap come from the spacing scale?</li><li>Is space inside groups clearly smaller than between them?</li><li>Are paragraphs 75 characters wide or less?</li><li>Do components respond to their container?</li></ul><h3>Type &amp; color</h3><ul class="check"><li>Are all sizes from the type scale, with two main weights?</li><li>Do headings balance, and do diacritics fit?</li><li>Does every text pair pass WCAG 2.2?</li><li>Is no state shown by color alone?</li><li>Has dark mode been checked on its own?</li></ul></div><div><h3>Depth &amp; finish</h3><ul class="check"><li>Do shadows come from elevation tokens?</li><li>Can any border become a background, shadow or space?</li><li>Are empty, loading, error, success and focus designed?</li><li>Is any glass readable on the worst background?</li></ul><h3>Motion</h3><ul class="check"><li>Does every animation have a job?</li><li>Are durations and easing tokens, under 400ms for UI?</li><li>Only <code>transform</code> and <code>opacity</code> animate?</li><li>Is reduced motion designed and tested?</li><li>Does each motion spec name trigger, properties, timing and reduced motion?</li></ul></div></div>'),
        ]},
    ],
}
