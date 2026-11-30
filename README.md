# CSM Feedback Intake

**Turn your customer calls into clear bug reports and feature requests your dev team can act on, without writing them yourself.**

You had a great call. The customer told you about a bug, asked for two features, and mentioned a workaround they hate. Now it has to reach the dev team in a way they'll actually use. This skill does that part with you:

1. It reads your Zoom call (the transcript, or the recording itself if the transcript is missing).
2. It picks out every piece of product feedback the customer gave.
3. It sorts each one: **Bug, Feature, Enhancement, Duplicate,** or **Needs Clarification**.
4. It checks your feedback Slack channel, so the same request isn't posted twice.
5. It writes a short, structured post for each item, the way developers like to receive them.
6. It shows you the posts. **Nothing goes to Slack until you say yes.**

It's built for Customer Success Managers (CSMs) at small teams who want to be more involved with product, and who don't have time to write tickets after every call.

## Why I built this

*Created by Victoria Laya.*

I'm a CSM in love with product and no engineering experience. I know how hard it can be to not only communicate with the dev team in a way that benefits everyone involved, but to create a lasting relationship with the team that will make your customers succeed.

Customers tell me things on every call that our developers need to hear: bugs, ideas, workarounds they've invented. But by the time I'd written it all up, the details were fuzzy, and my notes didn't look anything like what the dev team needed. I built this so that what customers say reaches the people who build the product quickly, accurately, and in a format developers trust, and so CSMs like me can be real partners to our product team instead of a forwarding service.

---

## What it will and won't do

**It will:**
- Quote the customer's own words, with the time in the call, so developers can hear it themselves.
- Write "TBD" for anything the customer didn't say, rather than guessing.
- Add a customer to an existing post's thread when they ask for something already reported, so the dev team sees how many customers want it.
- Note anything your team promised on the call ("coming by end of year"), because developers need to know about commitments.
- Suggest one question to ask the customer next time, to fill the biggest gap.

**It won't:**
- Make up dates, customer names, numbers of users, revenue, or technical details.
- Post anything without showing you first.
- Change existing posts. It adds replies in their threads instead.
- Replace your judgement. It will sometimes call something a Bug that your team sees as an Enhancement, or miss a duplicate that was worded very differently. That's why you review before posting.

---

## Before you start (one-time setup, about 15 minutes)

You need four things.

### 1. The Claude desktop app, with skills turned on
This skill is made for the **Claude desktop app** (Mac or Windows). Skills must be enabled for your account. If you're on a team plan and don't see skills, ask whoever manages Claude for your company.

### 2. Zoom and Slack connected to Claude
In Claude's settings, open **Connectors** and connect:
- **Zoom**: so Claude can find your recordings and transcripts.
- **Slack**: so Claude can read your feedback channel and post to it.

Use your own work accounts. Claude can only see what you can see.

### 3. A Slack channel for feedback
Pick (or create) one channel where bugs and feature requests go, e.g. `#product-feedback`. **Join it yourself**: Claude can't read or post to a channel you're not in. Agree with your dev team that this channel is where requests live. The skill works best when everyone posts there in the same format.

