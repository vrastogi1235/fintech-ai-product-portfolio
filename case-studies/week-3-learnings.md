# Week 3 learnings

Week 3 produced the [merchant underwriting project](merchant-underwriting-signals.md), with research, a teardown, a PRD and risk framework, a simulator, a model with reason codes, a backtest and a fairness check.

## What I learned

1. Money rules come first. The profit threshold turned a vague question into one line of arithmetic.
2. Fairness has a price tag. The same model, with and without one signal, showed what closing a gap costs.
3. Blind is not neutral. The model never saw region and still approved the regions at different rates.
4. Lending product terms were harder to find than regulation. PayPal's terms and Pine Labs' product page could not be read, while the regulators' own pages were open. I kept claims to what I could read.

## What I would change

- Treat explainability as a design constraint from day one instead of adding reasons at the end.
- Build the fairness table before the model is tuned, so the choice is made with the numbers visible.
- Look for a public dataset before writing a simulator.

## Month so far

Three projects, each around a different payments problem: [retry advisor](payment-retry-advisor.md), [dispute copilot](dispute-evidence-copilot.md) and underwriting signals. The common thread is a cost-based decision rule with an interval around the result.
