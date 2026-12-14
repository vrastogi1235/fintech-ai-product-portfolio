# PayPal: what would a clear status for limited accounts be worth?

The [evidence note](paypal-evidence.md) found that the largest official complaint groups are fraud, unauthorized transactions, funds access and account limits, and that where an Ombudsman upheld a complaint the failing was handling and explanation. This note sizes a status layer for limited accounts and held funds. It is arithmetic on mostly placeholder inputs. PayPal knows the real inputs and I do not.

Run it: `python value_report.py paypal` in [`ai-products/company-studies`](../../ai-products/company-studies/value_model.py). Inputs are in [`scenarios/paypal.json`](../../ai-products/company-studies/scenarios/paypal.json).

## The inputs

| Input | Value | Status |
|---|---|---|
| Limited or held accounts a year | 100,000 | Assumed sizing unit |
| Margin per account per month | USD 3.0 | Derived: transaction margin dollars of USD 3,950M for the September 2026 quarter, over 440M active accounts, over three months. Read in PayPal's quarterly release. This is an average across all accounts |
| Chance a limited account leaves | 35% | Assumed |
| Share of that a clear status prevents | 20% | Assumed |
| Months of margin a kept account would still give | 36 | Assumed |
| Contacts per limited account, and cost each | 4, USD 8 | Assumed |
| Share of contacts removed | 30% | Assumed |
| Build cost | USD 5 million | Assumed |

## Result, per 100,000 limited accounts a year

| | USD |
|---|---|
| Margin protected | 756,000 |
| Handling cost saved | 960,000 |
| Build cost | 5,000,000 |
| Net, first year | -3,284,000 |

At the average margin per account, the fix breaks even at about 291,000 limited accounts a year.

## What moves the answer

| Margin per account per month | Net, first year |
|---|---|
| USD 1.5 | -3.66 million |
| USD 3 (the average) | -3.28 million |
| USD 6 | -2.53 million |
| USD 15 | -0.26 million |
| USD 30 | +3.52 million |

| Build cost | Net, first year |
|---|---|
| USD 2.5 million | -0.78 million |
| USD 5 million | -3.28 million |
| USD 10 million | -8.28 million |

## How to read it

- The average account earns PayPal about USD 3 a month in transaction margin. At that value the fix does not pay for a population of 100,000. It pays when the accounts it protects are worth more.
- Sellers and freelancers, the people most often described as limited, plausibly earn PayPal several times the average. At about USD 15 a month the fix roughly breaks even at 100,000 accounts, and at USD 30 it clears USD 3.5 million. That is an assumption about who gets limited, which PayPal can check.
- So the first design decision is the target: business accounts, not all accounts.
- A cheaper build matters a lot. At USD 2.5 million the loss at average value shrinks to under USD 0.8 million.
- The model leaves out fraud and scam losses, which are a comparable share of the complaint data (31% against 35% for funds access and account management). A trust effect on how much people use PayPal, beyond those who leave, is also left out.

## Limits

- Everything except margin per account is assumed, and that figure is an average.
- One year of effect. No time value of money.
- A "limited" account in one market or segment is not the same as in another.
