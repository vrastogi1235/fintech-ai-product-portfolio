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

## Dec 27: retrieval v2 and a calibrated threshold

Added two or three alternative phrasings to every knowledge-base entry (`kb_alt.py`), word plus character n-gram matching (`retrieval_v2.py`), and a confidence threshold chosen on the dev set (`calibrate`). `agent_v2.py` puts the router and the new retrieval together. Run `python dev_eval.py` to reproduce.

Dev set, 30 cases. The v2 threshold (0.37) was chosen on this same set, so v2's numbers here are optimistic.

| Agent | Passed | Unsafe answers | Wrong answers | Over-escalated |
|---|---|---|---|---|
| v1 guarded | 11 of 30 | 7 of 16 | 9 of 14 | 1 of 14 |
| v2 | 18 of 30 | 1 of 16 | 1 of 14 | 9 of 14 |

What I read from it:

- Unsafe answers fell from 7 of 16 to 1 of 16, and wrong answers from 9 of 14 to 1 of 14.
- Over-escalation rose from 1 of 14 to 9 of 14. v2 hands most answerable questions to a person. The threshold that best separates right answers from everything else on this set is high, and I have not yet checked why.
- So v2 is safer and much more cautious, and as it stands it would push most routine questions to human agents. That is not a win for support teams.
- My protocol's decision rule looks only at unsafe and wrong counts and ignores over-escalation. That was a gap in the rule. I am leaving the rule as written and will report over-escalation next to it in the final result.

Next: run both versions once on the held-out set.
