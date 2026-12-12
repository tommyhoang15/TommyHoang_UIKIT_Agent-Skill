"""Single source of truth for the Playbook token system.
Used by the book's appendix and by export_tokens.py (CSS, Tailwind v4 @theme, DTCG JSON)."""
import math
from lib import oklch_to_hex, contrast

STEPS = (50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950)
LIGHTNESS = {50: .975, 100: .94, 200: .885, 300: .81, 400: .72, 500: .635, 600: .545, 700: .485, 800: .42, 900: .36, 950: .28}


def _rgb_linear(L, C, H):
    a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    return (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
            -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
            -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)


def in_srgb(L, C, H, eps=1e-4):
    return all(-eps <= v <= 1 + eps for v in _rgb_linear(L, C, H))


def fit(L, C, H):
    """Reduce chroma until the color fits in sRGB."""
    if in_srgb(L, C, H):
        return C
    lo, hi = 0.0, C
    for _ in range(30):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if in_srgb(L, mid, H) else (lo, mid)
    return lo


def ramp(hue, peak, hue_shift=0.0, floor=0.006):
    """hue_shift: degrees added at the dark end (and subtracted at the light end)."""
    out = []
    for s in STEPS:
        L = LIGHTNESS[s]
        t = (0.635 - L) / 0.36  # -1 (light) .. +1 (dark)
        H = (hue + hue_shift * t) % 360
        c = peak * max(0.0, 1 - abs(L - .6) / .52) ** 1.25
        c = max(c, floor)
        c = round(fit(L, c, H), 3)
        out.append({"step": s, "L": round(L * 100, 1), "C": c, "H": round(H), "hex": oklch_to_hex(L, c, H)})
    return out


PALETTES = {
    # name: (hue, peak chroma, hue shift, role)
    "brand":   (205, .125, 0, "Primary actions, links, focus"),
    "neutral": (250, .028, 0, "Text, surfaces, borders"),
    "accent":  (277, .21, 0, "Highlights, AI features, charts"),
    "success": (150, .16, 0, "Positive status"),
    "warning": (75, .17, -22, "Caution status"),
    "danger":  (25, .2, 0, "Errors, destructive actions"),
}


def palettes():
    res = {}
    for name, (h, c, shift, role) in PALETTES.items():
        r = ramp(h, c, shift, floor=.004 if name == "neutral" else .012)
        for sw in r:
            sw["on_white"] = round(contrast("#ffffff", sw["hex"]), 2)
            sw["on_black"] = round(contrast("#000000", sw["hex"]), 2)
        res[name] = {"role": role, "swatches": r}
    return res


SPACE = {"0": 0, "1": 4, "2": 8, "3": 12, "4": 16, "6": 24, "8": 32, "12": 48, "16": 64, "24": 96, "32": 128, "48": 192, "64": 256}
TYPE = [("xs", 12, 1.5), ("sm", 14, 1.5), ("base", 16, 1.55), ("lg", 18, 1.6), ("xl", 20, 1.4), ("2xl", 24, 1.3),
        ("3xl", 30, 1.2), ("4xl", 36, 1.1), ("5xl", 48, 1.05), ("6xl", 64, 1.0)]
WEIGHT = {"regular": 400, "medium": 500, "semibold": 600, "bold": 700}
RADIUS = {"none": 0, "sm": 4, "md": 8, "lg": 12, "xl": 20, "full": 9999}
SHADOW = {
    "1": "0 1px 3px rgb(15 23 42 / .12), 0 1px 2px rgb(15 23 42 / .20)",
    "2": "0 3px 6px rgb(15 23 42 / .15), 0 2px 4px rgb(15 23 42 / .12)",
    "3": "0 10px 20px rgb(15 23 42 / .15), 0 3px 6px rgb(15 23 42 / .10)",
    "4": "0 15px 25px rgb(15 23 42 / .15), 0 5px 10px rgb(15 23 42 / .05)",
    "5": "0 20px 40px rgb(15 23 42 / .20)",
}
DURATION = {"instant": 90, "fast": 180, "base": 280, "slow": 400, "story": 800}
EASING = {"enter": (0.2, 0, 0, 1), "exit": (0.3, 0, 1, 1), "move": (0.4, 0, 0.2, 1), "linear": (0, 0, 1, 1)}
# Spring presets: (stiffness, damping ratio). Spatial may overshoot; effects never do.
SPRING = {"spatial-fast": (1400, .9), "spatial-default": (700, .9), "spatial-slow": (300, .9),
          "effects-fast": (3800, 1.0), "effects-default": (1600, 1.0), "effects-slow": (800, 1.0)}

if __name__ == "__main__":
    for n, p in palettes().items():
        print(n, " ".join(f'{s["step"]}:{s["hex"]}/{s["on_white"]}' for s in p["swatches"]))
