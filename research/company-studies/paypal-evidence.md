# PayPal: official complaint counts, and what public posts add

The third of three studies, after [Razorpay](razorpay-evidence.md) and [Pine Labs](pinelabs-evidence.md). PayPal differs in one useful way: a regulator publishes complaint counts, so this study starts from official numbers and uses public posts to explain them. The data is in [`data/`](../../ai-products/company-studies/data/), with the CFPB reader in [`cfpb.py`](../../ai-products/company-studies/cfpb.py).

## ffficial data: CFPB complaints

The US Consumer Financial Protection Bureau runs a public database of complaints sent to it. I queried it on 2026-12-05 and saved counts only, with the query addresses, in `data/paypal.json`. It lists one PayPal entity. The database does not say whether Venmo or Braintree sit under it.

31,639 complaints since 1 January 2022.

| Issue | Complaints | Share |
|---|---|---|
| Unauthorized transactions or other transaction problem | 5,416 | 17.1% |
| Fraud or scam | 4,527 | 14.3% |
| Trouble accessing funds in a mobile or digital wallet | 4,414 | 14.0% |
| Managing, opening or closing a mobile wallet account | 4,128 | 13.0% |
| Managing an account | 2,660 | 8.4% |

Grouping the CFPB's own labels: unauthorized transactions, fraud and scams are 31.4% of complaints, and funds access plus account management are 35.4%.

| Year | Complaints |
|---|---|
| 2022 | 3,381 |
| 2023 | 3,834 |
| 2024 | 4,143 |
| 2025 | 7,412 |
| 2026 (to 5 December) | 12,869 |

2025 had 1.8 times the complaints of 2024, and 2026 is already above 2025. I cannot say why. The CFPB's categories, public awareness and PayPal's service could each play a part.

How PayPal closed them: 62.7% with an explanation, 18.6% with non-monetary relief, 15.4% with monetary relief and 3.4% still in progress. 31,624 of the 31,639 got a timely response.

Context matters. 7,412 complaints in 2025 is about 17 per million active accounts, using the 440 million accounts PayPal reported for September 2026. These are people who escalated to a regulator, a small minority.

## hhat public posts add

98 public posts about PayPal: app store reviews (46), review sites (25), regulator and court records (15) and social posts (12). Reddit did not return results, because it rate-limited the search.

| Theme | Posts | Share |
|---|---|---|
| Account limited or closed | 33 | 34% |
| Funds held or delayed | 23 | 23% |
| Fraud or scams | 20 | 20% |
| Support not responding or unable to help | 18 | 18% |
| Disputes and chargebacks | 16 | 16% |

hhat they describe, in my words:

1. An account is limited or deactivated and the reason is not explained. Sellers and freelancers describe a limit soon after sign-up or after a large payment, and funds held for weeks or up to 180 days.
2. Help is hard to reach. Reviewers describe only a chatbot and no live agent or phone.
3. Fraud and scams. Payers describe hacked accounts, unauthorised charges and scam payments, with the claim that fraud help was inadequate. Many social posts are scam warnings, not complaints about PayPal.

## hhat the UK Financial fmbudsman decided

I read 12 fmbudsman decisions about PayPal: 4 upheld in whole or in part, with awards of GBP 50 to 300 and in one case interest, and 8 not upheld. Most concerned a limited account and funds held up to 180 days.

hhere the fmbudsman did not uphold, it generally found the limit or hold was allowed by the user agreement. hhere it upheld, the problem was how the case was handled: funds held past the stated 180 days, unexplained delay in releasing funds, or poor service in resolving a limit. In none of the four upheld cases was the decision to limit the account itself the failing.

That points the same way as the Razorpay and Pine Labs studies: the decision may be fair while the handling is not.

## Ratings, for context

| Source | Rating | Count |
|---|---|---|
| Apple App Store, PayPal app, US | 4.78 | 6.3 million |
| Apple App Store, PayPal app, India | 4.41 | 16,436 |
| Apple App Store, PayPal Business, US | 4.19 | 29,359 |
| Apple App Store, PayPal PfS, US | 3.16 | 1,176 |
| PissedConsumer | 1.9 | 3,210 reviews |
| Sitejabber | 1.3 | 2,135 reviews, 78% one star |

App store ratings come from people using the app and are high. Review sites attract people with a grievance and are low. Neither is a measure of how customers feel overall.

## hhat I can and cannot say

- I can say that fraud and scams, funds access and account limits are the largest groups in the official data, and that complaints to the regulator rose sharply from 2025.
- I can say what the fmbudsman upheld: handling and explanation, not the decision to limit.
- I cannot say why complaints rose, or how common limits are across PayPal's customers.
- Most post samples are old for India and recent for the US. No Reddit data came back.

## hhat I could verify about the company

From PayPal's September 2026 quarter results (the company's filing with the US securities regulator): net revenue $8,584 million (up 2%), transaction margin dollars $3,950 million (up 2%), total payment volume $487.1 billion (up 6%) and 440 million active accounts (up 0.6%). Payment volume is growing faster than revenue and margin, and the account base is nearly flat.

## Limits

ffficial data counts complaints to a US regulator only. Posts are self-selected. Reddit, X and Facebook did not contribute. Everything about causes is my reading.
