# PRD: Dispute evidence copilot

Status: draft for a portfolio project. Personas are hypothetical. All numbers in this repo come from a synthetic simulator. Background: [dispute research](../../research/dispute-lifecycle.md) and the [dispute flow teardown](../../product-teardowns/stripe-dispute-flow.md).

## Overview

A tool that looks at a card dispute before the merchant responds and answers three questions: should we contest it, what evidence is missing, and is it worth the fees?

## Problem

On Stripe, the merchant gets one evidence submission with no edits afterwards, 7 to 21 days to respond, and pays a fee on every dispute (US: $15 received, plus $15 more if contested, returned on a win). A merchant who submits a thin package loses a case that complete evidence might have won. A merchant who contests every small dispute can spend more than the order was worth. Neither decision has much support in the pages I read.

## Objectives

1. Help merchants contest the disputes worth contesting and accept the rest.
2. Show which missing evidence would change the odds most, before the one-shot submission.
3. Make every recommendation explainable in plain language.

## Non-goals

- Submitting evidence or touching a payment processor.
- Legal advice or any claim about card network rules. The evidence checklists here are illustrative.
- Real merchant data. The MVP runs on synthetic disputes only.

## Personas (hypothetical)

- **Merchant owner at a small online shop.** A few disputes a month. Does not know which reason codes matter.
- **Risk or finance lead at a mid-size merchant.** Dozens of disputes a month. Needs a clear rule for contest versus accept.

## User stories

- As a merchant, I want to know whether contesting a $40 dispute can pay off after fees.
- As a finance lead, I want to see which missing evidence would raise the odds most.
- As a merchant, I want a warning that submission is final before I send a thin package.

## Functional requirements

1. Accept a dispute: reason family, amount, and the evidence already on hand.
2. Estimate the chance of winning.
3. Compare that chance with the break-even chance implied by the fees, and recommend contest, accept, or gather evidence first.
4. List the missing evidence items with the odds each would give if added.
5. Reject unknown reasons and unknown evidence items with a clear error.

## Decision rule

Accepting costs the amount plus the received fee. Contesting costs the received fee, and on a loss also the amount and the countered fee. Contesting beats accepting when the win probability exceeds fee_countered / (amount + fee_countered). For a $60 dispute with a $15 countered fee that is 20%.

This ignores staff time. A real version would add an effort cost per contested dispute.

## Non-functional requirements

- Runs with no API keys and no external services.
- Deterministic for the same input and training data.
- Response well under a second on a laptop.

## Acceptance criteria

- Break-even formula is tested.
- Tiny disputes with no evidence get an accept recommendation. Large disputes with full evidence get contest.
- A backtest compares the copilot with contest-everything and accept-everything on held-out disputes, with an interval.

## Edge cases

- Evidence item that does not belong to the reason family.
- Amounts too small for any contest to pay.
- Disputes where gathering evidence could change the answer (the copilot says gather first).
- Evidence that is present but weak, which the simulator cannot represent.

## KPIs

Headline: net loss per 100 disputes (amounts lost plus fees) against the contest-everything baseline. Guardrails: share of wins missed by accepting, and share of contests that lose.

## Risks and assumptions

- Assumption: the simulator's win odds and checklists are plausible. They are mine, not measured, so results show the method works and not that the savings exist.
- Risk: in real data you only observe outcomes for disputes that were contested. Learning from that alone biases the model toward cases merchants already thought were winnable. Mitigation: state it, and propose a small randomised contest rate in a real pilot.
- Risk: advice to skip a contest may be wrong for amounts near break-even. Mitigation: show the probability and the break-even next to the recommendation.

## MVP scope

Synthetic disputes, a model that estimates win odds from reason, amount and evidence, the break-even rule, ranked missing evidence, a small API and demo page, and a backtest.

## Roadmap

1. Deadline queue that ranks open disputes by days left and value.
2. Evidence quality, not only presence.
3. Per-reason-code learning from the merchant's own outcomes.
4. A pilot with real merchants and a randomised contest rate to remove selection bias.
