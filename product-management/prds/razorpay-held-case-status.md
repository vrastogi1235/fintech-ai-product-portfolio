# PRD: A status layer for held Razorpay cases

Status: draft for a portfolio project. I do not work at Razorpay and have no access to its systems or data. Everything below is built from public posts and public pages, and the numbers are placeholders. Evidence: [what public posts say](../../research/company-studies/razorpay-evidence.md). Sizing: [what a clear status could be worth](../../research/company-studies/razorpay-value.md).

## Overview

When a merchant's settlements are held or an account is blocked, show the merchant a status page that says why in general terms, what is outstanding, who has to act, by when and what happens next. Later, give a payer whose refund is in flight the same kind of tracker.

## Problem

In public posts, merchants describe settlements held for weeks for a compliance review. They answer long lists of questions, supply documents and sometimes host a physical visit, and still cannot find out what is outstanding or when the review ends. Their tickets get template replies and escalations go nowhere. Payers describe a refund or a failed-but-debited payment stuck between the merchant, the gateway and their bank, and do not know whom to contact. The posts say support and communication come up more than any single product failure: 32% of the 82-post Razorpay sample mention it.

This is a view of public posts, not a count of Razorpay's cases. The review itself may be needed and fair. The gap is the customer's visibility.

## Goals

1. A merchant with a held case can see the current step, who owns it and the next date at any time.
2. Fewer repeat tickets per held case.
3. Faster time from hold to resolution, without weakening the review.
4. Less churn among held merchants who are eventually cleared.

## Non-goals

- Changing risk rules, thresholds or decisions.
- Promising a release date for a review the company does not control.
- Revealing fraud signals or detection thresholds.

## Users

- A small online seller whose settlements are held and who needs to know what to send.
- A payer waiting for a refund who does not know whom to ask.
- A support agent who today answers the same "where is my money" question repeatedly.

## What the customer sees

A timeline of the case. Each step names who has to act (the company, the customer or a third party such as a partner bank), the time that party has, and a plain sentence for the current state. Closing states explain the outcome and how to appeal. A prototype of the model is in [`case_status.py`](../../ai-products/company-studies/case_status.py), with a draft flow for a held settlement: flagged, information requested, information received, verification, decision, then released or closed with a reason.

## Requirements

1. One owner per open step, always shown.
2. A clock on every company or third-party step. A step past its time escalates to a person and tells the customer.
3. A list of what is outstanding, in plain words, with a way to upload it.
4. The reason shown as a general category, not as a signal or rule.
5. An appeal route on every closing decision.
6. For payers, a refund tracker with the bank reference once one exists.
7. Support agents see the same timeline the customer sees.

## Risks

- Too much transparency can help bad actors learn how reviews work. Reasons stay general, and compliance must review what is shown. This needs legal and compliance input I cannot provide.
- Service-level times that are never met create a new complaint. The times in the prototype are placeholders and must come from operations.
- A status page that only repeats "under review" would be worse than none.
- Some holds are requested by a partner bank. The status must say so without misleading.

## Metrics

| Metric | Why |
|---|---|
| Time from hold to resolution | The headline |
| Tickets per held case | Shows whether the page removes repeat questions |
| Share of steps past their time | Shows whether the clocks are honest |
| Churn of held merchants after 90 days | The business result |
| Share of cases cleared after review | A guardrail: the page must not push reviews to rubber-stamp |

## Experiment

Randomise newly held merchants into the status page or business as usual. Primary measure: tickets per case. Secondary: time to resolution and churn at 90 days. Stop early if the share of cases cleared after review changes sharply, because that would mean the review changed. [A value model](../../research/company-studies/razorpay-value.md) suggests the project pays for itself only above a certain number of held merchants a year, which Razorpay can check against its own figures.

## Rollout

1. Merchant status page for settlement holds.
2. Payer refund tracker.
3. The same layer for account suspensions and disputes.

## Open questions

What share of holds are requested by partner banks? What can legally be shown during a review? How many held merchants leave, compared with similar merchants who were not held?
