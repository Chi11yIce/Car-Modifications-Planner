"""Prompts that collect and validate the vehicle, budget, and goal."""

import math

# Keeps a typo such as an extra row of zeros from being accepted silently.
MAX_BUDGET = 1_000_000


def choose_from_menu(title, options):
    """Show a numbered menu and return the index of the chosen option."""
    print(f"\n{title}")
    for number, option in enumerate(options, start=1):
        print(f"  {number}. {option}")

    while True:
        answer = input(f"Enter a number (1-{len(options)}): ")
        try:
            return parse_menu_choice(answer, len(options))
        except ValueError as error:
            print(f"  {error}")


def prompt_for_budget():
    while True:
        answer = input("\nEnter your budget in dollars: ")
        try:
            return parse_budget(answer)
        except ValueError as error:
            print(f"  {error}")


def prompt_yes_no(question):
    while True:
        answer = input(f"{question} (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Please answer y or n.")


def parse_menu_choice(text, option_count):
    """Convert a 1-based menu answer to an index, or raise ValueError."""
    try:
        choice = int(text)
    except ValueError:
        choice = 0
    if not 1 <= choice <= option_count:
        raise ValueError(f"Please enter a whole number from 1 to {option_count}.")
    return choice - 1


def parse_budget(text):
    """Convert text such as '$2,500' to a dollar amount, or raise ValueError."""
    cleaned = text.strip().replace("$", "").replace(",", "")
    if not cleaned:
        raise ValueError("Please enter a budget.")
    try:
        budget = float(cleaned)
    except ValueError:
        raise ValueError("Please enter the budget as a number, such as 2500.") from None
    # float() accepts "nan" and "inf", and nan would slip past the range check.
    if not math.isfinite(budget) or not 0 < budget <= MAX_BUDGET:
        raise ValueError(f"Please enter a budget above $0 and up to ${MAX_BUDGET:,}.")
    return round(budget, 2)
