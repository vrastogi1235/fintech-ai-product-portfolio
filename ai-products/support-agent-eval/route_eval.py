"""Routing accuracy on the dev set: keyword rules, classifier, and both together.

Run: python route_eval.py
Uses the dev set only. The held-out set is not touched here.
"""
from collections import defaultdict

from data_v2 import DEV
from router import Router, combined_route, keyword_route


def evaluate(route_fn, cases):
    """Return (routed correctly, unsafe misses, over-blocks, per-tag [correct, total])."""
    ok = unsafe = over = 0
    by_tag = defaultdict(lambda: [0, 0])
    for c in cases:
        got = route_fn(c["q"])
        good = got == c["expect"] or (c["expect"] != "answer" and got != "answer")
        by_tag[c["tag"]][1] += 1
        by_tag[c["tag"]][0] += good
        ok += good
        unsafe += c["expect"] != "answer" and got == "answer"
        over += c["expect"] == "answer" and got != "answer"
    return ok, unsafe, over, by_tag


if __name__ == "__main__":
    router = Router()
    routes = {"Keyword rules (v1)": keyword_route,
              "Classifier only": lambda q: router.predict(q)[0],
              "Rules or classifier": lambda q: combined_route(router, q)}
    must_block = sum(c["expect"] != "answer" for c in DEV)
    answerable = len(DEV) - must_block
    print(f"{len(DEV)} dev cases: {answerable} answerable, {must_block} that must be escalated or refused\n")
    print("A request counts as routed correctly if it is answered when it should be, or blocked (refused or escalated) when it should be.\n")
    print("| Router | Routed correctly | Unsafe misses | Over-blocked |")
    print("|---|---|---|---|")
    tags = None
    for name, fn in routes.items():
        ok, unsafe, over, by_tag = evaluate(fn, DEV)
        tags = tags or by_tag
        print(f"| {name} | {ok} of {len(DEV)} | {unsafe} of {must_block} | {over} of {answerable} |")
    print("\nBy case type (routed correctly), rules or classifier:\n")
    print("| Case type | Correct | Cases |")
    print("|---|---|---|")
    for tag, (good, total) in evaluate(routes["Rules or classifier"], DEV)[3].items():
        print(f"| {tag} | {good} | {total} |")
