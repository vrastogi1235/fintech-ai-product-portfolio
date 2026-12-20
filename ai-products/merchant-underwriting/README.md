# Merchant cash-flow underwriting signals

Can payment history help decide which small merchants should get a short-term advance, and can the decision be explained to the applicant? Read first: the [case study](../../case-studies/merchant-underwriting-signals.md) and the [PRD](../../product-management/prds/merchant-underwriting.md).

Everything runs on synthetic data. The default formula, fee and loss rate are my assumptions.

## Run it

Needs Python 3.12, scikit-learn, fastapi and uvicorn.

```
python generate.py             # dataset size and default rate
python backtest.py             # policies, profit and fairness by region
python -m unittest -q          # all tests
uvicorn api:app                # demo at http://127.0.0.1:8000
```

## Files

| File | What it does |
|---|---|
| `generate.py` | Simulator: merchants, features, repayment outcome |
| `underwriter.py` | Risk model, fee-based approval rule, plain-language reasons |
| `api.py`, `demo.html` | HTTP API and a small demo page |
| `backtest.py` | Profit with intervals and a region disparity check |

## The decision rule

An advance earns a fee if repaid and loses a share of the advance if the merchant defaults. With a 10% fee and a 70% loss, approve when the default chance is below 0.10 / (0.10 + 0.70), about 12.5%. Change `FEE` and `LOSS_GIVEN_DEFAULT` in `underwriter.py`.

## Limits

- The model learns the simulator, so results show the method, not real lending performance.
- One flat fee and loss rate for everyone, one advance size.
- The fairness table is a screening aid for one made-up attribute, not a legal test.
- Not a credit decision tool. The demo page is minimal.
