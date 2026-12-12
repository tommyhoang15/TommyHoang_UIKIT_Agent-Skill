# Color: OKLCH and contrast

## Rules
1. Define ramps in OKLCH: constant hue (± 5–10° rotation at the ends allowed), even lightness steps, chroma peaking in 400–600 and reduced to stay inside sRGB.
2. Two token layers: raw (`--color-brand-700`) and semantic (`--color-action-primary`). Components use semantic tokens only.
3. Contrast is WCAG 2.2: 4.5:1 normal text; 3:1 large text (≥ 24px, or ≥ 18.5px bold), UI components and focus indicators. WCAG 3 is a draft; APCA is optional extra input, never a replacement.
4. Never communicate state with color alone: add an icon and a word.
5. On a colored background, secondary text is a lighter/darker shade of that hue, never grey.
6. Dark mode is designed: near-black tinted backgrounds (L ≈ 15–22%), raised surfaces get lighter, brand colors lose a little chroma, body text is off-white.

## The Playbook palette (tokens/tokens.css)
Lightness is shared across ramps, so these rules hold for every hue:
- Text on white: **600 or darker** (every 600 ≥ 4.5:1).
- Solid fill with white text: **700** (every 700 ≥ 6:1).
- Tints 50–100 are backgrounds; pair with 800–900 text in the same hue.
- `--color-text-subtle` (neutral-500, 3.4:1 on white) is for placeholders and large text only.

## Quick conversions
```css
--brand-700: oklch(48.5% 0.083 205);
--brand-700-hover: oklch(from var(--brand-700) calc(l - 0.05) c h);
--brand-disabled: color-mix(in oklch, var(--brand-700) 40%, white);
```
