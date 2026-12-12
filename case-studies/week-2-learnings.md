# Week 2 learnings

Week 2 produced the [dispute evidence copilot](dispute-evidence-copilot.md), with its PRD, simulator, model, API, demo page and backtest. It followed the [dispute research](../research/dispute-lifecycle.md) and the [dispute flow teardown](../product-teardowns/stripe-dispute-flow.md) from the end of week 1.

## What I learned

1. A fee rule can beat a model. The break-even formula does most of the work, and it fits on one line.
2. Check where the dollars are before promising a result. About 1% of the money sat in disputes worth accepting, so the headline gain was small.
3. Honest baselines make results smaller and more believable. Contest everything was a strong opponent.
4. The data you can see decides what you can learn. Real dispute logs show outcomes only for contested cases, so the copilot's most important design question is how to avoid that bias.

## What I would change

- Test the result under several win-rate assumptions instead of one.
- Build the demo page with a real user in mind and watch someone use it.
- Spend the first day on a dataset question: is there a public dispute or chargeback dataset I can use?

## Coming next

The next block turns to merchant lending: how payment data could signal repayment ability for small merchants, and what a fair, explainable version looks like.
