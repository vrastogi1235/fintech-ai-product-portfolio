# Payment retry advisor

When a payment fails, should you retry it, wait, ask the customer, or stop? This project builds a small advisor for that decision and tests it against a fixed-timing baseline.

Everything here runs on synthetic data. The failure mix and retry odds are assumptions written in `generate.py`, so results describe the simulator, not a real payment network.

Read first: the [case study](../../case-studies/payment-retry-advisor.md) and the [PRD](../../product-management/prds/retry-advisor.md).

## Run it

Needs Python 3.12, numpy, scikit-learn, fastapi and uvicorn.

```
python generate.py 50000 7     # writes transactions.csv (rows, seed)
python analysis.py             # recovery by failure class and delay
python backtest.py             # policies vs fixed 60 minutes
python evaluate_outage.py     # outage detector vs the simulator's known outages
python backtest_outage.py      # does the outage flag help the advisor?
python -m unittest -q          # all tests
uvicorn api:app                # demo at http://127.0.0.1:8000
```

## Files

| File | What it does |
|---|---|
| `generate.py` | Simulator: attempts, failures, one logged retry per failure |
| `analysis.py` | Recovery rate by class and delay |
| `advisor.py` | Rules v0, one rule per failure class |
| `model.py` | Model v1, scores each delay and decides when to stop |
| `api.py`, `demo.html` | HTTP API and a small demo page |
| `backtest.py` | Time-split backtest with intervals |
| `outage.py`, `evaluate_outage.py` | Outage detector with no look-ahead, and its precision and recall |
| `model_outage.py`, `backtest_outage.py` | Model that receives the outage flag, and its backtest. Result: no measurable gain, see the [outage update](../../case-studies/retry-advisor-outage-update.md) |

## Data dictionary

| Column | Meaning |
|---|---|
| `txn_id` | Attempt id |
| `ts` | Attempt time |
| `rail` | `card` or `upi` |
| `issuer` | Made-up bank name |
| `amount_inr` | Amount, lognormal around INR 490 |
| `hour` | Hour of day of the attempt |
| `status` | `success` or `failed` |
| `failure_class` | `soft_decline`, `insufficient_funds`, `hard_decline`, `technical`, `auth_failed`, `pending_timeout`, `user_error` |
| `retry_delay_min` | Minutes before the logged retry (failed rows only) |
| `retry_success` | 1 if the retry succeeded |

The data is not committed. The seed makes it reproducible.

## Limits

- The recovery odds in `RETRY_P` are my assumptions, not measurements.
- The model learns the simulator, so any gain shows the method works, not that the lift exists in production.
- No fees and no double-debit modelling for pending payments. The outage flag was tested and added nothing measurable.
- The demo page is minimal.
