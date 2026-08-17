import sys
from pathlib import Path
import csv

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


PROJECT_ROOT = (
    Path(__file__).resolve().parent.parent
)

RESULTS_DIR = (
    PROJECT_ROOT / "results"
)

RESULTS_FILE = (
    RESULTS_DIR / "experiment_003.csv"
)


def analyze_game(
    game_data,
    information_structure
):

    game = build_game(
        information_structure=information_structure,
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

    return {
        "game_id": game_data["game_id"],
        "seed": game_data["seed"],
        "information_structure":
            information_structure,
        "num_information_sets":
            len(information_sets),
        "num_p2_strategies":
            len(p2_strategies),
        "num_equilibria":
            len(equilibria)
    }


def main():

    number_of_games = 100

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
                payoff_max=100,
                payoff_mode="zero_sum"
            )
        )

        for information_structure in [
            "full",
            "merged"
        ]:

            result = analyze_game(
                game_data,
                information_structure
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
                "payoff_mode",
                "information_structure",
                "num_information_sets",
                "num_p2_strategies",
                "num_equilibria"
            ]
        )

        writer.writeheader()

        for result in results:

            result["payoff_mode"] = "zero_sum"

            writer.writerow(result)

    full_results = [
        result
        for result in results
        if result[
            "information_structure"
        ] == "full"
    ]

    merged_results = [
        result
        for result in results
        if result[
            "information_structure"
        ] == "merged"
    ]

    full_average = (
        sum(
            result["num_equilibria"]
            for result in full_results
        )
        / len(full_results)
    )

    merged_average = (
        sum(
            result["num_equilibria"]
            for result in merged_results
        )
        / len(merged_results)
    )

    decreased = 0
    unchanged = 0
    increased = 0

    full_zero_merged_zero = 0

    for game_id in range(
        1,
        number_of_games + 1
    ):

        full = next(
            result
            for result in full_results
            if result["game_id"] == game_id
        )

        merged = next(
            result
            for result in merged_results
            if result["game_id"] == game_id
        )

        full_ne = full["num_equilibria"]
        merged_ne = merged["num_equilibria"]

        if merged_ne < full_ne:
            decreased += 1

        elif merged_ne > full_ne:
            increased += 1

        else:
            unchanged += 1

        if (
            full_ne > 0
            and merged_ne == 0
        ):
            full_zero_merged_zero += 1

    print(
        "EXPERIMENT 003 — ZERO-SUM GAMES"
    )

    print("=" * 60)

    print(
        "Payoff range: 0–100"
    )

    print(
        "Payoff structure: u2 = -u1"
    )

    print(
        f"Games: {number_of_games}"
    )

    print()

    print("FULL INFORMATION")
    print("-" * 60)

    print(
        f"Average pure Nash equilibria: "
        f"{full_average:.2f}"
    )

    print()

    print("MERGED INFORMATION")
    print("-" * 60)

    print(
        f"Average pure Nash equilibria: "
        f"{merged_average:.2f}"
    )

    print()

    print("EQUILIBRIUM COUNT CHANGES")
    print("-" * 60)

    print(
        f"Decreased: {decreased} "
        f"({decreased / number_of_games * 100:.1f}%)"
    )

    print(
        f"Unchanged: {unchanged} "
        f"({unchanged / number_of_games * 100:.1f}%)"
    )

    print(
        f"Increased: {increased} "
        f"({increased / number_of_games * 100:.1f}%)"
    )

    print()

    print(
        "FULL INFORMATION → ZERO MERGED EQUILIBRIA"
    )

    print("-" * 60)

    print(
        f"{full_zero_merged_zero} games "
        f"({full_zero_merged_zero / number_of_games * 100:.1f}%)"
    )

    print()

    print("DATA SAVED")
    print("-" * 60)

    print(RESULTS_FILE)


if __name__ == "__main__":
    main()