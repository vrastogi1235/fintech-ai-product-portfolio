"""Print the value of fixing one customer problem, with its sensitivities, as markdown.

Run: python value_report.py razorpay      (reads scenarios/razorpay.json)
Every figure follows from the inputs listed first. Inputs marked assumed are placeholders.
"""
import sys
from pathlib import Path

from value_model import break_even_accounts, load, net_first_year, revenue_protected, sensitivity, support_saved

HERE = Path(__file__).parent
GRID = {"p_churn": (0.05, 0.10, 0.20, 0.30, 0.40), "reduction": (0.10, 0.25, 0.50), "ticket_reduction": (0.10, 0.30, 0.50, 0.75),
        "monthly_value": (0.5, 1, 2, 5, 10), "build_cost": (0.5, 1, 2)}


def num(x):
    return f"{x:,.0f}" if abs(x) >= 100 else f"{x:g}"


def money(x, s):
    return f"{s.currency} {x:,.0f}"


def render(s):
    out = [f"Scenario: {s.name}. Unit: {s.unit}.", "", "| Input | Value | Status | Basis |", "|---|---|---|---|"]
    for p, b in s.basis.items():
        out.append(f"| {p} | {num(getattr(s, p))} | {b['status']} | {b.get('note', '')} |")
    out += ["", "| Result | Value |", "|---|---|",
            f"| Revenue protected, first year | {money(revenue_protected(s), s)} |",
            f"| Support cost saved, first year | {money(support_saved(s), s)} |",
            f"| Build cost | {money(s.build_cost, s)} |",
            f"| Net, first year | {money(net_first_year(s), s)} |",
            f"| Break-even affected accounts per year | {break_even_accounts(s):,.0f} |"]
    for p, grid in GRID.items():
        base = getattr(s, p)
        values = grid if p in ("p_churn", "reduction", "ticket_reduction") else [base * g for g in grid]
        out += ["", f"Net first-year value as {p} changes:", "", f"| {p} | Net |", "|---|---|"]
        out += [f"| {num(v)} | {money(net, s)} |" for v, net in sensitivity(s, p, values)]
    return "\n".join(out)


if __name__ == "__main__":
    print(render(load(HERE / "scenarios" / f"{sys.argv[1] if len(sys.argv) > 1 else 'razorpay'}.json")))
