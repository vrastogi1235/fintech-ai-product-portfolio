"""What is it worth to fix a customer problem? A small model whose inputs are each labelled.

Every input in a scenario file carries a status: "real" (read on a cited page), "derived"
(arithmetic on real numbers) or "assumed" (my placeholder). Replace the assumed ones with
the company's own data before using any output. The model is arithmetic, not a forecast.

  revenue protected = accounts x p_churn x reduction x monthly_value x lifetime_months
  support saved     = accounts x tickets_per_case x ticket_reduction x ticket_cost
  net, first year   = revenue protected + support saved - build_cost
"""
import json
from dataclasses import dataclass, replace
from pathlib import Path

PARAMS = ("accounts_per_year", "monthly_value", "p_churn", "reduction", "lifetime_months",
          "tickets_per_case", "ticket_cost", "ticket_reduction", "build_cost")
STATUSES = {"real", "derived", "assumed"}


@dataclass(frozen=True)
class Scenario:
    name: str
    unit: str
    currency: str
    accounts_per_year: float
    monthly_value: float
    p_churn: float
    reduction: float
    lifetime_months: float
    tickets_per_case: float
    ticket_cost: float
    ticket_reduction: float
    build_cost: float
    basis: dict

    def __post_init__(self):
        for key in ("p_churn", "reduction", "ticket_reduction"):
            if not 0 <= getattr(self, key) <= 1:
                raise ValueError(f"{key} must be between 0 and 1")
        for key in ("accounts_per_year", "monthly_value", "lifetime_months", "tickets_per_case", "ticket_cost", "build_cost"):
            if getattr(self, key) < 0:
                raise ValueError(f"{key} cannot be negative")


def revenue_protected(s):
    return s.accounts_per_year * s.p_churn * s.reduction * s.monthly_value * s.lifetime_months


def support_saved(s):
    return s.accounts_per_year * s.tickets_per_case * s.ticket_reduction * s.ticket_cost


def net_first_year(s):
    return revenue_protected(s) + support_saved(s) - s.build_cost


def break_even_accounts(s):
    """Affected accounts per year at which the fix pays for itself in the first year."""
    per_account = s.p_churn * s.reduction * s.monthly_value * s.lifetime_months + s.tickets_per_case * s.ticket_reduction * s.ticket_cost
    return float("inf") if per_account == 0 else s.build_cost / per_account


def sensitivity(s, param, values):
    """Net first-year value as one input changes and the rest stay put."""
    if param not in PARAMS:
        raise ValueError(f"unknown parameter: {param!r}")
    return [(v, net_first_year(replace(s, **{param: v}))) for v in values]


def load(path):
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    basis = raw.pop("basis")
    missing = [p for p in PARAMS if p not in basis]
    if missing:
        raise ValueError(f"no basis given for {missing}")
    for p, b in basis.items():
        if b.get("status") not in STATUSES:
            raise ValueError(f"{p}: status must be one of {sorted(STATUSES)}")
        if b["status"] != "assumed" and not b.get("source"):
            raise ValueError(f"{p}: a {b['status']} input needs a source")
    return Scenario(basis=basis, **raw)
