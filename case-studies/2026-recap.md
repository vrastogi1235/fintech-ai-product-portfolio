# 2026 recap and what comes next

I started this repo in late November 2026 with a plan and nothing else. About five weeks later it holds four projects, three teardowns, a stack of research notes and the product documents that go with them. This is where things stand.

## What shipped

| Project | Question | Headline result (simulated) |
|---|---|---|
| [Payment retry advisor](payment-retry-advisor.md) | When should a failed payment be retried? | Class-aware timing beat a fixed 60-minute policy, with about 10% fewer retries |
| [Dispute evidence copilot](dispute-evidence-copilot.md) | Is a dispute worth contesting after fees? | About 1.5% less net loss than contesting everything |
| [Merchant underwriting signals](merchant-underwriting-signals.md) | Can payment history decide small-merchant advances, fairly? | More than double the profit of a simple rule, with a priced fairness trade-off |
| [Support agent evaluation](support-agent-evaluation.md) | Does a support bot escalate what it should? | Guards cut unsafe answers from 100% to 32% on 50 cases |

Follow-ups from the last week of the month:

- [Support agent v2](support-agent-v2.md) cut unsafe answers on a held-out set from 7 of 20 to 2 of 20 and wrong answers from 4 to 2, but sent 8 of 20 answerable questions to a person. It is not ready to ship.
- The [outage update](retry-advisor-outage-update.md) is a negative result. An outage detector worked as designed, and the advisor gained nothing measurable from it.

## What I would tell someone reading this

- Every number comes from a simulator I wrote, and each write-up says so. The value is in the method: a decision rule tied to money or risk, a plain baseline, an interval or a list of failures next to every result.
- The most useful things I found were the awkward ones: a model that quietly retried hard declines, a decision rule that ignored a cost that turned out to matter, and a feature that added nothing.
- The research notes separate what I read on a page from what I could not verify. Card-network retry rules and the NPCI figures are still in the second group.

## What is missing

- Real data. Nothing here has touched a real payment, merchant or customer.
- Users. Personas are hypothetical and nobody has used the demo pages.
- Interfaces. The demos are minimal, and the support agent has none.
- A held-out set I have not used. The v2 set is spent.

## January plan

Research comes before building, and real data before another simulator.

| Week | Idea | Why |
|---|---|---|
| 1 | Read the NPCI circulars on UPI technical and business declines, and write what they say, with links | Closes the biggest unverified claim, and gives the India work a primary source |
| 2 | Look for public payment or fraud datasets with a licence that allows reuse, and write down what each can and cannot support | Real data is the largest gap |
| 3 | Support agent v3: more sensitive-topic examples, a clarifying-question step, a new held-out set | Fixes the over-escalation v2 introduced |
| 4 | A project built on whichever real dataset week 2 supports, or a second teardown if none does | Avoids building on data I cannot defend |

The plan changes if the research says it should.
