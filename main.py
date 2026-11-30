"""Entry point for the ModMatch command-line application."""

from src.data_loader import load_modifications, load_vehicles
from src.goals import GOALS
from src.recommender import recommend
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

    print(f"\n{goal.capitalize()} build for a {vehicle.display_name}:")
    for mod in recommend(vehicle, goal, budget, modifications):
        print(f"  {mod.name}: ${mod.cost:,}")


if __name__ == "__main__":
    main()
