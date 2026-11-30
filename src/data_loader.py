"""Loads and validates vehicles and modifications from the JSON files in data/."""

import json
import os

from src.goals import RATED_GOALS
from src.models import Modification, Vehicle

# Resolved from this file rather than the working directory so the program
# also runs when it is started from outside the project folder.
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
VEHICLES_FILE = os.path.join(DATA_DIR, "vehicles.json")
MODIFICATIONS_FILE = os.path.join(DATA_DIR, "modifications.json")


class DataError(Exception):
    """A data file is missing, unreadable, or does not have the expected contents."""


def load_vehicles(path=VEHICLES_FILE):
    return load_records(path, Vehicle)


def load_modifications(path=MODIFICATIONS_FILE):
    modifications = load_records(path, Modification)
    for mod in modifications:
        check_cost(mod, path)
        check_ratings(mod, path)
        check_hp_gain(mod, path)
    check_requirements(modifications, path)
    return modifications


def load_records(path, record_type):
    records = read_json(path)
    if not isinstance(records, list) or not records:
        raise DataError(f"{path} must contain a non-empty list.")
    try:
        return [record_type(**record) for record in records]
    except TypeError as error:
        raise DataError(f"{path} has a record with wrong or missing fields: {error}") from error


def read_json(path):
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError as error:
        raise DataError(f"Data file not found: {path}") from error
    except OSError as error:
        raise DataError(f"Could not read {path}: {error.strerror}") from error
    # UnicodeDecodeError and JSONDecodeError are both ValueErrors.
    except ValueError as error:
        raise DataError(f"{path} is not valid JSON: {error}") from error


def check_cost(mod, path):
    if not is_number(mod.cost) or mod.cost <= 0:
        raise DataError(f"{path}: '{mod.id}' needs a cost above 0.")


def check_ratings(mod, path):
    if not isinstance(mod.ratings, dict):
        raise DataError(f"{path}: '{mod.id}' needs a rating for each goal.")
    for goal in RATED_GOALS:
        if not is_number(mod.ratings.get(goal)):
            raise DataError(f"{path}: '{mod.id}' needs a numeric {goal} rating.")


def check_hp_gain(mod, path):
    gain = mod.hp_gain if isinstance(mod.hp_gain, dict) else {}
    low, high = gain.get("low"), gain.get("high")
    if not (is_number(low) and is_number(high) and 0 <= low <= high):
        raise DataError(f"{path}: '{mod.id}' needs an hp_gain with low no greater than high.")


def is_number(value):
    # JSON true and false load as bool, which Python counts as an int.
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def check_requirements(modifications, path):
    """Reject requirements that could never be met on a compatible vehicle."""
    by_id = {mod.id: mod for mod in modifications}
    for mod in modifications:
        for required_id in mod.requires:
            if required_id not in by_id:
                raise DataError(f"{path}: '{mod.id}' requires unknown part '{required_id}'.")
            required_vehicles = by_id[required_id].compatible_vehicles
            if not set(mod.compatible_vehicles).issubset(required_vehicles):
                raise DataError(
                    f"{path}: '{mod.id}' fits vehicles that its required part "
                    f"'{required_id}' does not."
                )
