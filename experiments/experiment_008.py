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
    find_pure_nash_equilibria
)


FULL_INFORMATION_SETS = [
    "P2_1",
    "P2_2",
    "P2_3"
]

MERGED_INFORMATION_SETS = [
    "P2_all"
]


def normalize_p1_strategy(strategy):
    """
    Convert a P1 strategy into a hashable tuple.
    """

    return (
        strategy["P1_root"],
        strategy["P1_after_RU"]
    )


def normalize_full_p2_strategy(strategy):
    """
    Convert a full-information P2 strategy
    into its three-action tuple.
    """

    return (
        strategy["P2_1"],
        strategy["P2_2"],
        strategy["P2_3"]
    )


def normalize_merged_p2_strategy(strategy):
    """
    Convert a merged-information P2 strategy
    into its single action.
    """

    return strategy["P2_all"]


def equilibrium_key(
    p1_strategy,
    p2_strategy
):
    """
    Create a representation-independent key
    for comparing equilibrium strategy profiles.

    A merged strategy is expanded into the
    equivalent full-information strategy.
    """

    p1_key = normalize_p1_strategy(
        p1_strategy
    )

    if "P2_all" in p2_strategy:

        action = (
            p2_strategy["P2_all"]
        )

        p2_key = (
            action,
            action,
            action
        )

    else:

        p2_key = normalize_full_p2_strategy(
            p2_strategy
        )

    return (
        p1_key,
        p2_key
    )


def analyze_game(
    game_data,
    p1_strategies
):

    # -----------------------------------------
    # Full information
    # -----------------------------------------

    full_game = build_game_006(
        payoffs=game_data["payoffs"],
        information_structure="full"
    )

    full_p2_strategies = (
        generate_p2_strategies(
            FULL_INFORMATION_SETS
        )
    )

    full_equilibria = (
        find_pure_nash_equilibria(
            full_game,
            p1_strategies,
            full_p2_strategies
        )
    )

    # -----------------------------------------
    # Merged information
    # -----------------------------------------

    merged_game = build_game_006(
        payoffs=game_data["payoffs"],
        information_structure="merged"
    )

    merged_p2_strategies = (
        generate_p2_strategies(
            MERGED_INFORMATION_SETS
        )
    )

    merged_equilibria = (
        find_pure_nash_equilibria(
            merged_game,
            p1_strategies,
            merged_p2_strategies
        )
    )

    # -----------------------------------------
    # Convert to comparable sets
    # -----------------------------------------

    full_set = {
        equilibrium_key(
            p1,
            p2
        )
        for p1, p2, payoff
        in full_equilibria
    }

    merged_set = {
        equilibrium_key(
            p1,
            p2
        )
        for p1, p2, payoff
        in merged_equilibria
    }

    survived = (
        full_set
        & merged_set
    )

    destroyed = (
        full_set
        - merged_set
    )

    created = (
        merged_set
        - full_set
    )

    return {
        "full_count": len(full_set),
        "merged_count": len(merged_set),
        "survived": len(survived),
        "destroyed": len(destroyed),
        "created": len(created)
    }


def main():

    number_of_games = 100

    p1_strategies = (
        generate_p1_strategies()
    )

    total_full = 0
    total_merged = 0
    total_survived = 0
    total_destroyed = 0
    total_created = 0

    games_with_creation = 0
    games_with_destruction = 0
    games_with_both = 0

    net_increase_games = 0
    net_decrease_games = 0
    unchanged_games = 0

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

        result = analyze_game(
            game_data,
            p1_strategies
        )

        total_full += (
            result["full_count"]
        )

        total_merged += (
            result["merged_count"]
        )

        total_survived += (
            result["survived"]
        )

        total_destroyed += (
            result["destroyed"]
        )

        total_created += (
            result["created"]
        )

        has_creation = (
            result["created"] > 0
        )

        has_destruction = (
            result["destroyed"] > 0
        )

        if has_creation:
            games_with_creation += 1

        if has_destruction:
            games_with_destruction += 1

        if (
            has_creation
            and has_destruction
        ):
            games_with_both += 1

        net_change = (
            result["created"]
            - result["destroyed"]
        )

        if net_change > 0:
            net_increase_games += 1

        elif net_change < 0:
            net_decrease_games += 1

        else:
            unchanged_games += 1

    print(
        "EXPERIMENT 008 — "
        "EQUILIBRIUM CREATION VS DESTRUCTION"
    )

    print("=" * 70)

    print(
        f"Games analyzed: "
        f"{number_of_games}"
    )

    print()

    print(
        "EQUILIBRIUM COUNTS"
    )

    print("-" * 70)

    print(
        f"Total full-information equilibria: "
        f"{total_full}"
    )

    print(
        f"Total merged-information equilibria: "
        f"{total_merged}"
    )

    print()

    print(
        "EQUILIBRIUM FATE"
    )

    print("-" * 70)

    print(
        f"Survived:  "
        f"{total_survived}"
    )

    print(
        f"Destroyed: "
        f"{total_destroyed}"
    )

    print(
        f"Created:   "
        f"{total_created}"
    )

    print()

    print(
        "RATES RELATIVE TO FULL INFORMATION"
    )

    print("-" * 70)

    if total_full > 0:

        print(
            f"Survival rate: "
            f"{total_survived / total_full * 100:.1f}%"
        )

        print(
            f"Destruction rate: "
            f"{total_destroyed / total_full * 100:.1f}%"
        )

        print(
            f"Creation rate: "
            f"{total_created / total_full * 100:.1f}%"
        )

    print()

    print(
        "GAME-LEVEL CREATION / DESTRUCTION"
    )

    print("-" * 70)

    print(
        f"Games with ≥1 created equilibrium: "
        f"{games_with_creation} "
        f"({games_with_creation / number_of_games * 100:.1f}%)"
    )

    print(
        f"Games with ≥1 destroyed equilibrium: "
        f"{games_with_destruction} "
        f"({games_with_destruction / number_of_games * 100:.1f}%)"
    )

    print(
        f"Games with both creation and destruction: "
        f"{games_with_both} "
        f"({games_with_both / number_of_games * 100:.1f}%)"
    )

    print()

    print(
        "NET EQUILIBRIUM CHANGE"
    )

    print("-" * 70)

    print(
        f"Games with net increase: "
        f"{net_increase_games}"
    )

    print(
        f"Games with net decrease: "
        f"{net_decrease_games}"
    )

    print(
        f"Games unchanged: "
        f"{unchanged_games}"
    )

    print()

    print(
        "AGGREGATE NET CHANGE"
    )

    print("-" * 70)

    print(
        f"Created − Destroyed: "
        f"{total_created - total_destroyed}"
    )


if __name__ == "__main__":
    main()