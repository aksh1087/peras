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

    information_sets = collect_information_sets(game)

    p2_strategies = generate_pure_strategies(
        player=2,
        information_sets=information_sets
    )

    return find_pure_nash_equilibria(
        game,
        p2_strategies
    )


def get_merged_information_equilibria(game_data):

    game = build_game(
        information_structure="merged",
        payoffs=game_data["payoffs"]
    )

    information_sets = collect_information_sets(game)

    p2_strategies = generate_pure_strategies(
        player=2,
        information_sets=information_sets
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


def get_realized_outcome(
    p1_action,
    p2_strategy
):

    choices = p2_strategy.choices

    if p1_action == "L":
        p2_action = choices["P2_after_L"]
    else:
        p2_action = choices["P2_after_R"]

    return (
        p1_action,
        p2_action
    )


def main():

    number_of_games = 100

    contingent_total = 0
    contingent_survived = 0

    non_contingent_total = 0
    non_contingent_survived = 0

    games_with_contingent_equilibria = 0
    games_with_contingent_only_equilibria = 0

    games_with_contingent_elimination = 0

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

        merged_equilibria = (
            get_merged_information_equilibria(
                game_data
            )
        )

        # -------------------------------------
        # Build set of merged equilibrium
        # profiles.
        #
        # Since merged strategies use the
        # single P2_decision key, we compare
        # realized strategic behavior.
        # -------------------------------------

        merged_profiles = set()

        for (
            p1_action,
            p2_strategy,
            payoff
        ) in merged_equilibria:

            p2_action = (
                p2_strategy.choices[
                    "P2_decision"
                ]
            )

            merged_profiles.add(
                (
                    p1_action,
                    p2_action
                )
            )

        game_contingent = 0
        game_non_contingent = 0

        game_contingent_survived = 0

        for (
            p1_action,
            p2_strategy,
            payoff
        ) in full_equilibria:

            strategy_type = (
                classify_strategy(
                    p2_strategy
                )
            )

            realized_outcome = (
                get_realized_outcome(
                    p1_action,
                    p2_strategy
                )
            )

            survived = (
                realized_outcome
                in merged_profiles
            )

            if strategy_type == "contingent":

                contingent_total += 1
                game_contingent += 1

                if survived:
                    contingent_survived += 1
                    game_contingent_survived += 1

            else:

                non_contingent_total += 1
                game_non_contingent += 1

                if survived:
                    non_contingent_survived += 1

        # -------------------------------------
        # Game-level statistics
        # -------------------------------------

        if game_contingent > 0:

            games_with_contingent_equilibria += 1

            if game_contingent_survived == 0:

                games_with_contingent_only_equilibria += 1

            elif (
                game_contingent_survived
                < game_contingent
            ):

                games_with_contingent_elimination += 1

    # -----------------------------------------
    # Calculate survival rates
    # -----------------------------------------

    contingent_survival_rate = (
        contingent_survived
        / contingent_total * 100
        if contingent_total > 0
        else 0
    )

    non_contingent_survival_rate = (
        non_contingent_survived
        / non_contingent_total * 100
        if non_contingent_total > 0
        else 0
    )

    print(
        "EXPERIMENT 005 — "
        "EQUILIBRIUM SURVIVAL"
    )

    print("=" * 60)

    print(
        f"Games analyzed: "
        f"{number_of_games}"
    )

    print()

    print(
        "CONTINGENT EQUILIBRIA"
    )

    print("-" * 60)

    print(
        f"Total contingent equilibria: "
        f"{contingent_total}"
    )

    print(
        f"Survived merged information: "
        f"{contingent_survived}"
    )

    print(
        f"Survival rate: "
        f"{contingent_survival_rate:.1f}%"
    )

    print()

    print(
        "NON-CONTINGENT EQUILIBRIA"
    )

    print("-" * 60)

    print(
        f"Total non-contingent equilibria: "
        f"{non_contingent_total}"
    )

    print(
        f"Survived merged information: "
        f"{non_contingent_survived}"
    )

    print(
        f"Survival rate: "
        f"{non_contingent_survival_rate:.1f}%"
    )

    print()

    print(
        "GAME-LEVEL RESULTS"
    )

    print("-" * 60)

    print(
        f"Games with contingent equilibria: "
        f"{games_with_contingent_equilibria} "
        f"({games_with_contingent_equilibria / number_of_games * 100:.1f}%)"
    )

    print(
        f"Games where all contingent "
        f"equilibria disappeared: "
        f"{games_with_contingent_only_equilibria} "
        f"({games_with_contingent_only_equilibria / number_of_games * 100:.1f}%)"
    )

    print(
        f"Games with partial contingent "
        f"equilibrium elimination: "
        f"{games_with_contingent_elimination} "
        f"({games_with_contingent_elimination / number_of_games * 100:.1f}%)"
    )


if __name__ == "__main__":
    main()