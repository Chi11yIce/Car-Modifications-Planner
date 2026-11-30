"""Entry point for the ModMatch command-line application."""

from src.data_loader import load_modifications, load_vehicles
from src.user_input import choose_from_menu, prompt_for_budget

GOALS = ["Acceleration", "Handling", "Braking", "Balanced"]


def main():
    vehicles = load_vehicles()
    modifications = load_modifications()

    print("ModMatch: Car Modification Planner")
    vehicle_names = [vehicle.display_name for vehicle in vehicles]
    vehicle = vehicles[choose_from_menu("Select your vehicle:", vehicle_names)]
    goal = GOALS[choose_from_menu("Select your performance goal:", GOALS)]
    budget = prompt_for_budget()

    compatible = [mod for mod in modifications if mod.fits(vehicle)]
    print(f"\n{goal} build for a {vehicle.display_name} with ${budget:,.2f}")
    print(f"{len(compatible)} modifications fit this vehicle.")


if __name__ == "__main__":
    main()
