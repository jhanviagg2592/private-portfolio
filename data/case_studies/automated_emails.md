---
slug: automated-emails
title: Automated Client Email Follow-Ups
subtitle: Bridging Bitrix24's missing CC field with Google Apps Script — pulling the team out of daily follow-up duty.
role: Process Coordinator @ GAA Advisory
timeline: ~2 weeks
tools: Bitrix24 (Workflows, Webhooks) · Google Apps Script · Gmail · AI-assisted code generation
domain: Client Operations / Communication Automation
hero_metrics:
  - value: "~5–8 hrs/week"
    caption: "Team time freed from daily follow-ups"
  - value: "Zero"
    caption: "Manual follow-up emails since launch"
  - value: "3 / 3"
    caption: "Follow-up categories fully automated"
metrics_note: "Estimates — based on observed team time before vs after rollout. Internal verification pending."
tags:
  - Workflow Automation
  - Bitrix24
  - Google Apps Script
  - Webhook Integration
  - Client Communications
  - AI-assisted Development
order: 2
---

## TL;DR

The team was sending the same three follow-up emails to clients every day — Payment, Preliminary Data, GST. Bitrix24's native workflow could fire emails automatically, but it didn't support a CC field, which meant losing the partner-team visibility loop. I bridged the gap with a Google Apps Script that handles CC properly, wired it to a Bitrix24 workflow webhook, and pulled the team out of daily email duty.

## The problem nobody wanted to keep doing manually

Three recurring email categories ate into the team's day:

- **Payment follow-ups** — chasing clients on overdue invoices
- **Preliminary Data requests** — collecting inputs from clients ahead of site visits
- **GST follow-ups** — verifying tax details before billing

Each one followed the same pattern: open Bitrix24, copy a template, send to the client, **CC the partner team** (Finance, Sales, or Legal depending on the email type). When someone went on leave or got busy, the chain broke. We needed full automation.

## What I tried first (and why it failed)

Bitrix24's workflow has an Email block — exactly what the doctor ordered. It supports **To, Subject, Body, automation triggers** — everything I needed for the actual send.

Everything except **CC**.

I tried to find a workaround inside Bitrix24 — adding the CC address to the To list, using BCC, putting it in a "notify" field. None of them did the right thing. The CC team needed to see they were CC'd (so they knew they were a watcher, not a primary recipient). Stuffing them into "To" broke that signal.

> The realization: I didn't need Bitrix24 to *send* the email. I just needed Bitrix24 to *trigger* the email at the right moment.

## The fix — Apps Script as the email engine

Once I separated **triggering** from **sending**, the path opened:

1. **Bitrix24 stays in charge of "when"** — workflow stage transitions still drive the timing (e.g., invoice 7 days overdue → fire the payment-reminder workflow).
2. **Google Apps Script becomes the "how"** — a small script that accepts `To`, `CC`, `Subject`, `Body`, and the email type, then sends from our designated Gmail account.
3. **Bitrix24 calls the script via webhook** — the workflow makes an HTTP request to the Apps Script endpoint with the right payload built from the deal record.
4. **Apps Script sends with proper CC** — the partner team sees they're CC'd; the client sees a clean From; everyone keeps their visibility.
5. **AI as the copilot for the script** — I used AI to generate the first version of the Apps Script (handling JSON parsing, MailApp.sendEmail with options, basic error handling), then iterated on the template logic for our three email types.

End-to-end: a stage transition in Bitrix24 fires a webhook → Apps Script picks up the payload → email goes out with the right CC → return status logs back to the CRM. No human in the loop.

## What changed

| | Before | After |
|---|---|---|
| Composition | Manual, per email | Templated, per email type |
| Daily team time | ~5–8 hrs/week across the team | ~0 |
| CC partner visibility | Inconsistent (broken when staff on leave) | 100% — always populated correctly |
| Follow-up coverage | Missed when people forgot | Triggered on every qualifying stage transition |
| Tone consistency | Variable — depended on who wrote it | Standardized templates per email type |
| Audit trail | Scattered in individual sent folders | Centralized via Apps Script logs + Bitrix24 status |

## What I learned

**Tool limits aren't always architecture walls — sometimes they're just feature gaps.** Bitrix24's "no CC" felt like a hard stop until I asked the right question: *"do I actually need Bitrix24 to send this, or just to know when to send it?"* The moment I separated the trigger from the sender, the design unblocked itself.

**Webhooks are the API of last resort.** When a tool exposes a webhook out and another tool exposes a webhook in, you can stitch almost anything together. I now look for webhooks first whenever two systems need to talk and there's no native integration.

**AI is a great copilot for languages I don't write daily.** Apps Script is JavaScript-flavored but with Google-specific APIs (MailApp, ScriptApp, etc.). Drafting the first version with AI saved me hours of API documentation reading. I kept the iteration in my own hands — AI for the boilerplate, me for the business logic.

## What I'd do differently next time

**Ship a "preview before send" mode for the first week of any new automation.** I'd have caught one template typo on day one if the script had a "log only — don't send" mode I could flip during the rollout window. I now build that switch into every email automation by default.

**Version the script in Google Drive with date-stamped backups.** Apps Script's built-in version history is fine but easy to bypass. A weekly export to a date-stamped Drive folder makes rollback trivial if a future template change breaks something.
