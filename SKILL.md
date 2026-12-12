---
name: ui-refactor-playbook
description: Design, refactor or review user interfaces with the UI Refactor Playbook 2026 by Tommy Hoàng. Use when asked to improve, polish, redesign or critique a screen, component, landing page or design system; to build UI with consistent tokens (OKLCH color, spacing, type, elevation, motion); to check contrast and accessibility; or to specify motion and states for hand-off.
---

# UI Refactor Playbook 2026

A practical system for turning "good enough" interfaces into professional ones: hierarchy, spacing, type, OKLCH color, depth, images, states, motion, and design for AI features. The full book with figures is `book/UI-Refactor-Playbook-2026.pdf`; the rules you apply are in `references/`.

## When to use which file

| Task | Read |
|---|---|
| Any UI work | This file, then `references/principles.md` |
| Reviewing a screen or a PR with UI changes | `references/checklist.md` |
| Choosing or fixing colors, contrast, dark mode | `references/color.md` |
| Adding animation or writing a motion spec | `references/motion.md` |
| Designing loading, empty, error, AI states | `references/states.md` |
| Writing CSS / Tailwind | `tokens/tokens.css` or `tokens/theme.css`, `components/ui-kit.css` |

## Core rules (apply always)

1. **Rank before styling.** Decide primary, secondary, tertiary content. One primary action per view.
2. **Use tokens only.** Spacing from the 4-based scale (4, 8, 12, 16, 24, 32, 48, 64, 96, 128), sizes from the type scale, colors from the ramps, shadows from the 5 elevation levels, motion from duration/easing tokens. Never invent one-off values.
3. **Hierarchy with weight and color, not only size.** Two weights, three text colors. No grey text on colored backgrounds.
4. **Group with space.** Space inside a group is clearly smaller than between groups. Prefer space, background or shadow over borders.
5. **Contrast is measured, not guessed.** WCAG 2.2: 4.5:1 body text, 3:1 large text and UI components. With the Playbook palette: text on white uses shade 600+, solid fills with white text use 700.
6. **Never color alone.** Status = color + icon + word.
7. **Design every state:** empty, loading (skeleton), partial/streaming, error, success with Undo, offline, AI working, focus.
8. **Motion has a job** (feedback, orientation, continuity, attention), stays under 400ms for UI, animates only `transform`/`opacity`, and has a reduced-motion version.
9. **Glass only for floating controls**, with an opaque-enough backing and a solid fallback.
10. **AI features show the plan, progress and stop point**, separate suggestions from applied changes, and let people review, edit, cancel and undo.

## Workflow: refactoring a screen

1. Read the screen (code, screenshot or Figma). List its content in order of importance.
2. Run `references/checklist.md` and write findings as: **issue → principle → concrete fix** (with the token to use).
3. Apply fixes in this order: hierarchy → spacing/layout → type → color/contrast → depth → states → motion. Earlier fixes often remove later ones.
4. Replace hard-coded values with tokens from `tokens/`. If the project has its own tokens, map to them instead of importing these.
5. Verify: contrast numbers for every changed text pair, light and dark themes, keyboard focus, reduced motion.
6. Report what changed and anything you could not verify.

## Workflow: reviewing a design or PR

Return at most the 5–7 findings with the biggest impact, ordered by impact. For each: where, what's wrong, which principle, the fix (with token or value). Do not restyle what already follows the rules. Mention what was checked and passed in one line.

## Output conventions

- Use the semantic tokens (`--color-action-primary`, `--color-text-muted`, …) in components; raw ramp tokens only inside theme definitions.
- Class prefix for the bundled component styles is `.pb-` (e.g. `.pb-btn pb-btn--primary`).
- Respect the project's existing stack. These tokens and components are a reference implementation, not a required dependency.

## Notes

- Status notes about browser features and standards reflect December 2026. Check current Baseline status before relying on a newer CSS feature.
- The playbook is an independent work by Hoàng Tiến Đạt (Tommy Hoàng), inspired by *Refactoring UI* (Adam Wathan & Steve Schoger, 2018). No text from that book is reproduced here.
