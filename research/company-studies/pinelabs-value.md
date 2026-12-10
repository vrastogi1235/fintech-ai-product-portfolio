# Pine Labs: what would a clear EMI cost screen be worth?

The [evidence note](pinelabs-evidence.md) found two repeating situations: buyers who cannot tell what an EMI will cost, and failed or hung payments where the money leaves and nobody owns the refund. This note sizes the first. It is arithmetic on placeholder inputs, not a forecast. Pine Labs knows the real inputs and I do not.

Run it: `python value_report.py pinelabs` in [`ai-products/company-studies`](../../ai-products/company-studies/value_model.py). Inputs are in [`scenarios/pinelabs.json`](../../ai-products/company-studies/scenarios/pinelabs.json). The model is the same one used for [Razorpay](razorpay-value.md).

## The inputs

Every input is an assumption.

| Input | Value |
|---|---|
| EMI sales a year the screen is shown on | 1,000,000 (a sizing unit) |
| Revenue to Pine Labs per EMI sale | Rs 120 |
| Share of sales lost, cancelled or disputed for lack of clarity | 5% |
| Share of that the screen prevents | 40% |
| Share of sales that become a question or dispute | 3% |
| Handling cost per question or dispute, across all parties | Rs 400 |
| Share of those the screen removes | 50% |
| Build cost | Rs 1.5 crore |

For scale, a media write-up of the September 2026 quarter gives 229 crore transactions and Rs 806.2 crore of revenue, about Rs 3.5 of revenue per transaction on average across all payments. That is why an EMI sale is assumed to earn much more than the average.

## Result, per million EMI sales a year

| | Rs |
|---|---|
| Revenue protected | 24 lakh |
| Handling cost saved | 60 lakh |
| Build cost | 1.50 crore |
| Net, first year | -66 lakh |

The fix breaks even at about 1.79 million EMI sales a year. Each further million adds about Rs 84 lakh a year. Pine Labs knows its EMI volume, so it can check at once whether it is above or below that line.

## What moves the answer

| Share of questions and disputes the screen removes | Net, first year |
|---|---|
| 10% | Rs -1.14 crore |
| 30% | Rs -0.90 crore |
| 50% | Rs -0.66 crore |
| 75% | Rs -0.36 crore |

| Share of EMI sales lost for lack of clarity | Net, first year |
|---|---|
| 5% | Rs -0.66 crore |
| 10% | Rs -0.42 crore |
| 20% | Rs 0.06 crore |
| 40% | Rs 1.02 crore |

| Build cost | Net, first year |
|---|---|
| Rs 75 lakh | Rs 0.09 crore |
| Rs 1.5 crore | Rs -0.66 crore |
| Rs 3 crore | Rs -2.16 crore |

## How to read it

- At a million sales a year this does not pay under these inputs. It pays only at higher volume or with a cheaper build. That says the question is scale, and Pine Labs processes at scale.
- The handling cost saved is larger than the sales protected. The case rests on fewer questions and disputes, not on rescued sales.
- The two numbers to measure first are the share of EMI sales that turn into a question or dispute, and what each one costs across the merchant, the bank and Pine Labs.
- A build that depends on bank screens and bank content may cost more than a team estimates, because banks and merchants control parts of what is shown.

## Limits

- Every input is assumed.
- Handling cost is split among parties who are not all Pine Labs. A saving to a bank or a merchant is not a saving to Pine Labs, except through trust and retention.
- The model counts one year and ignores any effect on a merchant choosing Pine Labs over a rival.
