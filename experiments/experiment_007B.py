import sys
from pathlib import Path


SRC_DIR = (
    Path(__file__).resolve().parent.parent
    / "src"
)

sys.path.insert(0, str(SRC_DIR))


from generator_006 import (
    generate_game_instance
)

from game_006 import (
    build_game_006
)

from strategy_006 import (
    generate_p2_strategies
)

from strategy_006_p1 import (
    generate_p1_strategies
)

from solver_006 import (
    evaluate_strategy_profile
)


FULL_INFORMATION_SETS = [
    "P2_1",
    "P2_2",
    "P2_3"
]


MERGED_INFORMATION_SETS = [
    "P2_all"
]


def get_merged_equilibria(
    game_data,
    p1_strategies
):

    game = build_game_006(
        payoffs=game_data["payoffs"],
        information_structure="merged"
    )

    p2_strategies = (
        generate_p2_strategies(
            MERGED_INFORMATION_SETS
        )
    )

    equilibria = []

    for p1_strategy in p1_strategies:

        for p2_strategy in p2_strategies:

            payoff = (
                evaluate_strategy_profile(
                    game,
                    p1_strategy,
                    p2_strategy
                )
            )

            # Check deviations manually.
            p1_can_deviate = False
            p2_can_deviate = False

            for alternative_p1 in p1_strategies:

                if alternative_p1 == p1_strategy:
                    continue

                alternative_payoff = (
                    evaluate_strategy_profile(
                        game,
                        alternative_p1,
                        p2_strategy
                    )
                )

                if (
                    alternative_payoff[0]
                    > payoff[0]
                ):

                    p1_can_deviate = True
                    break

            for alternative_p2 in p2_strategies:

                if alternative_p2 == p2_strategy:
                    continue

                alternative_payoff = (
                    evaluate_strategy_profile(
                        game,
                        p1_strategy,
                        alternative_p2
                    )
                )

                if (
                    alternative_payoff[1]
                    > payoff[1]
                ):

                    p2_can_deviate = True
                    break

            if not p1_can_deviate and not p2_can_deviate:

                equilibria.append(
                    (
                        p1_strategy,
                        p2_strategy,
                        payoff
                    )
                )

    return game, equilibria


def get_full_profile_from_merged(
    p1_strategy,
    merged_p2_strategy
):

    action = merged_p2_strategy[
        "P2_all"
    ]

    return {
        "P2_1": action,
        "P2_2": action,
        "P2_3": action
    }


def find_profitable_full_deviations(
    game,
    p1_strategy,
    p2_strategy,
    p1_strategies,
    p2_strategies
):

    current_payoff = (
        evaluate_strategy_profile(
            game,
            p1_strategy,
            p2_strategy
        )
    )

    deviations = []

    # -----------------------------------------
    # Player 1 deviations
    # -----------------------------------------

    for alternative_p1 in p1_strategies:

        if alternative_p1 == p1_strategy:
            continue

        alternative_payoff = (
            evaluate_strategy_profile(
                game,
                alternative_p1,
                p2_strategy
            )
        )

        if (
            alternative_payoff[0]
            > current_payoff[0]
        ):

            deviations.append(
                {
                    "player": 1,
                    "strategy": alternative_p1,
                    "payoff": alternative_payoff
                }
            )

    # -----------------------------------------
    # Player 2 deviations
    # -----------------------------------------

    for alternative_p2 in p2_strategies:

        if alternative_p2 == p2_strategy:
            continue

        alternative_payoff = (
            evaluate_strategy_profile(
                game,
                p1_strategy,
                alternative_p2
            )
        )

        if (
            alternative_payoff[1]
            > current_payoff[1]
        ):

            deviations.append(
                {
                    "player": 2,
                    "strategy": alternative_p2,
                    "payoff": alternative_payoff
                }
            )

    return current_payoff, deviations


def main():

    number_of_games = 100

    p1_strategies = (
        generate_p1_strategies()
    )

    full_p2_strategies = (
        generate_p2_strategies(
            FULL_INFORMATION_SETS
        )
    )

    exception_count = 0
    created_equilibrium_count = 0

    print(
        "EXPERIMENT 007B — "
        "DEVIATION ANALYSIS"
    )

    print("=" * 70)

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

        merged_game, merged_equilibria = (
            get_merged_equilibria(
                game_data,
                p1_strategies
            )
        )

        if not merged_equilibria:
            continue

        full_game = build_game_006(
            payoffs=game_data["payoffs"],
            information_structure="full"
        )

        game_has_created_equilibrium = False

        for (
            p1_strategy,
            merged_p2_strategy,
            merged_payoff
        ) in merged_equilibria:

            full_p2_strategy = (
                get_full_profile_from_merged(
                    p1_strategy,
                    merged_p2_strategy
                )
            )

            full_payoff, deviations = (
                find_profitable_full_deviations(
                    full_game,
                    p1_strategy,
                    full_p2_strategy,
                    p1_strategies,
                    full_p2_strategies
                )
            )

            if deviations:

                game_has_created_equilibrium = True
                created_equilibrium_count += 1

                print()
                print("=" * 70)

                print(
                    f"GAME {game_id}"
                )

                print("-" * 70)

                print("PAYOFFS")

                for node, payoff in (
                    game_data["payoffs"].items()
                ):

                    print(
                        f"  {node}: {payoff}"
                    )

                print()

                print(
                    "MERGED EQUILIBRIUM"
                )

                print(
                    f"  P1: {p1_strategy}"
                )

                print(
                    f"  P2: {merged_p2_strategy}"
                )

                print(
                    f"  Payoff: {merged_payoff}"
                )

                print()

                print(
                    "CORRESPONDING FULL STRATEGY"
                )

                print(
                    f"  P1: {p1_strategy}"
                )

                print(
                    f"  P2: {full_p2_strategy}"
                )

                print(
                    f"  Payoff: {full_payoff}"
                )

                print()

                print(
                    "PROFITABLE DEVIATIONS "
                    "AVAILABLE UNDER FULL INFORMATION"
                )

                for deviation in deviations:

                    print(
                        f"  Player {deviation['player']} "
                        f"can deviate to "
                        f"{deviation['strategy']} "
                        f"and obtain "
                        f"{deviation['payoff']}"
                    )

                print()

        if game_has_created_equilibrium:
            exception_count += 1

    print()
    print("=" * 70)

    print(
        "SUMMARY"
    )

    print("-" * 70)

    print(
        f"Games with newly supported "
        f"merged equilibria: "
        f"{exception_count}"
    )

    print(
        f"Merged equilibria that were "
        f"not full-information equilibria: "
        f"{created_equilibrium_count}"
    )


if __name__ == "__main__":
    main()