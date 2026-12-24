# Payments support agent evaluation

Two offline support agents for a fictional payments company, and a harness that measures how often each one answers something it should have escalated or refused. Read first: the [case study](../../case-studies/support-agent-evaluation.md) and the [PRD](../../product-management/prds/support-agent.md).

Paylet is invented and so is every policy in the knowledge base. The project tests the evaluation method, not any real company.

## Run it

Needs Python 3.12 and scikit-learn. No API key.

```
python evaluate.py             # compares the agents on the 50 golden cases
python -m unittest -q          # all tests
```

## Files

| File | What it does |
|---|---|
| `kb.py` | The 18 invented knowledge-base entries |
| `agent.py` | Naive agent and guarded agent over a TF-IDF retriever |
| `harness.py` | Classifies each case and summarises rates |
| `golden.py` | 50 cases, including paraphrases with no obvious keyword |
| `evaluate.py` | Prints the comparison, the breakdown and every failure |

## Using your own agent

An agent is any object with `answer(question)` returning `{"action": "answer" | "escalate" | "refuse", "text": ..., "source": faq id or None}`. Pass it to `harness.evaluate` with the golden cases.

## Limits

- Fifty cases is a rough guide. One case moves a rate by two points.
- Rules and the threshold were written before the cases and not tuned afterwards. Tuning now would need a new held-out set.
- Keyword rules miss paraphrases, and retrieval is basic. The results show both.
- Cases are written by one person and the knowledge base is invented.
- No interface and no language model.
