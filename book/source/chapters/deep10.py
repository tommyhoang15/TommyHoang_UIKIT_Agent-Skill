from lib import *
from kit import *


def _listing(skin):
    """One listing card, three skins built from the same markup."""
    if skin == "neutral":
        wrap = "background:#fff;border-radius:10px;border:1px solid #e2e8f0"
        ph = photo(58, None, SKY, 7)
        price = '<span class="w7" style="font-size:12px;color:#1e293b">$1,840</span>'
        btn = '<span class="btn btn-p btn-sm" style="font-size:9.5px;padding:3px 8px">Book visit</span>'
        cls = "e2"
    elif skin == "glass":
        wrap = "background:rgba(255,255,255,.16);border-radius:14px;border:1px solid rgba(255,255,255,.35);color:#fff"
        ph = photo(58, None, DUSK, 10)
        price = '<span class="w7" style="font-size:12px;color:#fff">$1,840</span>'
        btn = '<span class="btn btn-sm" style="font-size:9.5px;padding:3px 8px;background:#fff;color:#0f172a;border-radius:99px">Book visit</span>'
        cls = ""
    else:
        wrap = "background:#fef9c3;border-radius:0;border:2px solid #0f172a;box-shadow:4px 4px 0 #0f172a"
        ph = photo(58, None, WARM, 0, "border:2px solid #0f172a;")
        price = '<span class="w8" style="font-size:12px;color:#0f172a">$1,840</span>'
        btn = '<span class="btn btn-sm" style="font-size:9.5px;padding:3px 8px;background:#0f172a;color:#fef9c3;border-radius:0">Book visit</span>'
        cls = ""
    sub = "#cbd5e1" if skin == "glass" else "#64748b"
    return (f'<div class="ui {cls}" style="width:126px;padding:7px;{wrap}">{ph}'
            f'<div class="w6" style="font-size:10.5px;margin-top:6px">2BR, Thảo Điền</div>'
            f'<div style="font-size:9px;color:{sub};margin-bottom:5px">68 m² · river view</div>'
            f'<div class="row between">{price}{btn}</div></div>')


def _stage_bg(skin, inner):
    bg = "linear-gradient(160deg,#0f172a,#0e7490)" if skin == "glass" else "transparent"
    return f'<div style="background:{bg};padding:8px;border-radius:10px">{inner}</div>'


def _step(state, text, sub=""):
    ic = {"done": icon("check", 10, "#fff"), "run": icon("refresh", 10, "#fff"),
          "wait": icon("lock", 10, "#92400e"), "todo": ""}[state]
    bg = {"done": "#16a34a", "run": "#4f46e5", "wait": "#fde68a", "todo": "#fff"}[state]
    bd = "#cbd5e1" if state == "todo" else bg
    s = f'<div class="c5" style="font-size:9px">{sub}</div>' if sub else ""
    return (f'<div class="row" style="gap:7px;align-items:flex-start;margin:4px 0"><span style="flex:none;width:16px;height:16px;border-radius:50%;'
            f'background:{bg};border:1.5px solid {bd};display:flex;align-items:center;justify-content:center">{ic}</span>'
            f'<div style="font-size:10.5px;line-height:1.3">{text}{s}</div></div>')


def _agent_card(title, body, tone="#e0e7ff", fg="#3730a3"):
    return (f'<div class="card" style="width:112px;padding:8px;flex:none"><span class="badge" style="background:{tone};color:{fg};font-size:9px">{title}</span>'
            f'<div style="margin-top:6px">{body}</div></div>')


