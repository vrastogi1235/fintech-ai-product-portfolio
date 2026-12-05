# Case study: a payment retry advisor, built on synthetic data

## The problem

When a payment fails, most systems retry on a fixed schedule. But failures have different causes. A technical error often clears within the hour, insufficient funds usually needs a day, and a hard decline will never recover. One schedule is wrong for most of them.

Research behind this: [failure taxonomy](../research/payment-failure-taxonomy.md), [Stripe Smart Retries teardown](../product-teardowns/stripe-smart-retries.md), and the [PRD](../product-management/prds/retry-advisor.md).

## What I built

1. A [simulator](../ai-products/retry-advisor/generate.py) producing 50,000 attempts with a logged retry at a randomly assigned delay for every failure.
2. An [analysis](../research/failure-analysis.md) of recovery by failure class and delay.
3. Rules v0: one rule per class, with tests.
4. Model v1: a logistic regression that scores every delay and decides when to stop.
5. An API and a small demo page.
6. A backtest against a fixed 60-minute policy.

## Result

Backtest on 200,000 simulated attempts: trained on the earlier 70% of failures, scored on the later 30% (4,772 failures). Delays were assigned at random in the logs, so a policy is scored on the rows where its choice matches the logged delay.

| Policy | Recovered INR per 1,000 failures | Difference vs baseline (95% range) | Retries per 1,000 | Retries on hard declines |
|---|---|---|---|---|
| Fixed 60 min for everything | 241,816 | baseline | 1,000 | 461 |
| Rules v0 | 284,710 | +14,235 to +74,533 | 903 | 0 |
| Model v1 | 343,692 | +38,459 to +186,852 | 903 | 0 |

Model v1 minus Rules v0 is +58,982, with a 95% range of -4,358 to +129,347.

## How to read it

- Both policies beat fixed timing, and the ranges stay above zero. About 10% fewer retries, none of them on hard declines.
- The model's edge over the rules is not established. The range includes zero. In practice the two differ on one main point: technical failures wait 360 minutes in the model and 60 in the rules.
- This is a simulator. I wrote the recovery odds, then trained a model on them, so a gain was always likely. What the project shows is the method: randomised delays, a time-ordered split, an interval and a comparison to a simple baseline. It says nothing about real payment networks.

## Decisions and what I learned

1. Rules first. A rules table is the baseline any model has to beat, and it turned out to capture most of the gain.
2. A silent failure caught by the backtest. With scikit-learn's default regularisation, the model kept retrying hard declines on a smaller training set. The unit tests passed. The backtest showed 117 retries on hard declines among 1,211 held-out failures. Loosening the regularisation fixed it. Lesson: test the decision you care about on held-out data, not only that the code runs.
3. Too little data hides everything. On 50,000 attempts the ranges were too wide to separate any policy. I raised it to 200,000.
4. Waiting has a cost. The model prefers 360 minutes for technical failures because it recovers slightly more. Whether five more hours is worth a few points of recovery is a product call, not a model one.

## Honest score (my own review)

| Area | Score | Why |
|---|---|---|
| Problem relevance | 8 | Retry decisions are real and documented |
| Product thinking | 7 | PRD, metrics tree and experiment plan exist, no user research |
| Technical implementation | 7 | Tested end to end, but a small model on simulated data |
| User experience | 5 | Demo page is minimal |
| Documentation | 7 | Clear, sources linked, few diagrams |
| Originality | 6 | Standard idea, careful evaluation |
| Industry relevance | 7 | Matches how payment platforms talk about retries |
| Recruiter appeal | 6 | Needs a real-data angle or a sharper story |

Several scores are under my 8 target. The biggest gaps are the demo UX, no real data, and a thin story about business impact.

## What I would do next

- Test on a public, real dataset of payment outcomes if one exists with a licence that allows it.
- Add outage detection, since some technical failures come from issuer outages and the advisor cannot tell those apart.
- Add a status check path for pending payments and measure duplicate-charge risk.
- Run the experiment in the [plan](../product-management/experiments/retry-timing-experiment-plan.md) with a real partner.
