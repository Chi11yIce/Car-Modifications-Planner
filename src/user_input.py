"""Prompts that collect the vehicle, budget, and goal from the user."""


def choose_from_menu(title, options):
    """Show a numbered menu and return the index of the chosen option."""
    print(f"\n{title}")
    for number, option in enumerate(options, start=1):
        print(f"  {number}. {option}")
    return int(input(f"Enter a number (1-{len(options)}): ")) - 1


def prompt_for_budget():
    return float(input("\nEnter your budget in dollars: "))


def prompt_yes_no(question):
    return input(f"{question} (y/n): ").strip().lower() == "y"
