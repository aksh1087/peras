import sys
from pathlib import Path
import csv

SRC_DIR = (
    Path(__file__).resolve().parent.parent
    / "src"
)

sys.path.insert(0, str(SRC_DIR))

from generator_006 import generate_game_instance
from game_006 import build_game_006
from strategy_006 import generate_p2_strategies
from strategy_006_p1 import generate_p1_strategies
from solver_006 import find_pure_nash_equilibria


PROJECT_ROOT = (
    Path(__file__).resolve().parent.parent
)

RESULTS_DIR = (
    PROJECT_ROOT / "results"
)

RESULTS_FILE = (
    RESULTS_DIR / "experiment_006.csv"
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


def analyze_game(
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

    return {
        "game_id": game_data["game_id"],
        "seed": game_data["seed"],
        "condition": condition,
        "p2_strategies": len(
            p2_strategies
        ),
        "num_equilibria": len(
            equilibria
        )
    }


def main():

    number_of_games = 100

    p1_strategies = (
        generate_p1_strategies()
    )

    results = []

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

        for condition in CONDITIONS:

            result = analyze_game(
                game_data,
                condition,
                p1_strategies
            )

            results.append(result)

    RESULTS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        RESULTS_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "game_id",
                "seed",
                "condition",
                "p2_strategies",
                "num_equilibria"
            ]
        )

        writer.writeheader()
        writer.writerows(results)

    # -----------------------------------------
    # Group results by game
    # -----------------------------------------

    games = {}

    for result in results:

        game_id = result["game_id"]

        if game_id not in games:
            games[game_id] = {}

        games[game_id][
            result["condition"]
        ] = result

    # -----------------------------------------
    # Summary statistics
    # -----------------------------------------

    averages = {}

    for condition in CONDITIONS:

        values = [
            games[game_id][condition][
                "num_equilibria"
            ]
            for game_id in games
        ]

        averages[condition] = (
            sum(values) / len(values)
        )

    # -----------------------------------------
    # Pairwise comparisons
    # -----------------------------------------

    full_to_partial_decreased = 0
    full_to_partial_same = 0
    full_to_partial_increased = 0

    partial_to_merged_decreased = 0
    partial_to_merged_same = 0
    partial_to_merged_increased = 0

    full_to_merged_decreased = 0
    full_to_merged_same = 0
    full_to_merged_increased = 0

    monotonic_games = 0

    for game in games.values():

        full = game["full"]["num_equilibria"]
        partial = game["partial"]["num_equilibria"]
        merged = game["merged"]["num_equilibria"]

        # Full → Partial

        if partial < full:
            full_to_partial_decreased += 1

        elif partial == full:
            full_to_partial_same += 1

        else:
            full_to_partial_increased += 1

        # Partial → Merged

        if merged < partial:
            partial_to_merged_decreased += 1

        elif merged == partial:
            partial_to_merged_same += 1

        else:
            partial_to_merged_increased += 1

        # Full → Merged

        if merged < full:
            full_to_merged_decreased += 1

        elif merged == full:
            full_to_merged_same += 1

        else:
            full_to_merged_increased += 1

        # Monotonicity

        if (
            full >= partial >= merged
        ):
            monotonic_games += 1

    print(
        "EXPERIMENT 006 — "
        "INFORMATION COARSENING"
    )

    print("=" * 70)

    print(
        f"Games analyzed: "
        f"{number_of_games}"
    )

    print()

    print(
        "AVERAGE PURE NASH EQUILIBRIA"
    )

    print("-" * 70)

    print(
        f"Full:    "
        f"{averages['full']:.2f}"
    )

    print(
        f"Partial: "
        f"{averages['partial']:.2f}"
    )

    print(
        f"Merged:  "
        f"{averages['merged']:.2f}"
    )

    print()

    print(
        "FULL → PARTIAL"
    )

    print("-" * 70)

    print(
        f"Decreased: "
        f"{full_to_partial_decreased}"
    )

    print(
        f"Unchanged: "
        f"{full_to_partial_same}"
    )

    print(
        f"Increased: "
        f"{full_to_partial_increased}"
    )

    print()

    print(
        "PARTIAL → MERGED"
    )

    print("-" * 70)

    print(
        f"Decreased: "
        f"{partial_to_merged_decreased}"
    )

    print(
        f"Unchanged: "
        f"{partial_to_merged_same}"
    )

    print(
        f"Increased: "
        f"{partial_to_merged_increased}"
    )

    print()

    print(
        "FULL → MERGED"
    )

    print("-" * 70)

    print(
        f"Decreased: "
        f"{full_to_merged_decreased}"
    )

    print(
        f"Unchanged: "
        f"{full_to_merged_same}"
    )

    print(
        f"Increased: "
        f"{full_to_merged_increased}"
    )

    print()

    print(
        "MONOTONIC EQUILIBRIUM CHANGE"
    )

    print("-" * 70)

    print(
        f"Games satisfying "
        f"Full ≥ Partial ≥ Merged: "
        f"{monotonic_games} "
        f"({monotonic_games / number_of_games * 100:.1f}%)"
    )

    print()

    print(
        "DATA SAVED"
    )

    print("-" * 70)

    print(RESULTS_FILE)


if __name__ == "__main__":
    main()