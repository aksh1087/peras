from itertools import product


def generate_p1_strategies():
    """
    Generate all pure strategies for Player 1.

    Player 1 has two decision nodes:

        P1_root
        P1_after_RU

    Each requires one action.
    Therefore:

        2^2 = 4 pure strategies.
    """

    information_sets = [
        ("P1_root", ["L", "R"]),
        ("P1_after_RU", ["A", "B"])
    ]

    strategies = []

    for actions in product(
        ["L", "R"],
        ["A", "B"]
    ):

        strategy = {
            "P1_root": actions[0],
            "P1_after_RU": actions[1]
        }

        strategies.append(strategy)

    return strategies


def main():

    strategies = generate_p1_strategies()

    print(
        "EXPERIMENT 006 — PLAYER 1 STRATEGY SPACE"
    )

    print("=" * 60)

    print(
        f"Pure strategies: {len(strategies)}"
    )

    for strategy in strategies:

        print(
            f"  {strategy}"
        )


if __name__ == "__main__":
    main()