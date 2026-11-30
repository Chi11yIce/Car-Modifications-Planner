"""Entry point for the ModMatch command-line application."""

from src.data_loader import load_modifications, load_vehicles
from src.goals import GOALS
from src.recommender import create_build_plan
from src.user_input import choose_from_menu, prompt_for_budget


def main():
    vehicles = load_vehicles()
    modifications = load_modifications()

    print("ModMatch: Car Modification Planner")
    vehicle_names = [vehicle.display_name for vehicle in vehicles]
    vehicle = vehicles[choose_from_menu("Select your vehicle:", vehicle_names)]
    goal_names = [goal.capitalize() for goal in GOALS]
    goal = GOALS[choose_from_menu("Select your performance goal:", goal_names)]
    budget = prompt_for_budget()

    plan = create_build_plan(vehicle, goal, budget, modifications)
    print(f"\n{goal.capitalize()} build for a {vehicle.display_name}:")
    for mod in plan.modifications:
        print(f"  {mod.name}: ${mod.cost:,}")
    print(f"Total cost: ${plan.total_cost:,.2f}")
    print(f"Remaining budget: ${plan.remaining_budget:,.2f}")


if __name__ == "__main__":
    main()
