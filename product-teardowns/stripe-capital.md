# Teardown: Stripe Capital

Scope: Stripe's public documentation, not the product. I have not used it. Source: [Stripe Capital overview](https://docs.stripe.com/capital/overview). Background: [lending research](../research/merchant-lending-research.md).

## What it does

Stripe, with financial partners, offers financing to businesses that process payments through it. Offers come as a merchant cash advance, a term loan or a line of credit, and the merchant cannot request a type. Repayment is taken as a percentage of Stripe sales.

## Who it is for

Businesses with at least 3 months of processing history, at least USD 5,000 a year, and an average of USD 1,000 a month over the last 3 months.

## How the decision is made, as documented

Stripe says eligibility combines overall processing volume and history on Stripe. It names growth, a steady record with few low or zero periods, customer base size and a low unresolved-chargeback rate. A linked bank account is optional and lets Stripe view balances and transactions.

## Terms

- A flat fee added to the advance, with no late, early-payment or origination fees.
- No prepayment penalty.
- Offers are typically valid for 30 days, and the merchant can lower the amount.
- Loans typically carry security interests, and a UCC-1 filing may be made.

## Strengths

1. Cost is simple to state: a flat fee, no hidden charges listed.
2. Repayment is a percentage of sales, so payments scale with sales, though loans also carry minimum payments.
3. Eligibility signals are named in plain terms, which lets merchants guess how to qualify.
4. The docs say plainly where an explanation will and will not come from.

## Gaps visible from the docs

These are gaps in one documentation page, not claims about the whole product.

1. A decline "is final", and Stripe says it offers no account-specific eligibility insights, no manual review and no preview of future offers.
2. The most detailed explanation is the adverse action notice. For a small merchant that is a legal document, not a way to learn what to change.
3. A flat fee repaid as a share of sales has no stated annual rate. Cost per year depends on how fast the merchant repays, which the page does not show.
4. A banner for a possible future offer "doesn't reflect a credit decision", which leaves merchants guessing.

## If I owned it

1. Reasons a merchant can act on. For declines, show up to three specific drivers from the merchant's own history, such as volatile monthly revenue or a high dispute rate. The design has to avoid advice that invites gaming, and it has to match the factors actually used.
2. Expected cost and time. Show estimated repayment time and total cost at the chosen repayment rate. The Federal Reserve banks' 2026 small business survey found that 60% of online-lender borrowers said costs were higher than expected, so clarity here matters.
3. A "what would change this" view for merchants close to eligibility, with a rule that it never promises an offer.
4. A fairness review before launch. Compare approval and default rates across groups and report what removing a signal would cost.

I would not claim an impact on approvals or repayment without testing. The metric would be profit per applicant, with default rate and approval-rate ratio as guardrails.

## What I am taking into my own project

The underwriter in this repo gives specific reasons built from the features it scored, shows the break-even rule behind approvals, and reports a disparity check. It runs on synthetic data, so none of its numbers describe Stripe or any real lender.
