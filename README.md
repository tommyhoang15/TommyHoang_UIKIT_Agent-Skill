# UI Refactor Playbook 2026 · Agent Skill & UI Kit

By **Hoàng Tiến Đạt (Tommy Hoàng)**, product designer & product owner.

A practical playbook for turning "good enough" interfaces into professional ones, updated for 2026: OKLCH color and WCAG 2.2 contrast, two-layer elevation, glass done responsibly, a full chapter on motion, every UI state including AI states, and design for AI agents. It ships in three forms:

1. **A book** (`book/UI-Refactor-Playbook-2026.pdf`, 248 pages, English): 11 chapters, 96 principles and 2 appendices. Every principle has before/after figures drawn as real UI, an *In code* section (CSS, Tailwind, HTML, JS/TS) and a quick check.
2. **A token & component kit** (`tokens/`, `components/`): OKLCH color ramps, spacing, type, radius, elevation and motion tokens as CSS, Tailwind v4 and W3C DTCG JSON, plus a small component stylesheet with light and dark themes.
3. **An agent skill** (`SKILL.md` + `references/`): lets AI coding and design agents apply the playbook when they build or review UI.

## Repository structure

```
SKILL.md                     Agent skill entry point (frontmatter + workflows)
references/
  principles.md              One rule per principle, all chapters
  checklist.md               Yes/no review checklist for any screen
  color.md                   OKLCH ramps, contrast rules, dark mode
  motion.md                  Duration/easing/spring tokens, rules, hand-off spec
  states.md                  The states every screen needs
tokens/
  tokens.css                 CSS custom properties, light + dark (prefers-color-scheme and data-theme)
  theme.css                  Tailwind CSS v4 @theme
  tokens.json                W3C Design Tokens (DTCG) format, incl. spring presets
components/
  ui-kit.css                 .pb- components built only from tokens
  preview.html               Light/dark preview of every component
book/
  UI-Refactor-Playbook-2026.pdf
  source/                    Everything needed to rebuild the PDF and the tokens
```

## Use the tokens

Plain CSS:

```html
<link rel="stylesheet" href="tokens/tokens.css">
<link rel="stylesheet" href="components/ui-kit.css">
<button class="pb-btn pb-btn--primary">Book a visit</button>
```

Theme switching: tokens follow `prefers-color-scheme` automatically; force a theme with `data-theme="light"` or `data-theme="dark"` on `<html>` or any container.

Tailwind CSS v4: import `tokens/theme.css` in your main stylesheet instead of `@import "tailwindcss"`. Utilities such as `bg-brand-700`, `text-neutral-600`, `shadow-e2` and `rounded-lg` become available.

## The palette in one rule

All six ramps (brand, neutral, accent, success, warning, danger) share the same lightness steps, so:

- **Text on white:** shade **600** or darker (every 600 passes WCAG 2.2 AA, 4.5:1).
- **Solid fills with white text:** shade **700** (6:1 or more).
- **Tints 50–100** are backgrounds; pair them with 800–900 text of the same hue.

## Use the skill

Copy this repository (or `SKILL.md` + `references/` + `tokens/`) into your agent's skills folder. The agent loads it when a task involves designing, refactoring or reviewing UI.

## Rebuild the book and tokens

```bash
cd book/source
npm install                      # fonts (@fontsource packages)
pip install -r requirements.txt  # weasyprint, fonttools, pillow, pypdf
python3 build_book.py            # → build/UI-Refactor-Playbook-2026.pdf
python3 export_tokens.py ../../tokens
```

The color ramps are defined once in `book/source/tokens_data.py`; the book's appendix and the exported tokens are both generated from it.

## Credits

This playbook is an independent work by Hoàng Tiến Đạt (Tommy Hoàng). Its structure and many core principles are inspired by *Refactoring UI* by Adam Wathan and Steve Schoger (2018); all text, examples and figures here were written and drawn from scratch, and no content from that book is reproduced. Status notes on web platform features and standards reflect December 2026.

© 2026 Tommy Hoàng. All rights reserved unless a license file says otherwise.
