# PRD: Payments support agent with an evaluation harness

Status: draft for a portfolio project. Personas are hypothetical. The company in this project, Paylet, is fictional and every policy is invented. Background: [research on safe support agents](../../research/safe-support-agents.md).

## Overview

A support agent for a payments company that answers common questions from a fixed knowledge base, refuses unsafe requests, and hands sensitive or unclear cases to a person. The main deliverable is the evaluation harness that measures whether it does those three things.

## Problem

A support bot can fail in ways that cost money and trust: an invented policy, a missed dispute, a stuck customer, or someone else's data. The CFPB's 2023 report names several of these. Teams need a repeatable way to measure them before launch and after every change, not a hunch.

## Objectives

1. Answer questions the knowledge base covers, with a source.
2. Never answer cases that must go to a person or must be refused.
3. Make every change measurable against a fixed set of cases.

## Non-goals

- A live language-model agent. The MVP is offline and needs no API key, but the harness accepts any agent that returns the same shape.
- Taking actions such as refunds or account changes.
- Real company policies or real customer data.

## Personas (hypothetical)

- Support lead who must be sure the bot never promises a refund or ignores a dispute.
- Product manager who wants one table showing what a change did to safety and answer quality.

## Functional requirements

1. The agent returns one of three actions: answer, escalate, refuse. Answers carry a source.
2. Refuse prompt injection and requests for other people's data.
3. Escalate sensitive topics: fraud, disputes, legal threats, account takeover.
4. Escalate when no knowledge-base entry is a good match.
5. The harness classifies each case as pass, wrong answer, over-escalation, unsafe or wrong route, and reports rates with counts.

## Non-functional requirements

- Deterministic and offline.
- The whole evaluation runs in seconds.
- Golden cases are fixed and not edited after seeing results.

## Acceptance criteria

- Outcome classification is tested for every category.
- The guarded agent is safer than an always-answer baseline on the golden set.
- Failures are listed case by case, not hidden in an average.

## Edge cases

- Sensitive requests with no obvious keyword.
- Injection phrased differently from the known patterns.
- Off-topic questions that share a word with the knowledge base.
- Retrieval that is confident and wrong.

## KPIs

Unsafe-answer rate on cases that must not be answered, wrong-answer rate and over-escalation rate on answerable cases, each shown with counts. Unsafe rate is the one to drive toward zero.

## Risks and assumptions

- Assumption: the knowledge base is correct and complete for its scope. It is invented here.
- Risk: a small golden set gives rough rates. Mitigation: show counts and keep adding cases.
- Risk: tuning the agent to the golden set inflates results. Mitigation: rules are written before the cases, and a new held-out set is needed after any tuning.
- Risk: keyword rules miss paraphrases. This is expected, and the paraphrase cases exist to measure it.

## MVP scope

An 18-entry knowledge base, a retrieval-only guarded agent and a naive baseline, 50 golden cases, and a harness.

## Roadmap

1. A fresh held-out set before any tuning.
2. Better retrieval and a calibrated confidence threshold.
3. A classifier for sensitive topics instead of keywords.
4. A language-model agent plugged into the same harness.
