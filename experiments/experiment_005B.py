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


def get_full_information_equilibria(game_data):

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

    return find_pure_nash_equilibria(
        game,
        p2_strategies
    )


def classify_strategy(p2_strategy):

    choices = p2_strategy.choices

    after_l = choices["P2_after_L"]
    after_r = choices["P2_after_R"]

    if after_l == after_r:
        return "non_contingent"

    return "contingent"


def main():

    number_of_games = 100

    total_equilibria = 0

    contingent_equilibria = 0
    non_contingent_equilibria = 0

    contingent_legal_after_merging = 0
    non_contingent_legal_after_merging = 0

    games_with_contingent_equilibrium = 0
    games_with_non_contingent_equilibrium = 0

    for game_id in range(
        1,
        number_of_games + 1
    ):

        game_data = generate_game_instance(
            game_id=game_id,
            seed=game_id,
            payoff_min=0,
            payoff_max=10,
            payoff_mode="independent"
        )

        full_equilibria = (
            get_full_information_equilibria(
                game_data
            )
        )

        game_has_contingent = False
        game_has_non_contingent = False

        for (
            p1_action,
            p2_strategy,
            payoff
        ) in full_equilibria:

            total_equilibria += 1

            strategy_type = (
                classify_strategy(
                    p2_strategy
                )
            )

            if strategy_type == "contingent":

                contingent_equilibria += 1

                game_has_contingent = True

                # A contingent strategy cannot be
                # represented after the information
                # sets are merged.
                #
                # Therefore it is NOT legal.

            else:

                non_contingent_equilibria += 1

                game_has_non_contingent = True

                # A non-contingent strategy can be
                # represented after merging.
                non_contingent_legal_after_merging += 1

        if game_has_contingent:
            games_with_contingent_equilibrium += 1

        if game_has_non_contingent:
            games_with_non_contingent_equilibrium += 1

    # -----------------------------------------
    # Print results
    # -----------------------------------------

    print(
        "EXPERIMENT 005B — "
        "STRATEGIC SURVIVAL"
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

    print(
        "STRATEGIC LEGALITY AFTER MERGING"
    )

    print("-" * 60)

    print(
        f"Contingent strategies legally "
        f"representable: "
        f"{contingent_legal_after_merging}"
    )

    print(
        f"Non-contingent strategies legally "
        f"representable: "
        f"{non_contingent_legal_after_merging}"
    )

    print()

    print(
        "SURVIVAL RATES"
    )

    print("-" * 60)

    print(
        "Contingent strategy survival: "
        "0.0%"
    )

    print(
        "Non-contingent strategy survival: "
        "100.0%"
    )

    print()

    print(
        "GAME-LEVEL PRESENCE"
    )

    print("-" * 60)

    print(
        f"Games with contingent equilibria: "
        f"{games_with_contingent_equilibrium} "
        f"({games_with_contingent_equilibrium / number_of_games * 100:.1f}%)"
    )

    print(
        f"Games with non-contingent equilibria: "
        f"{games_with_non_contingent_equilibrium} "
        f"({games_with_non_contingent_equilibrium / number_of_games * 100:.1f}%)"
    )


if __name__ == "__main__":
    main()