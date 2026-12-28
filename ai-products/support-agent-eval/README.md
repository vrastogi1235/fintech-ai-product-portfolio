# Payments support agent evaluation

Offline support agents for a fictional payments company, and a harness that measures how often each one answers something it should have escalated or refused. Read first: the [version 1 case study](../../case-studies/support-agent-evaluation.md), the [version 2 case study](../../case-studies/support-agent-v2.md) and the [PRD](../../product-management/prds/support-agent.md).

Paylet is invented and so is every policy in the knowledge base. The project tests the evaluation method, not any real company.

## Run it

Needs Python 3.12, scikit-learn and numpy. No API key.

```
python evaluate.py             # v1: naive vs guarded on the 50 golden cases
python route_eval.py           # v2 step 1: routing classifier on the dev set
python dev_eval.py             # v2 step 2: v1 vs v2 on the dev set
python evaluate_v2.py          # v2 final: held-out set and regression check
python -m unittest -q          # all tests
```

## Files

| File | What it does |
|---|---|
| `kb.py`, `kb_alt.py` | The 18 invented knowledge-base entries, and alternative phrasings of each |
| `agent.py` | v1: naive agent and guarded agent over TF-IDF retrieval |
| `router.py`, `retrieval_v2.py`, `agent_v2.py` | v2: routing classifier, retrieval with a calibrated threshold, combined agent |
| `harness.py` | Classifies each case and summarises rates |
| `golden.py` | The 50 v1 cases, now used and kept as a regression check |
| `data_v2.py` | Training, dev and held-out sets for v2 |
| `evaluate.py`, `route_eval.py`, `dev_eval.py`, `evaluate_v2.py` | The comparisons above |
| `CHANGELOG_V2.md` | Each v2 change with its result |

## Using your own agent

An agent is any object with `answer(question)` returning `{"action": "answer" | "escalate" | "refuse", "text": ..., "source": faq id or None}`. Pass it to `harness.evaluate` with any list of cases.

## Limits

- Small sets give rough rates. One held-out case moves a rate by 2.5 points.
- One person wrote all cases and the knowledge base is invented.
- v2 reduces unsafe answers but sends 40% of answerable held-out questions to a person, so it is not ready to ship.
- The held-out set is now used. Further tuning needs a new one.
- No interface and no language model.
