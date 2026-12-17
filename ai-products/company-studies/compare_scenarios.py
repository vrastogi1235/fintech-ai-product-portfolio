"""The three value scenarios side by side.

Run: python compare_scenarios.py
The units and currencies differ, so the point is not which number is bigger. It is where each
case depends on a different input, and which one the company can measure first.
"""
from pathlib import Path

from value_model import break_even_accounts, load, net_first_year, revenue_protected, support_saved

HERE = Path(__file__).parent


def lines(paths):
    out = ["| Company | Unit | Revenue protected | Handling saved | Build cost | Net, first year | Break-even per year |",
           "|---|---|---|---|---|---|---|"]
    for path in paths:
        s = load(path)
        c = s.currency
        out.append(f"| {s.name.split(':')[0]} | {s.unit} | {c} {revenue_protected(s):,.0f} | {c} {support_saved(s):,.0f} "
                   f"| {c} {s.build_cost:,.0f} | {c} {net_first_year(s):,.0f} | {break_even_accounts(s):,.0f} |")
    return out


def share_of_value_from_handling(s):
    """How much of the gross benefit is handling cost saved, as opposed to revenue protected."""
    gross = revenue_protected(s) + support_saved(s)
    return support_saved(s) / gross if gross else 0.0


if __name__ == "__main__":
    paths = sorted((HERE / "scenarios").glob("*.json"))
    print("\n".join(lines(paths)))
    print("\n| Company | Share of the gross benefit that is handling cost saved |\n|---|---|")
    for path in paths:
        s = load(path)
        print(f"| {s.name.split(':')[0]} | {share_of_value_from_handling(s):.0%} |")
