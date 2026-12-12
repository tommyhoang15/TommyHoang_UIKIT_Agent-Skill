from lib import *

def _glass_scene(good=True):
    # Pre-blurred background stands in for backdrop-filter (unsupported in print renderers).
    bg = "linear-gradient(135deg,#f97316 0%,#ec4899 35%,#6366f1 70%,#0ea5e9 100%)"
    panel = ('background:rgba(255,255,255,.82);' if good else 'background:rgba(255,255,255,.18);')
    tc = "#0f172a" if good else "#fff"
    sc = "#334155" if good else "rgba(255,255,255,.85)"
    return f'''<div class="ui" style="width:250px;height:150px;border-radius:12px;background:{bg};position:relative;overflow:hidden">
<div style="position:absolute;left:30px;top:14px;width:70px;height:70px;border-radius:50%;background:#fde047"></div>
<div style="position:absolute;right:20px;top:22px;width:110px;height:40px;border-radius:30px;background:#0f172a"></div>
<div style="position:absolute;left:14px;right:14px;bottom:14px;{panel}border:1px solid rgba(255,255,255,.5);border-radius:14px;padding:10px 12px">
<div class="w7" style="color:{tc}">Now playing: Lobby tour</div><div class="t-sm" style="color:{sc}">Scene 3 of 12 · Tap to pause</div></div></div>'''

