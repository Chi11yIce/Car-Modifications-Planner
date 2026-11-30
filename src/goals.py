"""Performance goals and how well a modification serves each one."""

RATED_GOALS = ("acceleration", "handling", "braking")
BALANCED_GOAL = "balanced"
GOALS = RATED_GOALS + (BALANCED_GOAL,)


def score_for_goal(modification, goal):
    """Return how much a modification helps the goal. Higher is better."""
    if goal == BALANCED_GOAL:
        # Summed instead of averaged so scores stay whole numbers. Averages
        # pick up rounding errors that make equal builds look different.
        return sum(modification.ratings[rated] for rated in RATED_GOALS)
    return modification.ratings[goal]
