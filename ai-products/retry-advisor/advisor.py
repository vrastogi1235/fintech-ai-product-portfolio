"""Retry advisor v0: one rule per failure class, no model.

Delays come from failure-analysis.md (best or near-best observed delay per class).
shortcut: rules ignore rail, amount and hour, upgrade to a model when those matter.
"""
RULES = {
    "hard_decline": ("stop", None, "Hard declines do not recover. A retry adds cost and issuer risk."),
    "technical": ("retry", 60, "Technical failures usually clear within an hour. Waiting beats retrying at once."),
    "soft_decline": ("retry", 60, "Issuer soft declines recover best after about an hour."),
    "insufficient_funds": ("retry", 1440, "Funds usually arrive within a day. Earlier retries rarely work."),
    "auth_failed": ("ask_customer", 5, "Authentication needs the customer. Prompt them while they are still on the page."),
    "user_error": ("ask_customer", 0, "Input error. Ask the customer to correct it now."),
    "pending_timeout": ("check_status", 60, "Confirm the first payment did not debit before any retry, then wait an hour."),
}


def advise(failure_class):
    if failure_class not in RULES:
        raise ValueError(f"unknown failure class: {failure_class!r}")
    action, delay_min, reason = RULES[failure_class]
    return {"action": action, "delay_min": delay_min, "reason": reason}
