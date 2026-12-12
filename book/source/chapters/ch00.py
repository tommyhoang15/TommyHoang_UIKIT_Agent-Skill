from lib import *

CHAPTER = {
    "n": 0, "intro": True, "title": "Introduction", "lead": "",
    "principles": [
        {"title": "Why this playbook exists", "blocks": [
            P("Most interfaces don't look amateur because their designers lack taste. They look amateur because of a few dozen small decisions made by default: every label the same weight, every gap a guess, a brand color that fails contrast, a modal that pops in with no sense of where it came from.",
              "This book is a collection of those decisions, made on purpose. Each principle is small enough to apply in an afternoon and concrete enough to check: you can look at a screen and say whether it follows the rule or not.",
              "The foundation is the approach Adam Wathan and Steve Schoger made popular in *Refactoring UI* (2018): design in greyscale first, build hierarchy with more than font size, use systems instead of one-off values. Those ideas have aged remarkably well, and I have restated the ones that still hold in my own words, with my own examples."),
            H("What changed since 2018"),
            P("A lot of the craft moved. Color moved from HEX and HSL to perceptual spaces like OKLCH. Motion went from an afterthought to a design material with its own tokens, and from JavaScript libraries to native CSS. Glass came back as an operating-system material. Accessibility standards matured. And AI products created whole new states that no 2018 checklist had to think about: streaming answers, suggestions waiting for approval, agents doing work on your behalf."),
            P("So every classic chapter here ends with what is different in 2026, and four chapters are entirely new: color in OKLCH with real contrast math, motion and animation, the 2026 UI landscape, and turning all of it into a token and component system."),
            TIP("Every page marked **New in 2026** is material that did not exist in the original approach. Everything else is a classic principle, rewritten and re-illustrated, with modern techniques added where they help."),
        ]},
        {"title": "How to read this book", "blocks": [
            P("You don't need to read it in order. The chapters follow the order I refactor a real screen in:"),
            OL("**Start from zero** and **Hierarchy**: decide what matters before decorating anything.",
               "**Layout & spacing** and **Typography**: give the content structure and rhythm.",
               "**Color** and **Depth**: add meaning and layering, then check the numbers.",
               "**Images** and **Finishing touches**: the details that make a product feel intentional.",
               "**Motion**: make change understandable.",
               "**UI in 2026** and **From principles to a system**: choose what to adopt, then lock it into tokens and components."),
            P("Each principle is one or two pages: the idea, why it works, a before-and-after figure, and the practical numbers. The last chapter ends with a one-page checklist you can paste into any design review."),
            H("A note on the examples"),
            P("All figures in this book are mock interfaces drawn for the book, mostly from the kinds of products I work on: SaaS dashboards, real-estate sites and virtual tours, internal tools and AI assistants. They are rendered with the same tokens that ship in the companion repository, so every value you see can be copied directly."),
            P("The tokens, a starter component kit and an agent skill that applies this playbook automatically live at **" + REPO + "**."),
            P("— " + AUTHOR_FULL),
        ]},
    ],
}
