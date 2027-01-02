"""Synthetic support tickets, and the assumptions about how each model tier handles them.

Prices are real (see pricing.py). Everything in this file is invented: how able each tier
is, what a human costs and what a wrong answer costs. None of it is measured, so results
describe these assumptions, not any real model or company. Latency is not modelled.

Each ticket gets one random draw u. A tier answers correctly when u is below its chance of
being right on that ticket. Because the draw is shared, a stronger tier never fails a ticket
a weaker tier solves, which keeps policies comparable on the same tickets.
"""
import math
import random

TIERS = ["haiku-5.5", "sonnet-5.5", "opus-5.5", "fable-5.2"]
ABILITY = {"haiku-5.5": 2.5, "sonnet-5.5": 3.5, "opus-5.5": 4.0, "fable-5.2": 4.3}   # assumption
STEEPNESS = 5.0          # how fast quality falls as tickets get harder (assumption)
HUMAN_COST = 5.0         # dollars for a human to handle an escalated ticket (assumption)
WRONG_COST = 25.0        # dollars when a wrong answer reaches the customer (assumption)
CACHED_SHARE = 0.8       # share of input tokens served from the cache (assumption)
SIGNAL_NOISE = 0.15      # how noisy the difficulty estimate is that a router can see


def p_correct(model, difficulty):
    return 1 / (1 + math.exp(-(ABILITY[model] - STEEPNESS * difficulty)))


def generate(n=20_000, seed=31):
    rng = random.Random(seed)
    out = []
    for i in range(n):
        d = rng.betavariate(2, 3)
        u = rng.random()
        out.append({
            "id": f"S{i:05d}",
            "difficulty": d,
            "signal": min(1.0, max(0.0, d + rng.gauss(0, SIGNAL_NOISE))),
            "input_tokens": max(300, int(math.exp(rng.gauss(math.log(1500), 0.4)))),
            "output_tokens": max(50, int(math.exp(rng.gauss(math.log(250), 0.4)))),
            "correct": {m: u < p_correct(m, d) for m in TIERS},
        })
    return out
