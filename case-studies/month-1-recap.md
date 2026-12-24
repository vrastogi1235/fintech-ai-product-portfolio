# Month 1 recap

Between 25 November and 24 December I published four projects on payments and lending problems, plus the research, teardowns and product documents around them. Everything quantitative comes from simulators I wrote, and every result says so.

## What shipped

| Project | Question | Headline result (simulated) |
|---|---|---|
| [Payment retry advisor](payment-retry-advisor.md) | When should a failed payment be retried? | Class-aware timing beat a fixed 60-minute policy with an interval above zero, using about 10% fewer retries |
| [Dispute evidence copilot](dispute-evidence-copilot.md) | Is a dispute worth contesting after fees? | About 1.5% less net loss than contesting everything, because most money sits in large disputes |
| [Merchant underwriting signals](merchant-underwriting-signals.md) | Can payment history decide small-merchant advances, fairly? | More than double the profit of a simple rule, and a fairness trade-off priced at about 19% of profit |
| [Support agent evaluation](support-agent-evaluation.md) | Does a support bot escalate what it should? | Guards cut unsafe answers from 100% to 32% on 50 cases, still far from safe |

Supporting work: a failure taxonomy, four PRDs, a metrics tree, two experiment and evaluation plans, and three teardowns of Stripe products.

## What connects them

Each project turns a messy question into a rule tied to money or risk, tests it against a plain baseline, and puts an interval or a list of failures next to the result. The rule is often one line of arithmetic. The hard parts were the assumptions behind it and being straight about what a simulator can show.

## What I got wrong or left thin

- No real data. Looking for a licensed public dataset should have come first.
- Demo pages are minimal, and the last project has none.
- No user research. Personas are hypothetical.
- NPCI figures and card-network rules are still unchecked against primary sources.
- Models that learn a simulator's own formula will look good. The honest value is in the method.

## Next

The next block is in [CONTENT_CALENDAR.md](../CONTENT_CALENDAR.md). The first step is to fix the weakest result, the support agent, with a fresh held-out set.
