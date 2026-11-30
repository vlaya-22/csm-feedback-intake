# Field definitions

Use `TBD` for any value not stated in the call or the Slack channel. Never invent dates, owners, customer or organization names, requester counts, revenue impact, or technical implementation details.

## Common fields (every Slack post)

| Field | How to fill it |
|---|---|
| Customer | Organization name from the Zoom meeting or the CSM, spelled as in earlier channel posts. Unknown → `TBD`. |
| Date Received | The call's date (from Zoom metadata). Not the date you ran the intake. |
| Description | 2–4 sentences for a developer: goal, blocker, customer quote. |
| Platform | One of the platforms in `config.md` if stated or clearly implied by the call; else `TBD`. |
| Type | Feature / Enhancement / Bug / Duplicate / Needs Clarification |
| Status | Default `New` |
| Users affected | Only if stated ("our 40 support agents") — quote the basis. Else `TBD`. |
| Customers requesting | All organizations that asked, separated by `; ` (for a duplicate: the original post's list plus earlier thread replies plus this one). |
| Notes | Assumptions, links to possibly related posts, workaround described. |
| Zoom call link | Meeting/recording URL. Else `TBD`. |

## Defaults (only when unknown)

| Field | Default |
|---|---|
| Status | New |
| Priority | Medium |
| Size | TBD |
| Bug Severity | Medium |
| Owner | Unassigned |
| ETA | TBD |

If the call gives real signal (e.g. "this is blocking our renewal", "every user hits this daily"), set priority/severity accordingly and say why in Notes.

## Features & Enhancements

- **Feature Category** — from `config.md`. None fits → propose a new value, ask the CSM for approval before adding it to `config.md`, keep `TBD` until approved.
- **Why Prioritize** — 1–2 sentences on customer impact, workflow improvement, or business value, grounded in what was said. No invented numbers.

## Bugs

| Field | How to fill it |
|---|---|
| Severity | See rubric below |
| Platform | As stated; else `TBD` |
| Steps to Reproduce | Numbered, only from what the customer described; missing → `TBD` |
| Expected Result | What the customer expected |
| Actual Result | What actually happened, including error text if quoted |
| Affected Users / Organizations | Who is hit, as stated |
| Environment | Browser, OS, app version, account/workspace — only if stated |

### Severity rubric

- **Critical** — Outage, data loss or corruption, security/privacy exposure, or a core workflow fully blocked for an organization with no workaround.
- **High** — A major feature broken or wrong results, no reasonable workaround, or affecting many users.
- **Medium** — Feature partially broken, a workaround exists, or limited users affected. *(Default when unknown.)*
- **Low** — Cosmetic, typo, minor inconvenience.

Pick the level the evidence supports; state the reason in one phrase (e.g. "High — exports blocked, no workaround mentioned").
