import sys
from pathlib import Path

SRC_DIR = (
    Path(__file__).resolve().parent.parent
    / "src"
)

sys.path.insert(0, str(SRC_DIR))

from generator_006 import generate_game_instance
from game_006 import build_game_006
from strategy_006 import generate_p2_strategies
from strategy_006_p1 import generate_p1_strategies
from solver_006 import (
    find_pure_nash_equilibria,
    evaluate_strategy_profile
)


CONDITIONS = {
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


def analyze_condition(
    game_data,
    condition,
    p1_strategies
):

    game = build_game_006(
        payoffs=game_data["payoffs"],
        information_structure=condition
    )

    p2_strategies = (
        generate_p2_strategies(
            CONDITIONS[condition]
        )
    )

    equilibria = (
        find_pure_nash_equilibria(
            game,
            p1_strategies,
            p2_strategies
        )
    )

    return game, equilibria


def format_equilibrium(
    equilibrium
):

    p1_strategy, p2_strategy, payoff = (
        equilibrium
    )

    return (
        f"P1={p1_strategy} | "
        f"P2={p2_strategy} | "
        f"Payoff={payoff}"
    )


def main():

    number_of_games = 100

    p1_strategies = (
        generate_p1_strategies()
    )

    exceptions = []

    for game_id in range(
        1,
        number_of_games + 1
    ):

        game_data = (
            generate_game_instance(
                game_id=game_id,
                seed=game_id,
                payoff_min=0,
                payoff_max=10
            )
        )

        results = {}

        for condition in CONDITIONS:

            game, equilibria = (
                analyze_condition(
                    game_data,
                    condition,
                    p1_strategies
                )
            )

            results[condition] = {
                "game": game,
                "equilibria": equilibria
            }

        full_count = len(
            results["full"]["equilibria"]
        )

        partial_count = len(
            results["partial"]["equilibria"]
        )

        merged_count = len(
            results["merged"]["equilibria"]
        )

        # -------------------------------------
        # Identify non-monotonic games
        # -------------------------------------

        if not (
            full_count
            >= partial_count
            >= merged_count
        ):

            exceptions.append(
                (
                    game_data,
                    results
                )
            )

    print(
        "EXPERIMENT 007 — "
        "EXCEPTION ANALYSIS"
    )

    print("=" * 70)

    print(
        f"Games analyzed: "
        f"{number_of_games}"
    )

    print(
        f"Non-monotonic games found: "
        f"{len(exceptions)}"
    )

    print()

    # -----------------------------------------
    # Detailed exception output
    # -----------------------------------------

    for index, (
        game_data,
        results
    ) in enumerate(
        exceptions,
        start=1
    ):

        print("=" * 70)

        print(
            f"EXCEPTION {index}"
        )

        print("-" * 70)

        print(
            f"Game ID: "
            f"{game_data['game_id']}"
        )

        print(
            f"Seed: "
            f"{game_data['seed']}"
        )

        print()

        print("PAYOFFS")

        for node, payoff in (
            game_data["payoffs"].items()
        ):

            print(
                f"  {node}: {payoff}"
            )

        print()

        for condition in [
            "full",
            "partial",
            "merged"
        ]:

            equilibria = (
                results[condition][
                    "equilibria"
                ]
            )

            print(
                condition.upper()
            )

            print("-" * 70)

            print(
                f"Pure Nash equilibria: "
                f"{len(equilibria)}"
            )

            for equilibrium in equilibria:

                print(
                    "  "
                    + format_equilibrium(
                        equilibrium
                    )
                )

            print()

    print("=" * 70)

    print(
        "INTERPRETATION"
    )

    print("-" * 70)

    print(
        "Non-monotonic games violate:"
    )

    print(
        "    Full >= Partial >= Merged"
    )

    print()

    print(
        "These games will be used to investigate "
        "whether information coarsening can create "
        "equilibria by removing profitable deviations."
    )


if __name__ == "__main__":
    main()