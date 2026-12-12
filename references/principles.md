# Principles: one rule per principle

Condensed from *UI Refactor Playbook 2026* (book/UI-Refactor-Playbook-2026.pdf). Each line is the rule to apply; the book has the reasoning and figures. Lines marked **[2026]** are new in this edition.

## 1. Starting from zero
- **Start with a feature, not a layout.** Design the core task (e.g. the search form) before nav, sidebar or header.
- **Postpone details.** No fonts, shadows or icons while the structure is still moving; sketch or grey wireframes.
- **Work in greyscale first.** Hierarchy must come from size, weight, spacing and contrast; color is added last.
- **Design the smallest thing that ships.** Leave out what can't be built yet; plan v1 without nice-to-haves.
- **Choose a personality on purpose.** Font, color, corner radius and wording together set the tone; pick deliberately.
- **[2026] Limit your choices with tokens.** Predefine spacing, type, color, radius, shadow and motion; choose only from them.
- **[2026] Feed AI your system, not a blank page.** Name tokens by role, document variants, map Figma to code, ship an agent skill.

## 2. Hierarchy
- **Not everything can be important.** Rank content (primary, secondary, tertiary) before styling.
- **Size is only one lever.** Use weight (2 weights: ~400 and ~600–700) and color (3 text colors) as well.
- **Keep grey text off colored backgrounds.** Use a lighter or darker shade of the background's own hue instead.
- **Promote by demoting.** If the main element doesn't stand out, quiet its competitors rather than enlarging it.
- **Let the data speak before the labels.** Drop labels the format explains; merge labels into values ("12 units left").
- **Visual order is not document order.** An `h1` doesn't have to be huge; section titles can be small labels.
- **Balance weight against contrast.** Soften heavy icons; thicken (don't darken) thin borders.
- **Give every view one primary action.** Primary = solid, secondary = outline/tint, tertiary = link. Destructive is only loud at the confirm step.
- **[2026] Show who did what: people versus AI.** Distinguish user content, AI suggestions (not applied) and actions the AI took.
- **[2026] Sharpen hierarchy as density grows.** Dense expert UIs rely on text color, weight and alignment more than whitespace.

## 3. Layout & spacing
- **Start with too much white space,** then remove it.
- **Use a non-linear spacing scale:** 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 · 128 (px).
- **You don't have to fill the screen.** Give content the width it needs (a sign-in form ≈ 400px).
- **Grids are a tool, not a law.** Fixed-width sidebars, max-width cards, fluid content.
- **Relative sizing doesn't scale.** Large headings shrink more on mobile than body text; padding isn't a fixed ratio of font size.
- **Avoid ambiguous spacing.** Space inside a group must be clearly smaller than space between groups.
- **[2026] Use container queries** (`@container`) so components respond to their container, plus `clamp()` for fluid spacing and type.
- **[2026] Bento grids need a lead cell.** The largest tile carries the main message.

## 4. Typography
- **Hand-pick a type scale** of 8–10 sizes (12, 14, 16, 18, 20, 24, 30, 36, 48, 64). Avoid pure modular ratios and `em` scales.
- **Use good fonts:** neutral sans with 5+ weights; UI fonts have a tall x-height.
- **Keep line length to 45–75 characters.**
- **Align mixed sizes on the baseline,** not the center.
- **Line height is inversely proportional to font size** and grows with line length.
- **Not every link needs a color.** In link-heavy UIs use weight; underline secondary links on hover.
- **Align for readability:** left by default, center only for 2–3 short lines, numbers right-aligned.
- **Use letter-spacing deliberately:** tighten large headings slightly, loosen small uppercase labels.
- **[2026] Modern type toolkit:** variable fonts, `text-wrap: balance` for headings, `pretty` for paragraphs, fluid type with `clamp()`. For Vietnamese, check every weight has full diacritics and add ~0.1 line height.
- **[2026] Expressive type is for brand surfaces** (landing, editorial), not forms and tables.

## 5. Color
- **You need more colors than you think:** 8–10 greys, 8–10 primary shades, 5–10 shades per semantic color.
- **Define every shade up front;** never generate with `lighten()`/`darken()` on demand.
- **Keep saturation alive at the extremes;** rotate hue slightly (toward bright hues to lighten, dark hues to darken).
- **Greys have a temperature.** Cool (blue-tinted), warm (yellow-tinted) or brand-tinted; chroma 0.01–0.03.
- **Never rely on color alone.** Pair status color with icon + word; vary lightness in charts; underline inline links.
- **Accessible doesn't have to mean dull.** Flip to dark text on a light tint of the same hue.
- **[2026] Move from HSL to OKLCH.** L is perceptual; same L = similar contrast across hues. Supports Display P3.
- **[2026] Build ramps in OKLCH:** fixed hue, even L steps (97.5% → 28%), chroma peaking mid-ramp, raw + semantic tokens.
- **[2026] Measure contrast, don't eyeball it.** WCAG 2.2: 4.5:1 body text, 3:1 large text (≥24px or ≥18.5px bold) and UI components.
- **[2026] Which standard:** comply with WCAG 2.2. WCAG 3 is still a draft; APCA is an optional second opinion only.
- **[2026] Design dark mode, don't invert it.** Tinted near-black backgrounds, lighter = higher, softer brand colors, off-white text, re-check contrast.

## 6. Depth
- **Pick a light source (above) and stick to it.** Raised: light top edge + shadow below. Inset: darker, shaded top inner edge.
- **Elevation is a token:** 5 levels (cards, buttons, dropdowns, popovers, modals).
- **Two shadows look better than one:** large soft offset shadow + small tight dark shadow (fades at higher levels).
- **Flat designs still have depth:** lighter = closer; solid unblurred shadows for flat styles.
- **Overlap elements to create layers;** separate overlapping images with a border in the background color.
- **[2026] Glass is for controls, not content.** Floating control layers only, ≥0.7 opaque backing under text, solid fallback for `prefers-reduced-transparency` / `prefers-contrast: more`.
- **[2026] Decorative materials are decoration** (clay, chrome, Y2K): heroes and campaigns, never functional UI.

## 7. Images
- **Start with good images;** never design around placeholders you'll swap later.
- **Make text on images reliably readable:** overlay/gradient, lower image contrast, colorize, or soft text shadow.
- **Everything has an intended size:** small icons go in shapes instead of scaling up; redraw favicons; don't shrink screenshots.
- **Plan for user uploads:** fixed aspect frames + `object-fit: cover`, inset shadow instead of border, fallbacks.
- **[2026] Ship modern formats:** AVIF → WebP → JPEG via `<picture>`, always reserve space (width/height or `aspect-ratio`).
- **[2026] Use AI imagery honestly:** consistent style, check hands/text, never fake real products or property.
- **[2026] Video and 360° need controls:** poster frame, no sound on autoplay, pause for >5s motion, no autoplay under reduced motion, clear exit.

## 8. Finishing touches & states
- **Upgrade the defaults:** icon bullets, styled quotes, custom link underlines, `accent-color` for checkboxes.
- **Add color with accent borders** (top of card, side of alert, under active tab).
- **Decorate backgrounds with restraint:** alternating tints, close-hue gradients, low-contrast patterns.
- **Empty states are first impressions:** image + one sentence + one action; hide controls that can't be used yet.
- **Use fewer borders:** shadow, background contrast or spacing instead.
- **Rethink familiar components:** rich dropdowns, enriched tables, selectable cards instead of radios.
- **[2026] Design every state** (see states.md).
- **[2026] Let the platform do the plumbing:** `popover`, `<dialog>`, anchor positioning; `corner-shape` as enhancement.

## 9. Motion & animation (all new; see motion.md)
- Every animation needs a job (feedback, orientation, continuity, attention).
- Duration tokens: 90 / 180 / 280 / 400 / 800ms; exits 20–30% faster; UI rarely >400ms.
- Easing by direction: enter `cubic-bezier(.2,0,0,1)`, exit `(.3,0,1,1)`, move `(.4,0,.2,1)`.
- Springs are the default for movement; bounce only spatial properties, never color/opacity.
- Choreograph: 20–40ms stagger, ≤6 items, direction follows navigation, one lead actor.
- Animate only `transform`/`opacity`; never block input.
- CSS first: `@starting-style`, `linear()`, View Transitions, scroll-driven animations (with `@supports`).
- Design the reduced-motion version; hand off motion as a spec (trigger, properties, timing, reduced motion).

## 10. UI in 2026 (all new)
- Behavior trends last (agentic AI, adaptive UI, visible trust, accessibility, speed); visual trends are a skin.
- Design for agents: show the plan, progress, the stop point; allow review, edit, cancel, undo.
- Adapt the content, not the frame: keep navigation and key actions fixed; explain and allow reset.
- Make trust visible: label AI content, cite sources, show provenance and freshness, quietly.

## 11. From principles to a system (all new)
- Tokens first, in two layers (raw + semantic).
- Build components on accessible primitives (shadcn/ui on Radix/Base UI, or native elements).
- Document every state in Storybook (light/dark, reduced motion, a11y addon in CI).
- Connect design and code (Figma Variables, Code Connect) so AI tools use real components.
