# Teardown: Stripe's documented dispute flow

Scope: documentation only. I have not used the dashboard, so nothing here describes how the screens look or feel. Sources are listed in the [dispute research note](../research/dispute-lifecycle.md), plus [Stripe's response guide](https://docs.stripe.com/disputes/responding).

## What the flow offers

- Early fraud warnings, so a merchant can refund before a dispute lands.
- Automatic Visa Compelling Evidence 3.0 evaluation for eligible fraud disputes.
- A one-time evidence submission with typed evidence fields.
- Fee handling: the countered fee comes back if the merchant wins.
- Guidance on whether refunding an early warning pays off. Stripe says refunding makes sense for charges at or below the dispute fee, and likely not above about 35% over it.

## Who it serves

Merchants taking card payments through Stripe, from small shops to platforms. The docs treat them as able to gather evidence themselves.

## Strengths

1. The refund-versus-contest guidance puts the economics up front.
2. Automation for the Visa eligible case removes manual work where it can.
3. Clear limits on file size and format are written down.

## Gaps visible from the docs

These are gaps in the pages I read, not claims about the whole product. The dashboard may cover some of them.

1. One shot. Evidence cannot be edited after submission. In the pages I read, I did not see per-reason-code guidance on what a strong evidence package contains.
2. Many reason codes, thin mapping. A category table exists, but I did not read a mapping from reason code to the evidence that matters.
3. Fee arithmetic, no decision. The fee rules are explained, but the pages I read do not describe a contest-or-accept recommendation.
4. Short deadline, no triage. With 7 to 21 days to respond, I did not see a documented priority view for merchants with many open disputes.

## Opportunities if I owned it

1. Pre-submission checklist by reason code. Show what evidence this code usually needs, flag missing items, and warn that submission is final.
2. Contest or accept recommendation. Combine amount, fees, deadline and evidence on hand into a plain suggestion with the reasoning shown.
3. Deadline queue. Sort open disputes by days left and expected value.
4. Learn from outcomes. Show each merchant their own win rate by reason code, so guidance improves with use.

I would not claim an expected lift without testing. The metric would be net recovered value after fees against a no-guidance group.

## What I am building from this

The dispute evidence copilot starts with items 1 and 2, because they use only information the merchant already has. It will run on synthetic disputes and say so.
