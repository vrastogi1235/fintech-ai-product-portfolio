# Case study: PayPal and the limit nobody can explain

## The question

If I were a product manager at PayPal, what would I fix to grow share and profit? This time there was official data to start from, which the other two companies lacked.

## What I did

1. Queried the CFPB's public complaint database for PayPal and saved counts only. The [evidence note](../research/company-studies/paypal-evidence.md) has the numbers and the limits.
2. Added 98 public posts from app stores, review sites, regulators and social networks, labelled and stripped of identifying detail.
3. Read 12 UK Financial Ombudsman decisions about PayPal.
4. Sized one fix with the [value model](../research/company-studies/paypal-value.md) and wrote a [PRD](../product-management/prds/paypal-limit-status.md).

## What I found

- Funds access and account management are 35% of 31,639 CFPB complaints since 2022, and unauthorized transactions, fraud and scams are 31%.
- Complaints rose from 4,143 in 2024 to 7,412 in 2025, and 2026 is already at 12,869. I cannot say why.
- In the Ombudsman decisions I read, four were upheld, and in each the failing was handling: funds held past the stated 180 days, unexplained delay, poor service. As far as my summaries show, none turned on the decision to limit the account.
- In PayPal's September 2026 quarter, payment volume grew 6% while revenue and transaction margin grew 2% and active accounts 0.6%. Growth that is not turning into margin makes the accounts it already has more valuable to keep.

## What I proposed

A status layer for limited accounts and held funds: reason category, what is outstanding, owner, time left and next step, with the stated hold period shown from day one and an appeal on every outcome. Scam reports get their own status. Start with business accounts.

## What it might be worth

At the average transaction margin per account, about USD 3 a month, the fix loses money for 100,000 limited accounts a year. It roughly breaks even at about USD 15 a month and clears USD 3.5 million at USD 30. So the design decision is who to build it for. Sellers and freelancers, who are most often described as limited, plausibly earn more than the average, and PayPal can check.

## What this does not show

- CFPB complaints are people who wrote to a US regulator. They are a small minority, about 17 per million active accounts in 2025.
- I cannot explain the rise in complaints. Categories and awareness may play a part.
- Reddit, X and Facebook did not contribute. Reddit rate-limited the search, and X and Facebook need a login.
- Only margin per account is derived from a primary source. The rest of the model is assumed.
- Whether a limit was justified is outside what this can say. Many were allowed by the user agreement.

## What I would do next

Ask PayPal for three numbers: limited accounts a year by account value, share of holds that pass their stated date, and 90-day churn of limited accounts against similar accounts that were not limited.

## Honest score (my own review)

| Area | Score | Why |
|---|---|---|
| Problem relevance | 8 | Official data and decisions point at the same gap |
| Product thinking | 8 | Clear target, proposal, metrics and a segment decision from the model |
| Technical implementation | 6 | Shared model, CFPB reader and prototype, tested |
| User experience | 3 | No interface |
| Documentation | 8 | Official numbers, method and limits are written down |
| Originality | 7 | Combines a regulator's data with an ombudsman's reasoning |
| Industry relevance | 8 | A live problem for any payments company |
| Recruiter appeal | 7 | Shows judgement, held back by the missing Reddit and X coverage |
