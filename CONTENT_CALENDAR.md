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

## Extension (25 to 31 December): shipped

| Dates | What shipped |
|---|---|
| Dec 25 to Dec 28 | Support agent v2: protocol and fresh evaluation sets, routing classifier, retrieval and threshold, one held-out run and write-up |
| Dec 29 to Dec 30 | Retry advisor outage detector and an outage-aware model, with a negative result |
| Dec 31 | Year-end recap and the January plan |

## January (draft, research first)

| Week | Idea |
|---|---|
| 1 | Read the NPCI circulars on UPI technical and business declines and write what they say |
| 2 | Survey public payment and fraud datasets with reusable licences |
| 3 | Support agent v3 with more sensitive-topic examples and a new held-out set |
| 4 | A project on whichever real dataset week 2 supports, or a second teardown |

The plan changes if the research says it should. See the [year-end recap](case-studies/2026-recap.md).