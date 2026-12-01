# Experiment plan: advisor-chosen retry timing vs fixed timing

## Question

Does choosing retry timing by failure class recover more payment value than retrying every failure after a fixed delay?

## Hypothesis

For failures where waiting helps (insufficient funds, technical, soft declines), class-aware timing recovers more value than a single fixed delay, and avoiding retries on hard declines costs nothing in recovered value.

## Design

| Item | Choice |
|---|---|
| Unit | One failed payment attempt |
| Randomisation | Each eligible failure is assigned to an arm when it fails |
| Control | Fixed delay of 60 minutes for every failure class |
| Treatment | Advisor decision: retry now, wait, ask the customer, or do not retry |
| Excluded | Pending payments with unknown status (handled by a separate status-check rule) |
| Duration | Until the planned sample is reached, no peeking at results to stop early |

## Primary metric

Recovered payment value per 1,000 failed attempts. See the [metrics tree](../metrics/payment-success-metrics-tree.md).

## Guardrails

- Duplicate charge rate must not rise.
- Retries per payment stay under the configured cap.
- Median time to final outcome does not worsen beyond a limit agreed in advance.

## Sample size (illustrative)

For a two-arm comparison of recovery rates, the usual estimate is n per arm = 2 x (1.96 + 0.84)^2 x p(1 - p) / d^2, for 5% significance and 80% power.

If the control recovers 25% and the smallest difference worth detecting is 3 percentage points, that gives about 3,300 failed attempts per arm. Both inputs are assumptions I picked to show the method. A real test would use the merchant's own baseline.

## Segment cuts, planned in advance

- Rail (card, UPI)
- Failure class
- Amount band
- Issuer, to check that one outage does not drive the result

I would report segment results as exploratory and not use them to declare a winner.

## Decision rule

- Ship if the primary metric improves with a confidence interval above zero and no guardrail breaks.
- Do not ship if a guardrail breaks, even when the primary metric improves.
- If the result is flat, keep the simpler fixed policy.

## Risks

- Novelty: customers who just failed may behave differently during a test.
- Interference: retries share issuer limits, so heavy retrying in one arm can affect the other.
- Issuer outages inside the test window add noise. Log outage periods and report with and without them.

## What this repo can and cannot show

The simulator already contains randomly assigned retry delays, so I can run an offline version of this analysis. That tests the method, not the real world. The result would describe the simulator's assumptions only.
