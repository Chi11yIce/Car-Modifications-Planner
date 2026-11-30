"""Data structures shared by the loader, the engine, and the interfaces."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Vehicle:
    id: str
    make: str
    model: str
    years: str
    engine: str
    drivetrain: str
    stock_hp: int

    @property
    def display_name(self):
        return f"{self.make} {self.model} ({self.years})"


@dataclass(frozen=True)
class Modification:
    id: str
    name: str
    # Two modifications in the same category replace each other, so a build
    # never contains more than one of them.
    category: str
    cost: int
    compatible_vehicles: list
    ratings: dict
    requires: list
    reason: str
    # Estimated range in horsepower, as {"low": 25, "high": 40}.
    hp_gain: dict

    def fits(self, vehicle):
        return vehicle.id in self.compatible_vehicles


@dataclass(frozen=True)
class BuildPlan:
    vehicle: Vehicle
    goal: str
    budget: float
    modifications: list

    @property
    def total_cost(self):
        return sum(mod.cost for mod in self.modifications)

    @property
    def remaining_budget(self):
        return self.budget - self.total_cost

    @property
    def estimated_hp(self):
        """Return the (low, high) crank horsepower expected after the build."""
        return (
            self.vehicle.stock_hp + sum(mod.hp_gain["low"] for mod in self.modifications),
            self.vehicle.stock_hp + sum(mod.hp_gain["high"] for mod in self.modifications),
        )
