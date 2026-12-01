# Metrics tree: payment success and recovery

North star for the retry advisor: **recovered payment value per 1,000 failed attempts**, measured against a fixed-timing baseline.

I chose recovered value over recovery rate because a rate can rise by retrying only easy cases. Value per failed attempt rewards finding the recoverable money, and a counter-metric below stops it from doing so recklessly.

## Tree

```
Net recovered value per 1,000 failed attempts
├── Recovery rate (share of failed attempts that succeed on retry)
│   ├── By failure class (soft, insufficient funds, technical, auth, pending)
│   ├── By retry delay
│   └── By rail (card, UPI)
├── Average value of recovered payments
└── Retry cost
    ├── Retries per failed attempt
    ├── Network or issuer fees triggered by excess retries
    └── Customer friction (extra prompts, duplicate-charge reports)
```

## Guardrails

| Metric | Why it matters | Alert if |
|---|---|---|
| Duplicate charge rate | A retry on a pending payment can double debit | Any increase over baseline |
| Retries on hard declines | Pure cost and issuer risk | Above 0 |
| Retries per payment | Networks limit reattempts | Above the configured cap |
| Time to final outcome | Slow recovery hurts the customer | Median rises |

## Diagnostic metrics

- Recovery rate by hour of day and by issuer, to spot outages.
- Share of failures with an unknown reason, since vague codes limit what any model can do.
- Advisor decision mix: retry now, wait, ask customer, do not retry.

## How each metric is measured here

All of these are computed on synthetic data from the simulator in this repo. Targets are not set against real benchmarks, because I could not verify an industry baseline. Any target in this project is a hypothesis to compare against the fixed-timing baseline, not a market claim.

## Review cadence (if this were live)

- Daily: guardrails.
- Weekly: recovery by class and delay, advisor decision mix.
- Per experiment: north star against holdout.
