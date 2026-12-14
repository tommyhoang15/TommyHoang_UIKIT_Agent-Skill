# UI Refactor Playbook 2026 · Book, UI Kit & Agent Skill

**Author:** Hoàng Tiến Đạt (Tommy Hoàng), product designer & product owner
**Edition:** December 2026 · English · 248 pages

A practical playbook for turning "good enough" interfaces into professional ones. It covers the classic craft of hierarchy, spacing, type, color and depth, and brings it up to date for 2026: OKLCH color and WCAG 2.2 contrast, two-layer elevation, glass used responsibly, a full chapter on motion, every UI state (including AI states), and design for AI-powered products.

**[Download the book (PDF, 2.8 MB)](book/UI-Refactor-Playbook-2026.pdf)**

---

## Contents

- [What's inside](#whats-inside)
- [The book](#the-book)
- [Repository structure](#repository-structure)
- [Using the design tokens](#using-the-design-tokens)
- [Using the components](#using-the-components)
- [Using the agent skill](#using-the-agent-skill)
- [Rebuilding the book and tokens](#rebuilding-the-book-and-tokens)
- [Credits](#credits)
- [License](#license)

---

## What's inside

The playbook ships in three forms that share one source of truth:

| Part | Where | What it is for |
|---|---|---|
| **The book** | `book/UI-Refactor-Playbook-2026.pdf` | Reading and teaching. Every principle is explained with before/after figures drawn as real UI, an *In code* section and a quick check. |
| **Tokens & UI kit** | `tokens/`, `components/` | Building. Color, spacing, type, radius, elevation and motion tokens as CSS, Tailwind CSS v4 and W3C DTCG JSON, plus a small component stylesheet with light and dark themes. |
| **Agent skill** | `SKILL.md`, `references/` | Automating. Lets AI coding and design agents apply the playbook when they build, refactor or review UI. |

---

## The book

**UI Refactor Playbook 2026** · 248 pages · 11 chapters · 88 principles (40 of them new for 2026) · an introduction and 2 appendices.

Each principle follows the same pattern:

1. **The idea** in plain language, with the reasoning behind it.
2. **Before / after figures** drawn with HTML and CSS (no screenshots), so they stay sharp at any zoom.
3. **In code**: the same fix in CSS, Tailwind, HTML or JS/TS.
4. **Quick check**: a short test you can run on your own screen.

### Chapters

| # | Chapter | Principles | New in 2026 |
|---|---|---|---|
| 0 | Introduction | – | – |
| 1 | Starting from Zero | 7 | 2 |
| 2 | Hierarchy | 10 | 2 |
| 3 | Layout & Spacing | 8 | 2 |
| 4 | Typography | 10 | 2 |
| 5 | Color | 11 | 5 |
| 6 | Depth | 7 | 2 |
| 7 | Working with Images | 7 | 3 |
| 8 | Finishing Touches & States | 8 | 2 |
| 9 | Motion & Animation | 10 | 10 |
| 10 | UI in 2026 | 5 | 5 |
| 11 | From Principles to a System | 5 | 5 |
| A | The Playbook Palette & Tokens | appendix | – |
| B | Sources & Further Reading | appendix | – |

### Who it is for

- **Developers** who want their interfaces to look designed without a designer on every ticket.
- **Designers and product owners** who need a shared vocabulary for reviews and hand-off.
- **Teams building AI features** that need clear patterns for plans, progress, suggestions, undo and agent states.

---

## Repository structure

```
README.md                    This file
SKILL.md                     Agent skill entry point (YAML frontmatter + workflows)
references/
  principles.md              One rule per principle, all chapters
  checklist.md               Yes/no review checklist for any screen
  color.md                   OKLCH ramps, contrast rules, dark mode
  motion.md                  Duration, easing and spring tokens, rules, hand-off spec
  states.md                  The states every screen needs
tokens/
  tokens.css                 CSS custom properties, light + dark
  theme.css                  Tailwind CSS v4 @theme
  tokens.json                W3C Design Tokens (DTCG) format, including spring presets
components/
  ui-kit.css                 .pb- components built only from tokens
  preview.html               Light/dark preview of every component
book/
  UI-Refactor-Playbook-2026.pdf
  source/                    Everything needed to rebuild the PDF and the tokens
```

---

## Using the design tokens

### Plain CSS

```html
<link rel="stylesheet" href="tokens/tokens.css">
<link rel="stylesheet" href="components/ui-kit.css">

<button class="pb-btn pb-btn--primary">Book a visit</button>
```

### Light and dark themes

Tokens follow `prefers-color-scheme` automatically. To force a theme, set `data-theme="light"` or `data-theme="dark"` on `<html>` or on any container:

```html
<section data-theme="dark"> ... </section>
```

Under `prefers-reduced-motion: reduce`, every duration token drops to 1ms.

### Tailwind CSS v4

Import `tokens/theme.css` in your main stylesheet in place of `@import "tailwindcss"`. Utilities such as `bg-brand-700`, `text-neutral-600`, `shadow-e2` and `rounded-lg` then map to the playbook tokens.

### Token pipelines and design tools

`tokens/tokens.json` uses the W3C Design Tokens Community Group (DTCG) format, so token tools that read DTCG files can import it.

### What the tokens include

| Group | Tokens |
|---|---|
| **Color** | Six OKLCH ramps (brand, neutral, accent, success, warning, danger), shades 50 to 950, plus semantic tokens such as `--color-action-primary` and `--color-text-muted` |
| **Spacing** | A 4-based scale with real jumps: 0, 4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256 px (`--space-*`) |
| **Type** | `--text-xs` (12px) to `--text-6xl` (64px), each with a matching `--leading-*` line height |
| **Radius** | `none` 0, `sm` 4px, `md` 8px, `lg` 12px, `xl` 20px, `full` |
| **Elevation** | Five two-layer shadow levels (`--shadow-1` to `--shadow-5`; `shadow-e1` to `shadow-e5` in Tailwind) |
| **Motion** | Durations (`instant` 90ms, `fast` 180ms, `base` 280ms, `slow` 400ms, `story` 800ms), easings (`enter`, `exit`, `move`, `linear`) and spring presets in the JSON file |

### The palette in one rule

All six ramps share the same lightness steps, so one rule works for every hue:

- **Text on white:** shade **600** or darker. Every 600 passes WCAG 2.2 AA (4.5:1).
- **Solid fills with white text:** shade **700** (6:1 or more).
- **Tints 50 to 100** are backgrounds. Pair them with 800 to 900 text of the same hue.

---

## Using the components

`components/ui-kit.css` is a small reference implementation built only from the tokens. Every class starts with `.pb-`:

`pb-btn` · `pb-input` · `pb-field` · `pb-label` · `pb-help` · `pb-error` · `pb-card` · `pb-badge` · `pb-alert` · `pb-toast` · `pb-dialog` · `pb-tabs` · `pb-tab` · `pb-table` · `pb-avatar` · `pb-avatar-stack` · `pb-skeleton` · `pb-empty` · `pb-glass` · `pb-ai-label` · `pb-ai-suggestion`

Open `components/preview.html` in a browser to see every component in light and dark themes side by side.

These styles are a reference, not a required dependency. If your project already has a component library, map its values to the tokens instead of importing the kit.

---

## Using the agent skill

`SKILL.md` follows the common agent skill format: a Markdown file with YAML frontmatter (`name`, `description`) and supporting files in `references/`. It teaches an AI agent to:

- apply ten core rules on every UI task (rank before styling, tokens only, measured contrast, every state designed, motion with a purpose, and more);
- **refactor a screen** in a fixed order: hierarchy → spacing → type → color → depth → states → motion;
- **review a design or pull request** and return the 5 to 7 highest-impact findings, each as *issue → principle → fix*;
- use the bundled tokens, or map to the project's own tokens when it has them.

### Install

**Agents that support skills:** copy `SKILL.md`, `references/` and `tokens/` (or the whole repository) into your agent's skills folder:

```bash
git clone https://github.com/tommyhoang15/TommyHoang_UIKIT_Agent-Skill.git \
  <your-agent-skills-folder>/ui-refactor-playbook
```

The agent loads the skill when a task involves designing, refactoring or reviewing UI.

**Other agents and editors:** add the repository to your project and point your agent's rules file (for example `AGENTS.md` or your editor's project rules) to `SKILL.md`:

```md
For any UI work, follow ui-refactor-playbook/SKILL.md and the files it references.
```

### Example prompts

- "Refactor this settings page using the UI Refactor Playbook."
- "Review this PR for UI issues and list the top fixes with tokens."
- "Check the contrast of every text color on this screen against WCAG 2.2."
- "Write a motion spec for this modal: enter, exit and reduced motion."

---

## Rebuilding the book and tokens

The book is generated from Python and HTML/CSS and rendered to PDF with [WeasyPrint](https://weasyprint.org/).

### Requirements

- Python 3.10 or newer
- Node.js 18 or newer (only to install the font packages)
- WeasyPrint's system libraries (Pango); see the WeasyPrint installation guide for your OS

### Build

```bash
cd book/source
npm install                             # fonts (@fontsource packages)
pip install -r requirements.txt         # weasyprint, fonttools, pillow, pypdf
python3 build_book.py                   # → build/UI-Refactor-Playbook-2026.pdf
python3 export_tokens.py ../../tokens   # → tokens.css, theme.css, tokens.json
```

### How the source is organized

- `chapters/chNN.py`: chapter content (principles, figures, tables)
- `chapters/deepNN.py`: the deep-dive pages for each chapter (extra figures, code and a quick check per principle)
- `kit.py`, `lib.py`, `style.css`: the figure kit, content helpers and page layout
- `tokens_data.py`: the single source for color ramps and all tokens. The book's appendix and the exported tokens are both generated from it.
- `audit_layout.py`, `audit_ui.py`: automated checks that flag overflowing elements, off-centre items and boxes split across pages
- `preview.py`, `view.py`, `pagefind.py`: tools to review rendered pages

See `book/source/README.md` for details.

---

## Credits

This playbook is an independent work written and designed by **Hoàng Tiến Đạt (Tommy Hoàng)**.

Its structure and many core principles are inspired by *Refactoring UI* by Adam Wathan and Steve Schoger (2018). All text, examples, figures, palettes and code samples here were written and drawn from scratch, and no content from that book is reproduced.

Notes on web platform features and standards reflect their status in December 2026.

---

## License

© 2026 Hoàng Tiến Đạt (Tommy Hoàng). All rights reserved unless a license file says otherwise.
