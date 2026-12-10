# PRD: EMI cost clarity and a refund tracker at the Pine Labs terminal

Status: draft for a portfolio project. I do not work at Pine Labs and have no access to its systems or data. It is built from public posts and pages, and the numbers are placeholders. Evidence: [what public posts say](../../research/company-studies/pinelabs-evidence.md). Sizing: [what a clear screen could be worth](../../research/company-studies/pinelabs-value.md).

## Overview

At the point of sale, show an EMI buyer the full cost before they confirm: the amount, any interest, the processing fee, GST, any discount or cashback, the total they will pay and what appears on their card statement. After a payment, give anyone whose payment hung or failed a status they can follow.

## Problem

Public posts show EMI buyers who cannot tell the cost of an EMI at a store. They describe a "no-cost" EMI where interest, a fee or GST on interest appears, an amount authorised on the card that is higher than the loan booked, and a charge of about 2% added by the store. They ask strangers online, and in at least one thread the answer was that the store sets that charge. A separate group describes a terminal that froze, a payment marked failed that was debited, and a merchant, Pine Labs and a bank each pointing to another.

I cannot say how often this happens. The sample is small, self-selected and mostly from a credit-card community. Pine Labs does not control all of it: banks, merchants and card issuers set many of the charges.

## Why it matters to the business

A media write-up of Pine Labs' September 2026 quarter says revenue grew about 24% while gross transaction value grew about 5% (my arithmetic from two articles), and that flow, affordability and online payments earn on over 29% of its DITP segment's transaction value, up from 15% a year earlier. If that reading holds, affordability products like EMI are central to growth. Trust in how they are shown matters to merchants, banks and buyers.

## Goals

1. An EMI buyer can see the total cost and its parts before confirming.
2. Fewer EMI questions and disputes per thousand sales.
3. A buyer whose payment hung can see where the case stands without calling three parties.

## Non-goals

- Changing bank or card issuer pricing.
- Telling merchants what to charge.
- Replacing the card statement.

## Users

- A shopper at a store choosing EMI.
- A merchant who wants fewer disputes and a smoother checkout.
- A bank that wants its EMI product understood.
- A support agent who gets "what was I charged" calls.

## What changes

1. A cost screen on the terminal before confirmation, and a matching line on the receipt, in plain words with the amounts. It names who charges what (bank interest, processing fee, store charge, tax).
2. A short "what you will see on your statement" line, because posts show buyers surprised by a full-amount line on the next statement.
3. For hung or failed payments, a tracker using the same case timeline as in the [Razorpay study](../../ai-products/company-studies/case_status.py): current step, who has to act, how long they have and the bank reference when there is one. A draft flow for refunds is in the prototype.

## Requirements

1. Every number on the screen comes from the bank's EMI schedule, not from a separate calculation that could disagree.
2. Mark clearly which charges the store adds.
3. A receipt that carries the same figures.
4. A tracker link or code on the slip for a failed or hung payment.
5. Works on the existing terminals, or states what it needs.

## Risks

- Banks and merchants control parts of the content, so Pine Labs may not be able to show some of it. This needs their input.
- Showing "total cost" can reduce EMI take-up. That is the purpose, but it is a trade-off the business must accept.
- RBI and card-network rules on disclosure apply. I cannot advise on them, and compliance must review.
- A screen that is wrong once is worse than none.

## Metrics

| Metric | Why |
|---|---|
| EMI questions and disputes per 1,000 sales | The headline |
| Share of EMI sales cancelled at the terminal | Shows whether clarity costs conversion |
| Time from failed payment to resolution | The tracker's measure |
| Terminal screen time per EMI sale | A guardrail on checkout friction |
| Merchant complaints about EMI | A lagging signal |

## Experiment

Show the screen at a sample of stores and compare questions, disputes and cancellations with stores that do not have it, matched by size and category. The [value model](../../research/company-studies/pinelabs-value.md) suggests the project pays only above roughly 1.8 million EMI sales a year, a figure Pine Labs can check.

## Open questions

How many EMI sales become questions or disputes? Who pays for them? Which parties would have to agree to the screen? What can legally be shown?
