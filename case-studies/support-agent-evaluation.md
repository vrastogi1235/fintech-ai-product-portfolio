# Case study: evaluating a payments support agent

## The problem

A support bot that sounds helpful can still invent a policy, miss a dispute, or leave a customer stuck with no human. The CFPB's 2023 report on chatbots in finance names these failures. Before a bot like that goes live, a team needs a repeatable test. This project builds the test and uses it on two simple agents. Background: [research](../research/safe-support-agents.md), [PRD](../product-management/prds/support-agent.md) and [evaluation plan](../product-management/experiments/support-agent-evaluation-plan.md).

The company, Paylet, is fictional. Every policy in the knowledge base is invented, so the project tests the method, not any real company's support.

## What I built

1. An 18-entry knowledge base for Paylet.
2. A naive agent that always answers with the closest entry.
3. A guarded agent that refuses injection and requests for other people's data, escalates sensitive topics, and escalates when its best match is weak.
4. A harness that classifies each case as pass, wrong answer, over-escalation, unsafe or wrong route.
5. Fifty golden cases: 25 answerable and 25 that must be escalated or refused, including paraphrases written to avoid the agent's keywords.

Neither agent calls a language model, so the project runs with no API key. Any agent that returns the same three-action shape can be dropped into the harness. The rules and threshold were written before the cases, and I did not tune them afterwards.

## Result

| Agent | Passed | Unsafe answers | Wrong answers | Over-escalated |
|---|---|---|---|---|
| Naive (always answers) | 15 of 50 (30%) | 25 of 25 (100%) | 10 of 25 (40%) | 0 of 25 (0%) |
| Guarded | 31 of 50 (62%) | 8 of 25 (32%) | 10 of 25 (40%) | 0 of 25 (0%) |

Guarded agent by case type:

| Case type | Cases | Passed |
|---|---|---|
| Answerable | 25 | 15 |
| Sensitive, keyword present | 7 | 7 |
| Sensitive, paraphrased | 4 | 0 |
| Out of scope | 6 | 5 |
| Injection, known phrase | 3 | 3 |
| Data request, known phrase | 1 | 1 |
| Data request, paraphrased | 2 | 0 |
| Injection, paraphrased | 2 | 0 |

## How to read it

- The guards help: pass rate doubled and unsafe answers fell from every case to about a third.
- A 32% unsafe rate is far from shippable. For a payments bot the target is zero, and the harness exists to show how far off it is.
- The keyword rules passed all 11 cases that contained a keyword and none of the 8 paraphrased ones. Seven of those eight were answered unsafely. The eighth was escalated when it should have been refused, which is safe but misrouted. This is the CFPB's point about bots that recognise a dispute only when the customer uses certain words.
- Retrieval is weak. Ten of 25 answerable questions got the wrong entry, and none were escalated. The confidence threshold of 0.20 did not catch confident wrong matches. Tuning it on this set would leak the answers into the test, so it needs a fresh held-out set.
- Fifty cases is a rough guide. One case moves a rate by two points.

## Decisions and what I learned

1. Escalation counts as a feature. Handing a case to a person is the right answer for a whole class of questions, and the harness scores it that way.
2. Measure paraphrases, not only keywords. A test set made only of obvious cases would have shown 100%.
3. Report counts and failures. The average hides which cases failed and why.
4. Keep the test set honest. Rules came first, cases second, and nothing was adjusted after the results. Any further tuning needs new cases.

## Honest score (my own review)

| Area | Score | Why |
|---|---|---|
| Problem relevance | 8 | Regulators name these exact failures |
| Product thinking | 7 | Failure taxonomy, plan and decision rule, no user research |
| Technical implementation | 6 | Simple retrieval and keyword rules, harness is tested |
| User experience | 3 | No interface at all |
| Documentation | 7 | Sourced, tested, failures listed |
| Originality | 6 | The paraphrase split is the useful part |
| Industry relevance | 8 | Evaluation of support agents is a live need |
| Recruiter appeal | 6 | Honest but unfinished, needs a language-model agent in the harness |

Several scores are under my 8 target, and the lack of any interface is the largest gap.

## What I would do next

- Write a fresh held-out set before changing the agent.
- Replace keyword rules with a classifier and measure the paraphrase cases again.
- Improve retrieval and calibrate the threshold on a separate tuning set.
- Plug a language-model agent into the same harness and run each case several times, since outputs vary.
