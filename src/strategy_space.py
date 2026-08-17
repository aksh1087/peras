"""
Experiment: Enumerate the pure strategies available
under our information structure.
"""

from itertools import product


player_1_strategies = ["L", "R"]
player_2_strategies = ["U", "D"]


def get_payoff(player_1_action, player_2_action):
    """
    Return the terminal payoff for a pair of actions.
    """

    outcomes = {
        ("L", "U"): (3, 2),
        ("L", "D"): (0, 0),
        ("R", "U"): (1, 1),
        ("R", "D"): (2, 3),
    }

    return outcomes[(player_1_action, player_2_action)]


def main():
    print("PURE STRATEGY PROFILES")
    print("=" * 40)

    strategy_profiles = product(
        player_1_strategies,
        player_2_strategies
    )

    for p1, p2 in strategy_profiles:
        payoff = get_payoff(p1, p2)

        print(
            f"P1: {p1} | "
            f"P2: {p2} | "
            f"Payoff: {payoff}"
        )


if __name__ == "__main__":
    main()