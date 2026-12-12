from lib import *
from tokens_data import palettes, SPACE, TYPE, RADIUS, DURATION, EASING

PAL = palettes()


def _ramp(name):
    p = PAL[name]
    cells = []
    for s in p["swatches"]:
        ok = s["on_white"] >= 4.5
        cls = "ok" if ok else ("mid" if s["on_white"] >= 3 else "no")
        cells.append(f'<div class="s"><div class="sw" style="background:{s["hex"]}"></div><div class="meta"><b>{s["step"]}</b>{s["hex"]}<br>L {s["L"]:g}<br>C {s["C"]:.3f}<br>H {s["H"]}<br><span class="{cls}">{s["on_white"]:.2f}</span></div></div>')
    return f'<div class="pal-title">{name} · {esc(p["role"])}</div><div class="ramp">{"".join(cells)}</div>'


def _misc_rows():
    r = [f"`--radius-{k}` {v}px" for k, v in RADIUS.items()]
    d = [f"`--duration-{k}` {v}ms" for k, v in DURATION.items()]
    e = [f"`--ease-{k}` " + ", ".join(f"{x:g}" for x in v) for k, v in EASING.items()]
    n = max(len(r), len(d), len(e))
    pad = lambda xs: xs + [""] * (n - len(xs))
    return [list(t) for t in zip(pad(r), pad(d), pad(e))]


CHAPTER = {
    "n": 12, "title": "The Playbook Palette & Tokens", "color": "#006c75", "label": "Appendix A", "toc_no": "A", "big": "A",
    "lead": "A complete, ready-to-use token set built with the recipes in this book: six OKLCH color ramps, spacing, type, radius, elevation and motion. The same values ship as code in the companion repository.",
    "principles": [
        {"title": "Color ramps", "blocks": [
            P("Each ramp keeps a constant hue and spaces lightness evenly from 97.5% to 28%; chroma peaks in the middle and is reduced wherever a shade would fall outside sRGB. The number under each swatch is its contrast with white text (green = passes AA for body text)."),
            RAW(_ramp("brand") + _ramp("neutral") + _ramp("accent")),
        ]},
        {"title": "Status colors and the rules of use", "blocks": [
            RAW(_ramp("success") + _ramp("warning") + _ramp("danger")),
            P("Two rules hold across all six ramps, because lightness is shared:"),
            L("**Text on white uses 600 or darker.** Every 600 shade passes 4.5:1.",
              "**Solid fills with white text use 700.** Every 700 shade passes with room to spare (6:1 or more).",
              "Light tints (50–100) are backgrounds; pair them with 800–900 text in the same hue."),
            P("The warning ramp rotates its hue toward orange as it darkens, so its dark shades read as amber rather than brown."),
        ]},
        {"title": "Semantic tokens", "blocks": [
            P("Components never use raw ramp tokens directly. They use semantic aliases, which is what lets dark mode and theming swap values in one place."),
            TABLE(["Semantic token", "Light theme", "Dark theme"], [
                ["`--color-bg`", "white", "neutral-950"],
                ["`--color-surface`", "neutral-50", "neutral-900"],
                ["`--color-surface-raised`", "white + shadow-2", "neutral-800"],
                ["`--color-border`", "neutral-200", "neutral-800"],
                ["`--color-text`", "neutral-950", "neutral-50"],
                ["`--color-text-muted`", "neutral-600", "neutral-300"],
                ["`--color-action-primary`", "brand-700", "brand-400"],
                ["`--color-on-action-primary`", "white", "brand-950"],
                ["`--color-link`", "brand-700", "brand-300"],
                ["`--color-focus-ring`", "brand-600", "brand-300"],
                ["`--color-danger`", "danger-700", "danger-400"],
                ["`--color-ai`", "accent-600", "accent-300"],
            ], "mono"),
        ]},
        {"title": "Spacing, type, radius and motion", "blocks": [
            P("**Spacing** (`--space-N`, base 4): " + " · ".join(f"{k} = {v}px" for k, v in SPACE.items() if k != "0") + "."),
            TABLE(["Type token", "Size", "Line height"], [[f"`--text-{k}`", f"{s}px", f"{lh}"] for k, s, lh in TYPE], "mono"),
            TABLE(["Radius", "Duration", "Easing"], _misc_rows(), "mono"),
            P("Spring presets for spatial and effects motion are included in the repository's tokens.json."),
        ]},
    ],
}
