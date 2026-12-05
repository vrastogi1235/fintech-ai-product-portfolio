# Razorpay: what public posts say, and what that sample can and cannot tell us

This is the first of three studies, one each on Razorpay, Pine Labs and PayPal, asking where customers run into trouble and what fixing it would be worth. Everything here comes from public posts written by other people. I paraphrased them, removed anything that identifies a person or a business, and counted the themes. The dataset is in [`data/razorpay.json`](../../ai-products/company-studies/data/razorpay.json) so anyone can recount it.

## What the sample is

- 82 public Reddit threads about Razorpay, dated February 2024 to October 2026. 73 are from 2025 or 2026.
- Found with 28 searches on Agent Reach's public routes. 117 threads turned up and I kept the 82 that were really about Razorpay.
- Each record is based on the search result text. I did not open every full thread, so a summary may miss context.
- A company reply was visible in only 4 records. Whether Razorpay replied elsewhere is not known.

## What it shows

| Theme | Posts | Share of sample |
|---|---|---|
| Support not responding or unable to help | 26 | 32% |
| Fees and pricing | 17 | 21% |
| Failed payments | 16 | 20% |
| Developer integration | 15 | 18% |
| Refund delays | 11 | 13% |
| Settlement held | 10 | 12% |
| Disputes and chargebacks | 9 | 11% |
| Account suspended | 7 | 9% |

A post can carry more than one theme, so shares add up to more than 100%. A further 17 posts (21%) fit none of these themes.

Grouped by what the writer wants back:

| Group | Posts | Share |
|---|---|---|
| Merchant money held or account blocked | 13 | 16% |
| Payer money not back (refund or failed payment) | 14 | 17% |
| Nobody to ask | 26 | 32% |

Who is writing: 51 merchants (62%), 18 payers (22%), 12 developers (15%) and 1 unknown.

## What the posts describe, in my words

1. **A merchant is told to wait, and nobody says for how long.** Merchants describe settlements held for a compliance review, asked for invoices, delivery proof and sometimes a physical visit, then waiting weeks while tickets and escalations get template replies. The complaint is less about the review than about not knowing what is outstanding or when it ends.
2. **A payer is stuck between three parties.** Payers describe a refund or a failed-but-debited payment where the merchant says it was sent, the gateway says it refunded, and the bank cannot find it. Several do not know whom to contact.
3. **A new merchant or developer is blocked at the start.** Developers and new merchants describe an account approved but no payment working, or suspended days after integration work, with a ticket that stays open.

The common thread across all three is a process with no visible status, owner or end date.

## What I can and cannot say

- I can say these situations recur in public posts, and that support and communication come up more than any single product failure.
- I cannot say how often they happen to Razorpay's customers. Complainers post and satisfied customers mostly do not, so a share of this sample is not a complaint rate.
- I cannot say who is right in any thread. Each is one person's account. Some posts are about the merchant, the bank or a card issuer more than about Razorpay.
- Reddit skews toward small merchants and developers. The sample says almost nothing about large merchants or about POS devices (2 posts).

## What I could verify about the company

Read on [Razorpay's pricing page](https://razorpay.com/pricing) on 2026-12-05:

- Standard domestic gateway pricing is 2% plus GST per successful transaction, with no setup fee or annual maintenance charge.
- International cards are 3%, with an optional 1% chargeback protection and FX charges on top.
- A 0% platform fee for the first 90 days is advertised, with conditions.
- Same-day settlement costs 0.15 to 0.20% and instant settlement 0.20 to 0.30%, subject to eligibility.
- Merchants above Rs 5 lakh a month are directed to custom quotes.

Read from Apple's public feed on 2026-12-05: the Razorpay merchant app is rated 4.55 from 3,086 ratings in India. The ratings are high, so the complaints above are about processes and not the app.

I did not verify Razorpay's financials, licences or any regulatory matter. Razorpay is private. The figures that appear in the media came from search summaries, not primary pages, so this study does not use them.

## What this means for the next step

The most valuable thing to fix looks like the visibility of cases, not the underlying review or refund. The next piece sizes what a better "where is my money" experience could be worth, using only inputs I label as assumptions.

## Limits

Reddit only, self-selected, mostly small merchants and developers, summaries based on search text, claims unverified, no company replies seen. No other platform contributed to this study: X and Facebook need a login, and YouTube rate-limited the search.
