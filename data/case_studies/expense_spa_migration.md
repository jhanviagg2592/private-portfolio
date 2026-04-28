---
slug: expense-spa-migration
title: Migrating Expense Reports from Feed Workflow to SPA
subtitle: An architecture-first move — pick the workflow type that gives you the dashboard for free.
role: Process Coordinator @ GAA Advisory
timeline: ~2 weeks (incl. failed attempts and AI-assisted debug)
tools: Bitrix24 (Feed Workflow, SPA, BI Builder, Workflow Designer) · AI-assisted debugging
domain: Platform Architecture / BI & Analytics
hero_metrics:
  - value: "Feed → SPA"
    caption: "Workflow architecture upgraded for analytics"
  - value: "100%"
    caption: "Historical records migrated with data integrity verified"
  - value: "Auto-generated"
    caption: "Dashboard via Bitrix24's native SPA analytics — zero charts hand-built"
metrics_note: "Migration verified by row-count match and sample-record field-by-field comparison. Production analytics live in Bitrix24."
tags:
  - Workflow Migration
  - Bitrix24 SPA
  - Bitrix24 BI Builder
  - Data Integrity
  - Platform Architecture
  - AI-assisted Debugging
order: 3
---

## TL;DR

The team wanted an Expense Report dashboard. The expense data lived in a Bitrix24 **Feed workflow**, which doesn't expose its records to Bitrix24's analytics layer. **SPA workflows do.** So instead of building a dashboard from scratch on top of Feed, I migrated the whole Expense workflow from Feed to SPA — and Bitrix24's BI Builder generated the dashboard for free. The migration rule failed 5–6 times with the same symptom; an AI-assisted debug spotted the configuration error; data flowed cleanly; the dashboard built itself.

## The problem nobody wanted to keep solving manually

The team needed visibility on expense reports — total spend by category, by employee, by month, with filters for status and date range. Finance and the CRM team were each pulling their own ad-hoc views. Building a custom dashboard manually meant defining every chart, every filter, every metric — then maintaining it forever.

The expense data already existed — it lived in a **Feed workflow**, the Bitrix24 workflow type optimized for activity-stream-style records. Feed is excellent for "X happened, Y happened" event logs. But Feed records don't surface to Bitrix24's analytics layer.

**SPA workflows do.** Once a record sits in an SPA, Bitrix24's BI Builder treats it as a structured analytics-eligible source — and offers automatic dashboard generation: chart types, filters, drill-downs, all built from the SPA's fields without writing a single chart definition.

So the real question wasn't *"how do I build this dashboard?"* It was *"do I build the dashboard the hard way, or change where the data lives so the dashboard builds itself?"*

I picked option two.

## What I tried first (and why it failed)

The migration plan was simple in principle:

1. Build a new SPA mirroring the Feed workflow's schema (employee, category, amount, date, status, attachments).
2. Add a **Create SPA record** automation rule on the Feed workflow that fires on the existing records.
3. Map every Feed field to its SPA equivalent.
4. Run, verify, retire the Feed.

I ran this 5 or 6 times. Every attempt the rule status said *"executed"* — but the target SPA stayed empty.

I changed the trigger conditions. Same symptom.
I rebuilt the field mapping from scratch. Same symptom.
I switched the rule from "fire always" to "fire on stage transition." Same symptom.
I tried it on a single test record. Same symptom.

By attempt 6 I was second-guessing the platform itself.

> When you've tried 5 things and they all fail the same way, you've stopped seeing the problem clearly.

## The breakthrough — AI as a debugger

I described the entire setup to an AI model — the Feed workflow's schema, the SPA's schema, the automation rule's configuration, the failure mode. The AI asked back the right clarifying questions and spotted a specific configuration error in how the rule was set up to bind the source record's data to the new SPA record's fields. The kind of subtle config mistake that's invisible after you've stared at the same screen six times.

I made the correction, re-ran the rule, and watched records appear in the SPA in real time.

**AI's lack of context fatigue is its superpower.** I had 6 failed attempts loaded into my head; the AI had none. It saw the configuration cleanly.

## The migration

Once the rule worked, the rest was disciplined execution:

1. **Mirrored the schema** — built the SPA with every field the Feed had (employee, category, amount, date, status, attachments, notes).
2. **Migrated all historical records** — the corrected automation rule pulled every existing Feed record into the SPA.
3. **Validated row counts** — confirmed the SPA had the same number of records as the Feed.
4. **Sampled field-by-field** — picked random records and compared every field across Feed and SPA. All matched.
5. **Retired the Feed workflow** for new submissions; SPA became the system of record.

## The dashboard (the free part)

Once Expense lived in an SPA, I opened Bitrix24's BI Builder. The SPA was already listed as an analytics-eligible source. Within an hour the dashboard had:

- Total expense by category (pie + bar)
- Spend trend by month
- Per-employee spend with drill-down
- Status filters (pending / approved / reimbursed)
- Date-range filtering
- Every slice-and-dice option the team had asked for

I did not write a single chart definition. The platform did.

## What changed

| | Before | After |
|---|---|---|
| Expense data location | Feed workflow | SPA workflow |
| Analytics eligibility | Not exposed to BI Builder | Native analytics source |
| Dashboard | None — manual reporting on request | Live, auto-generated, self-serve |
| Time to build dashboard | Weeks (estimate) — chart-by-chart | ~1 hour using BI Builder defaults |
| Schema-change resilience | Manual chart updates needed | Auto-reflected in dashboard |
| Audit trail | Feed activity stream | Structured SPA records + BI Builder logs |

## What I learned

**Pick the workflow type that compounds.** Feed and SPA do similar things on the surface, but only SPA feeds Bitrix24's analytics layer. That single architectural decision compounds for every future analytics need on the same data — not just this dashboard, but the next one and the one after that.

**AI debugs better than I do after 5 failed attempts.** When you've tried five things and they all fail the same way, your model of the problem is wrong somewhere — and you can't see it. AI doesn't carry your assumptions. I now reach for it earlier in any debugging cycle, not as a last resort.

**A failed migration is much worse than a slow one.** Row-count match plus field-by-field sample inspection is now my default closeout for any data move. Thirty minutes of validation beats three days of finding a corrupted dataset later.

## What I'd do differently next time

**Build the validation report into the migration rule itself.** A simple "records-migrated count" + "sum of amounts" comparison logged at each rule execution would catch any future drift on day one without manual inspection.

**Document the platform-specific tribal knowledge.** *"SPA records flow to BI Builder; Feed records don't"* belongs in a team wiki, not just my head. The next person who needs an analytics-eligible workflow shouldn't have to discover this the hard way.
