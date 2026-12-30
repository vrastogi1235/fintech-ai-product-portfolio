# Retry advisor update: does knowing about outages help?

A negative result, written up because it is a result.

## The hypothesis

The [retry advisor](payment-retry-advisor.md) waits 360 minutes before retrying a technical failure, because that recovered slightly more than 60 minutes. Some technical failures come from issuer outages, and the advisor cannot tell those apart. My hypothesis: if it could tell when an issuer is down, it could retry sooner when there is no outage, and recover as much without making customers wait.

## What I built

- An [outage detector](../research/outage-detection.md) that flags an attempt when its issuer looked down just before it, using only earlier attempts. It found 79% of the attempts inside an outage and was right about 47% of the time it fired.
- A second model that receives the flag as an extra input, and a [backtest](../ai-products/retry-advisor/backtest_outage.py) with the same time-ordered split as before.

## Result

200,000 simulated attempts. The models trained on the earlier 70% of failures and were scored on the later 30% (4,772 failures, 175 flagged as an outage).

| Policy | Recovered INR per 1,000 failures | Difference vs fixed 60 minutes (95% range) | Average delay chosen (min) |
|---|---|---|---|
| Fixed 60 min for everything | 241,816 | baseline | 60 |
| Model without outage flag | 343,692 | +38,459 to +186,852 | 452 |
| Model with outage flag | 345,362 | +39,450 to +187,660 | 453 |

With the flag minus without it: +1,670, with a 95% range of 0 to +5,063.

For technical failures, both models chose 360 minutes whether or not the attempt was flagged.

## How to read it

- The flag changed almost nothing. The gain is +1,670 on a base of about 344,000, and the range reaches zero.
- The hypothesis is not supported here. Without an outage, the model still prefers 360 minutes for technical failures, so there was no earlier retry for the flag to unlock.
- The reason sits in my own simulator. I set the recovery odds for technical failures to rise with delay (61% at an hour and 66% at six hours), so waiting wins whether or not an outage is going on. The flag matters only through the rule that a retry inside an outage window is much less likely to work, and 5% of failures fall in one.
- This is a statement about the simulator and not about real issuers. In real traffic the recovery curve after a non-outage technical failure could flatten sooner, and then the flag would change decisions.

## What I learned

1. A plausible feature can add nothing. I expected a gain and measured one that the interval cannot tell from zero.
2. Check how big the problem is before building the fix. Only 5% of failures happen inside an outage, and a quick count at the start would have capped the expected gain.
3. A negative result still tells you where to look: the useful question is whether real recovery curves flatten, and that needs real data.

## What I would do next

- Test on real or realistic retry logs where the recovery curve differs by cause.
- Measure the cost of waiting in the metric (customer time), so a retry that recovers the same money sooner scores better.
- Keep the detector. It is cheap, tested and honest about its error rate, and it may matter once outages are a bigger share of failures.
