# Case study: Razorpay and the cases nobody can see into

## The question

If I were a product manager at Razorpay, what would I fix to grow share and profit? I started from what customers say in public instead of from a guess.

## What I did

1. Read and labelled 82 public Reddit threads about Razorpay with a theme and one neutral sentence each, with names and identifying detail removed. The [evidence note](../research/company-studies/razorpay-evidence.md) has the method, the counts and the limits.
2. Looked for the pattern behind the counts.
3. Sized the fix with a [value model](../research/company-studies/razorpay-value.md) whose inputs are each labelled real, derived or assumed.
4. Wrote a [PRD](../product-management/prds/razorpay-held-case-status.md) and a small [case timeline prototype](../ai-products/company-studies/case_status.py).

## What I found

Support and communication come up in 32% of the sample, more than any single product failure. Three situations repeat:

- A merchant whose settlements are held for a review, who answers every request and still cannot learn what is outstanding or when it ends.
- A payer whose refund or failed-but-debited payment sits between a merchant, the gateway and a bank, with nobody who owns it.
- A new merchant or developer blocked at the start with a ticket that stays open.

They share one gap: a case with no visible status, owner or end date.

## What I proposed

A status layer: for any case where money is held or in flight, show the current step, who has to act, how long they have and what happens next. A step past its time goes to a person and the customer is told. Reasons stay general, because showing how reviews work could help bad actors, and that needs compliance review.

## What it might be worth

Under placeholder inputs, a status layer for held merchants pays for itself in the first year at about 6,350 held merchants a year. It loses money if held merchants rarely leave: at a 10% chance of leaving, the net is negative. The number that matters most is how often held merchants actually leave compared with similar merchants who were not held, which only Razorpay can measure.

## What this does not show

- It is a sample of public posts, mostly from small merchants and developers, written by people with a problem. It says nothing about how often these cases happen.
- Many posts are one side of a story. Reviews and holds can be justified.
- Every input in the value model except the pricing context is an assumption.
- I did not verify Razorpay's financials, licences or regulatory matters, so none appear in the study.
- X and Facebook need a login and YouTube rate-limited the search, so the sample is Reddit only.

## What I would do next

Ask Razorpay's team for three numbers: held merchants a year, churn of held merchants against a comparable group, and tickets per held case. Then replace the placeholders and decide.

## Honest score (my own review)

| Area | Score | Why |
|---|---|---|
| Problem relevance | 8 | Built from what customers say in public |
| Product thinking | 7 | Clear problem, proposal, metrics and experiment, but no access to real data |
| Technical implementation | 6 | Small model and prototype, tested |
| User experience | 3 | A timeline model, no interface |
| Documentation | 8 | Method, limits and sources are written down |
| Originality | 7 | Starts from public complaints and labels every assumption |
| Industry relevance | 8 | A live problem for any payments gateway |
| Recruiter appeal | 7 | Shows judgement, held back by Reddit-only evidence |
