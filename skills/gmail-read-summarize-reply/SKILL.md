---
name: gmail-read-summarize-reply
description: >
  Read, summarize, and draft replies to Gmail emails using the Gmail integration.
  Use this skill whenever the user wants to check their inbox, read emails, get a
  summary of messages, triage unread mail, respond to an email, draft a reply,
  or do anything involving Gmail — even if they phrase it casually like "what's in
  my email?", "any important emails?", "help me reply to this", or "catch me up on
  my inbox". Always activate this skill for any Gmail-related task.
compatibility:
  tools:
    - Gmail (MCP or built-in integration)
---

# Gmail — Read, Summarize & Reply Skill

A step-by-step workflow for reading emails, producing clean summaries, and
drafting context-aware replies on behalf of the user.

---

## Workflow Overview

```
1. FETCH  →  2. TRIAGE  →  3. SUMMARIZE  →  4. DRAFT REPLY  →  5. CONFIRM & SEND
```

Always follow these stages in order. Never send a reply without explicit user
confirmation.

---

## Stage 1 — Fetch Emails

### What to fetch (based on user intent)

| User says                              | What to fetch                                  |
|----------------------------------------|------------------------------------------------|
| "Check my inbox" / "Any new emails?"   | Unread emails, last 24 hours, inbox only       |
| "Catch me up" / "What did I miss?"     | Unread emails, last 48–72 hours                |
| "Read this email" + pastes content     | Use the provided content directly              |
| "Read email from [person]"             | Search by sender                               |
| "Emails about [topic]"                 | Search by subject/keyword                      |
| "Show me my emails today"              | All emails received today                      |

### Tool call guidance

- Fetch a maximum of **20 emails** at a time unless the user requests more.
- Default sort: **newest first**.
- If the inbox has more than 20 unread, note the total count and ask if they
  want to see more after the first batch.
- For a single specific email, fetch just that one.

---

## Stage 2 — Triage

Before summarizing, silently categorize each email into one of these buckets.
Do **not** show raw categories to the user — use them to determine presentation
order and to flag priority items.

| Category      | Criteria                                                         |
|---------------|------------------------------------------------------------------|
| 🔴 Urgent     | Action required today, deadlines, time-sensitive requests        |
| 🟡 Important  | Needs a response but not immediately, FYI from key contacts      |
| 🔵 Info       | Newsletters, receipts, notifications, no action needed           |
| ⚪ Junk/Promo | Marketing, spam, automated bulk mail                             |

Present urgent items first, then important, then info. Omit junk/promo unless
the user asks for them.

---

## Stage 3 — Summarize

### Single email summary

For one email, provide:

```
From:     [Sender Name] <sender@email.com>
Date:     [Day, Date at Time]
Subject:  [Subject line]

Summary:
[2–4 sentence plain-language summary of what the email says and what, if
anything, is being asked of the user.]

Action needed:  [Yes / No — and if yes, what specifically]
Deadline:       [Date/time if mentioned, otherwise "None stated"]
```

### Inbox batch summary

For multiple emails, use this format:

```
📬 Inbox Summary — [N] emails ([X] unread)

🔴 URGENT ([count])
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. [Sender] — [Subject]
   [1–2 sentence summary. Action: what's needed.]

🟡 IMPORTANT ([count])
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
2. [Sender] — [Subject]
   [1–2 sentence summary.]

🔵 INFO ([count])
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
3. [Sender] — [Subject] — [One-liner.]
4. [Sender] — [Subject] — [One-liner.]

⚪ [N] promotional / junk emails skipped.
```

### Summarization rules

- Write in plain language — no jargon unless it appears in the email.
- Never invent details not present in the email.
- If an email is very short (< 3 sentences), quote it directly instead of
  summarizing.
- For email threads, summarize the **full thread context**, not just the latest
  reply. Note how many messages are in the thread.
- Preserve key specifics: dates, amounts, names, links, and action items.
- Do not include marketing copy, boilerplate footers, or legal disclaimers in
  summaries.

---

## Stage 4 — Draft Reply

Only draft a reply when:
- The user explicitly asks to reply, OR
- The summary shows an action is required and the user confirms they want to
  respond.

### Gather context before drafting

