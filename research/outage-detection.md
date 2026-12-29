# Outage detection for the retry advisor

The [retry advisor case study](../case-studies/payment-retry-advisor.md) listed outage detection as a next step. If an issuer is down, retrying soon wastes an attempt and waiting is right. If it is not, the advisor can retry sooner. This note builds a detector and checks it against the simulator's known outages. The simulator and its outages are mine, so the results describe the method, not real issuers.

## How it works

`outage.py` flags an attempt when its issuer looked down just before it: in the last 30 minutes the issuer had at least 5 failures, and its failure rate was at least three times the overall rate so far. The flag uses only earlier attempts, so it could run live. Tests check that later attempts and the attempt's own outcome cannot change a flag. The thresholds were fixed before I ran the evaluation.

## Result

200,000 simulated attempts over 30 days, with 24 outage windows of two hours (three per issuer). Run `python evaluate_outage.py` to reproduce.

| | Count |
|---|---|
| Attempts inside an outage | 1,712 |
| Of those, flagged | 1,353 (79%) |
| Attempts outside an outage | 198,288 |
| Of those, wrongly flagged | 1,516 (0.76%) |
| Precision of a flag | 47% |

## How to read it

- The detector finds most of an outage (79% of attempts inside one) but not the first stretch, since it needs five failures to fire.
- Fewer than half of its flags are right (47%). Outages are rare, at under 1% of attempts, so even a 0.76% false-alarm rate produces nearly as many wrong flags as right ones.
- Outages are a small part of the failures. Of 15,906 failed attempts, 782 (5%) fell inside an outage, and 625 of those were flagged. The earlier claim in my notes that outages might be a large share of failures does not hold in this simulator: they are 5% of all failures, and 782 of the 4,374 technical failures (18%).
- That caps what outage-aware timing can win here, which the next step measures.

## Limits

- Thresholds are fixed and untuned. Real outages are partial, uneven and overlapping, unlike two clean hours.
- A simulator that makes failures six times likelier during an outage is easier to detect than a real one.
- No cost is put on a false flag. A wrong flag delays a retry, and a missed outage wastes one.
