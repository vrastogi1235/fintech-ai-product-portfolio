# Fintech AI product portfolio

I'm building a public body of work on payments and lending problems, aimed at AI product management roles in fintech. Each project starts with a problem and a metric, then ends in something that runs.

The first 30 days are mapped in [CONTENT_CALENDAR.md](CONTENT_CALENDAR.md). The approach is in [STRATEGY.md](STRATEGY.md).

## How this repo works

- One small deliverable most days: a micro-tool, an analysis, a teardown or a metrics tree.
- One larger project per week, built from the earlier days' research and PRD.
- Larger projects get their own repo and are linked from here.
- I write ahead and release on a daily schedule. Commit dates show when something was published, not when I wrote it.

## Projects

| Project | Problem | Status |
|---|---|---|
| [Payment retry advisor](ai-products/retry-advisor) | Failed payments that could have succeeded on retry | In progress |
| Dispute evidence copilot | Merchants losing chargebacks for missing evidence | Planned |
| Merchant cash-flow underwriting signals | Lending decisions for small merchants with thin files | Planned |
| Payments support agent with evaluation | Support answers that are fast but wrong | Planned |
| [Company studies: Razorpay, Pine Labs, PayPal](ai-products/company-studies) | Where customers of three payments companies get stuck, and what fixing it might be worth | [Read](case-studies/three-companies-one-gap.md) |

## Ground rules

- Most data here is synthetic and labelled that way. The company studies use public posts and official counts instead, with names and identifying detail removed.
- No employer information, no real customer data, no API keys.
- Company facts come from public sources and link to them. Estimates and assumptions are marked.
- Anything that calls an LLM has an offline mode, so you can run it without an API key.

## Repo files

- [STRATEGY.md](STRATEGY.md): positioning, stack and publishing rules
- [CONTENT_CALENDAR.md](CONTENT_CALENDAR.md): the 30-day plan
- [PORTFOLIO_STATUS.md](PORTFOLIO_STATUS.md): what is done and what is next
- [SKILLS_USED.md](SKILLS_USED.md): tools and skills used, with their limits
