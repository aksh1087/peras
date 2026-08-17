import sys
from pathlib import Path

SRC_DIR = (
    Path(__file__).resolve().parent.parent
    / "src"
)

sys.path.insert(0, str(SRC_DIR))

from generator import generate_game_instance
from game import build_game
from information import collect_information_sets
from strategy import generate_pure_strategies
from solver import find_pure_nash_equilibria


def analyze_game(game_data):

    game = build_game(
        information_structure="full",
        payoffs=game_data["payoffs"]
    )

    information_sets = (
        collect_information_sets(game)
    )

    p2_strategies = (
        generate_pure_strategies(
            player=2,
            information_sets=information_sets
        )
    )

    equilibria = (
        find_pure_nash_equilibria(
            game,
            p2_strategies
        )
    )

    contingent = 0
    non_contingent = 0

    for equilibrium in equilibria:

        p2_strategy = equilibrium[1]

        choices = p2_strategy.choices

        after_l = choices[
            "P2_after_L"
        ]

        after_r = choices[
            "P2_after_R"
        ]

        if after_l != after_r:
            contingent += 1

        else:
            non_contingent += 1

    return {
        "total_equilibria":
            len(equilibria),

        "contingent_equilibria":
            contingent,

        "non_contingent_equilibria":
            non_contingent
    }


def main():

    number_of_games = 100

    total_equilibria = 0
    contingent_equilibria = 0
    non_contingent_equilibria = 0

    games_with_contingent_equilibrium = 0
    games_with_only_contingent_equilibria = 0

    for game_id in range(
        1,
        number_of_games + 1
    ):

        game_data = (
            generate_game_instance(
                game_id=game_id,
                seed=game_id,
                payoff_min=0,
                payoff_max=10,
                payoff_mode="independent"
            )
        )

        result = analyze_game(
            game_data
        )

        total_equilibria += (
            result["total_equilibria"]
        )

        contingent_equilibria += (
            result["contingent_equilibria"]
        )

        non_contingent_equilibria += (
            result["non_contingent_equilibria"]
        )

        if (
            result["contingent_equilibria"]
            > 0
        ):

            games_with_contingent_equilibrium += 1

        if (
            result["contingent_equilibria"]
            > 0
            and result[
                "non_contingent_equilibria"
            ] == 0
        ):

            games_with_only_contingent_equilibria += 1

    print(
        "EXPERIMENT 004 — CONTINGENT "
        "STRATEGY DEPENDENCE"
    )

    print("=" * 60)

    print(
        f"Games analyzed: "
        f"{number_of_games}"
    )

    print()

    print(
        "FULL-INFORMATION EQUILIBRIA"
    )

    print("-" * 60)

    print(
        f"Total pure Nash equilibria: "
        f"{total_equilibria}"
    )

    print(
        f"Contingent equilibria: "
        f"{contingent_equilibria}"
    )

    print(
        f"Non-contingent equilibria: "
        f"{non_contingent_equilibria}"
    )

    print()

    if total_equilibria > 0:

        contingent_percentage = (
            contingent_equilibria
            / total_equilibria
            * 100
        )

        non_contingent_percentage = (
            non_contingent_equilibria
            / total_equilibria
            * 100
        )

        print(
            f"Contingent share: "
            f"{contingent_percentage:.1f}%"
        )

        print(
            f"Non-contingent share: "
            f"{non_contingent_percentage:.1f}%"
        )

    print()

    print(
        "GAME-LEVEL DEPENDENCE"
    )

    print("-" * 60)

    print(
        f"Games with at least one "
        f"contingent equilibrium: "
        f"{games_with_contingent_equilibrium} "
        f"({games_with_contingent_equilibrium / number_of_games * 100:.1f}%)"
    )

    print(
        f"Games with ONLY contingent "
        f"equilibria: "
        f"{games_with_only_contingent_equilibria} "
        f"({games_with_only_contingent_equilibria / number_of_games * 100:.1f}%)"
    )


if __name__ == "__main__":
    main()