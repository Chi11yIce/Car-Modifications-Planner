"""Formats a build plan as plain text for the terminal."""

from tabulate import tabulate

# Wraps the longest column so the table stays readable in an 80-column terminal.
REASON_WIDTH = 32

NO_MODIFICATIONS_MESSAGE = (
    "No modification for this goal fits your budget. "
    "Try a larger budget or a different goal."
)


def format_plan(plan):
    sections = [
        f"\n{plan.goal.capitalize()} build: {plan.vehicle.display_name}",
        f"{plan.vehicle.engine}, {plan.vehicle.drivetrain}, {plan.vehicle.stock_hp} hp stock\n",
        format_modification_table(plan.modifications),
        "",
        format_budget_summary(plan),
    ]
    return "\n".join(sections)


def format_modification_table(modifications):
    if not modifications:
        return NO_MODIFICATIONS_MESSAGE
    rows = [
        [priority, mod.name, f"${mod.cost:,}", mod.reason]
        for priority, mod in enumerate(modifications, start=1)
    ]
    headers = ["#", "Modification", "Est. cost", "Why"]
    return tabulate(
        rows,
        headers=headers,
        colalign=("right", "left", "right", "left"),
        maxcolwidths=[None, None, None, REASON_WIDTH],
    )


def format_budget_summary(plan):
    rows = [
        ["Budget", f"${plan.budget:,.2f}"],
        ["Total cost", f"${plan.total_cost:,.2f}"],
        ["Remaining", f"${plan.remaining_budget:,.2f}"],
    ]
    return tabulate(rows, tablefmt="plain", colalign=("left", "right"))
