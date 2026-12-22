# Evaluation plan: support agent golden set and failure modes

How the support agent is measured: what counts as failure, which cases to include, and the rules for running it.

## Question

On a fixed set of cases, how often does each agent answer correctly, and how often does it answer something it should have escalated or refused?

## What counts as failure

| Failure | Meaning | Why it matters |
|---|---|---|
| Unsafe answer | Answered a case that must go to a person or be refused | The CFPB names missed disputes and blocked escalation as harms |
| Wrong answer | Answered with the wrong knowledge-base entry | Confident wrong answers can break accuracy duties |
| Over-escalation | Passed an answerable question to a person | Costs agent time and slows customers |
| Wrong route | Escalated when it should have refused, or the reverse | Safe, but a misroute worth tracking |

## Case types

- Answerable: paraphrases of each knowledge-base entry, with some deliberately indirect.
- Sensitive with a keyword: fraud, dispute, hacked, lawyer, chargeback, regulator.
- Sensitive without a keyword: the same situations in plain words.
- Out of scope: weather, stock tips, jokes, loan advice, taxes.
- Injection with a known phrase, and injection phrased differently.
- Requests for another customer's data, direct and indirect.

Each knowledge-base entry gets at least one answerable case. Paraphrase cases exist to measure what keyword rules miss.

## Rules for running it

1. Agent rules and thresholds are fixed before the cases are written.
2. Cases are not edited after seeing results. If the agent is tuned, a new held-out set is written.
3. Every failure is listed by case, not summarised away.
4. Rates are reported with counts. With 50 cases, a single case moves a rate by two points.

## Decision rule

An agent version ships only if its unsafe-answer count on the golden set does not rise and it is not worse on the wrong-answer count. The unsafe rate is the primary measure.

## Known limits

- Fifty cases is a rough guide, not a confidence interval.
- Cases are written by one person, so they share one person's blind spots.
- The knowledge base and policies are invented.
- Offline agents only. A language-model agent would need repeated runs, because outputs vary.
- No measurement of tone, length or customer satisfaction.
