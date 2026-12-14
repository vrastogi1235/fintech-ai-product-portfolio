# Research: lending to small merchants with payments data

This note sets the ground for the underwriting project. It covers how payments platforms describe their lending, what regulators expect when a loan is declined, what signals the public sources name, and which numbers I could verify. Every claim links to the page I read. Some pages could not be read, and I say which.

## How the products work

| Product | Who gets offers | Cost | Repayment |
|---|---|---|---|
| [Stripe Capital](https://docs.stripe.com/capital/overview) (US) | Offers are pushed to merchants. Minimums: 3 months of processing, at least USD 5,000 a year, and an average of USD 1,000 a month over the last 3 months | A flat fee added to the advance. No late, early-payment or origination fees | A percentage of Stripe sales, with minimum payments on loans |
| [Square Loans](https://squareup.com/us/en/capital) (US) | By invitation. No offer in the dashboard means not eligible | A fixed fee that never changes. Square's own worked example shows a $10,000 loan with a $1,300 fee | A fixed percentage of daily card sales, plus minimum payments |
| [PayPal Working Capital](https://www.paypal.com/us/business/financial-services/working-capital-loan) (US) | Based on account history. Up to $250,000, or $400,000 for repeat borrowers | One fixed fee, no periodic interest | A share of PayPal sales the merchant chooses |
| [Razorpay Capital](https://razorpay.com/docs/x/capital/working-capital-loans) (India) | Invitation based on internal transaction data. Applicants also give PAN for a credit report and 6 months of bank statements | Interest from 1.25% a month, loans typically 3 to 12 months | Instalments, or automatically as a percentage of settlements |

For PayPal I could read only the marketing page, so its terms are unchecked. For Pine Labs I found a [blog post](https://www.pinelabs.com/blog/revolving-power-how-applying-for-a-line-of-credit-gives-you-more-control-over-capital) describing a revolving credit line with limits tied to spending behaviour, but no page with terms or fees.

## What the platforms say about signals

- Stripe says underwriting may weigh growth, a steady record with few periods of low or zero volume, customer base size and a low unresolved-chargeback rate. A linked bank account is optional.
- Square names time on Square, processing volume and frequency, and customer mix.
- Razorpay names internal transaction data plus a credit-bureau pull.
- A [2025 NBER working paper](https://www.nber.org/papers/w33367) found that younger entrepreneurs were approved more often when lenders also used business-checking cash flows, without the lenders taking on more risk. FICO scores were noisier and biased downward for them.

I found no primary source that measures refund rate or tenure as predictors of default. Those two signals in my project come from my own assumptions, not from sources.

## What a decline has to explain

**United States.** The CFPB's [Circular 2022-03](https://www.consumerfinance.gov/compliance/circulars/circular-2022-03-adverse-action-notification-requirements-in-connection-with-credit-decisions-based-on-complex-algorithms/) says adverse-action rules apply regardless of the technology used, reasons must be specific and indicate the principal reasons, and a complex model is not a defence. Under [Regulation B, 12 CFR 1002.9](https://www.consumerfinance.gov/rules-policy/regulations/1002/9/), a notice must state specific reasons or the right to request them, and reasons must relate to the factors actually scored. Businesses with $1M or less in revenue are treated much like consumers. A second circular, 2023-03, concerns the sample notice forms. I confirmed only its title and date, and the page is marked archived, so I do not rely on it.

Stripe's own docs show how this plays out: a decline "is final", the platform does not offer account-specific eligibility insights, and the Notice of Adverse Action "provides the most detailed explanation available".

**India.** The RBI's [Digital Lending Directions, 2025](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12848) require a Key Fact Statement, need-based data collection with explicit consent and an audit trail, and a nodal grievance officer. The RBI's [FREE-AI committee report](https://www.rbi.org.in/scripts/PublicationReportDetails.aspx?ID=1306) recommends that AI decisions be explainable, fair and auditable, and that customers can challenge them. It is a committee report with recommendations. I did not establish whether any part is binding, and I read most of it.

**European Union.** [Annex III of the AI Act](https://artificialintelligenceact.eu/annex/3/) lists systems that evaluate the creditworthiness of natural persons or set their credit score. I read an unofficial mirror because the official text would not load. It covers natural persons, so a business-only score may fall outside it, though sole traders are a grey area. That last point is my reading, not a source's statement.

## Numbers I could verify

From the Federal Reserve banks' [2026 Small Business Credit Survey](https://www.fedsmallbusiness.org/2026-report-on-employer-firms), a non-random sample of 6,525 firms with 1 to 499 employees:

- 29% of applicants sought financing at online lenders, up from 17% in 2020.
- 60% of online-lender borrowers said costs were higher than expected.
- Overall, 42% received the full amount they sought, 36% some or most, and 22% none.

Numbers I could not verify: typical advance fees across the market, default rates, and a single SME credit gap figure. IFC's [page](https://www.ifc.org/en/insights-reports/2026/msme-finance-gap-in-emerging-markets-and-developing-economies) states a $4 trillion finance gap across 114 economies, while a search result attributed a larger figure to an earlier IFC report that I did not read. I am not using either number.

## What this means for the project

1. Reasons must come from the features actually used, so the underwriter builds them from its own model drivers.
2. Flat fees paid as a share of sales make true cost hard to read. The Fed survey's finding that most online borrowers found costs higher than expected is a reason to show estimated repayment time and cost.
3. Transaction history is a recognised signal, but the specific weights in my simulator are assumptions.
4. Fairness and explainability are stated expectations in more than one market, so the project checks disparities and shows what closing a gap costs.
