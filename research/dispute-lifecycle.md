# Research: how card disputes work for merchants

Next project area is dispute handling. This note sets out the process as documented publicly, so the product problem is grounded before any design. Sources are Stripe's and PayPal's public documentation. I did not read the card network rulebooks, so network-level rules are not stated here.

## Lifecycle on Stripe

Source: [How disputes work](https://docs.stripe.com/disputes/how-disputes-work).

1. Early warning. Stripe says about 40% of Visa and Mastercard early fraud warnings become fraud disputes, varying by network and amount.
2. Enquiry. Mostly Amex and Discover. Stripe says Visa and Mastercard no longer use enquiries. An enquiry closes after 120 days if it does not escalate.
3. Chargeback. The disputed amount plus a fee is taken from the balance. Cardholders can usually dispute within 120 days. The merchant typically has 7 to 21 days to respond, depending on the network, and missing the deadline loses the dispute.
4. Issuer decision. Usually 60 to 75 days. The whole process often takes two to three months.
5. Appeals. Pre-arbitration and arbitration exist for eligible businesses. I did not read those pages.

## Evidence rules that shape the product

Source: [Responding to disputes](https://docs.stripe.com/disputes/responding).

- Evidence can be submitted once, with no edits afterwards.
- One file per evidence type, 4.5 MB combined, and no audio, video or external links.
- Visa Compelling Evidence 3.0: Stripe evaluates eligible Visa fraud disputes (reason 10.4) automatically.

A one-shot submission with tight limits means a merchant who gets it wrong cannot fix it. That is a clear product opportunity: guidance before the submit button.

## Fees (Stripe)

Source: [Stripe pricing update](https://support.stripe.com/questions/june-2025-pricing-updates-for-disputes). Effective for disputes from 17 June 2025: a received fee plus a countered fee if contested. For the US, $15 and $15. For India, INR 1,000 and INR 1,000. The received fee is generally not refunded, so contesting a small dispute can cost more than it recovers.

## Lifecycle on PayPal

Source: [PayPal disputes lifecycle](https://developer.paypal.com/disputes/disputes-lifecycle.md).

- An inquiry gives 20 days for direct resolution.
- A claim follows, which PayPal's API labels as a chargeback. The merchant can accept, offer a resolution, or submit evidence.
- Pre-arbitration and arbitration are further appeal steps. Appeal period lengths are not on that page.

PayPal Seller Protection evidence centres on shipping proof with a trackable delivery. Fee amounts for PayPal disputes are not verified here.

## Problems a PM could pick from

1. Merchants do not know which disputes are worth contesting after fees.
2. Evidence is one-shot and format-limited, so avoidable mistakes lose cases.
3. Deadlines are short and differ by network.
4. Reason codes are many and hard to map to what evidence works.

## Verified numbers used here

Only the figures cited above. I could not verify an industry-wide chargeback cost or average win rate, so none appears in this repo.

## Next

The 8 December teardown looks at how a documented dispute flow handles these problems, and the dispute copilot PRD follows.
