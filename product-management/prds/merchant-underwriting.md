# PRD and risk framework: merchant cash-flow underwriting

Status: draft for a portfolio project. Personas are hypothetical. All numbers in this repo come from a synthetic simulator, and this is not a credit decision tool. Background: [research note](../../research/merchant-lending-research.md) and [product teardown](../../product-teardowns/stripe-capital.md).

## Overview

A service that scores a small merchant's repayment risk from payment history, decides whether a short-term advance makes money for the lender, and gives a declined applicant specific reasons in plain language.

## Problem

A payment platform already sees a merchant's sales, refunds and disputes. Using that history could open credit to merchants a traditional lender would skip, but a score alone is not enough. The decision has to cover its losses, and the applicant needs to understand it. A black-box score that cannot be explained, or that treats groups unevenly for reasons nobody checked, is a product and regulatory risk.

## Objectives

1. Approve merchants whose expected profit is positive and decline the rest.
2. Give every declined applicant specific reasons based on their own history.
3. Measure how the policy treats groups, and show what closing a gap costs.

## Non-goals

- Real lending decisions, pricing for real products, or compliance advice.
- Real merchant data. The MVP runs on synthetic data only.
- Collections, fraud detection or identity checks.

## Personas (hypothetical)

- Small merchant with 18 months of trading history. Wants to know quickly whether an advance is available and, if not, what to change.
- Credit risk lead at a payments platform. Wants a rule tied to money, an interval around any claimed gain, and a view of disparities before launch.
- Compliance reviewer. Wants every decline to carry reasons that match the data, and a record of what was checked.

## User stories

- As a merchant, I want a decision and reasons I can act on.
- As a risk lead, I want to see profit against a simple baseline rule, with an interval.
- As a compliance reviewer, I want approval rates and default rates by group side by side.

## Functional requirements

1. Accept tenure, average monthly revenue, revenue volatility, 12-month trend, refund rate and dispute rate.
2. Estimate default risk and approve when it is below the break-even implied by fee and loss.
3. For declines, list up to three reasons, only for features that push this merchant above the average applicant.
4. Never take region or any group attribute as an input.
5. Reject invalid inputs with a clear error.

## Decision rule

An advance earns a fee F if repaid and loses a share L of the advance if the merchant defaults. It makes money when the default chance is below F / (F + L). With F of 10% and L of 70% that is about 12.5%. Both numbers are assumptions to be replaced with the lender's own.

## Non-functional requirements

- Runs with no API keys and no external services.
- Deterministic for the same training data.
- Reasons computed from the model, never written by hand per applicant.

## Risk framework

| Risk | Why it matters | Control in this project |
|---|---|---|
| Hidden unfair treatment | A model can differ by group without seeing the group | Disparity table by region |
| Unexplainable decline | Applicants and regulators expect reasons | Reason codes from the model's own drivers |
| Fee and loss assumptions wrong | The whole approval rule depends on them | Both are named constants, stated in every result |
| Training on approved merchants only | Real data shows repayment only for those already approved | Flagged as a limit, needs a pilot with random approvals |
| Overclaiming from a simulator | The model learns the formula that made the data | Every result says so |
| Drift | Revenue patterns change | Monitoring noted as future work |

## Acceptance criteria

- The break-even formula is tested.
- Strong merchants are approved with no reasons, and weak merchants are declined with reasons that name risky features only.
- A backtest compares the underwriter with approve-everyone and a simple rule, with an interval.
- The backtest reports approval rate and default rate of approved merchants by region.

## Edge cases

- Merchants with very short history.
- Revenue near zero or invalid rates.
- A gap in approval rates that matches a gap in default rates, versus one that does not.
- A signal that is predictive but correlated with a group.

## KPIs

Profit per 100 applicants against the baseline rule, default rate of approved merchants, approval-rate ratio between regions, and share of declines with at least one reason.

## MVP scope

Synthetic merchants, a logistic regression with reasons, the profit rule, a backtest with an interval and a region check, an API and a demo page.

## Roadmap

1. Per-merchant pricing and advance size.
2. More fairness definitions and tests across the score range.
3. Drift monitoring.
4. A pilot with randomised approvals to remove selection bias.
