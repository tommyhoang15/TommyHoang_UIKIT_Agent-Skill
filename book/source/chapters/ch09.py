from lib import *

MOTION_CSS = """:root {
  --motion-fast: 180ms;
  --motion-base: 280ms;
  --ease-enter: cubic-bezier(0.2, 0, 0, 1);
  --ease-exit: cubic-bezier(0.3, 0, 1, 1);
}

/* Enter and exit for a native dialog, no JavaScript */
dialog {
  opacity: 0; translate: 0 12px;
  transition: opacity var(--motion-base) var(--ease-enter),
              translate var(--motion-base) var(--ease-enter),
              display var(--motion-base) allow-discrete,
              overlay var(--motion-base) allow-discrete;
}
dialog[open] { opacity: 1; translate: 0 0; }
@starting-style { dialog[open] { opacity: 0; translate: 0 12px; } }

/* Same-document view transitions */
@view-transition { navigation: auto; }

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 1ms !important;
    transition-duration: 1ms !important;
    scroll-behavior: auto !important;
  }
}"""

CHAPTER = {
    "n": 9, "title": "Motion & Animation", "color": "#4f46e5", "tag": "All new",
    "lead": "Motion explains what just happened, where things came from and where they went. In 2026 it is used more sparingly, specified like any other token and, increasingly, written in plain CSS.",
    "principles": [
        {"title": "Every animation needs a job", "new": True, "blocks": [
            P("Before adding any motion, ask one question: what does this help the person understand? If there's no answer, remove it. Good interface motion does one of four jobs:"),
            single('<div class="ui row" style="gap:10px;align-items:stretch">' + "".join(f'<div class="card e2" style="width:132px;padding:12px">{ibox(i, bg, fg, 32, 16, 9)}<div class="w7" style="margin-top:8px">{t}</div><div class="t-xs c5" style="margin-top:2px">{d}</div></div>' for i, bg, fg, t, d in (("check", "#dcfce7", "#15803d", "Feedback", "Confirms the action was received: a press, a saved tick."), ("arrow", "#e0e7ff", "#4338ca", "Orientation", "Shows where new things come from and go: a sheet rising from below."), ("dots", "#cffafe", "#0e7490", "Continuity", "Keeps your place when layout changes: a list re-sorting, a shared element."), ("bell", "#fef3c7", "#b45309", "Attention", "Draws the eye to what matters. Use rarely: a new badge, a form error."))) + '</div>', "The four jobs of motion"),
            P("Decoration is not a job. A hero that drifts in, a card that wobbles on hover or a page that fades in letter by letter makes the product feel slower, and on repeat visits it becomes friction."),
            TIP("If people would notice the animation was missing only because something got confusing, it's doing its job. If they'd notice only because it got faster, remove it."),
        ]},
        {"title": "Use a small set of duration tokens", "new": True, "blocks": [
            P("Like spacing and color, durations work best as a short, fixed scale. These five cover almost everything:"),
            TABLE(["Token", "Duration", "Use for"], [
                ["`motion-instant`", "80–100ms", "Hover, press, color changes"],
                ["`motion-fast`", "150–200ms", "Toggles, tooltips, checkboxes, small fades"],
                ["`motion-base`", "250–300ms", "Dropdowns, accordions, card expansion"],
                ["`motion-slow`", "350–450ms", "Modals, bottom sheets, screen transitions"],
                ["`motion-story`", "500–1200ms", "Heroes, onboarding and storytelling only"],
            ]),
            L("**Bigger and further means longer.** A tooltip appears faster than a full-screen sheet.",
              "**Exits are faster than entrances**, by roughly 20–30%. People are already moving on.",
              "**Desktop runs slightly faster than mobile**, where elements travel further across the screen.",
              "**Functional UI rarely needs more than 400ms.** Anything slower should be telling a story."),
        ]},
        {"title": "Choose easing by direction", "new": True, "blocks": [
            P("Nothing in the physical world starts or stops instantly, so linear motion looks mechanical. The right curve depends on whether something is arriving, leaving or moving within the screen."),
            single('<div class="ui row" style="gap:10px;justify-content:center">' + bezier_svg(0.2, 0, 0, 1, "enter 0.2,0,0,1", 170, 150, "#15803d") + bezier_svg(0.3, 0, 1, 1, "exit 0.3,0,1,1", 170, 150, "#b91c1c") + bezier_svg(0.4, 0, 0.2, 1, "move 0.4,0,0.2,1", 170, 150, "#4338ca") + '</div>', "Three curves cover most interface motion"),
            L("**Entering: ease-out** (fast, then settling). It feels responsive because the movement starts immediately.",
              "**Leaving: ease-in** (gentle start, fast finish). The element accelerates away and gets out of the way.",
              "**Moving on screen: ease-in-out**, for something that starts and ends at rest.",
              "**Linear** only for progress bars, spinners and looping opacity or color changes."),
        ]},
        {"title": "Springs are the new default", "new": True, "blocks": [
            P("Both Google, with Material 3 Expressive in 2025, and Apple now describe motion with **spring physics** instead of a duration and a curve. A spring is defined by stiffness and damping, so it reacts naturally when someone drags, throws or interrupts an element halfway through."),
            single('<div class="ui row" style="gap:10px;justify-content:center">' + spring_svg(1.0, "damping 1.0", 170, 150, "#334155") + spring_svg(0.85, "damping 0.85", 170, 150, "#4338ca") + spring_svg(0.6, "damping 0.6", 170, 150, "#be185d") + '</div>', "Lower damping means more bounce"),
            L("Material 3 Expressive splits motion tokens into **spatial** (position, size, layout; may overshoot slightly) and **effects** (color, opacity; never overshoot), each in fast, default and slow.",
              "**Bounce only things that move.** Never bounce color or opacity.",
              "**Match bounce to the brand:** finance and B2B around 0.9–1.0 damping, consumer apps 0.7–0.8.",
              "On the web, use a library (Motion, GSAP) for true springs, or approximate one in CSS with the `linear()` easing function."),
        ]},
        {"title": "Choreograph, don't just animate", "new": True, "blocks": [
            P("When several things move at once, the order and direction matter as much as each individual animation."),
            FIG(timeline_svg([("Sheet slides up", 0, 300, "#4338ca"), ("Title fades in", 80, 200, "#0e7490"), ("Item 1", 120, 220, "#15803d"), ("Item 2", 150, 220, "#15803d"), ("Item 3", 180, 220, "#15803d"), ("Primary button", 260, 180, "#b45309")], 500), "A bottom sheet entrance: one lead movement, then a short stagger"),
            L("**Stagger lists by 20–40ms per item**, for about six items at most; the rest appear together.",
              "**Match direction to navigation:** going deeper enters from the right, going back from the left, overlays (sheets, modals) from below.",
              "**One lead actor at a time.** If everything moves, nothing stands out.",
              "**Good micro-interactions:** buttons scale to 0.97 on press, cards rise 2px and gain one shadow level on hover, a save or like icon gets one small bounce."),
        ]},
        {"title": "Keep motion fast and interruptible", "new": True, "blocks": [
            P("Janky motion is worse than none. Animations should run at the display's frame rate on a mid-range phone, and they must never block someone who already knows what they want."),
            L("**Animate only `transform` and `opacity`**, and `filter` with care. Animating `width`, `height`, `top`, `left` or `box-shadow` forces layout or paint on every frame, which hurts in long lists.",
              "For a shadow change, fade in a pre-rendered shadow on a pseudo-element instead of animating `box-shadow` itself.",
              "**Set `will-change` just before** an animation starts and remove it afterwards; leaving it on wastes memory.",
              "**Never block input.** People must be able to click again mid-animation. Springs handle interruption gracefully; fixed keyframes often don't."),
            TIP("Test on a real low-end Android phone with CPU throttling. Motion that's smooth on a new laptop is often the first thing to stutter in the field."),
        ]},
        {"title": "Reach for CSS first", "new": True, "blocks": [
            P("Effects that needed a JavaScript library a few years ago now ship in the platform. The status below is as of December 2026:"),
            TABLE(["Feature", "Use for", "Status"], [
                ["`@starting-style` + `allow-discrete`", "Entry and exit from `display: none`, dialogs, popovers", "Baseline; use now"],
                ["`linear()` easing", "Springs, bounce and elastic curves in CSS", "Baseline"],
                ["View Transitions (same document)", "State changes and shared elements in SPAs; React has `<ViewTransition>`", "Baseline since Interop 2025"],
                ["View Transitions (cross document)", "Smooth page changes on multi-page sites", "Interop 2026 focus; progressive enhancement"],
                ["Scroll-driven animations", "Reading progress, reveals, parallax tied to scroll", "Interop 2026 focus; wrap in `@supports`"],
                ["`interpolate-size` / `calc-size()`", "Animating to `height: auto` (accordions, `<details>`)", "Chromium; others snap without breaking"],
            ]),
            P("You'll still want a library for gestures, true springs and complex timelines: **Motion** (formerly Framer Motion) for React, **GSAP** (all plugins free since 2025) for landing pages and scroll stories, and **Rive** or **Lottie** for interactive illustrations."),
        ]},
        {"title": "A motion starter kit in CSS", "new": True, "blocks": [
            P("This is a solid base for most products: tokens for duration and easing, a native dialog that animates in and out without JavaScript, same-document view transitions, and a global reduced-motion fallback."),
            CODE(MOTION_CSS),
            P("Treat the reduced-motion block as a safety net, not the design. The next principle covers what reduced motion should actually look like."),
        ]},
        {"title": "Design the reduced-motion version", "new": True, "blocks": [
            P("For people with vestibular disorders, large or unexpected motion can cause dizziness and nausea. Respecting their settings is part of the design, not a checkbox."),
            L("**Honor `prefers-reduced-motion`** (WCAG 2.3.3, Animation from Interactions). Remove or replace parallax, large zooms, long slides and scroll-linked effects with a simple fade. Keep small feedback such as color changes.",
              "**In JavaScript libraries**, check `matchMedia('(prefers-reduced-motion: reduce)')` and switch animations off or to fades.",
              "**Anything that moves for more than five seconds** (carousels, background video) needs a pause control (WCAG 2.2.2).",
              "**Never flash more than three times per second** (WCAG 2.3.1).",
              "**Don't communicate state only through animation.** When the motion ends, the still screen must say everything."),
            compare('<div class="ui card e2" style="width:240px"><div class="t-sm c5">Full motion</div><div class="w7" style="margin-top:4px">Sheet slides up 320px</div><div class="t-sm c6">spring, spatial, default speed</div></div>',
                    '<div class="ui card e2" style="width:240px"><div class="t-sm c5">Reduced motion</div><div class="w7" style="margin-top:4px">Sheet fades in place</div><div class="t-sm c6">opacity, 150ms, no travel</div></div>',
                    "Default", "Reduced"),
        ]},
        {"title": "Hand off motion as a spec", "new": True, "blocks": [
            P("A Smart Animate prototype shows how something should feel, but it isn't a specification; developers end up guessing durations from a screen recording. For every animated interaction, write down four things:"),
            TABLE(["Field", "Example"], [
                ["Trigger", "Tap on 'Book visit'"],
                ["What changes", "Sheet `translate` from 100% to 0, backdrop opacity 0 to 0.4"],
                ["Timing", "`motion-base` + `ease-enter`, or spring spatial/default"],
                ["Reduced motion", "Sheet fades in place in 150ms; backdrop unchanged"],
            ]),
            P("Keep these next to the component in Figma (or in the component's documentation) and name the tokens, not raw numbers. When the tokens change, every specification stays correct."),
        ]},
    ],
}
