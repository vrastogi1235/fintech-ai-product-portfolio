# Case study: underwriting small merchants from payment history, on synthetic data

## The problem

Payment platforms see a merchant's sales every day. That history could help decide who gets a short-term advance, but two things make it hard: the decision has to make money, and the applicant has a right to a reason that makes sense. The background is in the [research note](../research/merchant-lending-research.md), the [Stripe Capital teardown](../product-teardowns/stripe-capital.md) and the [PRD](../product-management/prds/merchant-underwriting.md).

## What I built

1. A [simulator](../ai-products/merchant-underwriting/generate.py) of 20,000 merchants with tenure, revenue, volatility, trend, refund rate and dispute rate, plus a region label the model never sees.
2. A logistic regression that estimates default risk and turns the top risk drivers into plain sentences for declined applicants.
3. A fee-based approval rule. With a 10% fee on repaid advances and a 70% loss on defaults, an advance makes money when the default chance is below 0.10 / (0.10 + 0.70), about 12.5%. Both numbers are my assumptions.
4. A backtest with an interval, a fairness check by region, and an API and demo page.

## Result

Backtest on 6,000 held-out merchants, trained on 14,000. Each approved merchant gets an advance equal to one month of average revenue.

| Policy | Approved | Default rate of approved | Profit per 100 applicants | Difference vs simple rule (95% range) |
|---|---|---|---|---|
| Approve everyone | 100% | 11.7% | 12,177 | -10,591 to +4,658 |
| Simple rule (12+ months, revenue 5,000+) | 47% | 9.7% | 14,343 | baseline |
| Underwriter | 64% | 7.7% | 31,482 | +10,986 to +22,848 |
| Underwriter without volatility | 62% | 8.5% | 25,537 | +4,784 to +17,382 |

The underwriter approves more merchants than the simple rule, with a lower default rate among those it approves.

## The fairness check

Region is not in the default formula. It only raises volatility for non-metro merchants. The model never sees it.

| Policy | Approval rate, metro | Approval rate, non-metro | Ratio | Default rate of approved, metro | Non-metro |
|---|---|---|---|---|---|
| Simple rule | 46% | 48% | 1.05 | 8.9% | 10.7% |
| Underwriter | 71% | 56% | 0.80 | 7.7% | 7.8% |
| Underwriter without volatility | 62% | 63% | 1.01 | 8.0% | 9.1% |

- Leaving region out did not make the outcome even. The underwriter approves 56% of non-metro merchants against 71% of metro ones.
- The gap tracks risk: approved merchants default at nearly the same rate in both regions (7.7% and 7.8%).
- Dropping volatility closes the approval gap (ratio 1.01) but costs about 19% of the profit, and non-metro approved merchants then default more (9.1% against 8.0%).
- A ratio of 0.80 sits at a rule of thumb borrowed from US employment practice. It is not a lending standard, and this is a screening aid, not a legal test.

## How to read it

- The gain over the simple rule is clear and the interval stays above zero.
- All of it comes from a simulator whose default formula I wrote. The model recovers my formula, so a good result was likely. What the project shows is the method: a profit-based rule, an interval, reason codes and a disparity check.
- The fairness result is a trade-off, not an answer. Whether volatility is an acceptable signal is a policy and legal question for people, and the simulator cannot settle it.

## Decisions and what I learned

1. The approval rule is arithmetic. Once fee and loss are set, the cut-off falls out of one line. The hard part is setting those numbers honestly.
2. Not seeing a field does not mean treating groups alike. A correlated signal carries the difference through.
3. Showing the trade-off beats claiming fairness. Both models are on the table with their cost, so the decision can be argued from numbers.
4. Reasons need to be specific. The model lists only the features that pushed this applicant above the average one, so a strong merchant is never told they have high volatility.

## Honest score (my own review)

| Area | Score | Why |
|---|---|---|
| Problem relevance | 8 | Real lending question with a real explanation duty |
| Product thinking | 7 | Profit rule, reasons and fairness trade-off, no user research |
| Technical implementation | 7 | Tested end to end, simple model |
| User experience | 5 | Minimal demo page |
| Documentation | 7 | Sourced, tested, few diagrams |
| Originality | 7 | The fairness trade-off table is the strongest part |
| Industry relevance | 7 | Matches how payments-based lending is described publicly |
| Recruiter appeal | 6 | Needs real data or a sharper story |

Several scores are under my 8 target.

## What I would do next

- Replace the single flat fee and loss rate with per-merchant pricing and limits.
- Test other fairness definitions and a check for each region of the score distribution.
- Add monitoring for drift once revenue patterns change.
- Try a public credit dataset to see whether the method holds outside my simulator.
