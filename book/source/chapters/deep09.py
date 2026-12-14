from lib import *
from kit import *


def _bez(x1, y1, x2, y2, t):
    cx, bx = 3 * x1, 3 * (x2 - x1) - 3 * x1
    ax = 1 - cx - bx
    cy, by = 3 * y1, 3 * (y2 - y1) - 3 * y1
    ay = 1 - cy - by
    # solve x(u)=t by bisection
    lo, hi = 0.0, 1.0
    for _ in range(40):
        u = (lo + hi) / 2
        x = ((ax * u + bx) * u + cx) * u
        lo, hi = (u, hi) if x < t else (lo, u)
    u = (lo + hi) / 2
    return ((ay * u + by) * u + cy) * u


def _curve(name, b, color="#4f46e5", w=118, h=90):
    pts = " ".join(f"{8 + i / 40 * (w - 16):.1f},{h - 14 - _bez(*b, i / 40) * (h - 28):.1f}" for i in range(41))
    return (f'<div style="text-align:center"><svg width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect x="8" y="14" width="{w - 16}" height="{h - 28}" fill="#f8fafc" stroke="#e2e8f0"/>'
            f'<line x1="8" y1="{h - 14}" x2="{w - 8}" y2="14" stroke="#cbd5e1" stroke-dasharray="3 3"/>'
            f'<polyline fill="none" stroke="{color}" stroke-width="2.5" points="{pts}"/></svg>'
            f'<div class="w6" style="font-size:10.5px">{name}</div><div class="mono c5" style="font-size:8px">{",".join(str(v) for v in b)}</div></div>')


def _strip(fn, n=6, w=360, label="", color="#4f46e5", vals=None):
    vals = vals or [fn(i / (n - 1)) for i in range(n)]
    inset = 12                      # room for the square's half width at 0
    tx = (w - 2 * inset) / 1.12     # leave room for an 8-10% overshoot
    cells = ""
    for i, x in enumerate(vals):
        t = i / (len(vals) - 1)
        cells += (f'<div style="position:relative;height:18px;border-bottom:1px solid #eef2f6">'
                  f'<div style="position:absolute;left:{inset + tx:.0f}px;top:0;bottom:0;border-left:1px dashed #cbd5e1"></div>'
                  f'<div style="position:absolute;left:{inset + x * tx - 6:.0f}px;top:3px;width:12px;height:12px;border-radius:3px;background:{color};opacity:{0.35 + 0.65 * t:.2f}"></div></div>')
    return (f'<div style="width:{w}px;margin:0 auto"><div class="t-xs c5" style="margin-bottom:3px">{label}</div>'
            f'<div style="background:#fff;border:1px solid #e2e8f0;border-radius:8px;padding:2px 0">{cells}</div></div>')


def _spring(t, z=.55, f=2.2):
    import math
    return 1 - math.exp(-z * 9 * t) * math.cos(f * 2 * math.pi * t)


def _gantt(rows, total=600, w=420):
    out = ""
    for lab, start, dur, col in rows:
        out += (f'<div class="row" style="gap:8px;margin:4px 0"><span style="width:84px;font-size:10px" class="c6">{lab}</span>'
                f'<div style="position:relative;flex:none;width:{w - 100}px;height:12px;background:#f1f5f9;border-radius:3px">'
                f'<div style="position:absolute;left:{start / total * (w - 100):.0f}px;width:{dur / total * (w - 100):.0f}px;height:12px;border-radius:3px;background:{col}"></div></div></div>')
    ticks = "".join(f'<span style="position:absolute;left:{92 + i / 6 * (w - 100) - 15:.0f}px;width:30px;text-align:center;font-size:8px" class="mono c5">{int(i * total / 6)}</span>' for i in range(7))
    return f'<div style="width:{w}px;margin:0 auto">{out}<div style="position:relative;height:12px">{ticks}</div></div>'