def _mini_dash(order, moved=False, reason=False):
    hl = "outline:2px dashed #ef4444;outline-offset:1px;" if moved else ""
    nav = "".join(f'<div style="height:6px;border-radius:3px;background:{"#4f46e5" if i == 0 else "#cbd5e1"};margin:5px 0;width:{w}px"></div>' for i, w in enumerate(order))
    rs = ('<div style="font-size:8.5px;color:#4338ca;margin-top:3px">' + icon("sparkle", 9, "#4338ca") + ' Because you viewed riverside units</div>') if reason else ""
    slot = ('<div style="border:1px solid #c7d2fe;background:#eef2ff;border-radius:5px;padding:5px">'
            '<div style="font-size:9px;font-weight:600">Riverside picks</div>'
            '<div class="row" style="gap:4px;margin-top:4px">' + photo(22, 30, OCEAN, 3) + photo(22, 30, SKY, 3) + photo(22, 30, LEAF, 3) + '</div>' + rs + '</div>')
    btn = f'<span class="btn btn-p btn-sm" style="font-size:8.5px;padding:2px 7px;line-height:1.4">+ Listing</span>'
    if moved:
        btn = ring(btn, 0, "#ef4444", 2, 2, "dashed")
    top = f'<div class="row between" style="margin-bottom:6px"><span class="w7" style="font-size:10px">Today</span>{btn}</div>'
    side = f'<div style="width:44px;flex:none;border-right:1px solid #e2e8f0;padding-right:6px;{hl if moved else ""}">{nav}</div>'
    return (f'<div class="ui card" style="width:200px;padding:8px"><div class="row" style="gap:8px;align-items:flex-start">{side}'
            f'<div class="grow">{top}{slot}<div style="height:6px;background:#e2e8f0;border-radius:3px;margin-top:6px;width:80%"></div></div></div></div>')


def _trust_row(lbl, val, ok=True):
    col = "#15803d" if ok else "#b45309"
    return (f'<div class="row between" style="font-size:10px;padding:4px 0;border-top:1px solid #f1f5f9"><span class="c5">{lbl}</span>'
            f'<span class="w6" style="color:{col}">{val}</span></div>')


def _fit_dot(v):
    col = {3: "#0f766e", 2: "#5eead4", 1: "#e2e8f0", 0: "#fee2e2"}[v]
    txt = {3: "Fits", 2: "Some", 1: "Rare", 0: "Avoid"}[v]
    fg = "#fff" if v == 3 else ("#991b1b" if v == 0 else "#134e4a")
    return f'<td style="padding:3px"><div style="background:{col};color:{fg};border-radius:5px;font-size:9px;font-weight:600;text-align:center;padding:4px 0">{txt}</div></td>'


ROOM_GRAD = "linear-gradient(160deg,#fde68a,#f59e0b 60%,#92400e)"

FIT = [
    ("Agentic AI", [3, 2, 1, 3]),
    ("Adaptive UI", [3, 2, 1, 2]),
    ("Visible trust", [3, 3, 2, 2]),
    ("Springs", [2, 2, 3, 1]),
    ("Glass", [1, 2, 2, 0]),
    ("Editorial type", [1, 3, 3, 0]),
    ("Bento grid", [2, 1, 3, 1]),
    ("Neubrutalism", [1, 0, 2, 0]),
    ("Dense data UI", [2, 1, 0, 3]),
    ("3D / 360°", [0, 3, 2, 0]),
]

