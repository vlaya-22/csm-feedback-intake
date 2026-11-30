# Slack post template

The templates below use Slack mrkdwn (`*bold*`, `<url|text>`). Check what your Slack tool expects: some connectors take standard Markdown instead, so convert to `**bold**` and `[text](url)` for those. Never put a recording passcode in a post; write "(passcode needed)" after the link.

One top-level post per new item, so each bug or feature owns a thread where later duplicates collect. Keep every field line, using `TBD` when unknown: the consistent shape makes the channel scannable and searchable.

## Feature / Enhancement

```
:bulb: *[Type]: [Short title]*
*Customer:* [Org]
*Date Received:* [YYYY-MM-DD]
*Description:* [2–4 sentences]
*Platform:* [..]
*Type:* [Feature | Enhancement]
*Feature Category:* [..]
*Status:* [New]
*Priority:* [Medium]
*Users affected:* [.. | TBD]
*Customers requesting:* [Org A; Org B]
*Why Prioritize:* [1–2 sentences]
*Notes:* [..]
*Zoom call:* <[link]|Recording>
```

## Bug

```
:beetle: *Bug ([Severity]): [Short title]*
*Customer:* [Org]
*Date Received:* [YYYY-MM-DD]
*Description:* [..]
*Platform:* [..]
*Type:* Bug
*Status:* [New]
*Users affected:* [..]
*Customers requesting:* [..]
*Steps to Reproduce:*
1. ..
*Expected:* [..]
*Actual:* [..]
*Environment:* [.. | TBD]
*Notes:* [..]
*Zoom call:* <[link]|Recording>
```

## Duplicate (thread reply on the existing post, not a new post)

```
:repeat: *Also requested by [Org]* — _flagged for review_
*Date Received:* [..]
*What they said:* "[quote]"
*New context:* [anything not in the original post: platform, users affected, workaround, urgency | None]
*Customers requesting (now):* [Org A; Org B; Org C]
*Suggested change:* [e.g. raise severity to High because … | None]
*Zoom call:* <[link]|Recording>
```

## Needs Clarification

```
:grey_question: *Needs Clarification: [Short title]*
*Customer:* [Org]
*Date Received:* [..]
*What we heard:* "[quote]"
*Open question:* [what's unclear]
*Zoom call:* <[link]|Recording>
```
