from lib import *

CHAPTER = {
    "n": 13, "title": "Sources & Further Reading", "color": "#334155", "label": "Appendix B", "toc_no": "B", "big": "B",
    "lead": "Where the ideas in this book come from, and where to keep learning. Status notes about web platform features and standards reflect the state of things in December 2026.",
    "principles": [
        {"title": "Sources", "blocks": [
            H("The foundation"),
            RAW('<ul class="refs"><li><b>Adam Wathan &amp; Steve Schoger</b>, <i>Refactoring UI</i> (2018) and <i>Refactoring UI: Color Palettes</i>. The original inspiration for the structure and many of the core principles here. This playbook is an independent work: all text, examples and figures were written and drawn from scratch.</li><li><b>AdamMescher/refactoring-ui-component-library</b> on GitHub: an earlier attempt to turn the principles into components, inactive since January 2020.</li></ul>'),
            H("Web platform and motion"),
            RAW('<ul class="refs"><li>Interop 2026 announcements: web.dev and Mozilla Hacks</li><li>"What\'s new in view transitions" (2025) and "What\'s new in web UI" (I/O 2026): Chrome for Developers</li><li>"Now in Baseline: animating entry effects" and the June 2026 Baseline digest: web.dev</li><li>"Animate to height: auto": Chrome for Developers</li><li>Material 3 Expressive motion guidelines: Google</li></ul>'),
            H("Color and accessibility"),
            RAW('<ul class="refs"><li>WCAG 2.2 and Understanding SC 2.3.3 Animation from Interactions: W3C</li><li>WCAG 3 Introduction: W3C WAI; "WCAG3 Contrast as of April 2026": Adrian Roselli</li><li>"OKLCH explained for designers": UX Collective; Tailwind CSS theme variables documentation</li></ul>'),
            H("Trends and platforms"),
            RAW('<ul class="refs"><li>"Here\'s how Liquid Glass is changing in iOS 27": MacRumors</li><li>"18 UI design trends for 2026": daisyUI; "10 UI/UX design trends 2026": MockFlow</li></ul>'),
        ]},
        {"title": "About this edition", "blocks": [
            P("*UI Refactor Playbook 2026* was written by **Hoàng Tiến Đạt (Tommy Hoàng)**, a product designer and product owner, as a working reference for refactoring real product interfaces: SaaS tools, real-estate platforms, landing pages and internal systems."),
            P("It keeps the principles from the 2018 era that are still right, corrects the ones that have aged (HSL color, single shadows, contrast by eye), and adds what a product team needs in 2026: OKLCH color, WCAG 2.2 contrast, glass and materials, a full chapter on motion, and design for AI agents."),
            H("Companion repository"),
            P(f"Everything in Appendix A ships as code in **{REPO}**: OKLCH tokens as CSS custom properties, a Tailwind v4 theme and DTCG JSON; a small component stylesheet with a preview page; the source used to build this PDF; and a SKILL.md that lets AI agents apply the playbook when they design or review interfaces."),
            TIP("Found something out of date? Platform support changes quickly. Check the Baseline status of a feature before relying on it, and treat the status notes in this book as a snapshot of December 2026."),
        ]},
    ],
}