EXTRA = {
"Behavior trends last, visual trends are skin": [
    H("One card, three skins, one set of components"),
    P("The proof that a skin is only a skin: the listing card below is the same markup three times. Only the theme tokens change: surface, radius, border, shadow and the button shape. Product behavior (what the card shows, what Book visit does) is untouched."),
    trio([("Neutral (default)", "neutral", _stage_bg("neutral", _listing("neutral"))),
          ("Glass (campaign)", "neutral", _stage_bg("glass", _listing("glass"))),
          ("Neubrutal", "neutral", _stage_bg("brutal", _listing("brutal")))],
         caption="Same component, three token sets. Swap a data attribute, not the codebase."),
    P("If changing the skin needs edits inside components, the skin has leaked into the structure. Look for hard-coded radii, shadows and colors inside component files; each one is a token that's missing."),
    TABLE(["Layer", "Changes with a trend?", "Examples"], [
        ["Behavior", "Rarely; plan in years", "What the AI may do, how data adapts, undo, offline"],
        ["Structure", "Rarely", "Navigation, page templates, component anatomy"],
        ["Skin", "Often; plan in seasons", "Surface, radius, shadow, type pairing, accent color"],
    ]),
    INCODE(("CSS · component", """/* components read only semantic tokens */
.listing-card {
  background: var(--card-bg);
  border: var(--card-border);
  border-radius: var(--card-radius);
  box-shadow: var(--card-shadow);
}
.listing-card .btn { border-radius: var(--btn-radius); }"""),
           ("CSS · skins", """[data-skin="glass"] {
  --card-bg: rgb(255 255 255 / .16);
  --card-border: 1px solid rgb(255 255 255 / .35);
  --card-radius: 14px;  --card-shadow: none;  --btn-radius: 99px;
}
[data-skin="brutal"] {
  --card-bg: #fef9c3;  --card-border: 2px solid #0f172a;
  --card-radius: 0;    --card-shadow: 4px 4px 0 #0f172a;  --btn-radius: 0;
}"""),
           ("HTML", """<!-- a campaign page opts in; the product stays neutral -->
<main data-skin="glass"> ... </main>""", "html")),
    QUICK("Could you swap the visual skin by changing tokens only?",
          "Are radii, shadows and colors inside components all token references?",
          "Is each trend you adopt written down as skin or behavior?"),
],
"Design for agents, not just answers": [
    H("Stop before the step that can't be undone"),
    P("The most common failure in agent UI is reporting after the fact. The agent did something on the person's behalf, and the first they hear of it is a cheerful summary. Put an explicit checkpoint before any step that reaches other people, spends money or deletes data."),
    compare('<div class="ui card" style="width:206px;padding:10px">' + chat("Find buyers for the Thảo Điền unit and set up viewings.", me=True)
            + '<div style="margin-top:6px">' + chat("Done! I emailed 12 clients and booked 3 viewings for Saturday.", ai=True) + '</div></div>',
            '<div class="ui card" style="width:206px;padding:10px"><div class="w7" style="font-size:11px;margin-bottom:4px">Plan: viewings for Thảo Điền</div>'
            + _step("done", "Match 12 clients", "budget and area fit")
            + _step("done", "Draft 12 emails", "in your tone")
            + _step("wait", "Send emails", "waits for you")
            + _step("todo", "Book Saturday slots")
            + '<div class="row" style="gap:5px;margin-top:6px"><span class="btn btn-p btn-sm" style="font-size:9.5px;padding:3px 8px">Review &amp; send</span><span class="btn btn-s btn-sm" style="font-size:9.5px;padding:3px 8px">Edit plan</span></div></div>',
            "Reports after acting", "Plan, progress, checkpoint"),
    H("An agent run, from plan to receipt"),
    P("Every agent task passes through the same four moments. Each one needs its own screen state, and only the third needs the person."),
    single('<div class="ui row" style="gap:8px;align-items:stretch;justify-content:center">'
           + _agent_card("1 · Plan", '<div style="font-size:10px;line-height:1.35">4 steps, about 2 min. Sends 12 emails.</div><div class="t-xs" style="color:#4338ca;margin-top:5px;font-size:9.5px">Edit before start</div>')
           + _agent_card("2 · Running", '<div style="font-size:10px">Step 2 of 4</div><div style="margin:5px 0">' + bar(50, "#4f46e5", 5) + '</div><div class="c5" style="font-size:9.5px">Drafting email 7/12</div><div style="font-size:9.5px;color:#b91c1c;margin-top:4px">Stop</div>')
           + _agent_card("3 · Approval", '<div style="font-size:10px;line-height:1.35">Send 12 emails to clients?</div><div class="row" style="gap:4px;margin-top:6px"><span class="btn btn-p btn-sm" style="font-size:9px;padding:2px 6px">Send</span><span class="btn btn-s btn-sm" style="font-size:9px;padding:2px 6px">Review</span></div>', "#fef3c7", "#92400e")
           + _agent_card("4 · Receipt", '<div style="font-size:10px;line-height:1.35">Sent 12 · booked 3</div><div class="c5" style="font-size:9.5px;margin-top:3px">Activity log</div><div style="font-size:9.5px;color:#4338ca;margin-top:4px">Undo bookings</div>', "#dcfce7", "#166534")
           + '</div>', "Four states of one agent task"),
    TABLE(["Moment", "What the screen must show", "Common miss"], [
        ["Plan", "Steps, scope, what will reach other people", "Starting without showing the plan"],
        ["Running", "Current step, progress, a Stop that works", "A spinner with no detail"],
        ["Approval", "Exactly what will happen, with an edit path", "An Approve all that hides the list"],
        ["Receipt", "What changed, where, and how to undo it", "A chat message as the only record"],
    ]),
    INCODE(("TS", """type StepState = "todo" | "running" | "waiting" | "done" | "failed";
type AgentStep = {
  id: string; label: string; state: StepState;
  needsApproval: boolean;      // reaches people, spends money, deletes
  undo?: () => Promise<void>;  // offered on the receipt
};

function nextAction(steps: AgentStep[]) {
  const s = steps.find((x) => x.state !== "done");
  if (!s) return { kind: "receipt" } as const;
  if (s.needsApproval) return { kind: "ask", step: s } as const;
  return { kind: "run", step: s } as const;
}""", "ts"),
           ("HTML", """<ol class="agent-steps" aria-live="polite" aria-busy="true">
  <li data-state="done">Match 12 clients</li>
  <li data-state="running" aria-current="step">Draft 12 emails</li>
  <li data-state="waiting">Send emails <button>Review &amp; send</button></li>
</ol>""", "html")),
    QUICK("Does the agent show its plan before it starts?",
          "Is there a real checkpoint before anything that reaches people or spends money?",
          "Can people stop a run midway and undo the result afterwards?"),
],
"Adapt the content, not the frame": [
    H("Same frame, different contents"),
    P("Compare two visits to the same agent dashboard. On the left, the adaptive layout moved the New listing button and reordered the sidebar because usage changed; regular users lose a second hunting for it every time. On the right, only the recommendation slot changed, and it says why."),
    compare(_mini_dash([36, 28, 32, 22], moved=True), _mini_dash([30, 34, 26, 32], reason=True),
            "The frame moved", "Only the slot adapted"),
    anatomy('<div class="ui card" style="width:330px;padding:10px"><div class="row between" style="margin-bottom:8px"><span class="w7" style="font-size:12px">Good morning, Minh ' + mk(1) + '</span>'
            '<span class="row" style="gap:6px"><span class="btn btn-p btn-sm" style="font-size:10px">+ New listing</span>' + mk(2) + '</span></div>'
            '<div style="border:1px solid #c7d2fe;background:#eef2ff;border-radius:8px;padding:8px"><div class="row between"><span class="w6" style="font-size:11px">Suggested for you ' + mk(3) + '</span>'
            '<span class="row" style="gap:4px;font-size:9.5px;color:#4338ca;white-space:nowrap">' + icon("star", 10, "#4338ca") + ' Pin · Hide ' + mk(4) + '</span></div>'
            '<div class="row" style="gap:6px;margin-top:6px">' + photo(34, 60, OCEAN, 5) + photo(34, 60, SKY, 5) + photo(34, 60, LEAF, 5) + '</div>'
            '<div style="font-size:9.5px;color:#4338ca;margin-top:5px">Because you viewed 4 riverside units this week ' + mk(5) + '</div></div></div>',
            ["**Greeting and frame** are fixed: same header every visit.",
             "**Primary action** keeps its place, whatever the data says.",
             "**The adaptive slot** has a fixed size and position.",
             "**Pin and hide** hand control back to the person.",
             "**A reason line** turns a surprise into a feature."],
            "Anatomy of an adaptive slot"),
    INCODE(("CSS", """.dashboard {
  display: grid;
  grid-template-areas: "nav header" "nav suggested" "nav main";
  grid-template-columns: 14rem 1fr;
}
/* the slot reserves its height so adapting never shifts the page */
.slot-suggested { grid-area: suggested; min-block-size: 9rem; }"""),
           ("JS", """function fillSlot(candidates, prefs) {
  const pinned = candidates.filter((c) => prefs.pinned.includes(c.id));
  const rest = candidates
    .filter((c) => !prefs.hidden.includes(c.id) && !pinned.includes(c))
    .sort((a, b) => b.score - a.score);
  return [...pinned, ...rest].slice(0, 3).map((c) => ({
    ...c, reason: c.reason ?? "Popular in your area",  // always say why
  }));
}""", "js")),
    QUICK("Do navigation and primary actions stay put on every visit?",
          "Does each adaptive area say why it shows what it shows?",
          "Can people pin, hide and reset what adapts?"),
],
"Make trust visible": [
    H("Three signals, one quiet pattern"),
    P("Trust signals work when they look the same everywhere, sit next to the claim they support and stay small. Use a single visual language for three jobs: who made it, where it came from, and how fresh it is."),
    trio([("Who made it", "neutral", '<div class="ui card" style="width:126px;padding:8px;min-height:86px"><div style="font-size:10px;line-height:1.4">Bright 2BR with a river view, 5 min to Metro.</div>'
                                      '<div style="margin-top:6px"><span class="badge b-brand" style="font-size:8.5px;white-space:nowrap">' + icon("sparkle", 9, "#3730a3") + ' AI draft</span><div style="font-size:8.5px;color:#64748b;margin-top:3px">Edited by Minh, 9:40</div></div></div>'),
          ("Where it's from", "neutral", '<div class="ui card" style="width:126px;padding:8px;min-height:86px"><div style="font-size:10px">Avg rent nearby</div><div class="w8" style="font-size:15px">$1,840<sup style="font-size:8px;color:#4338ca"> 1</sup></div>'
                                       '<div style="font-size:8.5px;color:#64748b;border-top:1px solid #f1f5f9;margin-top:5px;padding-top:4px"><span style="color:#4338ca">Source 1:</span> 214 listings, District 2, Nov 2026</div></div>'),
          ("How fresh", "neutral", '<div class="ui card" style="width:126px;padding:8px;min-height:86px"><div class="row between" style="font-size:10px"><span>Unit 12A</span><span class="badge b-green" style="font-size:8.5px">Available</span></div>'
                                  '<div class="row" style="gap:4px;font-size:8.5px;color:#64748b;margin-top:6px">' + icon("clock", 9, "#64748b") + ' Checked 2 hours ago</div>'
                                  '<div class="row" style="gap:4px;font-size:8.5px;color:#b45309;margin-top:3px">' + icon("alert", 9, "#b45309") + ' Price from Oct</div></div>')],
         caption="Same size, same position, same tone across the product."),
    H("Provenance where it matters most"),
    P("For property photos, documents and anything a decision rests on, show where the media came from. Content Credentials (C2PA) data can be read from the file; when it's missing, say so plainly rather than implying authenticity."),
    compare('<div class="ui" style="width:206px">' + photo(78, None, ROOM_GRAD, 8)
            + '<div class="row" style="gap:3px;margin-top:5px;flex-wrap:wrap"><span class="badge b-brand" style="font-size:8px">AI</span><span class="badge b-green" style="font-size:8px">Verified</span><span class="badge b-amber" style="font-size:8px">Hot</span><span class="badge b-gray" style="font-size:8px">HD</span><span class="badge b-red" style="font-size:8px">New</span></div></div>',
            '<div class="ui" style="width:206px">' + photo(78, None, ROOM_GRAD, 8)
            + '<div class="card" style="padding:6px 8px;margin-top:5px">' + _trust_row("Captured", "Agent phone, 3 Dec") + _trust_row("Edits", "Brightness only") + _trust_row("Staging", "AI furniture added", False) + '</div></div>',
            "Five badges, no meaning", "One provenance panel"),
    INCODE(("HTML", """<p class="stat">
  $1,840<sup><a href="#src-rent" aria-describedby="src-rent">1</a></sup>
</p>
<p class="source" id="src-rent">214 listings, District 2,
  <time datetime="2026-11">Nov 2026</time></p>

<span class="ai-label"><svg aria-hidden="true">…</svg> AI draft</span>""", "html"),
           ("JS", """const rtf = new Intl.RelativeTimeFormat("en", { numeric: "auto" });
function freshness(checkedAt, staleAfterH = 24) {
  const h = Math.round((Date.now() - checkedAt) / 36e5);
  return {
    text: h < 1 ? "Checked just now" : `Checked ${rtf.format(-h, "hour")}`,
    stale: h > staleAfterH,   // switch to the amber warning style
  };
}""", "js")),
    QUICK("Is AI-made content labeled the same way everywhere?",
          "Do figures cite their source next to the number?",
          "Does important data show when it was last checked?",
          "Are there at most one or two trust signals per item?"),
],
"Filter the 2026 trends by fit": [
    H("A fit grid for your product type"),
    P("Before adopting a trend, place it on a grid like this one for the kind of product you're building. The verdicts below are a starting point from real projects; your own users and brand decide the final call."),
    single('<table class="ui" style="border-collapse:separate;border-spacing:0;width:470px;font-size:10px"><tr><th></th>'
           + "".join(f'<th style="font-size:9.5px;font-weight:600;color:#475569;padding:3px;text-align:center">{t}</th>' for t in ("SaaS app", "Real estate", "Landing", "Internal tool"))
           + "</tr>" + "".join(f'<tr><td class="w6" style="padding:3px 8px 3px 0;white-space:nowrap">{n}</td>' + "".join(_fit_dot(v) for v in vals) + "</tr>" for n, vals in FIT)
           + "</table>", "Trend fit by product type"),
    H("Write a one-paragraph trend brief"),
    P("When a team wants to adopt something, ask for a short brief before any design work. It turns a mood into a decision you can revisit next year."),
    single('<div class="ui card" style="width:400px;padding:14px"><div class="row between"><span class="w7" style="font-size:12px">Trend brief: editorial type on the landing page</span><span class="badge b-green">Approved</span></div>'
           + "".join(f'<div class="row" style="gap:8px;align-items:flex-start;margin-top:7px;font-size:10.5px"><span class="w6 c5" style="width:78px;flex:none">{k}</span><span>{v}</span></div>'
                     for k, v in (("Layer", "Skin only (type pairing token)"), ("Where", "Marketing pages; never forms or tables"),
                                  ("Why", "Premium projects read as generic with Inter only"),
                                  ("Risk", "Serif headlines wrap badly on mobile"),
                                  ("Measure", "Scroll depth and enquiry rate, 4 weeks"),
                                  ("Exit", "Remove the token; no component changes")))
           + '</div>', "A trend brief"),
    INCODE(("CSS", """/* scope an expressive trend to marketing pages only */
@layer brand {
  :where([data-surface="marketing"]) {
    --font-display: "Playfair Display", serif;
    --display-tracking: -0.02em;
  }
  :where([data-surface="marketing"]) h1 {
    font: 600 clamp(2.25rem, 5vw + 1rem, 4.5rem)/1.05 var(--font-display);
    letter-spacing: var(--display-tracking);
    text-wrap: balance;
  }
}
/* the product surface never inherits it */
:where([data-surface="app"]) { --font-display: var(--font-sans); }"""),),
    QUICK("Is each adopted trend placed in the skin or behavior layer?",
          "Has someone written down where it applies and where it never does?",
          "Is there a measure of success and an exit plan?"),
],
}
