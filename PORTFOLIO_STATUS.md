# Portfolio status

Last updated: 2026-12-28

## Completed
- Four projects, all on synthetic data: [payment retry advisor](case-studies/payment-retry-advisor.md), [dispute evidence copilot](case-studies/dispute-evidence-copilot.md), [merchant underwriting signals](case-studies/merchant-underwriting-signals.md), [support agent evaluation](case-studies/support-agent-evaluation.md).
- Support agent v2, run once on a held-out set: [write-up](case-studies/support-agent-v2.md). It cut unsafe answers but over-escalates, so it is not ready to ship.
- Company studies on Razorpay, Pine Labs and PayPal: [the shared gap](case-studies/three-companies-one-gap.md), with evidence notes, value models and PRDs for each.
- Product teardowns: Stripe Smart Retries, Stripe dispute flow, Stripe Capital.
- Research: payment failure taxonomy, failure analysis, dispute lifecycle, merchant lending and rules, safe support agents.
- [Month 1 recap](case-studies/month-1-recap.md).

## Active
Retry advisor follow-up: detecting issuer outages so the advisor can retry sooner when there is none.

## Known gaps
- No real data. Everything quantitative comes from simulators.
- Demo pages are minimal, and the support agent has none.
- NPCI figures and card network rules are not yet checked against primary sources.
- The support agent's held-out set is now used. Further tuning needs a new one.

## Skills used
See SKILLS_USED.md.

## Next action
Build an outage detector for the retry advisor and test it against the simulator's known outage windows.
