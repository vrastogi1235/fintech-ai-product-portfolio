# Dispute evidence copilot

Helps a merchant decide whether to contest a card dispute, and which missing evidence would help most. Read first: the [case study](../../case-studies/dispute-evidence-copilot.md) and the [PRD](../../product-management/prds/dispute-copilot.md).

Everything runs on synthetic data. The evidence checklists, how often each item is present and the win odds are my assumptions. They are not card network rules.

## Run it

Needs Python 3.12, scikit-learn, fastapi and uvicorn.

```
python generate.py             # dataset size and win rate
python backtest.py             # copilot vs contest-everything and accept-everything
python -m unittest -q          # all tests
uvicorn api:app                # demo at http://127.0.0.1:8000
```

## Files

| File | What it does |
|---|---|
| `generate.py` | Simulator: disputes, evidence on hand, outcomes |
| `copilot.py` | Win-chance model, fee break-even, recommendation |
| `api.py`, `demo.html` | HTTP API and a small demo page |
| `backtest.py` | Held-out comparison with intervals |

## The decision rule

Accepting costs the amount plus the received fee. Contesting costs the received fee, and on a loss the amount and the countered fee too. Contesting is cheaper when the win chance is above fee_countered / (amount + fee_countered). The fees in `copilot.py` are Stripe's published US dispute fees ($15 and $15, from June 2025). Change them for other markets.

## Limits

- The model learns the simulator, so results show the method, not real savings.
- Real data shows outcomes only for contested disputes, which would bias a model trained on it.
- The backtest treats "gather evidence first" as accept, because gathering cannot be replayed from logs.
- Staff time is ignored.
- Evidence is present or absent. Quality is not modelled.
- The demo page is minimal.
