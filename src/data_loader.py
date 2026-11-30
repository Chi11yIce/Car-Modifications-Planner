"""Loads vehicles and modifications from the JSON files in data/."""

import json
import os

from src.models import Modification, Vehicle

# Resolved from this file rather than the working directory so the program
# also runs when it is started from outside the project folder.
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
VEHICLES_FILE = os.path.join(DATA_DIR, "vehicles.json")
MODIFICATIONS_FILE = os.path.join(DATA_DIR, "modifications.json")


def load_vehicles(path=VEHICLES_FILE):
    return [Vehicle(**record) for record in read_json(path)]


def load_modifications(path=MODIFICATIONS_FILE):
    return [Modification(**record) for record in read_json(path)]


def read_json(path):
    with open(path, encoding="utf-8") as file:
        return json.load(file)
