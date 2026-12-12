# States every screen and component needs

| State | What to design | Note |
|---|---|---|
| Empty | Image or icon, one sentence, one action | Hide filters, tabs and sort until there is data |
| Loading | Skeleton that matches the real layout | Spinners only for actions under ~1s or inside a button |
| Partial / streaming | Content that appears progressively | Required for any AI response |
| Error | What happened and how to fix it | Keep everything the person typed |
| Success | Short confirmation with Undo | Toast + Undo beats an "Are you sure?" dialog for reversible actions |
| Offline / slow | Whether work is saved | Optimistic UI, then sync |
| AI working | Which step, how long, where it will stop | Let people review and cancel; approval before send/pay/delete |
| Focus / keyboard | Visible `:focus-visible` ring | ≥ 2px, ≥ 3:1 contrast against adjacent colors |
| Disabled | Reduced emphasis, explanation if not obvious | Prefer explaining why over silently disabling |
| Hover / pressed | Subtle change (one elevation level, scale .97) | Never the only affordance; touch has no hover |
