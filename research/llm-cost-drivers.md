# Research: what an LLM feature costs to run

A product manager who proposes an AI feature gets asked what it will cost per use. This note collects the prices I could verify and works out what they mean for a support assistant. Prices were read on 2026-12-03 from [Anthropic's pricing page](https://platform.claude.com/docs/en/about-claude/pricing), which says to check its pricing page for the most current figures. They will change.

## Prices read on the page

USD per million tokens.

| Model | Input | Output | Cache hit |
|---|---|---|---|
| Claude Haiku 5.5 | 0.10 | 0.50 | 0.01 |
| Claude Sonnet 5.5 | 2.00 | 10.00 | 0.10 |
| Claude Opus 5.5 | 4.00 | 20.00 | 0.20 |
| Claude Fable 5.2 | 8.00 | 40.00 | 0.20 |

The page describes Haiku as the model for high-volume, latency-sensitive work such as classification, extraction and routing. Haiku's prices above apply to prompts up to 100,000 tokens, and the page lists higher prices beyond that. It also lists separate prices for writing to the cache (five-minute and one-hour), which I leave out of the table. I did not read the batch-processing prices.

## What follows from the prices

These are my calculations from the table, not quotes from the page.

- Output costs five times as much as input on every model listed.
- A cache hit costs 5% of normal input on Sonnet 5.5 (0.10 against 2.00) and 10% on Haiku 5.5 (0.01 against 0.10). A long, repeated prompt such as a knowledge base is the case where caching helps.
- A ticket with 1,500 input tokens and 250 output tokens costs about $0.0003 on Haiku, $0.0055 on Sonnet, $0.011 on Opus and $0.022 on Fable. Sonnet costs 20 times what Haiku does for the same ticket.
- Even the most expensive model costs a couple of cents per ticket at that size. A human handling the same ticket costs far more, though I have no verified figure and the project treats it as an assumption.

## What I could not verify

- Latency by model. I found no published figure on the pricing page, so this project does not model latency.
- Quality by model on a support task. The vendor describes intended uses but does not publish a figure for this task, so quality in this project is an assumption.
- The cost of a wrong answer or of a human handling a ticket. These depend on the business.

## Why this matters for the project

The token price gap between tiers is large in ratio and small in dollars. The [routing project](../ai-products/llm-routing-economics/pricing.py) tests whether the right tier is decided by token cost at all, or by how often a tier gets a ticket wrong and what a wrong answer costs. Quality and error costs are invented there and labelled that way.
