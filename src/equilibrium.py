"""
Pure-strategy equilibrium checker
for our small two-player game.
"""


def get_payoff(player_1_action, player_2_action):
    """
    Return the payoff associated with a strategy profile.
    """

    outcomes = {
        ("L", "U"): (3, 2),
        ("L", "D"): (0, 0),
        ("R", "U"): (1, 1),
        ("R", "D"): (2, 3),
    }

    return outcomes[(player_1_action, player_2_action)]


def is_pure_nash_equilibrium(player_1_action, player_2_action):
    """
    Check whether a strategy profile is a pure Nash equilibrium.
    """

    current_payoff = get_payoff(
        player_1_action,
        player_2_action
    )

    # Check whether Player 1 can improve by changing action.
    alternative_p1_action = "R" if player_1_action == "L" else "L"

    alternative_p1_payoff = get_payoff(
        alternative_p1_action,
        player_2_action
    )

    p1_wants_to_deviate = (
        alternative_p1_payoff[0] > current_payoff[0]
    )

    # Check whether Player 2 can improve by changing action.
    alternative_p2_action = "D" if player_2_action == "U" else "U"

    alternative_p2_payoff = get_payoff(
        player_1_action,
        alternative_p2_action
    )

    p2_wants_to_deviate = (
        alternative_p2_payoff[1] > current_payoff[1]
    )

    return not p1_wants_to_deviate and not p2_wants_to_deviate


def main():
    strategy_profiles = [
        ("L", "U"),
        ("L", "D"),
        ("R", "U"),
        ("R", "D"),
    ]

    print("PURE NASH EQUILIBRIUM CHECK")
    print("=" * 40)

    for p1, p2 in strategy_profiles:

        payoff = get_payoff(p1, p2)

        equilibrium = is_pure_nash_equilibrium(p1, p2)

        print(
            f"P1: {p1} | "
            f"P2: {p2} | "
            f"Payoff: {payoff} | "
            f"Nash equilibrium: {equilibrium}"
        )


if __name__ == "__main__":
    main()