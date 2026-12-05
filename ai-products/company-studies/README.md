# Company studies: Razorpay, Pine Labs, PayPal

Three studies on where customers of three payments companies run into trouble, and what fixing it might be worth. Each starts from public posts and official records and ends in a product proposal and a value model.

Read first: the [Razorpay evidence note](../../research/company-studies/razorpay-evidence.md).

## How the data was gathered

- Public sources only, through Agent Reach's public routes, Apple's public review feed, and official databases. No logins, no cookies, no attempt to get around a login wall.
- Each record is one public post, review or ruling. I wrote a one-sentence paraphrase and gave it themes. No usernames, quotes, business names or links inside the summary, and `complaints.py` rejects any record that has them.
- Counts describe a non-random sample. They are not complaint rates, and they say nothing about who is right in any one case.

## Run it

Needs Python 3.12 and nothing beyond the standard library.

```
python report.py razorpay      # theme, cluster, who-is-writing and quarter tables
python -m unittest -q          # includes a privacy check on every record in data/
```

## Files

| File | What it does |
|---|---|
| `complaints.py` | Loads and validates records, rejects personal detail, counts themes and finds themes shared across companies |
| `report.py` | Prints the evidence tables for one company |
| `data/` | One annotated dataset per company |

## Limits

- Reddit and a few other public sources only. Platforms that need a login are not covered.
- Search-result text, not always the full thread.
- Self-selected writers, mostly small merchants and developers.
- Company replies are mostly not visible, so silence does not mean no reply.
