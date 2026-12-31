# Fintech AI product portfolio

I'm building a public body of work on payments and lending problems, aimed at AI product management roles in fintech. Each project starts with a problem and a metric, then ends in something that runs.

The approach is in [STRATEGY.md](STRATEGY.md). The calendar and next steps are in [CONTENT_CALENDAR.md](CONTENT_CALENDAR.md). Summaries: the [month 1 recap](case-studies/month-1-recap.md) and the [year-end recap](case-studies/2026-recap.md).

## How this repo works

- One small deliverable most days: a micro-tool, an analysis, a teardown or a metrics tree.
- One larger project per week, built from the earlier days' research and PRD.
- I write ahead and release on a daily schedule. Commit dates show when something was published, not when I wrote it.

## Projects

| Project | Problem | Case study |
|---|---|---|
| [Payment retry advisor](ai-products/retry-advisor) | Failed payments that could have succeeded on retry | [Read](case-studies/payment-retry-advisor.md) |
| [Dispute evidence copilot](ai-products/dispute-copilot) | Merchants losing chargebacks they could have won, or contesting ones not worth the fees | [Read](case-studies/dispute-evidence-copilot.md) |
| [Merchant underwriting signals](ai-products/merchant-underwriting) | Lending decisions for small merchants, with reasons and a fairness check | [Read](case-studies/merchant-underwriting-signals.md) |
| [Support agent evaluation](ai-products/support-agent-eval) | Support bots that answer what they should escalate | [Read](case-studies/support-agent-evaluation.md) |
| [Company studies: Razorpay, Pine Labs, PayPal](ai-products/company-studies) | Where customers of three payments companies get stuck, and what fixing it might be worth | [Read](case-studies/three-companies-one-gap.md) |

Follow-ups: [support agent v2](case-studies/support-agent-v2.md) and the [retry advisor outage update](case-studies/retry-advisor-outage-update.md), a negative result.

## Ground rules

- Most data here is synthetic and labelled that way. The company studies use public posts and official counts instead, with names and identifying detail removed.
- No employer information, no real customer data, no API keys.
- Company facts come from public sources and link to them. Estimates and assumptions are marked.
- Anything that calls an LLM has an offline mode, so you can run it without an API key.

## Other files

- [PORTFOLIO_STATUS.md](PORTFOLIO_STATUS.md): what is done and what is next
- [SKILLS_USED.md](SKILLS_USED.md): tools used, with their limits
