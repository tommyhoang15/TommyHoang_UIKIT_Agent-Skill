from lib import *
from kit import *
from chapters.ch05 import ramp, ramp_html, _sw


def _chip(bg, fg, text, w=None):
    r = contrast(fg, bg)
    ws = f"width:{w}px;" if w else ""
    return (f'<div style="{ws}background:{bg};color:{fg};border-radius:8px;padding:8px 10px;font-size:11.5px">'
            f'<b>{text}</b><div style="font-size:9.5px;opacity:.9" class="mono">{r:.1f}:1</div></div>')


def _ratio_cell(fg, bg):
    r = contrast(fg, bg)
    tone, lab = (("#15803d", "AA") if r >= 4.5 else (("#b45309", "3:1") if r >= 3 else ("#b91c1c", "fail")))
    return (f'<td style="padding:0;text-align:center"><div style="background:{bg};color:{fg};font-weight:700;font-size:12px;padding:5px 0;border-radius:5px 5px 0 0;border:1px solid #e2e8f0;border-bottom:0">Aa</div>'
            f'<div style="background:#fff;border:1px solid #e2e8f0;border-radius:0 0 5px 5px;font-size:8.5px;padding:2px 0;color:{tone}" class="mono"><b>{r:.1f}</b> {lab}</div></td>')


NEUT = {k: oklch_to_hex(L, .02, 255) for k, L in [(50, .985), (100, .965), (200, .925), (300, .87), (400, .71), (500, .56), (600, .45), (700, .37), (800, .28), (900, .21)]}
BR = {s: hx for s, L, c, hx in ramp(277, .2)}

