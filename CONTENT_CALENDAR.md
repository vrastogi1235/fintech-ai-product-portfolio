# Content calendar

## Month 1 (25 November to 24 December): shipped

Work was written ahead and released one day at a time, so commit dates are release dates. Topics matched the plan except where noted.

| Dates | What shipped |
|---|---|
| Nov 25 to Nov 26 | Repo setup, plan, synthetic payments generator |
| Nov 27 to Nov 29 | Failure taxonomy, failure analysis (a script, not a notebook), retry advisor PRD and rules version |
| Nov 30 to Dec 2 | Stripe Smart Retries teardown, metrics tree, experiment plan |
| Dec 3 to Dec 6 | Retry model and API, demo page, backtest and case study, week 1 learnings |
| Dec 7 to Dec 9 | Dispute research, Stripe dispute teardown, dispute copilot PRD |
| Dec 10 to Dec 13 | Dispute generator, copilot, API, demo and backtest, case study |
| Dec 14 to Dec 16 | Lending research, Stripe Capital teardown, underwriting PRD and risk framework |
| Dec 17 to Dec 20 | Underwriting generator, model and reasons, backtest and fairness check, case study |
| Dec 21 to Dec 24 | Support agent research, PRD and evaluation plan, agents and harness, golden set, case study, recap |

Change from plan: the support agent uses retrieval only and no language model, so it needs no API key.

## Month 2 (draft, to be revised after research)

Each item still needs a research check before it is committed to.

| Week | Idea | Why |
|---|---|---|
| 1 | Support agent v2: fresh held-out set, classifier for sensitive topics, better retrieval | Fixes the weakest result from month 1 |
| 2 | A fraud or anomaly project on a public dataset, after checking its licence | First use of real data, and a pillar not yet covered |
| 3 | UPI deep dive from NPCI primary documents: failure categories and retry safety | Closes the unverified NPCI claims and adds an India focus |
| 4 | Financial document processing: extracting fields from invoices with an evaluation set | Another pillar, with clear measurable accuracy |

The first-week item is the only one with a firm start. The rest move if research shows a better problem.
