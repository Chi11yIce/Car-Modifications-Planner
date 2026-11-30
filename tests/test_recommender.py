import itertools
import unittest

from src.data_loader import load_modifications, load_vehicles
from src.goals import GOALS, score_for_goal
from src.models import Modification, Vehicle
from src.recommender import create_build_plan

CAR = Vehicle("car", "Test", "Car", "2020", "2.0L", "RWD", 200)


def make_mod(id, cost, acceleration, category=None, requires=(), vehicles=("car",), hp_gain=(0, 0)):
    return Modification(
        id=id,
        name=id,
        category=category or id,
        cost=cost,
        compatible_vehicles=list(vehicles),
        ratings={"acceleration": acceleration, "handling": 0, "braking": 0},
        requires=list(requires),
        reason="",
        hp_gain={"low": hp_gain[0], "high": hp_gain[1]},
    )


def recommended_ids(budget, modifications, goal="acceleration"):
    plan = create_build_plan(CAR, goal, budget, modifications)
    return [mod.id for mod in plan.modifications]


class RecommendationTests(unittest.TestCase):
    def test_only_recommends_compatible_parts(self):
        mods = [make_mod("fits", 100, 1), make_mod("other", 100, 9, vehicles=["truck"])]
        self.assertEqual(recommended_ids(1000, mods), ["fits"])

    def test_beats_buying_the_best_value_first(self):
        # "cheap" has the better score per dollar, but buying it leaves too
        # little money for "big", which helps more overall.
        mods = [make_mod("cheap", 100, 5), make_mod("big", 1000, 9)]
        self.assertEqual(recommended_ids(1000, mods), ["big"])

    def test_spends_the_exact_budget_when_possible(self):
        self.assertEqual(recommended_ids(100, [make_mod("exact", 100, 1)]), ["exact"])

    def test_picks_one_part_per_category(self):
        mods = [
            make_mod("springs", 100, 4, category="suspension"),
            make_mod("coilovers", 200, 9, category="suspension"),
        ]
        self.assertEqual(recommended_ids(1000, mods), ["coilovers"])

    def test_skips_a_part_when_its_requirement_is_unaffordable(self):
        mods = [make_mod("downpipe", 100, 9, requires=["tune"]), make_mod("tune", 500, 1)]
        self.assertEqual(recommended_ids(400, mods), [])

    def test_lists_a_required_part_first(self):
        mods = [make_mod("downpipe", 100, 9, requires=["tune"]), make_mod("tune", 500, 1)]
        self.assertEqual(recommended_ids(600, mods), ["tune", "downpipe"])

    def test_never_recommends_parts_that_do_not_help_the_goal(self):
        self.assertEqual(recommended_ids(1000, [make_mod("useless", 10, 0)]), [])

    def test_prefers_the_cheaper_of_equal_builds(self):
        mods = [
            make_mod("pricey", 300, 5, category="exhaust"),
            make_mod("cheap", 200, 5, category="exhaust"),
        ]
        self.assertEqual(recommended_ids(1000, mods), ["cheap"])

    def test_empty_plan_keeps_the_whole_budget(self):
        plan = create_build_plan(CAR, "acceleration", 50, [make_mod("part", 100, 5)])
        self.assertEqual((plan.modifications, plan.total_cost, plan.remaining_budget), ([], 0, 50))


class HorsepowerEstimateTests(unittest.TestCase):
    def test_adds_gains_to_stock_power(self):
        mods = [make_mod("tune", 100, 5, hp_gain=(25, 40)), make_mod("intake", 50, 2, hp_gain=(5, 10))]
        plan = create_build_plan(CAR, "acceleration", 500, mods)
        self.assertEqual(plan.estimated_hp, (230, 250))

    def test_equals_stock_power_for_an_empty_plan(self):
        plan = create_build_plan(CAR, "acceleration", 10, [])
        self.assertEqual(plan.estimated_hp, (200, 200))


class ShippedDataTests(unittest.TestCase):
    def test_every_plan_is_affordable_and_complete(self):
        modifications = load_modifications()
        for vehicle, goal, budget in itertools.product(
            load_vehicles(), GOALS, (1, 500, 1500, 3000, 6000, 20000)
        ):
            with self.subTest(vehicle=vehicle.id, goal=goal, budget=budget):
                plan = create_build_plan(vehicle, goal, budget, modifications)
                ids = {mod.id for mod in plan.modifications}
                self.assertLessEqual(plan.total_cost, budget)
                self.assertEqual(plan.remaining_budget, budget - plan.total_cost)
                for mod in plan.modifications:
                    self.assertTrue(mod.fits(vehicle))
                    self.assertTrue(ids.issuperset(mod.requires))

    def test_matches_a_search_of_every_combination(self):
        # Checking all subsets without the engine's shortcuts proves that
        # skipping branches never loses the best build.
        mods = [
            make_mod("tune", 600, 1),
            make_mod("downpipe", 700, 8, requires=["tune"]),
            make_mod("intake", 320, 3),
            make_mod("exhaust", 750, 3),
            make_mod("tires-a", 720, 5, category="tires"),
            make_mod("tires-b", 400, 3, category="tires"),
            make_mod("battery", 280, 2),
        ]
        for budget in range(0, 4000, 50):
            with self.subTest(budget=budget):
                plan = create_build_plan(CAR, "acceleration", budget, mods)
                score = sum(score_for_goal(mod, "acceleration") for mod in plan.modifications)
                self.assertEqual(
                    (score, plan.total_cost), self.best_score_and_cost(mods, budget)
                )

    def best_score_and_cost(self, mods, budget):
        best = (0, 0)
        for size in range(len(mods) + 1):
            for subset in itertools.combinations(mods, size):
                ids = {mod.id for mod in subset}
                cost = sum(mod.cost for mod in subset)
                score = sum(score_for_goal(mod, "acceleration") for mod in subset)
                is_valid = (
                    cost <= budget
                    and len({mod.category for mod in subset}) == size
                    and all(ids.issuperset(mod.requires) for mod in subset)
                )
                if is_valid and (-score, cost) < (-best[0], best[1]):
                    best = (score, cost)
        return best


if __name__ == "__main__":
    unittest.main()
