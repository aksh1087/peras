"""
Experiment 001:
Compare the strategy spaces under different
information structures.

This is a baseline experiment.
It is NOT a claim about general game-theoretic behavior.
"""


def get_payoff(p1_action, p2_action):
    """
    Return the payoff associated with a pair of actions.
    """

    outcomes = {
        ("L", "U"): (3, 2),
        ("L", "D"): (0, 0),
        ("R", "U"): (1, 1),
        ("R", "D"): (2, 3),
    }

    return outcomes[(p1_action, p2_action)]


def is_nash_equilibrium(p1_action, p2_action):
    """
    Check whether a strategy profile is a pure Nash equilibrium.
    """

    current = get_payoff(p1_action, p2_action)

    # Can Player 1 improve by switching?
    alternative_p1 = "R" if p1_action == "L" else "L"

    p1_deviation = get_payoff(
        alternative_p1,
        p2_action
    )

    p1_wants_deviation = (
        p1_deviation[0] > current[0]
    )

    # Can Player 2 improve by switching?
    alternative_p2 = "D" if p2_action == "U" else "U"

    p2_deviation = get_payoff(
        p1_action,
        alternative_p2
    )

    p2_wants_deviation = (
        p2_deviation[1] > current[1]
    )

    return (
        not p1_wants_deviation
        and not p2_wants_deviation
    )


def find_equilibria(p1_strategies, p2_strategies):
    """
    Find all pure Nash equilibria
    within the supplied strategy spaces.
    """

    equilibria = []

    for p1 in p1_strategies:
        for p2 in p2_strategies:

            if is_nash_equilibrium(p1, p2):

                equilibria.append(
                    (p1, p2, get_payoff(p1, p2))
                )

    return equilibria


def main():

    print("INFORMATION STRUCTURE COMPARISON")
    print("=" * 50)

    # ------------------------------------------------
    # CASE A: MERGED INFORMATION
    # ------------------------------------------------

    print("\nCASE A — MERGED INFORMATION")
    print("-" * 50)

    print(
        "Player 2 cannot distinguish whether "
        "Player 1 chose L or R."
    )

    p1_strategies = ["L", "R"]
    p2_strategies = ["U", "D"]

    merged_equilibria = find_equilibria(
        p1_strategies,
        p2_strategies
    )

    print("\nPure Nash equilibria:")

    for equilibrium in merged_equilibria:

        print(
            f"  Strategy: {equilibrium[:2]} "
            f"→ Payoff: {equilibrium[2]}"
        )

    # ------------------------------------------------
    # CASE B: FULL INFORMATION
    # ------------------------------------------------

    print("\nCASE B — FULL INFORMATION")
    print("-" * 50)

    print(
        "Player 2 observes whether "
        "Player 1 chose L or R."
    )

    full_information_strategies = [
        "U_after_L__U_after_R",
        "U_after_L__D_after_R",
        "D_after_L__U_after_R",
        "D_after_L__D_after_R",
    ]

    print("\nPlayer 2's possible contingent strategies:")

    for strategy in full_information_strategies:
        print(f"  {strategy}")

    # ------------------------------------------------
    # STRATEGY-SPACE COMPARISON
    # ------------------------------------------------

    print("\nSTRATEGY-SPACE COMPARISON")
    print("-" * 50)

    print(
        f"Merged-information P2 strategies: "
        f"{len(p2_strategies)}"
    )

    print(
        f"Full-information P2 strategies: "
        f"{len(full_information_strategies)}"
    )


if __name__ == "__main__":
    main()