from itertools import product


def generate_p2_strategies(information_sets):
    """
    Generate all pure strategies for Player 2.

    Each information set requires one action:
    U or D.

    Example:

        3 information sets
        -> 2^3 = 8 strategies
    """

    strategies = []

    information_sets = list(
        information_sets
    )

    for actions in product(
        ["U", "D"],
        repeat=len(information_sets)
    ):

        strategy = dict(
            zip(
                information_sets,
                actions
            )
        )

        strategies.append(strategy)

    return strategies


def main():

    conditions = {
        "full": [
            "P2_1",
            "P2_2",
            "P2_3"
        ],

        "partial": [
            "P2_12",
            "P2_3"
        ],

        "merged": [
            "P2_all"
        ]
    }

    print(
        "EXPERIMENT 006 — STRATEGY SPACE"
    )

    print("=" * 60)

    for condition, information_sets in conditions.items():

        strategies = generate_p2_strategies(
            information_sets
        )

        print()
        print(
            condition.upper()
        )

        print("-" * 60)

        print(
            f"Information sets: "
            f"{len(information_sets)}"
        )

        print(
            f"Pure strategies: "
            f"{len(strategies)}"
        )

        for strategy in strategies:

            print(
                f"  {strategy}"
            )


if __name__ == "__main__":
    main()