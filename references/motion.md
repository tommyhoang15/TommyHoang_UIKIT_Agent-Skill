# Motion

## Tokens
| Token | ms | Use |
|---|---|---|
| `--duration-instant` | 90 | hover, press, color change |
| `--duration-fast` | 180 | toggle, tooltip, checkbox, small fade |
| `--duration-base` | 280 | dropdown, accordion, card expand |
| `--duration-slow` | 400 | modal, sheet, screen transition |
| `--duration-story` | 800 | hero, onboarding, storytelling only |

Easing: `--ease-enter` `cubic-bezier(0.2,0,0,1)` · `--ease-exit` `cubic-bezier(0.3,0,1,1)` · `--ease-move` `cubic-bezier(0.4,0,0.2,1)` · linear only for progress, spinners, looping fades.

Springs (tokens.json): spatial fast/default/slow (damping 0.9, may overshoot slightly) and effects fast/default/slow (damping 1.0, never overshoot). Finance/B2B: damping 0.9–1.0; consumer: 0.7–0.8.

## Rules
- Every animation has a job: feedback, orientation, continuity or attention. Otherwise remove it.
- Bigger/further = longer. Exits 20–30% faster than entrances. Functional UI ≤ 400ms.
- Stagger 20–40ms per item, ≤ 6 items. Deeper = from the right, back = from the left, overlays = from below. One lead actor at a time.
- Animate only `transform` and `opacity` (`filter` with care). Fade a pre-rendered shadow instead of animating `box-shadow`. Never block input.
- CSS first: `@starting-style` + `allow-discrete` (entry/exit), `linear()` (springs), View Transitions (same-document Baseline; cross-document as enhancement), scroll-driven animations inside `@supports`.
- Libraries when needed: Motion (React), GSAP (scroll stories), Rive/Lottie (interactive illustration).

## Accessibility
- `prefers-reduced-motion: reduce` (WCAG 2.3.3): replace parallax, big zooms, long slides and scroll-linked effects with fades; keep small feedback.
- Pause control for anything moving > 5s (WCAG 2.2.2). No flashing > 3 per second (WCAG 2.3.1).
- The still screen after the animation must communicate everything.

## Hand-off spec (per interaction)
Trigger · What changes (properties, from → to) · Timing (token names) · Reduced-motion behavior.