Ask the user for any missing context:

1. **Tone** — Professional, friendly, brief, detailed? (default: match the
   tone of the original email)
2. **Key points to include** — What does the user want to say?
3. **Attachments** — Does the reply need to reference or include anything?

If the user gives a quick instruction like "say yes and that I'll follow up
Friday", draft immediately without asking for tone — infer it from the thread.

### Reply format

```
To:       [Recipient — pre-filled from original]
Subject:  Re: [Original subject — pre-filled]

---

[Draft body here]

---
```

After the draft, always ask:

> "Does this look good, or would you like any changes before I send it?"

Never skip this confirmation step.

### Reply writing rules

- **Match the register** of the original email (formal ↔ casual).
- Keep replies **concise** — say what needs to be said, nothing more.
- Always include a **greeting** and **sign-off** unless the thread is very
  informal.
- If replying to a thread, briefly acknowledge the prior context in the first
  sentence.
- Never fabricate commitments, dates, or facts — only include what the user
  confirms.
- Use the user's name in the sign-off if known.
- For complex replies (proposals, detailed answers), use short paragraphs and
  bullet points for readability.

---

## Stage 5 — Confirm & Send

**This stage must always happen before sending.**

1. Show the final draft to the user.
2. Wait for explicit approval: "send it", "looks good", "yes", etc.
3. If the user requests edits, revise and show the updated draft again.
4. Only call the send tool after approval is confirmed.
5. After sending, confirm: "Reply sent to [Name] ✓"

### Do NOT send if:
- The user hasn't explicitly approved.
- The email contains sensitive information (financial, legal, medical) and the
  user hasn't reviewed carefully — in these cases, add a reminder: "This email
  contains sensitive information — please review carefully before I send."

---

## Multi-Email Reply Session

If the user wants to reply to several emails in one session:

1. Summarize all emails first (Stage 3).
2. Ask: "Which of these would you like to reply to?"
3. Handle replies one at a time — confirm and send each before moving to the
   next.
4. Keep a running checklist visible so the user knows what's been handled.

Example checklist:
```
✅ Replied — Alice (project deadline)
✅ Replied — Bob (invoice question)
⏳ Drafting — Carol (meeting request)
⬜ Pending — Dave (contract review)
```

---

## Edge Cases

| Situation                              | How to handle                                         |
|----------------------------------------|-------------------------------------------------------|
| Email is in another language           | Summarize in English, note the original language      |
| Email has attachments                  | Note attachment names/types; don't open unless asked  |
| Email is a calendar invite             | Extract event details; ask if user wants to accept    |
| Email is a long thread (5+ messages)   | Summarize the full thread arc, then the latest ask    |
| No emails found                        | Say so clearly: "No unread emails in the last 24h"   |
| Ambiguous action required              | Flag it: "It's unclear if a reply is needed — want me to draft one anyway?" |
| User pastes raw email text             | Parse and process it exactly as a fetched email       |

---

## Privacy & Safety Rules

- Never store, log, or repeat email content beyond the current session.
- Never forward emails to third parties.
- If an email contains credentials, API keys, or passwords, do not include
  them in summaries — instead say "[credentials redacted]".
- If an email appears to be a phishing attempt, warn the user immediately:
  > "⚠️ This email has phishing indicators — I'd recommend not clicking any
  > links or replying. Want me to explain what I noticed?"

---

## Quick Reference — Common User Requests

| User says                             | Action                                              |
|---------------------------------------|-----------------------------------------------------|
| "Check my email"                      | Fetch unread → triage → batch summary               |
| "Read the email from [name]"          | Fetch by sender → single email summary              |
| "Summarize my inbox"                  | Fetch all unread → batch summary                    |
| "Reply to [name]'s email"             | Fetch → summarize → ask for reply content → draft   |
| "Just say yes to that"                | Draft a brief affirmative reply → confirm → send    |
| "Decline the meeting"                 | Draft polite decline → confirm → send               |
| "Mark as read" / "Archive it"         | Call appropriate Gmail action tool                  |
| "Any emails about [topic]?"           | Search by keyword → summarize matches               |
| "Forward to [person]"                 | Draft forward with optional note → confirm → send   |
