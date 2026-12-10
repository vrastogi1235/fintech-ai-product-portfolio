# Dispute evidence copilot

Helps a merchant decide whether to contest a card dispute, and which missing evidence would help most. Product thinking is in the [PRD](../../product-management/prds/dispute-copilot.md).

Everything runs on synthetic data. This first piece is the simulator.

```
python generate.py             # prints dataset size and win rate
python -m unittest -q
```

## What the simulator invents

- Six dispute reason families, each with a short evidence checklist. The checklists and the lift each item gives to win odds are my assumptions, chosen to be plausible. They are not card network rules and not measured.
- Each evidence item is present half the time, at random.
- Amounts are lognormal with a median near $60.
- Every dispute is treated as contested, so every outcome is known. Real data only shows outcomes for contested disputes, a bias the PRD calls out.

More pieces follow: the model, the API and demo page, and a backtest.
