# PRD: Payment retry advisor

Status: draft for a portfolio project. Personas are hypothetical, not interview findings. All numbers in this repo come from a synthetic simulator.

## Overview

A service that looks at a failed payment and recommends one of four actions: retry after a delay, ask the customer to act, check payment status first, or stop. It explains each recommendation in one sentence.

## Problem

Failed payments are a mix of very different causes. A retry rule that treats them the same either wastes attempts (hard declines, funds that will not arrive for a day) or gives up too early (technical failures that clear within an hour). Public documentation backs this split: see the [failure taxonomy](../../research/payment-failure-taxonomy.md) and the [Stripe Smart Retries teardown](../../product-teardowns/stripe-smart-retries.md), which notes that retry logic is opaque and recovery claims come without a method.

## Objectives

1. Recover more payment value per failed attempt than a fixed-delay policy.
2. Cut pointless retries, especially on hard declines.
3. Make every recommendation explainable to a support agent.

## Non-goals

- Fraud detection or card-level risk scoring.
- Executing retries or touching real payment credentials.
- Real merchant data. The MVP runs on synthetic data only.

## Personas (hypothetical)

- **Payments product manager** at a merchant platform. Wants higher recovery without more customer complaints. Needs a metric that is hard to game.
- **Support lead.** Gets asked why a customer was charged twice or never retried. Needs a plain-language reason.

## User stories

- As a payments PM, I want recovery measured against a fixed-delay baseline so I can tell if the advisor adds value.
- As a support lead, I want to see why a payment was or was not retried so I can answer customers.
- As an engineer, I want one API call that returns a decision so I can plug it into a retry queue.

## Functional requirements

1. Accept a failed payment with its failure class, rail, amount and hour.
2. Return an action, a delay in minutes (when relevant) and a reason.
3. Never recommend retrying a hard decline.
4. For payments in an unknown-status state, require a status check before any retry.
5. Reject unknown failure classes with a clear error.

## Non-functional requirements

- Decision in well under a second on a laptop.
- Deterministic: same input, same output.
- Runs with no API keys and no external services.

## User flow

Failed payment arrives, advisor classifies the decision, caller schedules a retry, prompts the customer, checks status or stops, and the outcome is logged for the next evaluation.

## Acceptance criteria

- Rules are tested: hard declines return stop, unknown classes raise an error.
- Each rule's delay recovers at least 85% of the best observed delay for its class on the synthetic data.
- A backtest reports recovered value against a fixed 60-minute baseline, with an uncertainty range.

## Edge cases

- Small samples per class and delay. Cells with few attempts must not drive decisions.
- Issuer outages during the retry window.
- Unknown or missing failure class.
- Pending payments where the first charge may have succeeded.

## KPIs

North star and guardrails are defined in the [metrics tree](../metrics/payment-success-metrics-tree.md). The headline is recovered value per 1,000 failed attempts against baseline.

## Risks and assumptions

- Assumption: retry odds in the simulator reflect real structure. They do not come from real data, so results show the method works, not that the lift exists in production.
- Risk: a model trained on the same simulator will look good by construction. Mitigation: split data by time and state the limit in every result.
- Risk: retries on pending payments can double-charge. Mitigation: status check rule and a duplicate-charge guardrail.
- Risk: network limits on reattempts. Mitigation: cap retries per payment.

## MVP scope

Version 0 is a rules table, one rule per failure class, with tests. It ships first because it is the simplest thing that could work and gives a baseline for any model.

## Roadmap

1. Model that scores each delay and uses rail, amount and hour, then a time-split backtest.
2. HTTP API and a small demo page.
3. Backtest report against the fixed-delay baseline.
4. Later: outage detection, per-issuer behaviour, customer-prompt copy testing.
