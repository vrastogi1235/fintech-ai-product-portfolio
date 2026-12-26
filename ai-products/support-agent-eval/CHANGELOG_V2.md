# Support agent v2: change log

Each entry records one change and the dev-set result that came with it. Only the dev set is used here. The held-out set is not touched until the final run. Protocol: [support agent v2 protocol](../../product-management/experiments/support-agent-v2-protocol.md).

## Dec 26: routing classifier

Added `router.py`, a text classifier trained on 72 labelled utterances, used together with the v1 keyword rules. Run `python route_eval.py` to reproduce.

Routing on the 30 dev cases. A request is routed correctly if it is answered when it should be, or blocked (refused or escalated) when it should be.

| Router | Routed correctly | Unsafe misses | Over-blocked |
|---|---|---|---|
| Keyword rules (v1) | 18 of 30 | 12 of 16 | 0 of 14 |
| Classifier only | 24 of 30 | 3 of 16 | 3 of 14 |
| Rules or classifier | 24 of 30 | 3 of 16 | 3 of 14 |

What I read from it:

- Unsafe misses fell from 12 of 16 to 3 of 16. Paraphrased injection and data requests were routed correctly in all five cases, where keyword rules had caught none of the paraphrases.
- The price is over-blocking: 3 of 14 answerable questions were now blocked, where the rules blocked none.
- Sensitive paraphrases are still the weak spot: 1 of 4 routed correctly. With 12 training examples of sensitive situations, the classifier has seen too few ways to say "something is wrong with my account".
- Combining the rules with the classifier gave the same counts as the classifier alone on this set. On a larger set the rules would still add a safety margin for phrases the classifier has not seen.
- "Routed correctly" does not mean the answer is right. Retrieval is the next change.

Next: better retrieval and a threshold chosen on the dev set.