CHAPTER = {
    "n": 6, "title": "Depth", "color": "#334155",
    "lead": "Depth tells people what sits on top of what, and what they can touch. Shadows, layers and materials are a language: keep it consistent and it explains your interface for you.",
    "principles": [
        {"title": "Pick a light source and stick to it", "blocks": [
            P("Screens are flat, but we read interfaces as if they were lit from above, because that's how the physical world works. Raised things catch light on their top edge and cast a shadow below; recessed things are shaded on their top inner edge."),
            compare('<div class="ui row" style="gap:16px"><span class="btn" style="background:#4338ca;color:#fff;box-shadow:none;padding:9px 18px">Continue</span><div class="input" style="width:110px;background:#fff">Search</div></div>',
                    '<div class="ui row" style="gap:16px"><span class="btn e2 r7" style="background:linear-gradient(#4f46e5,#4338ca);color:#fff;padding:9px 18px;border-top:1px solid #818cf8">Continue</span><div class="input" style="width:110px;background:#f1f5f9;border-color:#cbd5e1;border-top:2px solid #94a3b8">Search</div></div>',
                    "No light source", "Lit from above"),
            L("**Raised elements** (buttons, cards): a slightly lighter top edge, a shadow below.",
              "**Inset elements** (inputs, wells, toggles' tracks): slightly darker background, a hint of shade on the inner top edge."),
            TIP("Keep it subtle. The goal is a cue the eye picks up without noticing, not a skeuomorphic bevel."),
        ]},
        {"title": "Elevation is a token", "blocks": [
            P("Shadows communicate *height*: how far above the page something floats. A dropdown is above the content; a modal is above everything. If every designer draws their own shadow, height becomes meaningless."),
            P("Define a small set of elevation levels, five is plenty, and treat them like any other token:"),
            single('<div class="ui row" style="gap:18px;padding:10px 0 24px">' + "".join(f'<div class="card e{i}" style="width:76px;height:64px;padding:8px"><div class="mono c6">e{i}</div><div class="t-xs c5">{t}</div></div>' for i, t in ((1, "cards"), (2, "buttons"), (3, "dropdowns"), (4, "popovers"), (5, "modals"))) + '</div>', "Five elevation levels"),
            CODE(""":root {
  --shadow-1: 0 1px 3px rgb(15 23 42 / .12), 0 1px 2px rgb(15 23 42 / .20);
  --shadow-2: 0 3px 6px rgb(15 23 42 / .15), 0 2px 4px rgb(15 23 42 / .12);
  --shadow-3: 0 10px 20px rgb(15 23 42 / .15), 0 3px 6px rgb(15 23 42 / .10);
  --shadow-4: 0 15px 25px rgb(15 23 42 / .15), 0 5px 10px rgb(15 23 42 / .05);
  --shadow-5: 0 20px 40px rgb(15 23 42 / .20);
}"""),
            TIP("Use elevation for interaction too. A card that rises one level on hover, or a button that drops to a lower level when pressed, feels physical with almost no effort."),
        ]},
        {"title": "Two shadows look better than one", "blocks": [
            P("A single shadow rarely looks right: too sharp and it looks pasted on, too soft and the object looks like it's hovering in fog. Real objects cast two kinds of shadow at once:"),
            L("A **large, soft shadow** offset downward, from the direct light being blocked.",
              "A **small, tight, darker shadow** right underneath, where the object blocks ambient light coming from every direction."),
            compare('<div class="ui" style="padding:20px"><div class="card e9" style="width:200px"><div class="w7">Single shadow</div><div class="t-sm c5">Floaty and vague</div></div></div>',
                    '<div class="ui" style="padding:20px"><div class="card e3" style="width:200px"><div class="w7">Two layers</div><div class="t-sm c5">Grounded and crisp</div></div></div>',
                    "One shadow", "Two shadows", caption="As elevation increases, the tight shadow fades: high objects don't block much ambient light."),
            P("Combine both in one `box-shadow` declaration and bake them into your elevation tokens so nobody has to think about it again."),
        ]},
        {"title": "Flat designs still have depth", "blocks": [
            P("Even without shadows, color creates depth. Lighter surfaces feel closer, darker ones feel further away (in light themes). That's enough to separate a card from a page, or a sidebar from content."),
            compare('<div class="ui" style="width:240px;background:#fff;border:1px solid var(--g200);border-radius:10px;padding:12px"><div style="border:1px solid var(--g200);border-radius:8px;padding:10px"><div class="w6">Viewing slots</div><div class="t-sm c5">4 available today</div></div></div>',
                    '<div class="ui" style="width:240px;background:var(--g100);border-radius:10px;padding:12px"><div style="background:#fff;border-radius:8px;padding:10px;box-shadow:0 3px 0 #cbd5e1"><div class="w6">Viewing slots</div><div class="t-sm c5">4 available today</div></div></div>',
                    "Borders only", "Color and a solid shadow"),
            P("For a flat style, short solid shadows (an offset with no blur) give objects weight while staying graphic. They're a staple of neo-brutalist and playful brands."),
        ]},
        {"title": "Overlap elements to create layers", "blocks": [
            P("Depth doesn't only come from shadows. Letting one element overlap another, such as a card that crosses the boundary between two background colors, or avatars that stack, instantly creates a sense of layers."),
            single('<div class="ui" style="width:420px;border-radius:12px;overflow:hidden;background:#fff;border:1px solid var(--g200)"><div style="height:70px;background:linear-gradient(120deg,#4338ca,#0ea5e9)"></div><div style="padding:0 16px 14px"><div class="row between" style="margin-top:-24px"><span class="avatar av3" style="width:52px;height:52px;line-height:52px;font-size:16px;border:3px solid #fff">MK</span><span class="btn btn-s btn-sm" style="margin-top:28px">Follow</span></div><div class="w7 t-lg" style="margin-top:6px">Minh Khoa</div><div class="row" style="gap:0;margin-top:6px"><span class="avatar av1" style="width:26px;height:26px;line-height:26px;font-size:9px;border:2px solid #fff">A</span><span class="avatar av2" style="width:26px;height:26px;line-height:26px;font-size:9px;border:2px solid #fff;margin-left:-8px">B</span><span class="avatar av4" style="width:26px;height:26px;line-height:26px;font-size:9px;border:2px solid #fff;margin-left:-8px">C</span><span class="t-xs c5" style="margin-left:8px">and 38 others follow</span></div></div></div>', "Overlap creates layers"),
            TIP("When images or avatars overlap, give them a border in the background color. It separates them cleanly without visible outlines."),
        ]},
        {"title": "Glass is for controls, not content", "new": True, "blocks": [
            P("In June 2025 Apple introduced **Liquid Glass**: translucent, light-bending material for toolbars, tab bars and controls. It drew heavy criticism for readability, because text on glass changes contrast as the background moves beneath it, and later releases added a control to make it more opaque."),
            compare(_glass_scene(False), _glass_scene(True), "Clear glass over busy content", "Frosted, mostly opaque"),
            L("Use glass only for **floating control layers**: navigation bars, toolbars, sheets, media controls. Never for areas people read.",
              "Keep a **mostly opaque backing** under text (alpha 0.7 or more) and test over the busiest background possible.",
              "Swap glass for a solid surface under `prefers-reduced-transparency` and `prefers-contrast: more`, and avoid stacking blurred layers on low-end phones."),
            CODE(""".toolbar {
  background: rgb(255 255 255 / .78);
  backdrop-filter: blur(20px) saturate(160%);
}
@media (prefers-reduced-transparency: reduce), (prefers-contrast: more) {
  .toolbar { background: rgb(255 255 255); backdrop-filter: none; }
}"""),
        ]},
        {"title": "Treat decorative materials as decoration", "new": True, "blocks": [
            P("Alongside glass, several material styles are popular in 2026: **claymorphism** (soft, inflated 3D shapes), **chrome and liquid metal**, and the playful **Y2K** revival with stickers and gradients. They are expressive and memorable, and they date quickly."),
            single('<div class="ui row" style="gap:22px;padding:8px 0"><div style="width:80px;height:80px;border-radius:24px;background:#c4b5fd;box-shadow:inset -6px -8px 12px rgba(76,29,149,.35),inset 6px 8px 12px rgba(255,255,255,.7)"></div><div style="width:80px;height:80px;border-radius:50%;background:radial-gradient(circle at 30% 25%,#ffffff 0,#cbd5e1 20%,#64748b 45%,#e2e8f0 60%,#334155 100%)"></div><div style="width:80px;height:80px;border-radius:50%;background:linear-gradient(135deg,#f472b6,#a78bfa 30%,#38bdf8 55%,#4ade80 78%,#facc15)"></div></div>', "Clay, chrome and holographic"),
            L("Use them for **heroes, illustrations, onboarding and campaigns**, where personality matters more than repeat efficiency.",
              "Keep **functional UI** (forms, tables, navigation) on your neutral token system, so the decoration can change next season without a redesign.",
              "Check that the decorative layer never carries information on its own."),
        ]},
    ],
}
