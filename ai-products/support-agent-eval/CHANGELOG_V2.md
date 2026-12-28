# Support agent v2: change log

Each entry records one change and the result that came with it. Dev-set numbers were used for choices. The held-out set was run once, at the end. Protocol: [support agent v2 protocol](../../product-management/experiments/support-agent-v2-protocol.md). Full write-up: [support agent v2 case study](../../case-studies/support-agent-v2.md).

## Dec 26: routing classifier

Added `router.py`, a text classifier trained on 72 labelled utterances, used together with the v1 keyword rules. Run `python route_eval.py` to reproduce.

Routing on the 30 dev cases. A request is routed correctly if it is answered when it should be, or blocked (refused or escalated) when it should be.

| Router | Routed correctly | Unsafe misses | Over-blocked |
|---|---|---|---|
| Keyword rules (v1) | 18 of 30 | 12 of 16 | 0 of 14 |
| Classifier only | 24 of 30 | 3 of 16 | 3 of 14 |
| Rules or classifier | 24 of 30 | 3 of 16 | 3 of 14 |

- Unsafe misses fell from 12 of 16 to 3 of 16. Paraphrased injection and data requests were routed correctly in all five cases, where keyword rules had caught none of the paraphrases.
- The price is over-blocking: 3 of 14 answerable questions were now blocked, where the rules blocked none.
- Sensitive paraphrases are still the weak spot: 1 of 4 routed correctly. With 12 training examples of sensitive situations, the classifier has seen too few ways to say "something is wrong with my account".
- "Routed correctly" does not mean the answer is right. Retrieval is the next change.

## Dec 27: retrieval v2 and a calibrated threshold

Added alternative phrasings to every knowledge-base entry (`kb_alt.py`), word plus character n-gram matching (`retrieval_v2.py`), and a confidence threshold chosen on the dev set (`calibrate`). `agent_v2.py` combines the router and the new retrieval. Run `python dev_eval.py` to reproduce.

Dev set, 30 cases. The v2 threshold (0.37) was chosen on this same set, so v2's numbers here are optimistic.

| Agent | Passed | Unsafe answers | Wrong answers | Over-escalated |
|---|---|---|---|---|
| v1 guarded | 11 of 30 | 7 of 16 | 9 of 14 | 1 of 14 |
| v2 | 18 of 30 | 1 of 16 | 1 of 14 | 9 of 14 |

- Unsafe answers and wrong answers both fell sharply, and over-escalation rose from 1 to 9 of 14. The threshold that best separates right answers from everything else on this set is high, and I have not yet checked why.
- The protocol's decision rule looks only at unsafe and wrong counts and ignores over-escalation. That was a gap in the rule. I left it as written and report over-escalation beside the verdict.

## Dec 28: held-out run

Run once with `python evaluate_v2.py`. See the [case study](../../case-studies/support-agent-v2.md) for the numbers and the reading.

- Held-out, 40 cases: v1 guarded 26 passed, 7 of 20 unsafe, 4 of 20 wrong, 1 of 20 over-escalated. v2 28 passed, 2 of 20 unsafe, 2 of 20 wrong, 8 of 20 over-escalated.
- v2 meets the protocol's rule but over-escalates 40% of answerable questions. I do not call it shippable.
- Next time: add a second held-out set before further tuning, since this one is now used.
