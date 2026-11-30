# Classification guide

## Definitions

**Feature** — The customer wants the product to do something it can't do today.
> "We need to schedule reports to go out every Monday." (no scheduling exists)

**Enhancement** — Something exists and works as designed, but the customer wants it better, faster, more flexible, or easier.
> "The export works, but we need it to include the custom fields too."

**Bug** — Something exists and is *not* working as intended: errors, wrong data, crashes, broken UI, behavior that contradicts docs.
> "When I click export on Safari, the file is empty."

**Duplicate** — The item matches a bug or feature already posted in the Slack channel. Decided during the channel search, not from the transcript alone. A duplicate becomes a reply in the existing post's thread instead of a new post.

**Needs Clarification** — You can't responsibly tell what is being asked, which type it is, or what part of the product it concerns, and a reasonable assumption would be a guess.

## Tricky cases

- **Bug vs. Enhancement**: If the customer *expected* different behavior, ask: is the current behavior what the product is designed to do? If designed that way → Enhancement. If clearly broken (error, data loss, contradicts docs) → Bug. If you genuinely can't tell → note the assumption; if it changes routing materially, use Needs Clarification or one of your 3 questions.
- **What you see vs. what you get**: If the product shows something on screen (a column, a field, a value) and an export, report, email, print or API response leaves it out or shows it differently, treat it as a **Bug**. Users reasonably expect output to match what they see, and you can't know the omission is by design. Mention in Notes that it becomes an Enhancement if the team confirms it's intended.
- **Feature vs. Enhancement**: If it extends an existing screen/flow → Enhancement. If it's a new workflow, integration, or object → Feature.
- **Workarounds**: "We export to Excel and pivot it ourselves" is feedback — usually an Enhancement or Feature for the missing capability. Note the workaround; it's strong evidence of value.
- **Complaints without a request**: "Onboarding was confusing" — log it if it points at product behavior; Needs Clarification if you can't tie it to a specific area.
- **How-to questions** answered on the call (user didn't know a feature existed) — not a product record. Mention it in the report as a possible docs/training gap.
- **One sentence, two items**: "Export is broken and also we'd love PDF export" → one Bug + one Feature.
