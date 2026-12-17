# Three payments companies, one gap

I studied Razorpay, Pine Labs and PayPal separately, starting from what customers say in public. Each study ends in its own proposal. This note puts them side by side and asks what they share.

- [Razorpay](razorpay-held-case-status.md): merchants whose settlements are held.
- [Pine Labs](pinelabs-emi-clarity.md): EMI buyers who cannot price the EMI, and hung payments.
- [PayPal](paypal-limit-status.md): accounts that are limited and funds that are held.

## What the data covers

Razorpay 131 public posts, Pine Labs 111 and PayPal 98, plus the CFPB's official complaint counts for PayPal. Sources are Reddit, Apple App Store reviews, review sites, a consumer-complaints site, regulator and court records, and a few social posts. X and Facebook need a login and YouTube rate-limited, so they are out. Counts describe non-random samples. They are not complaint rates.

## The shared gap

The common issue is not a product failure. It is a case with money in limbo and no visible status, owner or end date.

- Razorpay: a settlement held for a review, with documents requested and no sense of what is outstanding.
- Pine Labs: a payment that hung or an EMI whose cost was unclear, passed between merchant, bank and Pine Labs.
- PayPal: a limit or a hold with no stated reason, no live person and, in the Ombudsman decisions I read, a hold that outlasted its stated date.

Support not helping is the one theme that is at least 15% of the posts for all three companies: 31% for Razorpay, 31% for Pine Labs and 18% for PayPal.

Comparing the same source across companies, since each source draws different writers:

| Source | Company | Posts | Support not helping | Money held, refund or payment stuck |
|---|---|---|---|---|
| Review sites | Razorpay | 17 | 35% | 59% |
| Review sites | Pine Labs | 22 | 41% | 27% |
| Review sites | PayPal | 25 | 28% | 56% |
| App store reviews | Razorpay | 22 | 41% | 41% |
| App store reviews | Pine Labs | 31 | 48% | 32% |
| App store reviews | PayPal | 46 | 13% | 54% |

Support is a problem in every row. Money in limbo is the larger share for Razorpay and PayPal, and smaller for Pine Labs, whose complaints are more about fees, EMI and devices.

The evidence for PayPal is the strongest, because it has official counts: funds access and account management are 35% of 31,639 complaints to the CFPB since 2022, and fraud, scams and unauthorized transactions another 31%. In the UK Ombudsman decisions I read, the four upheld complaints were about handling and, as far as my summaries show, not about the decision to limit.

## The shared fix

A case status layer: for any case where money is held or in flight, show the current step, who has to act, how long they have and what happens next. A step past its time goes to a person and the customer is told. Reasons stay general because showing how reviews work could help bad actors. The model is one small file, [`case_status.py`](../ai-products/company-studies/case_status.py), with a draft flow for each company.

## What it might be worth

The same value model, with each company's inputs labelled real, derived or assumed:

| Company | Unit | Revenue protected | Handling saved | Build cost | Net, first year | Break-even per year |
|---|---|---|---|---|---|---|
| Razorpay | held or blocked merchants | Rs 28,800,000 | Rs 2,700,000 | Rs 20,000,000 | Rs 11,500,000 | 6,349 |
| Pine Labs | EMI sales shown a cost screen | Rs 2,400,000 | Rs 6,000,000 | Rs 15,000,000 | Rs -6,600,000 | 1,785,714 |
| PayPal | limited or held accounts | USD 756,000 | USD 960,000 | USD 5,000,000 | USD -3,284,000 | 291,375 |

The cases rest on different things. For Razorpay, 91% of the gross benefit is revenue from merchants who would otherwise leave. For Pine Labs and PayPal, 71% and 56% is handling cost saved. So Razorpay's case turns on how often held merchants leave, while the other two turn on how many cases there are and what each costs to handle. For PayPal, margin per account matters most, so the first target is accounts worth more than the average.

Almost every input is a placeholder. The only derived input is PayPal's margin per account, from its quarterly release. These tables show where each company should measure first, not what the fix is worth.

## Differences that matter

- Razorpay's issue is a review that may be justified, so the gap is communication during it.
- Pine Labs does not control all of what customers complain about. Banks, merchants and issuers set many charges, so its fix needs partners to agree.
- PayPal's issue sits next to a larger fraud and scam problem that a status layer does not solve.

## What this does not show

- Public posts are self-selected and one-sided. They do not say how often these cases happen.
- I cannot say why PayPal's complaints rose.
- Company figures for Razorpay and Pine Labs are not from filings. I left out anything I could only find in search snippets, including serious regulatory allegations I could not confirm on a page I read.
- The value model is arithmetic on placeholders.

## What I would do next

Ask each company for the three numbers its case turns on, and replace the placeholders. Then design the screen with the people who run the process.
