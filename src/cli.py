"""Command-line interface: collects choices and displays the build plan."""

from src.data_loader import load_modifications, load_vehicles
from src.goals import GOALS
from src.plan_display import format_plan
from src.recommender import create_build_plan
from src.user_input import choose_from_menu, prompt_for_budget, prompt_yes_no

BANNER = """
========================================
  ModMatch: Car Modification Planner
========================================
Answer three questions to get a build plan."""


def run():
    vehicles = load_vehicles()
    modifications = load_modifications()

    print(BANNER)
    while True:
        plan = plan_one_build(vehicles, modifications)
        print(format_plan(plan))
        if not prompt_yes_no("\nPlan another build?"):
            print("Happy building!")
            return


def plan_one_build(vehicles, modifications):
    vehicle_names = [vehicle.display_name for vehicle in vehicles]
    vehicle = vehicles[choose_from_menu("Select your vehicle:", vehicle_names)]
    goal_names = [goal.capitalize() for goal in GOALS]
    goal = GOALS[choose_from_menu("Select your performance goal:", goal_names)]
    budget = prompt_for_budget()
    return create_build_plan(vehicle, goal, budget, modifications)
