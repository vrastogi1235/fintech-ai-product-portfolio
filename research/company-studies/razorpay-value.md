# Razorpay: what would a clear status for held cases be worth?

The [evidence note](razorpay-evidence.md) found that the most common thread in public posts is a case with no visible status, owner or end date. This note sizes what fixing that could be worth. It is a model with placeholder inputs, not a forecast. Razorpay knows the real inputs and I do not.

Run it yourself: `python value_report.py razorpay` in [`ai-products/company-studies`](../../ai-products/company-studies/value_model.py). The inputs live in [`scenarios/razorpay.json`](../../ai-products/company-studies/scenarios/razorpay.json).

## The model

- Revenue protected = affected accounts x chance an account leaves x share of that leaving the fix prevents x monthly revenue per account x months a kept account would still give.
- Support saved = affected accounts x tickets per case x share of tickets removed x cost per ticket.
- Net, first year = revenue protected + support saved - build cost.

## The inputs, and how far to trust each

Every input is an assumption except the pricing context.

| Input | Value | Status |
|---|---|---|
| Affected merchants per year | 10,000 | Assumed sizing unit |
| Revenue per merchant per month | Rs 2,400 | Assumed: Rs 2 lakh monthly volume at a 1.2% realised take rate. The headline price is 2% plus GST, read on the pricing page |
| Chance a held merchant leaves | 20% | Assumed |
| Share of that churn prevented | 25% | Assumed |
| Months of revenue kept | 24 | Assumed |
| Tickets per held case, and cost each | 6, Rs 150 | Assumed |
| Share of tickets removed | 30% | Assumed |
| Build cost | Rs 2 crore | Assumed |

## Result under those inputs, per 10,000 held merchants a year

| | Rs |
|---|---|
| Revenue protected | 2.88 crore |
| Support cost saved | 27 lakh |
| Build cost | 2.00 crore |
| Net, first year | 1.15 crore |

The fix pays for itself in the first year if about 6,350 merchants a year are held.

## What moves the answer

| Chance a held merchant leaves | Net, first year |
|---|---|
| 5% | Rs -1.01 crore |
| 10% | Rs -0.29 crore |
| 20% | Rs 1.15 crore |
| 30% | Rs 2.59 crore |
| 40% | Rs 4.03 crore |

| Revenue per merchant per month | Net, first year |
|---|---|
| Rs 1,200 | Rs -0.29 crore |
| Rs 2,400 | Rs 1.15 crore |
| Rs 4,800 | Rs 4.03 crore |

| Build cost | Net, first year |
|---|---|
| Rs 1 crore | Rs 2.15 crore |
| Rs 2 crore | Rs 1.15 crore |
| Rs 4 crore | Rs -0.85 crore |

## How to read it

- The answer swings with three inputs: how often held merchants leave, what each merchant is worth and what the fix costs. At a 10% or lower chance of leaving, this fix loses money in the first year under these other inputs.
- Support savings are the smaller part. They help but do not carry the case.
- The most useful thing a team could do next is measure the churn rate of held merchants against comparable merchants who were not held. That one number decides whether the project is worth starting.
- Only 13 of the 82 Reddit posts in the sample are about held money or blocked accounts, and the posts are self-selected. I cannot say how often it happens.

## Limits

- Every input except the pricing context is assumed.
- Revenue per merchant uses one average, and merchants differ widely.
- A held merchant who stays may still cost Razorpay support time and reputation, which this model leaves out.
- The model counts one year and ignores the time value of money.
