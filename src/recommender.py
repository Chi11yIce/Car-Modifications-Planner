"""Chooses the best set of compatible modifications for a budget and goal."""

from src.goals import score_for_goal
from src.models import BuildPlan


def create_build_plan(vehicle, goal, budget, modifications):
    """Return a plan with the highest-scoring affordable modifications."""
    compatible = [mod for mod in modifications if mod.fits(vehicle)]
    selected = find_best_combination(compatible, goal, budget)
    return BuildPlan(vehicle, goal, budget, order_by_priority(selected, goal))


def find_best_combination(modifications, goal, budget):
    """Return the combination with the highest total score within the budget.

    Buying the best score-per-dollar part first is simpler, but it can spend
    money on small parts and leave too little for a big upgrade that would have
    helped more. Each vehicle has fewer than 20 parts, so every combination can
    be searched as long as branches that cannot win are skipped.
    """
    categories = group_by_category(modifications)
    best_scores_left = highest_scores_remaining(categories, goal)
    best = {"score": 0, "cost": 0, "selection": []}

    def search(index, selection, score, cost):
        # Equal scores can still win by costing less, so a branch is only
        # hopeless when it cannot beat the best build on either measure.
        highest_possible = score + best_scores_left[index]
        if (-highest_possible, cost) >= (-best["score"], best["cost"]):
            return

        if index == len(categories):
            if has_all_requirements(selection):
                best.update(score=score, cost=cost, selection=selection)
            return

        for option in categories[index]:
            if cost + option.cost <= budget:
                search(
                    index + 1,
                    selection + [option],
                    score + score_for_goal(option, goal),
                    cost + option.cost,
                )
        search(index + 1, selection, score, cost)

    search(0, [], 0, 0)
    return best["selection"]


def group_by_category(modifications):
    categories = {}
    for mod in modifications:
        categories.setdefault(mod.category, []).append(mod)
    return list(categories.values())


def highest_scores_remaining(categories, goal):
    """Return the best score still obtainable from each category onward."""
    remaining = [0]
    for options in reversed(categories):
        best_option = max(score_for_goal(option, goal) for option in options)
        remaining.append(remaining[-1] + best_option)
    remaining.reverse()
    return remaining


def has_all_requirements(selection):
    selected_ids = {mod.id for mod in selection}
    return all(selected_ids.issuperset(mod.requires) for mod in selection)


def order_by_priority(selection, goal):
    """Sort by score, moving any required part ahead of the part that needs it."""
    by_id = {mod.id: mod for mod in selection}
    ordered = []

    def add_with_requirements(mod):
        if mod in ordered:
            return
        for required_id in mod.requires:
            add_with_requirements(by_id[required_id])
        ordered.append(mod)

    for mod in sorted(selection, key=lambda mod: (-score_for_goal(mod, goal), mod.cost)):
        add_with_requirements(mod)
    return ordered
