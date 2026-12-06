# Week 1 learnings

The first week produced one project, the [payment retry advisor](payment-retry-advisor.md), plus the research and product documents around it.

## What shipped

- Synthetic data generator with tests
- Failure taxonomy from public sources
- Analysis of recovery by failure class and delay
- PRD, metrics tree and experiment plan
- Rules advisor, model advisor, API and demo page
- Backtest and case study
- Teardown of Stripe Smart Retries

## What I learned

1. Decision quality shows up in held-out data, not unit tests. The model passed every test and still retried hard declines on a smaller training set.
2. A simple baseline is a strong opponent. Rules recovered most of the gain, and the model's extra benefit was not statistically established.
3. Sample size decides what you can say. With 50,000 attempts, no policy could be separated from another. At 200,000 the gap to the baseline was clear.
4. Sourcing took longer than building. Network rules and NPCI figures were hard to verify from primary sources, so several appear in the repo as unverified or not at all.

## What I would change

- Start from a real public dataset instead of a simulator.
- Put the evaluation method in place before the model, so the model has something to be measured against from day one.
- Write the demo page earlier. It was last, and it shows.

## Coming next

Week 2 turns to disputes: [research on how disputes work](../research/dispute-lifecycle.md) and a [teardown of a documented dispute flow](../product-teardowns/stripe-dispute-flow.md), then a PRD and prototype for an evidence copilot.
