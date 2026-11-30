"""Entry point for the ModMatch command-line application."""

from src.user_input import choose_from_menu, prompt_for_budget

VEHICLES = ["Honda Civic Si (2017-2020)", "Toyota GR86 (2022-2024)"]
GOALS = ["Acceleration", "Handling", "Braking", "Balanced"]


def main():
    print("ModMatch: Car Modification Planner")
    vehicle = VEHICLES[choose_from_menu("Select your vehicle:", VEHICLES)]
    goal = GOALS[choose_from_menu("Select your performance goal:", GOALS)]
    budget = prompt_for_budget()
    print(f"\nPlanning a {goal.lower()} build for a {vehicle} with ${budget:,.2f}.")


if __name__ == "__main__":
    main()
