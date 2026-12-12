from lib import *

CHAPTER = {
    "n": 10, "title": "UI in 2026", "color": "#0f766e", "tag": "All new",
    "lead": "There is no single dominant style this year. The big changes are in how products behave: AI that acts, interfaces that adapt and trust that has to be shown. The visual trends are a skin on top.",
    "principles": [
        {"title": "Behavior trends last, visual trends are skin", "new": True, "blocks": [
            P("Every year brings a list of design trends, and most of them are visual: a material, a type style, a color mood. They come and go. The changes that last are about behavior: how much the product does for people, how it adapts and how much they can trust it."),
            compare('<div class="ui"><div class="w7" style="margin-bottom:6px">Visual trends</div>' + "".join(f'<span class="chip" style="margin:0 4px 4px 0">{t}</span>' for t in ("Glass", "Clay", "Chrome", "Y2K", "Neubrutalism", "Bento", "Editorial type")) + '<div class="t-sm c5" style="margin-top:6px">Change every season or two</div></div>',
                    '<div class="ui"><div class="w7" style="margin-bottom:6px">Behavior trends</div>' + "".join(f'<span class="chip" style="margin:0 4px 4px 0;background:#ccfbf1;color:#134e4a">{t}</span>' for t in ("Agentic AI", "Adaptive UI", "Visible trust", "Accessibility", "Speed", "Purposeful motion")) + '<div class="t-sm c5" style="margin-top:6px">Compound over years</div></div>',
                    "Skin", "Foundation"),
            P("So invest in the behavior layer, and keep your token system neutral enough that you can change the skin for a campaign or a rebrand without rebuilding the product."),
        ]},
        {"title": "Design for agents, not just answers", "new": True, "blocks": [
            P("AI features have moved from chat boxes that answer questions to agents that take multi-step actions on people's behalf: booking, filing, editing, sending. That changes what the interface has to show."),
            single(window('<div class="ui"><div class="row between"><div class="w7">Preparing your viewing schedule</div><span class="badge b-brand">' + icon("sparkle", 11, "#3730a3") + ' AI</span></div><div class="col" style="gap:6px;margin-top:10px">' + "".join(f'<div class="row" style="gap:8px">{ibox(i, bg, fg, 20, 12, 10)}<span class="t-sm {c}">{t}</span></div>' for i, bg, fg, t, c in (("check", "#dcfce7", "#15803d", "Found 4 matching units", "c7"), ("check", "#dcfce7", "#15803d", "Checked agent availability", "c7"), ("dots", "#e0e7ff", "#4338ca", "Drafting invitations (step 3 of 4)", "w6"), ("mail", "#f1f5f9", "#94a3b8", "Send invites: waits for your approval", "c5"))) + '</div><div class="row" style="gap:8px;margin-top:12px"><span class="btn btn-s btn-sm">Review drafts</span><span class="btn btn-t btn-sm">Stop</span></div></div>', title="Agent run"), "Show the plan, the progress and the stop point"),
            L("**Show the plan** before acting and **progress** while acting: which step, what's done, what's next.",
              "**Make the stop point explicit:** which actions wait for approval (sending, paying, deleting).",
              "**Let people review, edit and cancel** at any moment, and undo afterwards where possible.",
              "**Distinguish what the AI suggested from what it did**, as covered in the hierarchy chapter."),
        ]},
        {"title": "Adapt the content, not the frame", "new": True, "blocks": [
            P("Generative and adaptive interfaces reshape themselves around each person: dashboards that surface what you need, content personalised by behavior, layouts assembled on the fly. Done badly, they destroy something people rely on without noticing: **spatial memory**."),
            L("**Keep the frame stable.** Navigation, primary actions and key panels stay in the same place every visit.",
              "**Adapt inside slots.** Personalise what fills a card or a list, not where the card lives.",
              "**Explain changes.** A short 'Because you viewed riverside units' line turns a surprise into a feature.",
              "**Give control back:** pin, hide and reset options for anything that adapts."),
            TIP("A useful test: if a regular user had to search for a button they used yesterday, the adaptation went too far."),
        ]},
        {"title": "Make trust visible", "new": True, "blocks": [
            P("When content can be generated and actions can be automated, people need to know what's real, where it came from and who did what. Trust is becoming a visible part of the interface."),
            L("**Label AI-generated content** and AI actions, consistently and quietly.",
              "**Cite sources** for answers and figures, close to the claim.",
              "**Show provenance** for media where it matters, such as listing photos or documents.",
              "**Show freshness:** when data was last updated, so people know whether to act on it."),
            single('<div class="ui card e2" style="width:400px"><div class="row between"><div class="w7">Average rent nearby</div><span class="t-xs c5">Updated 2 hours ago</span></div><div class="t-3xl w8" style="margin:6px 0">$1,840<span class="t-sm c5 w5"> / month</span></div><div class="row" style="gap:6px"><span class="badge b-brand">' + icon("sparkle", 11, "#3730a3") + ' AI summary</span><span class="t-xs c5">Source: 312 active listings within 2 km</span></div></div>', "Label, source and freshness in one quiet line"),
            P("The risk is noise. If every element carries three badges, people stop reading them. Use one consistent, low-key pattern."),
        ]},
        {"title": "Filter the 2026 trends by fit", "new": True, "blocks": [
            P("Here's how the year's trends look through the lens of real projects: SaaS, real estate, landing pages and internal tools."),
            TABLE(["Trend", "Use it when", "Watch out for"], [
                ["Agentic UX / AI copilot", "Multi-step tasks the AI can do for people", "Always preview, edit, cancel; show what the AI is doing"],
                ["Generative / adaptive UI", "Dashboards, personalised content", "Constant layout changes break spatial memory"],
                ["Visible trust", "Anywhere with AI content or important data", "Labels turning into visual noise"],
                ["Purposeful motion, springs", "Every product", "Reduced motion and mobile performance"],
                ["Liquid Glass / glass", "iOS apps (system style), floating nav", "Contrast; controls only"],
                ["Editorial / expressive type", "Landing, brand, portfolio, premium real estate", "Keep it out of forms and data tables"],
                ["Data-dense utilitarian", "Internal tools, expert users", "Still needs hierarchy; offer compact and comfortable"],
                ["Bento grid", "Feature overviews, summary dashboards", "The largest tile must hold the main message"],
                ["Neubrutalism, raw structure", "Young brands, developer tools", "Looks crude if spacing isn't precise"],
                ["Clay, Y2K, chrome, stickers", "Onboarding, illustration, short campaigns", "Decoration, not a system; dates fast"],
                ["Dark mode by default", "Every product", "Design it; don't invert"],
                ["360°, spatial, 3D", "Property tours, physical products", "Load time, mobile controls, a clear exit"],
            ]),
        ]},
    ],
}
