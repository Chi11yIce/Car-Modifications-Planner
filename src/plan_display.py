"""Formats a build plan as plain text for the terminal."""

from tabulate import tabulate

# Wraps the longest column so the table stays readable in an 80-column terminal.
REASON_WIDTH = 21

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
        format_plan_summary(plan),
    ]
    return "\n".join(sections)


def format_modification_table(modifications):
    if not modifications:
        return NO_MODIFICATIONS_MESSAGE
    rows = [
        [priority, mod.name, f"${mod.cost:,}", format_hp_gain(mod), mod.reason]
        for priority, mod in enumerate(modifications, start=1)
    ]
    headers = ["#", "Modification", "Est. cost", "Est. hp", "Why"]
    return tabulate(
        rows,
        headers=headers,
        colalign=("right", "left", "right", "right", "left"),
        maxcolwidths=[None, None, None, None, REASON_WIDTH],
    )


def format_hp_gain(mod):
    low, high = mod.hp_gain["low"], mod.hp_gain["high"]
    return f"+{low}-{high}" if high else "-"


def format_estimated_hp(plan):
    low, high = plan.estimated_hp
    if high == plan.vehicle.stock_hp:
        return f"{plan.vehicle.stock_hp} hp (unchanged)"
    return f"{low}-{high} hp"


def format_plan_summary(plan):
    rows = [
        ["Budget", f"${plan.budget:,.2f}"],
        ["Total cost", f"${plan.total_cost:,.2f}"],
        ["Remaining", f"${plan.remaining_budget:,.2f}"],
        ["Estimated power", format_estimated_hp(plan)],
    ]
    return tabulate(rows, tablefmt="plain", colalign=("left", "right"))
