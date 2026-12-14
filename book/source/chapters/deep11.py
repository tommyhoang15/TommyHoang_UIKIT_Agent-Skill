from lib import *
from kit import *


def _node(title, sub, bg="#fff", bd="#e2e8f0", fg="#0f172a", w=120):
    return (f'<div style="width:{w}px;flex:none;background:{bg};border:1px solid {bd};border-radius:8px;padding:7px 8px;color:{fg}">'
            f'<div class="w7" style="font-size:10.5px">{title}</div><div style="font-size:9px;opacity:.75;margin-top:2px;line-height:1.3">{sub}</div></div>')


def _arrow(w=18):
    return f'<div style="flex:none;width:{w}px;text-align:center;color:#94a3b8">{icon("arrow", 12, "#94a3b8")}</div>'


def _tok(raw, hexv, sem, use):
    return (f'<tr><td style="padding:4px 6px"><span class="row" style="gap:6px">{swatch(hexv, 14, 14, 4)}<code class="mono" style="font-size:9.5px">{raw}</code></span></td>'
            f'<td style="padding:4px 6px;color:#94a3b8">{icon("arrow", 10, "#94a3b8")}</td>'
            f'<td style="padding:4px 6px"><code class="mono" style="font-size:9.5px;color:#3730a3">{sem}</code></td>'
            f'<td style="padding:4px 6px;font-size:9.5px;color:#475569">{use}</td></tr>')


def _b(variant, state="default"):
    base = "display:inline-block;font-size:10px;font-weight:600;padding:5px 10px;border-radius:7px;border:1px solid transparent;"
    st = {
        "primary": "background:#4338ca;color:#fff;",
        "secondary": "background:#fff;color:#1e293b;border-color:#cbd5e1;",
        "tertiary": "background:transparent;color:#4338ca;",
        "destructive": "background:#dc2626;color:#fff;",
    }[variant]
    if state == "hover":
        st = {"primary": "background:#3730a3;color:#fff;", "secondary": "background:#f1f5f9;color:#1e293b;border-color:#94a3b8;",
              "tertiary": "background:#eef2ff;color:#3730a3;", "destructive": "background:#b91c1c;color:#fff;"}[variant]
    focus = state == "focus"
    if state == "disabled":
        st = "background:#f1f5f9;color:#94a3b8;border-color:#e2e8f0;"
    lab = {"primary": "Save", "secondary": "Cancel", "tertiary": "Details", "destructive": "Delete"}[variant]
    if state == "loading":
        lab = "Saving…" if variant == "primary" else lab
        st += "opacity:.85;"
    out = f'<span style="{base}{st}line-height:1.4">{lab}</span>'
    return ring(out, 7, "#4338ca") if state == "focus" else out


def _state_cell(html_, dark=False):
    bg = "#0f172a" if dark else "#fff"
    return f'<td style="padding:6px;background:{bg};border:1px solid #e2e8f0;text-align:center">{html_}</td>'


def _inp(state, dark=False):
    bd = {"default": "#cbd5e1", "focus": "#4338ca", "error": "#dc2626", "disabled": "#e2e8f0"}[state]
    bg = "#1e293b" if dark else ("#f8fafc" if state == "disabled" else "#fff")
    fg = "#e2e8f0" if dark else ("#94a3b8" if state == "disabled" else "#0f172a")
    if dark:
        bd = {"default": "#64748b", "focus": "#818cf8", "error": "#f87171", "disabled": "#334155"}[state]
        if state == "disabled":
            bg, fg = "#162032", "#64748b"
    ring = "box-shadow:0 0 0 3px rgba(99,102,241,.3);" if state == "focus" else ""
    return (f'<div style="width:78px;margin:0 auto;font-size:9.5px;text-align:left;padding:4px 6px;border-radius:5px;border:1.5px solid {bd};background:{bg};color:{fg};{ring}">'
            f'{"" if state != "error" else ""}12A</div>')


