# PRD: choosing a model tier for a support assistant

Status: draft for a portfolio project. The company is fictional and every business number is an assumption. Token prices are real and come from [Anthropic's pricing page](https://platform.claude.com/docs/en/about-claude/pricing) as read on 2026-12-03. Background: [what an LLM feature costs to run](../../research/llm-cost-drivers.md).

## Overview

A payments company wants an assistant that answers support tickets. The product decision is which model tier answers which ticket, when to hand a ticket to a person, and what that costs per thousand tickets. This PRD frames the decision and the analysis that supports it.

## Problem

Model tiers differ by up to 20 times in price per ticket, so the instinct is to pick the cheapest one that looks good in a demo. But a wrong answer that reaches a customer costs far more than the tokens spent producing it. A team that decides on token price alone may lose money, and a team that always picks the strongest model may spend more than it needs to. Nobody has measured the trade-off for their own tickets, and the right answer depends on numbers they have to supply.

## Objectives

1. Show cost per 1,000 tickets, the share answered correctly and the share sent to a person, for each routing policy.
2. Show how the best policy changes when the inputs change: token prices, the cost of a wrong answer, the cost of a human, and how good the cheap tier is.
3. Give the product team a rule they can recompute with their own numbers.

## Non-goals

- Measuring any real model's quality or latency. Both are assumptions here.
- Choosing a vendor. Only one vendor's prices are used, as an example.
- Building the support assistant itself. See the [support agent project](../../case-studies/support-agent-evaluation.md).

## Users (hypothetical)

- Product manager who has to pick a model tier and defend the choice to finance.
- Support operations lead who wants to know how many tickets a person will still handle.

## Policies compared

1. Always use one tier (four policies).
2. Route by estimated difficulty: easy tickets to the cheap tier, harder ones to a stronger tier.
3. Route by estimated difficulty, and send the hardest tickets to a person.

## Decision metric

Expected total cost per 1,000 tickets: model spend, plus the cost of wrong answers that reach customers, plus the cost of tickets handled by a person. Quality is reported next to it so cost is never read alone.

## Requirements

1. Tickets are simulated with a difficulty, token counts and a noisy difficulty estimate that a router can see.
2. Cost uses the real price table and supports a price multiplier.
3. All policies run on the same tickets, so differences are not luck of the draw.
4. A sensitivity analysis varies each assumption and reports where the best policy changes.
5. Every result states which numbers are real and which are assumed.

## Acceptance criteria

- Cost arithmetic is tested against the listed prices.
- Policies are tested on small fixed cases where the right answer can be worked out by hand.
- The write-up names a recommendation under the base assumptions and says what would change it.

## Risks and assumptions

- Assumption: quality rises smoothly with tier and falls smoothly with difficulty. Real models differ by task.
- Assumption: a router can estimate difficulty with some noise. Real routers can be much worse.
- Assumption: prices stay as read. They will change.
- Risk: invented business costs drive the answer. Mitigation: the sensitivity analysis shows how much.
- Risk: readers take the base case as a finding. Mitigation: every table says "assumed".

## MVP scope

The simulator, the cost function, the policies, a backtest and a sensitivity analysis.

## Later

- Replace assumed quality with measured quality from the support agent evaluation harness.
- Add latency as a constraint, not only a reported number.
- Add the cache write cost and batch pricing.
