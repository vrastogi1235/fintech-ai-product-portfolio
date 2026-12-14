# PRD: A status layer for limited accounts and held funds at PayPal

Status: draft for a portfolio project. I do not work at PayPal and have no access to its systems or data. It is built from public data and posts, and the numbers are placeholders. Evidence: [official complaint counts and public posts](../../research/company-studies/paypal-evidence.md). Sizing: [what a clear status could be worth](../../research/company-studies/paypal-value.md).

## Overview

When an account is limited or funds are held, show the account holder a status page: a plain category of reason, what is outstanding, who has to act, by when and what happens next, with a way to submit what is needed and to appeal. Treat suspected scam victims as a separate fast lane with its own status.

## Problem

In the CFPB's public database, funds access and account management make up 35% of 31,639 complaints against PayPal since 2022, and unauthorized transactions, fraud and scams another 31%. Complaints to the regulator rose from 4,143 in 2024 to 7,412 in 2025 and 12,869 so far in 2026. In public posts, sellers and freelancers describe a limit soon after sign-up or after a large payment and funds held for weeks or up to 180 days, with chatbot-only support.

The UK Financial Ombudsman decisions I read are informative. Of 12, four were upheld, and in each the failing was handling: funds held past the stated date, unexplained delay or poor service. Most of those not upheld found the user agreement allowed the restriction. The limit itself is often permitted. How it is handled is where customers get hurt.

I cannot say how often limits happen or why complaints rose. The CFPB's labels and public awareness could explain part of it.

## Goals

1. Anyone with a limit or a hold can see the reason category, what is outstanding, who owns the next step and the date, at any time.
2. Fewer contacts per limited account.
3. Faster time from limit to resolution, without weakening the review.
4. Less churn among limited accounts that are cleared, especially business accounts.
5. A clear route for someone who reports a scam.

## Non-goals

- Changing risk models, thresholds or decisions.
- Promising a release date PayPal does not control.
- Revealing detection signals.

## Users

- A seller or freelancer whose account was limited and who needs to know what to send.
- A payer who reports an unauthorised charge or a scam.
- A support agent who sees the same status the customer sees.

## What changes

1. A case timeline for limits and holds, using the model in [`case_status.py`](../../ai-products/company-studies/case_status.py): limited, information requested, information received, review, then restored or closed with a reason and an appeal. Each step names the owner, the time they have and a plain sentence.
2. The stated hold period shown from the first day, with a live count of days and the condition for early release. The Ombudsman decisions show that holding past the stated date is the clearest failing.
3. A scam report with a status page and a named next step, separate from account limits.
4. Business accounts first, since the [value model](../../research/company-studies/paypal-value.md) suggests the fix pays mostly where margin per account is higher.

## Requirements

1. One owner per open step, always visible.
2. A clock on every PayPal step. A step past its time escalates to a person and the account holder is told.
3. Reasons shown as general categories, never as signals.
4. A list of outstanding items and an upload route.
5. An appeal on every closing decision.
6. A live person reachable on any case past its time.

## Risks

- Transparency can help fraudsters learn how reviews work. Compliance and legal must set what is shown, and I cannot advise on it.
- The times must come from operations and must be met. Missed clocks create a new complaint.
- Regulators in several countries set rules for limits and holds that differ by market.
- A page that only says "under review" is no improvement.

## Metrics

| Metric | Why |
|---|---|
| Time from limit to resolution | Headline |
| Contacts per limited account | Shows whether the page removes repeat questions |
| Share of holds past the stated date | The clearest failing in the Ombudsman decisions |
| Churn of limited business accounts after 90 days | The business result |
| CFPB complaints about funds access, per million accounts | An external check |
| Share of reviews that end in a restore | A guardrail: the page must not push reviews to rubber-stamp |

## Experiment

Randomise newly limited business accounts into the status page or business as usual. Primary: contacts per account. Secondary: time to resolution, churn at 90 days and share held past the stated date. Stop early if the restore rate changes sharply.

## Rollout

1. Limited business accounts and funds held.
2. Scam reports.
3. Consumer account limits.

## Open questions

How many accounts are limited a year, and how are they distributed by account value? What share of holds pass their stated date? What can be shown in each market?