EXTRA = {
"Tokens come first": [
    H("From one source to every tool"),
    P("Keep tokens in one file in the W3C Design Tokens (DTCG) format and generate everything else from it. Designers edit Figma Variables, developers get CSS and Tailwind, and nobody copies hex values by hand."),
    single('<div class="ui row" style="gap:0;align-items:center;justify-content:center">'
           + _node("tokens.json", "DTCG source of truth, reviewed in Git", "#eef2ff", "#c7d2fe", w=110)
           + _arrow()
           + _node("Build step", "Style Dictionary or Terrazzo", "#f8fafc", w=96)
           + _arrow()
           + '<div class="col" style="gap:5px">'
           + _node("tokens.css", "Custom properties, light + dark", w=136)
           + _node("theme.css", "Tailwind v4 @theme", w=136)
           + _node("Figma Variables", "Synced by plugin or REST API", w=136)
           + '</div></div>', "One token pipeline"),
    H("Two layers of names"),
    P("Raw tokens describe the value; semantic tokens describe the job. Components only ever read the second column, so a rebrand changes the left side and dark mode remaps the arrows."),
    single('<table class="ui" style="border-collapse:collapse;width:440px">'
           + '<tr style="font-size:9px;color:#64748b;text-transform:uppercase;letter-spacing:.06em"><td style="padding:3px 6px">Raw</td><td></td><td style="padding:3px 6px">Semantic</td><td style="padding:3px 6px">Used by</td></tr>'
           + _tok("--indigo-700", "#4338ca", "--color-action-primary", "Primary button, links")
           + _tok("--slate-900", "#0f172a", "--color-text-strong", "Headings, values")
           + _tok("--slate-200", "#e2e8f0", "--color-border-subtle", "Dividers, inputs")
           + _tok("--red-600", "#dc2626", "--color-danger", "Errors, delete")
           + _tok("--slate-50", "#f8fafc", "--color-surface-sunken", "Page background")
           + '</table>', "Raw to semantic"),
    INCODE(("JSON · DTCG", """{
  "color": {
    "indigo": { "700": { "$type": "color", "$value": "oklch(45% 0.2 277)" } },
    "action": {
      "primary": { "$type": "color", "$value": "{color.indigo.700}" }
    }
  },
  "space": { "4": { "$type": "dimension", "$value": "16px" } }
}""", "json"),
           ("CSS", """@layer tokens {
  :root {
    --indigo-700: oklch(45% 0.2 277);
    --color-action-primary: var(--indigo-700);
    --space-card-padding: var(--space-4);
  }
  [data-theme="dark"] { --color-action-primary: var(--indigo-400); }
}"""),
           ("Tailwind v4", """@import "tailwindcss";
@theme inline {
  --color-primary: var(--color-action-primary);
  --spacing-card: var(--space-card-padding);
}
/* <button class="bg-primary p-card"> reads the semantic token */""")),
    QUICK("Is there one token source that generates code and design variables?",
          "Do components read semantic tokens only, never raw ones?",
          "Does dark mode work by remapping semantic tokens?"),
],
"Build components on accessible primitives": [
    H("A div that looks like a button isn't one"),
    P("Both buttons below look identical. Only one works with Tab, Enter and Space, announces itself to a screen reader and shows a focus ring. The difference is free if you start from the right element or primitive."),
    compare('<div class="ui" style="width:200px"><div style="display:inline-block;background:#4338ca;color:#fff;font-size:11px;font-weight:600;padding:6px 12px;border-radius:7px">Book visit</div>'
            '<div class="mono" style="font-size:9px;color:#b91c1c;margin-top:8px;line-height:1.5">&lt;div onClick&gt;<br>Tab: skipped<br>Screen reader: "Book visit"<br>Enter / Space: nothing</div></div>',
            '<div class="ui" style="width:200px">' + ring('<span style="display:inline-block;background:#4338ca;color:#fff;font-size:11px;font-weight:600;padding:6px 12px;border-radius:7px;line-height:1.4">Book visit</span>', 7, "#4338ca") + ''
            '<div class="mono" style="font-size:9px;color:#15803d;margin-top:8px;line-height:1.5">&lt;button&gt;<br>Tab: focus ring<br>Screen reader: "Book visit, button"<br>Enter / Space: activates</div></div>',
            "Hand-built", "Native element"),
    H("One button, every variant, every state"),
    P("Build the variant × state grid once and never design a one-off button again. Four variants from the hierarchy chapter, five states each."),
    single('<table class="ui" style="border-collapse:collapse;font-size:9.5px"><tr><td></td>'
           + "".join(f'<td style="padding:3px 6px;color:#64748b;text-align:center">{t}</td>' for t in ("Default", "Hover", "Focus", "Loading", "Disabled"))
           + "</tr>" + "".join(f'<tr><td style="padding:5px 8px 5px 0;font-weight:600;color:#334155">{v.capitalize()}</td>' + "".join(f'<td style="padding:5px 6px;text-align:center">{_b(v, st)}</td>' for st in ("default", "hover", "focus", "loading", "disabled")) + "</tr>"
                               for v in ("primary", "secondary", "tertiary", "destructive"))
           + '</table>', "Button: 4 variants × 5 states"),
    INCODE(("TSX", """import { cva, type VariantProps } from "class-variance-authority";

const button = cva(
  "inline-flex items-center gap-2 rounded-md font-semibold " +
  "focus-visible:outline-2 focus-visible:outline-offset-2 " +
  "disabled:pointer-events-none disabled:opacity-50",
  {
    variants: {
      variant: {
        primary: "bg-primary text-white hover:bg-primary/90",
        secondary: "border border-border bg-surface hover:bg-muted",
        tertiary: "text-primary hover:bg-primary/10",
        destructive: "bg-danger text-white hover:bg-danger/90",
      },
      size: { sm: "h-8 px-3 text-sm", md: "h-10 px-4", lg: "h-12 px-6" },
    },
    defaultVariants: { variant: "primary", size: "md" },
  },
);""", "ts"),
           ("TSX · usage", """type Props = React.ComponentProps<"button"> &
  VariantProps<typeof button> & { loading?: boolean };

export function Button({ variant, size, loading, children, ...p }: Props) {
  return (
    <button className={button({ variant, size })}
            disabled={loading || p.disabled} aria-busy={loading} {...p}>
      {loading && <Spinner aria-hidden />} {children}
    </button>
  );
}""", "ts")),
    QUICK("Is every interactive element a native element or an accessible primitive?",
          "Does each component have all variants and states built, not just designed?",
          "Can you reach and operate everything with the keyboard alone?"),
],
"Document every state in Storybook": [
    H("A state matrix, in light and dark"),
    P("The fastest review is one story that renders every state side by side, in both themes. A missing state shows as a gap; a broken dark state shows as a wrong color right next to the right one."),
    single('<table class="ui" style="border-collapse:collapse;font-size:9.5px"><tr><td></td>'
           + "".join(f'<td style="padding:3px 6px;color:#64748b;text-align:center">{t}</td>' for t in ("Default", "Focus", "Error", "Disabled"))
           + "</tr>"
           + '<tr><td style="padding:4px 8px 4px 0;color:#334155;font-weight:600">Light</td>' + "".join(_state_cell(_inp(s)) for s in ("default", "focus", "error", "disabled")) + "</tr>"
           + '<tr><td style="padding:4px 8px 4px 0;color:#334155;font-weight:600">Dark</td>' + "".join(_state_cell(_inp(s, True), True) for s in ("default", "focus", "error", "disabled")) + "</tr>"
           + '</table>', "Input: every state, both themes"),
    TABLE(["Story", "What it catches", "Runs in CI"], [
        ["AllStates", "Missing or inconsistent states", "Visual snapshot"],
        ["Dark", "Hard-coded colors, low contrast", "Snapshot + axe"],
        ["LongContent", "Overflow, truncation, wrapping", "Snapshot"],
        ["ReducedMotion", "Animation that ignores the setting", "Interaction test"],
        ["Keyboard", "Focus order, traps, missing handlers", "play() test"],
    ]),
    INCODE(("TSX · Input.stories (meta)", """import type { Meta, StoryObj } from "@storybook/react-vite";
import { expect, userEvent, within } from "storybook/test";
import { Input } from "./Input";

const meta = {
  component: Input,
  parameters: { a11y: { test: "error" } },   // fail on violations
} satisfies Meta<typeof Input>;
export default meta;
type Story = StoryObj<typeof meta>;""", "ts"),
           ("TSX · Input.stories (stories)", """export const Error: Story = {
  args: { label: "Unit", value: "12", error: "Use the format 12A" },
};
export const Keyboard: Story = {
  play: async ({ canvasElement }) => {
    const c = within(canvasElement);
    await userEvent.tab();
    await expect(c.getByLabelText("Unit")).toHaveFocus();
  },
};""", "ts")),
    QUICK("Does every component have an all-states story in light and dark?",
          "Do accessibility checks run on every story in CI?",
          "Is there a keyboard interaction test for interactive components?"),
],
"Connect design and code": [
    H("One component, three views of it"),
    P("When the link is in place, the designer's component, the developer's import and the AI tool's context all point to the same thing."),
    single('<div class="ui row" style="gap:10px;align-items:stretch;justify-content:center">'
           + '<div class="card" style="width:140px;padding:9px"><div class="row" style="gap:5px;font-size:9.5px;color:#64748b">' + icon("palette", 11, "#64748b") + ' Figma</div>'
           + '<div style="margin:8px 0">' + _b("primary") + '</div><div style="font-size:9px;color:#475569;line-height:1.5">Variant = Primary<br>Size = md<br>Loading = false</div></div>'
           + '<div class="card" style="width:150px;padding:9px"><div class="row" style="gap:5px;font-size:9.5px;color:#64748b">' + icon("code", 11, "#64748b") + ' Dev Mode</div>'
           + '<div class="mono" style="font-size:8px;background:#0f172a;color:#e2e8f0;border-radius:5px;padding:6px 7px;margin-top:8px;line-height:1.55;white-space:nowrap">import { Button }<br>&nbsp;&nbsp;from "@/ui/button"<br><br>&lt;Button<br>&nbsp;&nbsp;variant="primary"&gt;<br>&nbsp;&nbsp;Save<br>&lt;/Button&gt;</div></div>'
           + '<div class="card" style="width:140px;padding:9px"><div class="row" style="gap:5px;font-size:9.5px;color:#64748b">' + icon("sparkle", 11, "#64748b") + ' AI tool</div>'
           + '<div style="font-size:9px;color:#475569;line-height:1.5;margin-top:8px">Uses Button from the library. Reads guidelines.md: one primary per view.</div></div>'
           + '</div>', "Design, code and AI share one source"),
    P("Write the guidelines file for both readers: short rules, each with when and when not. AI tools follow concrete do-and-don't lists far better than prose."),
    single('<div class="ui card" style="width:400px;padding:12px"><div class="row" style="gap:6px;font-size:10px;color:#64748b">' + icon("file", 12, "#64748b") + ' guidelines/button.md</div>'
           + '<div class="mono" style="font-size:9.5px;line-height:1.6;margin-top:6px;color:#334155">## Button<br>- One `primary` per view; the rest `secondary` or `tertiary`.<br>- `destructive` only for actions that delete or cancel.<br>- Label = verb + noun: "Book visit", not "Submit".<br>- Never put two buttons with the same label on a screen.</div></div>',
           "Rules both people and agents can follow"),
    INCODE(("TSX · button.figma.tsx", """import figma from "@figma/code-connect";
import { Button } from "./button";

figma.connect(Button, "https://www.figma.com/design/FILE?node-id=1-2", {
  props: {
    variant: figma.enum("Variant", {
      Primary: "primary", Secondary: "secondary",
      Tertiary: "tertiary", Destructive: "destructive",
    }),
    loading: figma.boolean("Loading"),
    label: figma.string("Label"),
  },
  example: ({ variant, loading, label }) => (
    <Button variant={variant} loading={loading}>{label}</Button>
  ),
});""", "ts"),),
    QUICK("Is each Figma component linked to its code component?",
          "Do Figma Variables and code tokens come from the same source?",
          "Is there a short written guide that AI tools read too?"),
],
"A checklist for every screen": [
    H("Ten minutes, one screen"),
    P("Here is the checklist applied to a real screen: a listing detail page before review. Each marker is one failed line from the checklist, and each fix is small."),
    anatomy('<div class="ui card" style="width:330px;padding:10px">'
            '<div class="row between"><span class="w7" style="font-size:12px">Riverside Tower 12A ' + mk(1) + '</span>'
            '<span class="row" style="gap:4px"><span class="btn btn-p btn-sm" style="font-size:9.5px">Book visit</span><span class="btn btn-p btn-sm" style="font-size:9.5px">Call agent</span>' + mk(2) + '</span></div>'
            '<div style="margin:8px 0">' + photo(60, None, SKY, 6) + '</div>'
            '<div class="row" style="gap:12px;font-size:10px"><span><span class="c5">Price:</span> $1,840</span><span><span class="c5">Area:</span> 68 m²</span>' + mk(3) + '</div>'
            '<div style="font-size:9.5px;color:#94a3b8;margin-top:6px">Last updated 14/11 ' + mk(4) + '</div>'
            '<div style="border:1px solid #fecaca;background:#fef2f2;border-radius:6px;padding:5px 7px;margin-top:6px;font-size:9.5px;color:#f87171">Deposit required ' + mk(5) + '</div></div>',
            ["**Hierarchy:** the unit name is the same size as the price people came for.",
             "**Two primary buttons** compete; make Call agent secondary.",
             "**Labels** like Price: and Area: can go; $1,840 /month says it.",
             "**Contrast:** the grey date fails 4.5:1; use slate-500 or darker.",
             "**Pale red** text on pink fails contrast and says nothing about the amount."],
            "A listing page, reviewed"),
    P("Automate the lines a machine can check (contrast, labels, focus order, overflow) so the human review spends its ten minutes on hierarchy and judgment."),
    INCODE(("TS · Playwright", """import { test, expect } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";
for (const theme of ["light", "dark"]) {
  test(`listing page passes axe (${theme})`, async ({ page }) => {
    await page.emulateMedia({ colorScheme: theme as "light" | "dark" });
    await page.goto("/listings/riverside-12a");
    const tags = ["wcag2a", "wcag2aa", "wcag22aa"];
    const r = await new AxeBuilder({ page }).withTags(tags).analyze();
    expect(r.violations).toEqual([]);
  });
}""", "ts"),
           ("TS · one primary per view", """test("one primary action per view", async ({ page }) => {
  await page.goto("/listings/riverside-12a");
  await expect(page.locator("main [data-variant=primary]")).toHaveCount(1);
});""", "ts")),
    H("Split the checklist between people and machines"),
    P("Every line a test can answer is a line nobody has to remember. Keep the human review for the lines that need judgment."),
    TABLE(["Checklist line", "Checked by", "How"], [
        ["Text contrast passes WCAG 2.2", "Machine", "axe in Storybook and Playwright, both themes"],
        ["Every field has a label", "Machine", "axe, plus a lint rule on the form component"],
        ["One primary action per view", "Machine", "A Playwright count on data-variant"],
        ["Gaps come from the spacing scale", "Machine", "Stylelint: only var(--space-*) allowed"],
        ["Reduced motion is respected", "Machine", "A story run with the media emulated"],
        ["The main thing is clear in greyscale", "Person", "Squint test in the review"],
        ["Labels can be merged into values", "Person", "Read the screen aloud once"],
        ["Empty and error states feel designed", "Person", "Walk the states story"],
    ]),
    QUICK("Are the machine-checkable lines running in CI on every pull request?",
          "Does the human review focus on hierarchy, copy and states?",
          "Is the checklist kept next to the components, where AI tools can read it?"),
],
}
