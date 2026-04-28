---
slug: invoice-followup
title: Tiered Invoice Follow-Up Automation
subtitle: Building a self-escalating reminder engine on Bitrix24 — without rebuilding the tool.
role: Process Coordinator @ GAA Advisory
timeline: ~3 weeks
tools: Bitrix24 — CRM, Workflows, SPA, Calculation Blocks
domain: Finance / Accounts Receivable
hero_metrics:
  - value: "~7 hrs/week"
    caption: "Saved across the Finance team"
  - value: "Zero"
    caption: "Missed reminders since launch"
  - value: "3 → 1"
    caption: "Manual workflows consolidated"
metrics_note: "Estimates — Finance verification of DSO impact pending. Numbers will be updated to verified figures once the team shares post-rollout actuals."
tags:
  - Workflow Design
  - Process Automation
  - Bitrix24
  - CRM Operations
  - AR / Finance Ops
  - Conditional Logic
featured: true
order: 1
---

## TL;DR

Our Finance team was tracking invoice follow-ups in spreadsheets. The cadence policy needed reminders to *speed up* as invoices aged — but Bitrix24's native automation only supports one fixed pause interval per workflow. I designed a workaround using calculation blocks plus a CRM-entity self-loop, and replaced three manual processes with a single self-escalating engine.

## The problem nobody wanted to keep solving manually

Most invoices get paid on time. The painful ones get older — and as they age, the cost of forgetting them goes up.

Our Finance policy was simple in plain English:

- **0–45 days overdue** → nudge every **3 days**
- **45–90 days** → nudge every **2 days**
- **90+ days** → nudge every **day**

In Bitrix24, this turned out to be unexpectedly hard. The pause rule that drives recurring automations runs on a **single fixed interval**. You can set it to 3 days. Or 2. Or 1. But not all three, conditional on how old the invoice is.

So I had two options:

1. Maintain three parallel workflows and hand-toss invoices between them as they aged, or
2. Make Bitrix24 do something it wasn't really designed to do.

I picked option two.

## What I tried first (and why it failed)

My first attempt was the obvious one: chain three pause rules back-to-back — pause 3 days × 15 cycles, then pause 2 days × 22 cycles, then pause 1 day × N cycles.

It looked clean on paper. In practice, Bitrix24 ran the first pause loop, then the second, then the third — but never **re-checked which phase the invoice was actually in**. An invoice that hit Day 50 but had been sitting in the 0–45 chain since Day 0 kept getting nudged on the 3-day cadence forever.

> The realization: I didn't need a workflow that *followed* the policy. I needed a workflow that *re-asked the question on every cycle.*

## The fix — treat the invoice itself as memory

Instead of asking the workflow to remember which phase to use, I let the **invoice answer the question on every loop**.

The five moves:

1. **Stored the invoice issue-date** as a custom CRM field on every invoice record.
2. **Calculated `days_elapsed`** at the top of each loop using a Bitrix24 math block: `today − issue_date`.
3. **Branched conditionally** on `days_elapsed`: `<45` → 3-day pause + soft-tone reminder; `45–90` → 2-day pause + medium-tone reminder; `≥90` → 1-day pause + critical-tone reminder.
4. **Looped back** via a CRM-entity reference. Each new cycle recalculates aging — so as the invoice naturally crosses a threshold, the cadence automatically tightens. No human in the loop.
5. **Stop condition** tied to the `payment_received` stage. The moment Finance marks the invoice paid, the loop dies. No runaway reminders.

> One workflow, with no human ever scheduling the next reminder.

## What changed

|  | Before | After |
|---|---|---|
| Tracking method | Spreadsheet, manual | Self-driving Bitrix24 workflow |
| Finance scheduling time | ~7 hrs/week | ~0 |
| Missed reminders on aged invoices | Periodic gaps (leaves, holidays) | Zero misses since deployment |
| Number of processes | 3 parallel manual flows | 1 unified workflow |
| Reminder dispatch lag | 1–4 days (manual) | Same-day / next-day (automated) |
| Tone across follow-ups | Inconsistent | Stage-appropriate templates |

## What I learned

**Tool limits aren't business limits.** Bitrix24's fixed pause felt like a wall until I stopped fighting it and started routing around it. The most useful question wasn't *"how do I make this rule dynamic?"* — it was *"what does the rule actually do, and what can I put around it?"*

**State belongs on the entity, not in the workflow.** The moment I let the invoice answer *"what phase am I in?"* instead of forcing the workflow to track it, the design got an order of magnitude simpler. I now reach for this pattern by default whenever a workflow needs to behave differently across time.

**Stop conditions matter as much as start conditions.** I almost forgot the `payment_received` exit — without it, every paid invoice would have continued nudging forever. Reviewing exit logic on every workflow I build is now a default checklist item.

## What I'd do differently next time

**Baseline before shipping.** I didn't capture the pre-launch DSO (Days Sales Outstanding) or 90+ day overdue ratio, so I can't quote a clean financial-recovery number. I now baseline AR-aging metrics *before* deploying any AR workflow — even when the qualitative win is obvious.

**Loop in Sales earlier.** The current engine only nudges Finance. A 30-day-overdue alert to the **original deal owner in Sales** would shorten resolution further — clients respond faster when the relationship-holder pings them. That's the v2.