EXTRA = {
"Every animation needs a job": [
    H("Audit a screen's motion"),
    P("List every animation on one screen and write its job next to it. Anything without a job is a candidate for removal; anything with the wrong duration gets a token. This is a real audit of a listing page before a refactor."),
    TABLE(["Animation", "Job", "Verdict"],
          [["Heart pops when saved", "Feedback", "Keep, 180 ms"], ["Filter sheet slides up", "Orientation", "Keep, 280 ms enter"],
           ["Cards fade in one by one on load", "None (decoration)", "Remove: delays content"],
           ["Hero image slow zoom, 12 s loop", "None", "Remove or pause on reduced motion"],
           ["Sort reorders cards with FLIP", "Continuity", "Keep, 240 ms"], ["New-message badge pulses forever", "Attention", "Pulse twice, then stop"]]),
    INCODE(("CSS", """/* Feedback: a quick, small pop when a listing is saved */
.save-btn[aria-pressed="true"] .icon {
  animation: pop var(--motion-fast) var(--ease-spring);
}
@keyframes pop { 50% { scale: 1.25; } }

/* Attention, but bounded: two pulses, then stop */
.badge-new { animation: pulse 1s ease-out 2; }
@keyframes pulse {
  from { box-shadow: 0 0 0 0 oklch(from var(--brand-500) l c h / .5); }
  to   { box-shadow: 0 0 0 8px oklch(from var(--brand-500) l c h / 0); }
}"""),),
    QUICK("Can you name the job of every animation on the screen?",
          "Do attention animations stop after a few cycles?",
          "Does any animation delay content the person came for?"),
],
"Use a small set of duration tokens": [
    H("Duration follows distance and size"),
    P("Small things that move a short way need little time; large surfaces that travel across the screen need more. Drawn to scale, the four functional tokens look like this; motion-story is kept for storytelling moments."),
    single('<div class="ui" style="width:430px">' + "".join(
        f'<div class="row" style="gap:10px;margin:6px 0"><span class="mono" style="width:110px;font-size:10px">{t}</span><div style="flex:none;width:{ms / 500 * 200:.0f}px;height:14px;border-radius:4px;background:{c}"></div><span class="mono c5" style="font-size:10px">{ms} ms</span><span class="c5" style="font-size:9.5px">{u}</span></div>'
        for t, ms, c, u in [("--motion-instant", 100, "#a5b4fc", "hover, press"), ("--motion-fast", 180, "#818cf8", "toggles, icons"), ("--motion-base", 280, "#6366f1", "menus, sheets"), ("--motion-slow", 420, "#4338ca", "page, large panels")]) + '</div>',
           "Four duration tokens"),
    INCODE(("CSS", """:root {
  --motion-instant: 100ms;  /* hover, press, color changes    */
  --motion-fast:    180ms;  /* toggles, checkboxes, icons     */
  --motion-base:    280ms;  /* dropdowns, popovers, sheets    */
  --motion-slow:    420ms;  /* full-page, large panels        */
}
.switch-thumb { transition: translate var(--motion-fast) var(--ease-move); }
.sheet        { transition: translate var(--motion-base) var(--ease-enter); }
.page-panel   { transition: translate var(--motion-slow) var(--ease-move); }"""),
           ("Tailwind", """<!-- v4: define once in @theme, then use as utilities -->
@theme { --duration-fast: 180ms; --duration-base: 280ms; }
<div class="transition-transform duration-(--duration-base)">…</div>""", "html")),
    QUICK("Does every duration in the CSS come from a token?",
          "Is anything that people trigger often under 200 ms?",
          "Are large surfaces given more time than small ones?"),
],
"Choose easing by direction": [
    H("The same distance, two curves"),
    P("Each row below is six evenly spaced frames of one 280 ms move. With linear timing the square covers the same distance every frame. With the enter curve it covers most of the distance early, then settles gently into place, which is why it feels responsive."),
    single('<div class="ui">' + _strip(lambda t: t, label="linear: robotic") + '<div style="height:6px"></div>' + _strip(lambda t: _bez(0.2, 0, 0, 1, t), label="ease-enter: arrives and settles", color="#059669") + '</div>',
           "Six frames of one move"),
    INCODE(("CSS", """:root {
  --ease-enter: cubic-bezier(0.2, 0, 0, 1);    /* decelerate */
  --ease-exit:  cubic-bezier(0.3, 0, 1, 1);    /* accelerate */
  --ease-move:  cubic-bezier(0.4, 0, 0.2, 1);  /* standard   */
}
.toast         { transition: translate var(--motion-base) var(--ease-enter); }
.toast.leaving { transition: translate var(--motion-fast) var(--ease-exit);
                 translate: 0 120%; }       /* exits faster than it enters */"""),),
    QUICK("Do elements entering the screen decelerate?",
          "Do exits accelerate and finish faster than entrances?",
          "Is `linear` used only for progress and loops?"),
],
"Springs are the new default": [
    H("What a spring looks like, frame by frame"),
    P("A spring overshoots slightly and settles, like a physical object. With CSS `linear()` you can approximate one without JavaScript; the strip shows the overshoot as the square passes its target and comes back."),
    single('<div class="ui">' + _strip(lambda t: _bez(0.2, 0, 0, 1, t), n=7, label="ease-enter: stops at the target (dashed line)", color="#64748b") + '<div style="height:6px"></div>' + _strip(None, label="spring: passes the target by ~8%, then settles", vals=[0, .55, .93, 1.08, 1.03, .99, 1.0]) + '</div>',
           "Bezier vs spring"),
    TABLE(["Spring", "Feel", "Use for"], [["Stiff, high damping", "Quick, no bounce", "Menus, toggles"], ["Medium", "Small overshoot", "Sheets, cards, drag release"], ["Soft, low damping", "Visible bounce", "Celebrations only"]]),
    INCODE(("CSS", """:root {
  /* spring approximation, generated with a linear() easing tool */
  --ease-spring: linear(0, .25 6%, .61 14%, .88 23%, 1.04 33%,
                        1.08 40%, 1.05 50%, 1.0 62%, .99 75%, 1);
}
.sheet[open] { transition: translate 450ms var(--ease-spring); }"""),
           ("JS", """// Motion (motion.dev): a real spring, interruptible mid-flight
import { animate } from "motion";
animate(sheet, { y: 0 },
        { type: "spring", stiffness: 380, damping: 32 });""", "js")),
    QUICK("Is spring overshoot kept under ~10% for functional UI?",
          "Can a spring be interrupted and reversed mid-flight?",
          "Is the spring defined once as a token, not per component?"),
],
"Choreograph, don't just animate": [
    H("A dashboard load, as a timeline"),
    P("When several things appear at once, decide their order and overlap. The structure lands first, then the key number, then the details. Total time stays under 600 ms; each item starts 40–60 ms after the previous one."),
    single('<div class="ui">' + _gantt([("Page shell", 0, 160, "#cbd5e1"), ("Revenue KPI", 60, 260, "#4f46e5"), ("Leads KPI", 110, 260, "#6366f1"), ("Chart", 160, 300, "#818cf8"), ("Table rows", 220, 280, "#a5b4fc"), ("Side panel", 280, 260, "#c7d2fe")]) + '</div>',
           "Stagger timeline, milliseconds"),
    INCODE(("CSS", """.kpi, .chart, .row {
  animation: rise var(--motion-base) var(--ease-enter) both;
  animation-delay: calc(var(--i, 0) * 50ms);   /* set --i in the HTML */
}
@keyframes rise { from { opacity: 0; translate: 0 8px; } }

/* sibling-index() (Chromium 2025+) removes the need for --i */
@supports (animation-delay: calc(sibling-index() * 1ms)) {
  .row { animation-delay: calc(sibling-index() * 40ms); }
}"""),
           ("HTML", """<div class="kpi" style="--i: 1">…</div>
<div class="kpi" style="--i: 2">…</div>
<div class="chart" style="--i: 3">…</div>""", "html")),
    QUICK("Is there a deliberate order: structure, key content, details?",
          "Does the whole sequence finish within about 600 ms?",
          "Is the stagger capped so long lists don't take seconds?"),
],
"Keep motion fast and interruptible": [
    H("Interruptible versus blocking"),
    P("If a person taps 'close' while a sheet is still opening, the sheet should reverse from where it is, immediately. Keyframe animations restart or finish first; transitions reverse from their current value."),
    single('<div class="ui">' + _gantt([("Tap open", 0, 20, "#0f172a"), ("Sheet opening", 0, 280, "#a5b4fc"), ("Tap close", 120, 20, "#0f172a"), ("Blocking: waits", 280, 220, "#fca5a5"), ("Interruptible", 120, 120, "#4ade80")], total=600) + '</div>',
           "Close tapped at 120 ms"),
    INCODE(("CSS", """/* Transitions reverse from the current value: interruptible */
.sheet       { translate: 0 100%;
               transition: translate var(--motion-base) var(--ease-move); }
.sheet.open  { translate: 0 0; }

/* Never block input during motion */
.sheet.animating { pointer-events: auto; }   /* not none */"""),),
    QUICK("Can people act on the UI while it animates?",
          "Does reversing a motion start from the current position?",
          "Are frequent interactions under 200 ms?"),
],
"Reach for CSS first": [
    H("What CSS can do in 2026"),
    P("Most product motion no longer needs a library. This table maps common needs to the native feature that covers them."),
    TABLE(["Need", "Native feature", "Support"],
          [["Animate in from nothing", "@starting-style", "All engines"], ["Animate display: none", "transition-behavior: allow-discrete", "All engines"],
           ["Page and state transitions", "View Transitions API", "All engines, cross-doc in Chromium/Safari"],
           ["Scroll-linked progress", "animation-timeline: scroll() / view()", "Chromium, Safari 26"],
           ["Springs and bounces", "linear() easing", "All engines"], ["Stagger by position", "sibling-index()", "Chromium"]]),
    INCODE(("CSS", """/* Reading progress bar, no JavaScript */
.progress {
  position: fixed; inset: 0 0 auto; height: 3px;
  background: var(--brand-600); transform-origin: left;
  animation: grow linear both;
  animation-timeline: scroll(root);
}
@keyframes grow { from { scale: 0 1; } }

/* Listing cards fade up as they enter the viewport */
.listing-card {
  animation: rise linear both;
  animation-timeline: view();
  animation-range: entry 0% entry 60%;
}"""),),
    QUICK("Could this animation be done with a native CSS feature?",
          "Is there a fallback when a feature is unsupported?",
          "Is JavaScript animation reserved for gestures and physics?"),
],
"A motion starter kit in CSS": [
    H("The kit applied to a toast"),
    P("Using only the tokens from the kit: the toast enters from below with the enter curve, exits faster with the exit curve, and stacks with a view transition when another toast arrives."),
    single('<div class="ui" style="width:300px;height:140px;border-radius:12px;background:#f1f5f9;position:relative;overflow:hidden">'
           + '<div class="card" style="position:absolute;left:30px;right:30px;bottom:56px;padding:8px 10px;opacity:.45;font-size:10.5px">Offer sent to seller</div>'
           + '<div class="card e3" style="position:absolute;left:20px;right:20px;bottom:14px;padding:9px 11px"><div class="row between"><span class="row" style="gap:6px;font-size:11px">' + icon("check", 13, "#15803d") + ' <b style="white-space:nowrap">Viewing booked · Sat 10:00</b></span><span class="w6" style="font-size:10.5px;color:#4338ca">Undo</span></div></div>'
           + '<div style="position:absolute;right:12px;top:10px" class="mono c5">↑ 280ms enter · ↓ 180ms exit</div></div>', "Stacked toasts"),
    INCODE(("CSS", """.toast {
  view-transition-name: match-element;        /* each toast animates itself */
  translate: 0 0; opacity: 1;
  transition: translate var(--motion-base) var(--ease-enter),
              opacity  var(--motion-base) var(--ease-enter),
              display  var(--motion-base) allow-discrete;
}
@starting-style { .toast { translate: 0 100%; opacity: 0; } }
.toast[hidden] {
  translate: 0 100%; opacity: 0;
  transition-duration: var(--motion-fast);
  transition-timing-function: var(--ease-exit);
}"""),
           ("JS", """function showToast(el) {
  if (!document.startViewTransition) return stack.prepend(el);
  document.startViewTransition(() => stack.prepend(el));  // older toasts slide up
}""", "js")),
    QUICK("Is every motion built from the same tokens and curves?",
          "Do exits use the shorter duration?",
          "Does the kit include the reduced-motion override?"),
],
"Design the reduced-motion version": [
    H("Replace motion, don't just delete it"),
    P("Reduced motion means less movement, not less feedback. Swap travel for a cross-fade, keep color and opacity changes, and stop anything that loops."),
    TABLE(["Pattern", "Default", "Reduced motion"],
          [["Sheet / drawer", "Slides in 280 ms", "Fades in 150 ms"], ["Page transition", "Slide + scale", "Cross-fade"],
           ["Parallax hero", "Layers move on scroll", "Static image"], ["Success tick", "Draws on, pops", "Appears with fade"],
           ["Carousel", "Auto-advances", "Manual only"]]),
    INCODE(("CSS", """@media (prefers-reduced-motion: reduce) {
  .sheet {
    translate: none;                                   /* no travel   */
    transition: opacity 150ms linear;                  /* still fades */
  }
  ::view-transition-group(*) { animation-duration: 0s; }
  ::view-transition-old(root),
  ::view-transition-new(root) { animation: fade 150ms linear both; }
  .hero-parallax { animation: none; }
}"""),
           ("JS", """const reduce = matchMedia("(prefers-reduced-motion: reduce)");
carousel.autoplay = !reduce.matches;
reduce.addEventListener("change", e => carousel.autoplay = !e.matches);""", "js")),
    QUICK("Does every animated pattern have a reduced-motion version?",
          "Is feedback still visible when motion is reduced?",
          "Do loops and auto-advancing content stop?"),
],
"Hand off motion as a spec": [
    H("A spec card developers can implement"),
    P("A video shows the feel; a spec makes it buildable. Write one card per interaction with the trigger, properties, tokens and the reduced-motion fallback."),
    single('<div class="ui card" style="width:400px;padding:14px"><div class="row between"><span class="w7" style="font-size:13px">Filter sheet: open</span><span class="badge b-brand">Motion spec</span></div>'
           + '<table style="width:100%;font-size:10.5px;margin-top:8px;border-collapse:collapse">' + "".join(f'<tr style="border-top:1px solid var(--g100)"><td class="c5" style="padding:4px 0;width:110px">{a}</td><td class="mono" style="font-size:9.5px">{b}</td></tr>' for a, b in [("Trigger", "tap 'Filters' button"), ("Properties", "translate-y 100% → 0; backdrop 0 → .45"), ("Duration", "--motion-base (280 ms)"), ("Easing", "--ease-enter"), ("Interruptible", "yes, reverses from current"), ("Reduced motion", "opacity 0 → 1, 150 ms")]) + '</table></div>',
           "Motion spec card"),
    INCODE(("JSON", """{
  "filter-sheet.open": {
    "trigger": "click #filters",
    "properties": { "translate": ["0 100%", "0 0"] },
    "duration": "{motion.base}",
    "easing": "{ease.enter}",
    "reducedMotion": { "properties": { "opacity": [0, 1] },
                       "duration": "150ms" }
  }
}""", "js"),),
    QUICK("Does each interaction have a written trigger, properties, duration and easing?",
          "Do specs reference tokens rather than raw values?",
          "Is the reduced-motion behavior part of the spec?"),
],
}
