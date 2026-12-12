# Case study: a dispute evidence copilot, built on synthetic data

## The problem

A card dispute leaves a merchant two decisions: contest or accept, and if contesting, what evidence to send. On Stripe, evidence goes in once with no edits, the merchant has 7 to 21 days, and each dispute carries a fee (US: $15 received, plus $15 if contested, returned on a win). The pages I read gave little help with either decision. Sources are in the [dispute research](../research/dispute-lifecycle.md) and the [teardown](../product-teardowns/stripe-dispute-flow.md), and the plan is in the [PRD](../product-management/prds/dispute-copilot.md).

## What I built

1. A [simulator](../ai-products/dispute-copilot/generate.py) of 20,000 disputes across six reason families, with an illustrative evidence checklist per reason.
2. A model that estimates the chance of winning from reason, amount and evidence on hand.
3. A fee-based break-even rule. Accepting costs the amount plus the received fee. Contesting costs the received fee, and on a loss the amount and the countered fee as well. So contesting wins when the win chance is above fee_countered / (amount + fee_countered).
4. Three recommendations: contest, accept, or gather evidence first. Gather-first applies when one missing item would lift the odds above break-even. The copilot also ranks the missing items.
5. An API and a demo page, and a backtest.

## Result

Backtest on 6,000 held-out simulated disputes, trained on 14,000. Net loss counts amounts lost plus fees.

| Policy | Net loss per 100 disputes (USD) | Difference vs contest everything (95% range) | Contested |
|---|---|---|---|
| Contest everything | 8,993 | baseline | 100% |
| Accept everything | 11,542 | +2,324 to +2,777 | 0% |
| Copilot | 8,854 | -167 to -114 | 72% |

The copilot recommended contest for 72% of disputes, gather evidence for 18% and accept for 9%.

## How to read it

- The gain is small: about 1.5% less net loss than contesting everything. The interval excludes zero, so the effect is real in this simulator, but it is modest.
- The reason is where the money sits. Disputes the copilot would accept have a median amount of $13, and together they hold about 1% of the dollars at stake. Contesting the big ones is right either way.
- The backtest undersells the copilot, because the 18% marked "gather evidence" are treated as accepted. Gathering evidence cannot be replayed from logs.
- The baseline is strong here because I set the average win odds above most break-even points. With lower real-world odds, contesting everything would look worse. I did not test other settings.
- This is a simulator. I wrote the win odds and the checklists, then trained a model on them. It shows the method and the fee arithmetic. It says nothing about real merchants.

## Decisions and what I learned

1. The fee rule matters more than the model. A closed-form break-even does most of the work, and the model only supplies the win chance.
2. Three outcomes beat two. "Gather evidence first" is the output that fits the one-shot submission rule best.
3. Selection bias is the real problem to solve. In real data outcomes are visible only for contested disputes. A model trained on those learns what merchants already thought was winnable. I avoided it here by assuming every dispute was contested, which a real pilot could not do. A small random share of contested disputes would fix it.
4. A small gain is still a finding. Most of the value is concentrated in large disputes, so the product's pitch is closer to "stop leaving winnable cases thin" than "stop wasting fees".

## Honest score (my own review)

| Area | Score | Why |
|---|---|---|
| Problem relevance | 8 | Real fees, deadlines and a one-shot submission |
| Product thinking | 7 | Break-even logic and three outcomes, no user research |
| Technical implementation | 7 | Tested end to end, simple model |
| User experience | 5 | Minimal demo page |
| Documentation | 7 | Sourced, tested, few diagrams |
| Originality | 6 | The fee break-even framing is the interesting part |
| Industry relevance | 7 | Matches how disputes are described publicly |
| Recruiter appeal | 6 | Modest headline result, needs real data |

Several scores are under my 8 target. The biggest gaps are real data, a thin UI, and a modest headline number.

## What I would do next

- Add evidence quality, not only presence.
- Add a deadline queue that ranks open disputes by days left and value.
- Test how the result changes when win odds are lower.
- Run a pilot with a random share of contested disputes to remove selection bias.
