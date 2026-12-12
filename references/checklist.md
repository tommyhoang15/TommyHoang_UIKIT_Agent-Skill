# Screen review checklist

Run top to bottom. Each line is yes/no. Any "no" is a finding.

## Structure & hierarchy
- [ ] In greyscale, is it clear within three seconds what matters most?
- [ ] Is there exactly one primary action on the screen?
- [ ] Can any label be removed or merged into its value?
- [ ] No grey text on colored backgrounds?
- [ ] Are AI suggestions visually distinct from user content and from actions the AI already took?

## Spacing & layout
- [ ] Does every gap come from the spacing scale (4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 · 128)?
- [ ] Is space inside groups clearly smaller than space between groups?
- [ ] Are paragraphs ≤ 75 characters per line?
- [ ] Do components respond to their container, not only the viewport?

## Type & color
- [ ] Are all font sizes from the type scale, with two main weights?
- [ ] Do headings use `text-wrap: balance`, and do Vietnamese diacritics fit the line height?
- [ ] Does every text/background pair pass WCAG 2.2 (4.5:1 body, 3:1 large text and UI components)?
- [ ] Is no state communicated by color alone?
- [ ] Has dark mode been checked on its own (not just inverted)?

## Depth & finish
- [ ] Do shadows come from the 5 elevation tokens?
- [ ] Can any border become a background, shadow or space?
- [ ] Are empty, loading, error, success and focus states designed?
- [ ] Is any glass readable on the worst possible background, with a solid fallback?

## Motion
- [ ] Does every animation have a job (feedback, orientation, continuity, attention)?
- [ ] Are durations and easings tokens, under 400ms for functional UI?
- [ ] Do only `transform` and `opacity` animate?
- [ ] Is the reduced-motion version designed and tested?
- [ ] Does each motion spec name trigger, properties, timing and reduced-motion behavior?
