# Merchant cash-flow underwriting signals

Can payment history help decide which small merchants should get a short-term advance, and can the decision be explained to the applicant? Product thinking is in the [PRD](../../product-management/prds/merchant-underwriting.md).

Everything runs on synthetic data. This first piece is the simulator.

```
python generate.py             # prints dataset size and default rate
python -m unittest -q
```

## What the simulator invents

- Merchants with tenure, average monthly revenue, revenue volatility, 12-month trend, refund rate and dispute rate.
- A repayment outcome drawn from a hidden formula in `default_probability`. The formula is my assumption, not a measurement.
- A region label (metro or non-metro). Region is not in the default formula. It only raises volatility for non-metro merchants, so a model that never sees region can still end up treating regions differently. The fairness check later in this project looks for exactly that.

More pieces follow: the model with reason codes, a backtest and fairness check, and a demo page.