### 4. Zoom cloud recording with transcripts
In Zoom settings, turn on **Cloud recording** and **Create audio transcript**. Then remember to press Record on customer calls (and tell the customer you're recording).

### Install the skill
1. **Turn on file creation.** In the Claude desktop app, open **Settings → Capabilities** and switch on **Code execution and file creation** (in newer versions it's called **Create and edit files**). Skills don't work without it. On a company Team or Enterprise plan you won't see this switch: ask whoever manages Claude at your company to turn it on.
2. **Download the skill.** On this GitHub page, click the green **Code** button, then **Download ZIP**. Keep the ZIP file; you don't need to open it.
3. **Upload it.** In Claude, go to **Customize → Skills**, click the **+** button, choose **Create skill**, then **Upload a skill**, and select the ZIP you downloaded.
4. **Check it's on.** The skill appears in your skills list with a switch next to it. Make sure the switch is on.
5. **Test it.** In a new chat, ask *"What does the csm-feedback-intake skill do?"*

If you can't find the Skills section or it's greyed out, file creation from step 1 is off. The official guide, with screenshots, is Anthropic's [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Answer the setup questions
The first time you use it, Claude asks a few questions and saves your answers so it doesn't ask again:
- **Which Slack channel?**
- **Which platforms does your product run on?** (e.g. Web, iOS, Android)
- **Which feature areas does your team use?** (e.g. Reporting, Notifications, Scheduling). If you don't have a list, say so: Claude will suggest areas as they come up and ask before adding each one.
- **Show posts before sending?** (Strongly recommended: yes.)

If Claude gives you a short block of your settings and asks you to keep it, the easiest place is a **Claude Project**: create a project (e.g. "Customer feedback"), paste the block into the project's instructions, and start your feedback chats inside that project.

### Optional: transcribing calls yourself
Sometimes Zoom's transcript is empty or cut short. The skill can then transcribe the recording **on your own computer**, so the audio never goes to an outside service.
- This only works in the desktop app's **Code** tab, because Claude needs to run transcription software on your computer. In a regular chat, paste your notes instead.
- It needs Python on your computer (Macs usually have it) and a one-time download of about 650 MB. Claude walks you through it and asks permission first.
- You can skip this entirely and paste your notes whenever a transcript is missing.

---

## Using it

### 1. Ask Claude
Just say what you want, in your own words. For example:

> "Log the feedback from my Zoom call with Acme yesterday."

> "Here's the recording link from my Riverside Players walkthrough, can you send the feature requests to the devs?"

> "These are my notes from a call with Globex, post anything the dev team should know." *(then paste your notes)*

A Zoom share link works. If Claude can't tell which call it is, it lists your recent calls and asks you to pick one. **Never paste a recording passcode into a Slack post**; Claude won't either.

### 2. Wait a minute or two
Claude reads the call and checks the Slack channel. For a 30–60 minute call this usually takes one to three minutes. If it has to transcribe the audio itself, add about five minutes.

### 3. Answer up to three questions
Claude only asks when it truly can't tell something, like which tool a customer meant by "our other tool". Otherwise it makes a sensible assumption and tells you what it assumed. If you don't know an answer, say so: it uses "TBD".

### 4. Review the drafts
You get a short summary for each item, like this:

> **Feature: Volunteer shift sign-up**
> Priority: Medium · Draft: new post · Duplicate warning: none
> Missing info: platform unknown. Next time ask: how many volunteer slots a typical show needs.

Read them the way you'd read an email before sending:
- **Is the type right?** Bug means "it's broken". Feature means "it doesn't exist". Enhancement means "it exists but could be better".
- **Did it capture what the customer meant?**
- **Is anything confidential?** Pricing, other customers' names, things said off the record. Ask Claude to remove them.

Ask for any change in plain words: "Make the first one High priority" or "Drop the third one, that was a joke."

### 5. Say "post them"
Claude posts to Slack and gives you a link to each post. Duplicates go as a reply in the thread of the existing post, not as a new post.

---

## What a post looks like

> 🐞 **Bug (Medium): "Export CSV" downloads an empty file in Safari**
> **Customer:** Acme Logistics · **Date Received:** 2026-11-24 · **Platform:** Web
> **Description:** Dispatchers clicking Export CSV in Safari get a file with only the header row. Works in Chrome. *"The file downloads but it's empty."*
> **Steps to Reproduce:** 1. Open Shipments in Safari 2. Click Export CSV 3. Open the file
> **Expected:** shipment rows · **Actual:** header row only
> **Users affected:** 12 dispatchers · **Notes:** workaround is Chrome; started about a week ago
> **Zoom call:** Recording

Feature posts include a **Why Prioritize** line: one or two sentences on why it matters to the customer, in their words.

---

## Tips for better results

- **Name the customer and the date** when you ask. It saves a round of questions.
- **On the call, ask the follow-ups developers need:** Which device or browser? Does it happen every time? How many people does this affect? What do you do instead today? The skill suggests the most useful one after each call.
- **Keep the channel tidy.** One post per request, discussion in threads. That's what makes duplicate-checking work.
- **Read before you post.** It's good, not perfect.

## Privacy

- Claude uses your own Zoom and Slack access. It can't see anything you can't.
- Call recordings are only downloaded (to your computer) if the transcript is missing, and only after you agree.
- Posts include customer quotes. Make sure your feedback channel is one where that's appropriate.

## Troubleshooting

| What happened | What to do |
|---|---|
| "Channel not found" | Join the Slack channel yourself, then try again. Check you're connected to the right Slack workspace. |
| Claude can't find the call | Give the customer name and date, or the meeting title. Share links don't always say which meeting they belong to. |
| Transcript is almost empty | Zoom may not have transcribed it. Claude offers to transcribe the recording on your computer, or you can paste notes. |
| Claude says part of the recording is silent | The audio dropped out during the call (muted mic, wrong audio device). Paste your notes for that part. |
| A duplicate was missed | Tell Claude which post it matches; it will move the item into that thread. |

---

## For maintainers

| File | Purpose |
|---|---|
| `SKILL.md` | The step-by-step workflow Claude follows |
| `references/classification-guide.md` | How Bug / Feature / Enhancement / Duplicate are decided |
| `references/field-definitions.md` | Every field, the defaults, and the bug severity scale |
| `references/slack-template.md` | Slack post formats |
| `references/config.example.md` | The settings file Claude fills in on first use |
| `scripts/transcribe.py` | Local transcription of a recording (needs `pip install faster-whisper`) |
| `evals/` | Test cases. Run with `claude plugin eval .` |

Your own `config.md` is excluded from git, so your channel and settings stay private.

## License

MIT: free to use, change and share, including at your company. See [LICENSE](LICENSE).
