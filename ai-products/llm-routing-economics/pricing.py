"""Claude API prices in USD per million tokens, read from Anthropic's pricing page on 2026-12-03.

Source: https://platform.claude.com/docs/en/about-claude/pricing
Prices change, so check the page before relying on these numbers. Haiku 5.5 is listed at
$0.10 input and $0.50 output for prompts up to 100,000 tokens, and more above that. Every
prompt in this project is far below 100,000 tokens.
shortcut: cache writes cost more than normal input and are ignored here, add them if the
cached prefix changes often.
"""
PRICES = {  # model: (input, output, cache hit) per million tokens
    "haiku-5.5": (0.10, 0.50, 0.01),
    "sonnet-5.5": (2.00, 10.00, 0.10),
    "opus-5.5": (4.00, 20.00, 0.20),
    "fable-5.2": (8.00, 40.00, 0.20),
}


def cost(model, input_tokens, output_tokens, cached_tokens=0, scale=1.0):
    """Dollar cost of one call. cached_tokens is the part of the input served from the cache.

    scale multiplies every price, to test what a price change would do.
    """
    if model not in PRICES:
        raise ValueError(f"unknown model: {model!r}")
    if min(input_tokens, output_tokens, cached_tokens) < 0 or cached_tokens > input_tokens:
        raise ValueError("token counts must be non-negative and cached tokens cannot exceed input tokens")
    inp, out, hit = PRICES[model]
    fresh = input_tokens - cached_tokens
    return scale * (fresh * inp + cached_tokens * hit + output_tokens * out) / 1e6
