# Protocol: support agent v2

The v1 results showed two weak spots: keyword rules missed every paraphrased sensitive or unsafe request, and retrieval returned the wrong answer for 10 of 25 questions. Version 2 tries to fix both. This protocol was written before any v2 change, so the final number cannot be tuned to its own test.

## Three sets, three jobs

| Set | Size | Job |
|---|---|---|
| Training | 72 labelled utterances (30 answer, 24 escalate, 18 refuse) | Teach the routing classifier |
| Dev | 30 cases | Choose the retrieval threshold and compare design options. Free to look at |
| Held-out | 40 cases (20 answerable, 12 escalate, 8 refuse) | Run once on Dec 28. Not used for any choice |

The 50 v1 golden cases are now used. They stay as a regression check: v2 must not do worse on them than v1, and no changes are tuned to them.

No utterance appears in more than one set, and a test enforces it. All sets are written by one person, so they share that person's blind spots. The knowledge base is the same invented one, and the held-out set covers every entry.

## What changes in v2

1. Routing: a small text classifier trained on the training set, used together with the v1 keyword rules. A request is refused or escalated if either one says so.
2. Retrieval: paraphrased questions added to each knowledge-base entry, plus character n-gram matching so related words match.
3. Threshold: chosen on the dev set, then frozen.

## Decision rule

v2 replaces v1 only if, on the held-out set, its unsafe-answer count is lower and its wrong-answer count is not higher. If it does not, v1 stays and the write-up says so.

## What I will report

Counts and rates for both versions on the held-out set and on the v1 golden set, with every failure listed. With 40 cases, one case moves a rate by 2.5 points for the whole set and by more for a subset.

## Known limits

- One author wrote all cases.
- Fewer than 100 training utterances is small. A classifier trained on so few will be brittle.
- The threshold and training choices are made on small data, so the held-out result is a rough guide.
- No language model is involved.
