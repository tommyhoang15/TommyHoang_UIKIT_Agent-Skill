# Book build kit

Renders `UI-Refactor-Playbook-2026.pdf` with WeasyPrint (HTML + CSS → PDF).

- `chapters/chNN.py` · chapter content as Python data (principles, figures, tables)
- `chapters/deepNN.py` · the deep-dive pages for each chapter: extra figures, code and a quick check per principle
- `kit.py` · builders for the mock UI in figures (cards, fields, KPIs, chat bubbles, photos)
- `lib.py` · content helpers, figure kit, icons, OKLCH ↔ sRGB and WCAG contrast math
- `style.css` · page layout, typography and the mock-UI kit used in figures
- `shadows.py` · nine-slice PNG shadows (print renderers draw blurred box-shadows poorly)
- `merge_fonts.py` · merges latin + vietnamese font subsets so diacritics render in every weight
- `tokens_data.py` · single source for the color ramps and all tokens
- `export_tokens.py` · writes tokens.css, theme.css and tokens.json
- `preview.py [first last]` · contact sheets of rendered pages for layout review
- `view.py first last` · page images and 4-up sheets for close review
- `audit_layout.py build/…html` · flags elements that overflow their box or the page
- `audit_ui.py build/…html` · stricter check of figure mock-ups: elements spilling out of their card, off-centre items in a row, boxes split by a page break
- `pagefind.py TEXT…` · prints the page a heading or phrase lands on

```bash
npm install && pip install -r requirements.txt
python3 build_book.py
```

Figures are drawn with HTML/CSS, not screenshots, so they stay sharp at any zoom. Print renderers don't support `backdrop-filter`, so glass figures use pre-composed backgrounds.
