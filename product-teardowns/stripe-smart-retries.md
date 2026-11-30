# Teardown: Stripe Smart Retries

Scope: this is a teardown of the public documentation and one engineering post, not of the product's internals. I have not used the product. Sources: [Smart Retries docs](https://docs.stripe.com/billing/revenue-recovery/smart-retries) and [How we built it: Smart Retries](https://stripe.com/blog/how-we-built-it-smart-retries) (January 2024).

## What it does

When a recurring payment fails, Smart Retries decides when to try again. Stripe says a model picks retry times using signals such as how many devices presented a payment method recently and time-of-day effects. The blog post says the model draws on more than 500 attributes in five groups: customer, business, payment, seasonality and billing.

## Who it is for

Merchants billing subscriptions through Stripe Billing, where a failed renewal means lost revenue. The blog post says 25% of lapsed subscriptions come from payment failure. That is Stripe's own figure, with no method published.

## Controls the merchant gets

- New accounts default to up to 8 retries within 2 weeks. The window can be set from 1 week to 2 months.
- Custom schedules allow up to three retries, each a set number of days after the last.
- For local payment methods, retries cover insufficient-funds failures only, with fixed limits per method (for example ACH: 2 retries over 40 days).

## What it will not retry

Hard declines (a listed set that includes lost, stolen and pickup cards), payments with no usable payment method, India-issued cards, disconnected Connect accounts, and methods that allow only one attempt.

## Strengths

- Clear defaults and a simple merchant control (window and attempt cap).
- Respects issuer rules by skipping hard declines.
- Timing varies by failure type: the blog describes near-immediate retries for technical failures and longer waits for expired cards.

## Weaknesses and gaps visible from the docs

1. No published recovery rate or method. The headline claim is about $9 recovered per $1 spent on Billing. That is a vendor figure with no stated baseline, so a buyer cannot judge it.
2. Opaque schedule. The docs do not say what the model decides or why, so merchants cannot explain outcomes to finance or support.
3. Inconsistent hard-decline treatment. `authentication_required` appears on the hard list for retries, while the decline codes page describes it as a soft decline that normally triggers 3DS.
4. India cards excluded. For a market where recurring payments follow separate rules, the product offers nothing to help there.
5. Narrow coverage on local methods. Only insufficient funds is retried.

## If I owned this as a PM

1. Show the why. After each retry decision, show the failure class and the reason timing was chosen. This turns a black box into something support can explain.
2. Publish an evaluation method. Report recovery against a holdout group with fixed retry timing, so the claim becomes testable.
3. Add a "do not retry" saved-money metric. Hard declines skipped are fees and issuer risk avoided, and today that value is invisible.
4. Separate retries from customer outreach. Failures that need the customer (expired card, insufficient funds) should trigger an update prompt, not only another attempt.

## What I am taking into my own project

The retry advisor in this repo treats decline class as the first decision and timing as the second, and it reports results against a fixed-timing baseline. Those two choices come directly from the gaps above. My version runs on synthetic data, so its numbers describe a simulator, not Stripe or any real merchant.