EXTRA = {
"You need more colors than you think": [
    H("Count the shades in one small screen"),
    P("Pick any polished screen and count the distinct colors. This modest booking card uses twelve: six neutrals, three brand shades and three status shades. None of them is decoration; each has a job."),
    anatomy(card('<div class="row between"><span class="w7 c9">Visit request ' + mk(1) + '</span><span class="badge b-amber">' + icon("clock", 10, "#78350f") + ' Pending ' + mk(2) + '</span></div><div class="t-xs c5" style="margin:2px 0 10px">Riverside B-1204 · Sat 14 Dec, 10:00 ' + mk(3) + '</div>'
                 '<div style="background:var(--brand-50);border-radius:8px;padding:8px 10px" class="t-xs"><span class="w6" style="color:var(--brand-800)">Agent Linh</span> <span style="color:var(--brand-700)">will confirm within 2 hours ' + mk(4) + '</span></div>'
                 '<div class="row" style="gap:6px;margin-top:10px;justify-content:flex-end"><span class="btn btn-t btn-sm">Reschedule</span><span class="btn btn-p btn-sm">Confirm ' + mk(5, True) + '</span></div>', w=300),
            ["**Neutral 900 / 500 / 200:** title, meta, borders.", "**Amber 100 / 900:** pending badge fill and text.", "**Neutral 500:** metadata, checked at 4.6:1.",
             "**Brand 50 / 700 / 800:** tinted note and its text.", "**Brand 700:** the one filled action."],
            "Twelve colors, one card"),
    INCODE(("CSS", """:root {
  /* neutrals: 10 steps, tinted toward the brand hue */
  --neutral-50:  oklch(98.5% 0.004 255);  --neutral-500: oklch(56% 0.02 255);
  --neutral-100: oklch(96.5% 0.006 255);  --neutral-700: oklch(37% 0.02 255);
  --neutral-200: oklch(92.5% 0.01 255);   --neutral-900: oklch(21% 0.02 255);
  /* brand: 11 steps */
  --brand-50:  oklch(97.5% 0.016 277);  --brand-700: oklch(48.5% 0.18 277);
  --brand-100: oklch(94% 0.035 277);    --brand-800: oklch(42% 0.15 277);
  /* status: each needs at least a tint, a mid and a dark */
  --amber-100: oklch(95% 0.05 85);  --amber-700: oklch(55% 0.13 60);
  --amber-900: oklch(40% 0.09 55);
}"""),),
    QUICK("Does every hue have light, mid and dark shades?",
          "Can each color on the screen be named by its token?",
          "Are status colors (success, warning, danger, info) defined as full ramps?"),
],
"Define every shade up front": [
    H("What `lighten()` leaves behind"),
    P("Six months of `lighten($brand, 5%)` and `darken($brand, 8%)` produce something like the left row: shades that differ by a few percent, each used once. The right row is the same brand as a planned ramp. Fewer colors, and every step is clearly different."),
    compare('<div class="ui">' + '<div class="row" style="gap:3px;flex-wrap:wrap;width:220px">' + "".join(_sw(oklch_to_hex(L, c, 277), "", 22) for L, c in [(.52, .19), (.5, .19), (.55, .18), (.48, .2), (.53, .17), (.57, .17), (.51, .2), (.46, .19), (.54, .19), (.49, .18), (.56, .18), (.6, .16), (.47, .18), (.58, .17)]) + '</div><div class="t-xs c5" style="margin-top:6px">14 one-off blues found in a CSS audit</div></div>',
            '<div class="ui"><div class="row" style="gap:3px">' + "".join(_sw(BR[s], "", 18) for s in (50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950)) + '</div><div class="t-xs c5" style="margin-top:6px">11 planned steps, 50 to 950</div></div>',
            "Shades made on demand", "One ramp, made once"),
    P("To find the drift in an existing product, list every color in the compiled CSS and group them. Most teams discover 30 to 80 values where 20 to 30 would do."),
    INCODE(("SCSS: before", """.btn-primary:hover { background: darken($brand, 6%); }
.badge-info         { background: lighten($brand, 42%); }
.link:hover         { color: darken($brand, 11%); }   /* every one is new */"""),
           ("CSS: after", """.btn-primary:hover { background: var(--brand-800); }
.badge-info         { background: var(--brand-50); color: var(--brand-800); }
.link:hover         { color: var(--brand-800); }"""),
           ("Audit", """# list every distinct color in the build, most used first
grep -rhoE '#[0-9a-fA-F]{3,8}\\b|rgba?\\([^)]*\\)|oklch\\([^)]*\\)' dist/*.css \\
  | tr 'A-F' 'a-f' | sort | uniq -c | sort -rn | head -40""", "js")),
    QUICK("Are there any color functions (`lighten`, `darken`, `mix`) left in components?",
          "Does an audit of the CSS find fewer than ~30 distinct colors?",
          "Is every hover and active color a named step of the ramp?"),
],
"Keep saturation alive at the extremes": [
    H("Chalky tints versus living tints"),
    P("Tints are where the problem shows most: alert backgrounds, selected rows, badges. On the left the tints were made by mixing the brand color with white, which drains the chroma. On the right, each tint keeps a little more chroma than a straight mix would."),
    compare('<div class="ui" style="width:220px">' + "".join(f'<div style="background:{oklch_to_hex(.965, .008, h)};border-radius:7px;padding:6px 8px;margin-bottom:5px;font-size:11px;color:{oklch_to_hex(.38, .05, h)}">{t}</div>' for h, t in [(150, "Payment received"), (85, "Contract expires in 7 days"), (25, "Visit cancelled by buyer")]) + '</div>',
            '<div class="ui" style="width:220px">' + "".join(f'<div style="background:{oklch_to_hex(.965, .035, h)};border-radius:7px;padding:6px 8px;margin-bottom:5px;font-size:11px;color:{oklch_to_hex(.4, .12, h)}">{t}</div>' for h, t in [(150, "Payment received"), (85, "Contract expires in 7 days"), (25, "Visit cancelled by buyer")]) + '</div>',
            "Chroma 0.008: grey", "Chroma 0.035: still green, amber, red"),
    P("The chart below shows the chroma curve used for the ramps in this book. Chroma peaks around shade 500 and falls toward both ends, but never to zero: the 50 and 950 shades still carry their hue."),
    single('<svg width="440" height="140" viewBox="0 0 440 140" style="display:block">'
           + "".join(f'<line x1="40" x2="430" y1="{y}" y2="{y}" stroke="#e2e8f0"/>' for y in (20, 60, 100))
           + '<polyline fill="none" stroke="#4f46e5" stroke-width="2.5" stroke-linejoin="round" points="' + " ".join(f"{40 + i * 39},{120 - c / .2 * 100:.1f}" for i, (s, L, c, hx) in enumerate(ramp(277, .2))) + '"/>'
           + "".join(f'<circle cx="{40 + i * 39}" cy="{120 - c / .2 * 100:.1f}" r="5" fill="{hx}" stroke="#fff" stroke-width="1.5"/><text x="{40 + i * 39}" y="136" font-size="9" text-anchor="middle" font-family="Inter" fill="#64748b">{s}</text>' for i, (s, L, c, hx) in enumerate(ramp(277, .2)))
           + '<text x="4" y="23" font-size="9" font-family="Inter" fill="#64748b">C .20</text><text x="4" y="63" font-size="9" font-family="Inter" fill="#64748b">C .12</text><text x="4" y="103" font-size="9" font-family="Inter" fill="#64748b">C .04</text></svg>', "Chroma by shade, indigo ramp"),
    INCODE(("CSS", """/* A tint that keeps its hue: set chroma directly, don't mix with white */
.alert-success { background: oklch(96.5% 0.035 150);
                 color:      oklch(40% 0.12 150); }
.alert-warning { background: oklch(96.5% 0.035 85);
                 color:      oklch(40% 0.10 60); }      /* hue slides warmer */
.alert-danger  { background: oklch(96.5% 0.035 25);
                 color:      oklch(40% 0.14 25); }

/* color-mix in OKLCH keeps more chroma than sRGB mixing */
.row-selected { background: color-mix(in oklch, var(--brand-500) 12%, white); }"""),),
    QUICK("Can you still tell the hue of your lightest tint?",
          "Is the darkest shade a dark color, not a dark grey?",
          "Are tints mixed in OKLCH, not in sRGB?"),
],
"Greys have a temperature": [
    H("The same layout at three temperatures"),
    P("Changing only the neutral ramp changes the personality of the whole screen. Nothing else differs between these three cards: same brand color, same layout, same type."),
    trio([(nm, "neutral", f'<div class="ui" style="width:136px;background:{oklch_to_hex(.975, c, h)};border-radius:10px;padding:9px;border:1px solid {oklch_to_hex(.9, c, h)}"><div class="w7" style="font-size:11.5px;color:{oklch_to_hex(.22, c * 1.4, h)}">Weekly digest</div><div style="font-size:9.5px;color:{oklch_to_hex(.5, c * 1.6, h)};margin:2px 0 7px">12 new listings match your search</div><div style="background:#fff;border-radius:6px;padding:6px;font-size:9.5px;color:{oklch_to_hex(.35, c, h)}">District 2 · 3 bed</div></div>')
          for nm, c, h in [("Cool (H 255)", .018, 255), ("Neutral (C 0)", 0.0, 0), ("Warm (H 70)", .018, 70)]],
         caption="Cool reads as a tool, warm as a magazine; pure grey reads as unfinished."),
    INCODE(("CSS", """/* One variable sets the temperature of every neutral */
:root { --neutral-hue: 255; --neutral-chroma: 0.018; }
[data-theme="warm"] { --neutral-hue: 70; }

:root {
  --neutral-50:  oklch(98.5% calc(var(--neutral-chroma) * .3) var(--neutral-hue));
  --neutral-200: oklch(92.5% calc(var(--neutral-chroma) * .6) var(--neutral-hue));
  --neutral-500: oklch(56%   var(--neutral-chroma)            var(--neutral-hue));
  --neutral-900: oklch(21%   var(--neutral-chroma)            var(--neutral-hue));
}"""),),
    QUICK("Is your grey ramp tinted on purpose, and does the tint suit the brand?",
          "Do photos and illustrations sit well on the neutral background?",
          "Is the tint the same across every neutral step?"),
],
"Never rely on color alone": [
    H("Charts: label the lines, not a legend"),
    P("A three-series chart in red, green and brown is unreadable for the 1 in 12 men with red-green color blindness. Direct labels, different line styles and lightness differences fix it for everyone."),
    compare('<svg width="220" height="120" viewBox="0 0 220 120">' + "".join(f'<polyline fill="none" stroke="{c}" stroke-width="2.5" points="{p}"/>' for c, p in [("#dc2626", "10,90 60,70 110,75 160,45 210,40"), ("#16a34a", "10,80 60,82 110,60 160,62 210,50"), ("#a16207", "10,60 60,55 110,40 160,35 210,20")]) + '<g font-size="9" font-family="Inter" fill="#475569"><rect x="10" y="104" width="8" height="8" fill="#dc2626"/><text x="22" y="112">D2</text><rect x="52" y="104" width="8" height="8" fill="#16a34a"/><text x="64" y="112">D7</text><rect x="94" y="104" width="8" height="8" fill="#a16207"/><text x="106" y="112">Thu Duc</text></g></svg>',
            '<svg width="220" height="120" viewBox="0 0 220 120">' + "".join(f'<polyline fill="none" stroke="{c}" stroke-width="{w}" stroke-dasharray="{d}" points="{p}"/><text x="{tx}" y="{ty}" font-size="9.5" font-weight="600" font-family="Inter" fill="{c}">{lab}</text>' for c, w, d, p, lab, tx, ty in [("#4338ca", 3, "0", "10,60 60,55 110,40 150,28", "Thu Duc", 156, 31), ("#0e7490", 2.5, "6 4", "10,80 60,82 110,64 150,70", "D7", 156, 73), ("#94a3b8", 2, "2 3", "10,90 60,70 110,75 150,50", "D2", 156, 53)]) + '</svg>',
            "Red, green, brown + legend", "Direct labels, dash, lightness"),
    P("Forms have the same trap. A red border is not an error message."),
    compare('<div class="ui" style="width:210px">' + field("Phone", "090 555", mb=0).replace('class="input"', 'class="input" style="border-color:var(--red-600)"') + '</div>',
            '<div class="ui" style="width:210px">' + field("Phone", "090 555", err="Enter 10 digits, e.g. 090 555 0101", mb=0).replace('<div class="err">', '<div class="err">' + icon("alert", 13).replace('style="', 'style="vertical-align:-2px;margin-right:4px;', 1)) + '</div>',
            "Red border only", "Border + icon + words"),
    INCODE(("CSS", """.input[aria-invalid="true"] {
  border-color: var(--color-danger);
  box-shadow: 0 0 0 3px oklch(from var(--color-danger) l c h / .15);
}
.field-error {
  display: flex; gap: .375rem; align-items: start;
  color: var(--color-danger-text);           /* 4.5:1 on white */
  font-size: .8125rem;
}
.field-error::before { content: ""; width: 1em; height: 1em;
  background: currentColor; mask: url(/icons/alert.svg) center / contain; }"""),
           ("HTML", """<input id="phone" aria-invalid="true" aria-describedby="phone-err">
<p class="field-error" id="phone-err">Enter 10 digits, e.g. 090 555 0101</p>""", "html")),
    QUICK("Does the screen still work in greyscale?",
          "Is every status shown with a word or icon, not just a hue?",
          "Can chart series be told apart without the legend?"),
],
"Accessible doesn't have to mean dull": [
    H("Four tinted alerts, all passing"),
    P("Every pair below is dark text on a tint of the same hue. They are colorful, calm and comfortably above 4.5:1. The numbers are measured, not estimated."),
    single('<div class="ui" style="display:grid;grid-template-columns:1fr 1fr;gap:8px;width:420px">' + "".join(_chip(oklch_to_hex(.96, .035, h), oklch_to_hex(.38, .1, h), t) for h, t in [(250, "Info: new price list"), (150, "Success: payment received"), (80, "Warning: 7 days left"), (25, "Danger: visit cancelled")]) + '</div>', "Tint + dark text, measured"),
    P("For solid buttons, test every shade of the ramp with white text and pick the lightest one that passes. That is often a shade darker than the logo color, and that is fine."),
    single('<div class="ui row" style="gap:5px">' + "".join(f'<div style="text-align:center"><div style="background:{BR[s]};color:#fff;border-radius:7px;padding:7px 0;width:42px;font-size:10px;font-weight:600">Go</div><div class="mono" style="font-size:8.5px;margin-top:3px;color:{"#15803d" if contrast("#fff", BR[s]) >= 4.5 else "#b91c1c"}">{s}<br>{contrast("#fff", BR[s]):.1f}</div></div>' for s in (300, 400, 500, 600, 700, 800, 900)) + '</div>', "White text on each shade"),
    INCODE(("CSS", """:root {
  --color-action:       var(--brand-600);  /* lightest step ≥ 4.5:1 */
  --color-action-hover: var(--brand-700);
  --color-on-action:    white;
}
.callout-info    { background: var(--blue-50);  color: var(--blue-900); }
.callout-success { background: var(--green-50); color: var(--green-900); }
.callout-warning { background: var(--amber-50); color: var(--amber-900); }
.callout-danger  { background: var(--red-50);   color: var(--red-900); }"""),),
    QUICK("Did you test white text on every shade before choosing the button color?",
          "Are status messages dark-on-tint rather than white-on-mid-tone?",
          "Does any brand color fail contrast in the place it is used most?"),
],
"Move from HSL to OKLCH": [
    H("Interaction states from one token"),
    P("Relative color syntax lets every state derive from the base color with predictable steps. Because OKLCH is perceptual, the same recipe works for any hue: hover is 5% darker, active 10%, disabled loses most of its chroma."),
    single('<div class="ui" style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;width:430px">' + "".join(
        f'<div style="text-align:center"><div style="background:{oklch_to_hex(L, c, h)};color:#fff;border-radius:8px;padding:8px 0;font-size:11px;font-weight:600">Book visit</div><div class="mono c5" style="font-size:8.5px;margin-top:3px">{lab}</div></div>'
        for h in (277, 205) for L, c, lab in [(.52, .18 if h == 277 else .1, "base"), (.47, .18 if h == 277 else .1, "hover −5%"), (.42, .18 if h == 277 else .1, "active −10%"), (.72, .03, "disabled")]) + '</div>', "Same recipe, two hues"),
    TABLE(["", "HSL", "OKLCH"], [["Equal L looks equally light", "No", "Yes"], ["Safe to swap hue", "Breaks contrast", "Keeps contrast"],
                                 ["Wide gamut (P3)", "No", "Yes"], ["Ramps from one formula", "Uneven", "Even"]]),
    INCODE(("CSS", """.btn-primary {
  --bg: var(--color-action);                         /* oklch(52% .18 277) */
  background: var(--bg);
}
.btn-primary:hover    { --bg: oklch(from var(--color-action) calc(l - .05) c h); }
.btn-primary:active   { --bg: oklch(from var(--color-action) calc(l - .10) c h); }
.btn-primary:disabled { --bg: oklch(from var(--color-action) .72 .03 h); }

/* Wide gamut where the screen supports it */
@media (color-gamut: p3) {
  :root { --color-accent: oklch(70% 0.25 150); }   /* vivid, still sRGB-safe */
}"""),),
    QUICK("Are hover, active and disabled derived from the base token?",
          "Do the same lightness steps work across every hue you use?",
          "Is there a fallback for browsers without relative color syntax?"),
],
"Build a ramp in OKLCH": [
    H("A ramp generator you can paste"),
    P("The recipe from this chapter fits in twenty lines. This is the function that produced every ramp in the book; pass a hue and a peak chroma, get eleven CSS custom properties."),
    INCODE(("JS", """const L = { 50: .975, 100: .94, 200: .885, 300: .81, 400: .72,
            500: .635, 600: .555, 700: .485, 800: .42, 900: .36,
            950: .28 };

export function ramp(name, hue, peak = .16, center = .62) {
  return Object.entries(L).map(([step, l]) => {
    const c = Math.max(.012,
      peak * Math.pow(1 - Math.abs(l - center) / .55, 1.4));
    const h = hue + (center - l) * 12;   /* small warm/cool drift */
    return `--${name}-${step}: oklch(${(l * 100).toFixed(1)}% `
         + `${c.toFixed(3)} ${h.toFixed(1)});`;
  }).join("\\n");
}

console.log(ramp("brand", 277, .20));""", "js"),),
    P("The same function, run with three different hues, gives a consistent family. The 700 shade of each ramp has nearly the same contrast with white."),
    FIG(ramp_html(150, .15) + '<div style="height:8px"></div>' + ramp_html(25, .17), "Green (H 150) and red (H 25) from the same generator."),
    QUICK("Is the ramp generated from one formula, not hand-picked hexes?",
          "Does shade 700 pass 4.5:1 with white in every hue?",
          "Have you checked the 50 and 950 shades in real components?"),
],
"Measure contrast, don't eyeball it": [
    H("A contrast matrix for your tokens"),
    P("Build this table once for every text color against every surface it can appear on. It turns 'does this pass?' from a debate into a lookup."),
    single('<div class="ui" style="width:470px"><table style="width:100%;border-collapse:separate;border-spacing:3px;font-size:10px"><tr><td></td>' + "".join(f'<td class="mono c5" style="text-align:center;font-size:8.5px">{n}</td>' for n in ("white", "neutral-50", "neutral-100", "brand-50", "neutral-900")) + '</tr>'
           + "".join(f'<tr><td class="mono c5" style="font-size:8.5px;white-space:nowrap">{n}</td>' + "".join(_ratio_cell(fg, bg) for bg in ("#ffffff", NEUT[50], NEUT[100], BR[50], NEUT[900])) + '</tr>' for n, fg in [("neutral-900", NEUT[900]), ("neutral-600", NEUT[600]), ("neutral-500", NEUT[500]), ("brand-700", BR[700]), ("neutral-50", NEUT[50])]) + '</table></div>',
           "Text tokens × surfaces", caption="Each cell shows the text color on that surface. AA passes 4.5:1; 3:1 is for large text or UI parts only."),
    INCODE(("JS", """// contrast.test.js: fail the build when a pair drops below its target
import { wcagContrast } from "culori";
import tokens from "../tokens/tokens.json";

const pairs = [
  ["text.primary",  "surface.default", 4.5],
  ["text.muted",    "surface.default", 4.5],
  ["text.muted",    "surface.subtle",  4.5],
  ["action.bg",     "action.text",     4.5],
  ["border.strong", "surface.default", 3],   // inputs, focus rings
];
test.each(pairs)("%s on %s", (fg, bg, min) => {
  expect(wcagContrast(tokens[fg], tokens[bg])).toBeGreaterThanOrEqual(min);
});""", "js"),),
    QUICK("Is there a written list of every text/surface pair in the product?",
          "Do contrast checks run automatically when tokens change?",
          "Are borders of inputs and focus rings checked against 3:1?"),
],
"Which contrast standard to follow in 2026": [
    H("What must reach which ratio"),
    P("WCAG 2.2 sets two thresholds that cover almost every case. The figure below marks each element of a typical form with the ratio it must meet against its background."),
    anatomy(card('<span class="label">Email ' + mk(1) + '</span><div class="input" style="border-color:#8a94a6">linh@sunrise.vn ' + mk(2) + '</div><div class="help" style="margin-bottom:8px">We send the visit confirmation here ' + mk(3) + '</div>'
                 '<div class="row" style="gap:8px">' + ring('<span class="btn btn-p btn-sm" style="line-height:1.4">Send ' + mk(4, True) + '</span>', 6, "#4f46e5") + '<span class="row" style="gap:4px;font-size:11px" class="c6">' + icon("info", 13, "#64748b") + ' Help ' + mk(5) + '</span></div>', w=290),
            ["**Label text:** 4.5:1 (normal text).", "**Input border:** 3:1 against the page; it identifies the control.", "**Help text:** 4.5:1, it carries information.",
             "**Button text 4.5:1, focus ring 3:1** against adjacent colors.", "**Meaningful icon:** 3:1."],
            "WCAG 2.2 targets, by element"),
    TABLE(["Element", "Minimum", "Notes"],
          [["Body text < 24px", "4.5:1", "Placeholder text too, if it carries meaning"], ["Large text ≥ 24px or ≥ 18.5px bold", "3:1", "Headlines, big numbers"],
           ["Input borders, toggles, checkboxes", "3:1", "Against the adjacent background"], ["Focus indicator", "3:1", "2px minimum outline recommended"],
           ["Disabled controls, logos, decoration", "none", "Still make disabled readable"]]),
    INCODE(("CSS", """:root {
  --border-input: oklch(62% 0.02 255);     /* 3.1:1 on white */
  --focus-ring:   oklch(52% 0.18 277);     /* 6.2:1 on white */
}
:focus-visible {
  outline: 2px solid var(--focus-ring);
  outline-offset: 2px;
}
::placeholder { color: var(--neutral-500); }  /* 4.6:1 if it carries meaning */"""),),
    QUICK("Do input borders reach 3:1 against the page?",
          "Is the focus ring visible on every background, including brand fills?",
          "Is every piece of informational text at 4.5:1 or above?"),
],
"Design dark mode, don't invert it": [
    H("A token map for both themes"),
    P("Dark mode is easiest when components only use semantic tokens. Each token gets two values, chosen by hand. The table shows the main ones used in this book's kit."),
    single('<div class="ui" style="width:460px"><table style="width:100%;font-size:10.5px;border-collapse:collapse">' + '<tr class="c5" style="font-size:9px"><td style="padding:4px">Token</td><td>Light</td><td>Dark</td></tr>'
           + "".join(f'<tr style="border-top:1px solid var(--g100)"><td class="mono" style="padding:5px 4px;font-size:9px">{t}</td><td><span style="display:inline-block;width:14px;height:14px;border-radius:4px;background:{a};border:1px solid #e2e8f0;vertical-align:-3px"></span> <span class="mono c5" style="font-size:8.5px">{a}</span></td><td><span style="display:inline-block;width:14px;height:14px;border-radius:4px;background:{b};border:1px solid #334155;vertical-align:-3px"></span> <span class="mono c5" style="font-size:8.5px">{b}</span></td></tr>'
                     for t, a, b in [("surface.default", "#ffffff", oklch_to_hex(.18, .015, 255)), ("surface.raised", "#ffffff", oklch_to_hex(.23, .018, 255)), ("text.primary", NEUT[900], oklch_to_hex(.93, .01, 255)), ("text.muted", NEUT[600], oklch_to_hex(.72, .02, 255)), ("border.subtle", NEUT[200], oklch_to_hex(.3, .02, 255)), ("action.bg", BR[600], oklch_to_hex(.68, .14, 277))]) + '</table></div>', "Semantic tokens, two themes"),
    compare('<div class="ui" style="width:220px;background:#0b0b0b;border-radius:10px;padding:10px"><div style="background:#0b0b0b;border:1px solid #1a1a1a;border-radius:8px;padding:8px"><div class="w7" style="color:#fff;font-size:12px">Saved search</div><div style="color:#6b7280;font-size:10px">District 2 · under ₫5B</div></div></div>',
            f'<div class="ui" style="width:220px;background:{oklch_to_hex(.18, .015, 255)};border-radius:10px;padding:10px"><div style="background:{oklch_to_hex(.25, .018, 255)};border-radius:8px;padding:8px"><div class="w7" style="color:{oklch_to_hex(.93, .01, 255)};font-size:12px">Saved search</div><div style="color:{oklch_to_hex(.72, .02, 255)};font-size:10px">District 2 · under ₫5B</div></div></div>',
            "Shadow on black: invisible", "Lighter surface = higher"),
    INCODE(("CSS", """:root { color-scheme: light dark; }
:root {
  --surface-default: light-dark(#fff, oklch(18% .015 255));
  --surface-raised:  light-dark(#fff, oklch(23% .018 255));
  --text-primary:    light-dark(oklch(21% .02 255), oklch(93% .01 255));
  --text-muted:      light-dark(oklch(45% .02 255), oklch(72% .02 255));
  --action-bg:       light-dark(oklch(52% .18 277), oklch(68% .14 277));
}
[data-theme="dark"]  { color-scheme: dark; }   /* user override */
[data-theme="light"] { color-scheme: light; }"""),
           ("Tailwind", """<div class="bg-white text-neutral-900
            dark:bg-neutral-950 dark:text-neutral-100">…</div>""", "html")),
    QUICK("Do raised surfaces get lighter in dark mode?",
          "Did you lower the chroma of brand colors for the dark theme?",
          "Has every text/surface pair been measured again in dark mode?"),
],
}
