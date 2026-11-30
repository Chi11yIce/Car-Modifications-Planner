"""Website: the same three questions and build plan as the CLI, in a browser."""

from flask import Flask, render_template, request

from src.data_loader import load_modifications, load_vehicles
from src.goals import GOALS
from src.plan_display import NO_MODIFICATIONS_MESSAGE, format_estimated_hp, format_hp_gain
from src.recommender import create_build_plan
from src.user_input import parse_budget


def create_app():
    app = Flask(__name__)
    vehicles = load_vehicles()
    modifications = load_modifications()

    app.jinja_env.filters["hp_gain"] = format_hp_gain
    app.jinja_env.filters["estimated_hp"] = format_estimated_hp

    # The form uses GET so every plan has its own link that can be bookmarked
    # or sent to a friend.
    @app.get("/")
    def home():
        plan, error = None, None
        if request.args:
            try:
                plan = plan_from_form(request.args, vehicles, modifications)
            except ValueError as problem:
                error = str(problem)
        return render_template(
            "index.html",
            vehicles=vehicles,
            goals=GOALS,
            form=request.args,
            plan=plan,
            error=error,
            no_modifications_message=NO_MODIFICATIONS_MESSAGE,
        )

    return app


def plan_from_form(form, vehicles, modifications):
    """Build a plan from submitted form values, or raise ValueError."""
    vehicle = find_vehicle(form.get("vehicle"), vehicles)
    goal = form.get("goal")
    if goal not in GOALS:
        raise ValueError("Please choose a performance goal.")
    budget = parse_budget(form.get("budget", ""))
    return create_build_plan(vehicle, goal, budget, modifications)


def find_vehicle(vehicle_id, vehicles):
    for vehicle in vehicles:
        if vehicle.id == vehicle_id:
            return vehicle
    raise ValueError("Please choose a vehicle.")
