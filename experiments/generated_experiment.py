import sys
from pathlib import Path
import csv

# Add src/ to the Python import path.
SRC_DIR = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(SRC_DIR))

from generator import generate_game_instance
from game import build_game
from information import collect_information_sets
from strategy import generate_pure_strategies
from solver import find_pure_nash_equilibria


RESULTS_DIR = (
    Path(__file__).resolve().parent.parent
    / "results"
)

RESULTS_FILE = (
    RESULTS_DIR
    / "generated_experiment.csv"
)


def analyze_generated_game(
    game_data,
    information_structure
):
    """
    Analyze one generated game under one
    information structure.
    """

    game = build_game(
        information_structure=information_structure,
        payoffs=game_data["payoffs"]
    )

    information_sets = collect_information_sets(
        game
    )

    p2_strategies = generate_pure_strategies(
        player=2,
        information_sets=information_sets
    )

    equilibria = find_pure_nash_equilibria(
        game,
        p2_strategies
    )

    return {
        "game_id": game_data["game_id"],
        "seed": game_data["seed"],
        "information_structure": information_structure,
        "num_information_sets": len(
            information_sets
        ),
        "num_p2_strategies": len(
            p2_strategies
        ),
        "equilibrium_concept": "pure_nash",
        "num_equilibria": len(
            equilibria
        ),
        "equilibrium_payoffs": [
            payoff
            for _, _, payoff in equilibria
        ]
    }


def save_results(results):
    """
    Save all experimental observations to CSV.
    """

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
                "information_structure",
                "num_information_sets",
                "num_p2_strategies",
                "equilibrium_concept",
                "num_equilibria",
                "equilibrium_payoffs"
            ]
        )

        writer.writeheader()

        for result in results:

            writer.writerow({
                "game_id":
                    result["game_id"],

                "seed":
                    result["seed"],

                "information_structure":
                    result["information_structure"],

                "num_information_sets":
                    result["num_information_sets"],

                "num_p2_strategies":
                    result["num_p2_strategies"],

                "equilibrium_concept":
                    result["equilibrium_concept"],

                "num_equilibria":
                    result["num_equilibria"],

                "equilibrium_payoffs":
                    result["equilibrium_payoffs"]
            })


def main():

    # -----------------------------------------
    # Experiment configuration
    # -----------------------------------------

    number_of_games = 100

    information_structures = [
        "full",
        "merged"
    ]

    results = []

    # -----------------------------------------
    # Generate and analyze games
    # -----------------------------------------

    for game_id in range(
        1,
        number_of_games + 1
    ):

        game_data = generate_game_instance(
            game_id=game_id,
            seed=game_id
        )

        for information_structure in (
            information_structures
        ):

            result = analyze_generated_game(
                game_data,
                information_structure
            )

            results.append(result)

    # -----------------------------------------
    # Save dataset
    # -----------------------------------------

    save_results(results)

    # -----------------------------------------
    # Separate conditions
    # -----------------------------------------

    full_results = [
        result
        for result in results
        if result["information_structure"] == "full"
    ]

    merged_results = [
        result
        for result in results
        if result["information_structure"] == "merged"
    ]

    # -----------------------------------------
    # Calculate summary statistics
    # -----------------------------------------

    full_average_strategies = (
        sum(
            result["num_p2_strategies"]
            for result in full_results
        )
        / len(full_results)
    )

    full_average_equilibria = (
        sum(
            result["num_equilibria"]
            for result in full_results
        )
        / len(full_results)
    )

    merged_average_strategies = (
        sum(
            result["num_p2_strategies"]
            for result in merged_results
        )
        / len(merged_results)
    )

    merged_average_equilibria = (
        sum(
            result["num_equilibria"]
            for result in merged_results
        )
        / len(merged_results)
    )

    # -----------------------------------------
    # Print summary
    # -----------------------------------------

    print(
        "GENERATED GAME BATCH EXPERIMENT"
    )

    print("=" * 60)

    print(
        f"Games generated: {number_of_games}"
    )

    print(
        f"Information conditions: "
        f"{len(information_structures)}"
    )

    print(
        f"Total observations: {len(results)}"
    )

    print()

    print("FULL INFORMATION")
    print("-" * 60)

    print(
        f"Average P2 strategy count: "
        f"{full_average_strategies:.2f}"
    )

    print(
        f"Average pure Nash equilibria: "
        f"{full_average_equilibria:.2f}"
    )

    print()

    print("MERGED INFORMATION")
    print("-" * 60)

    print(
        f"Average P2 strategy count: "
        f"{merged_average_strategies:.2f}"
    )

    print(
        f"Average pure Nash equilibria: "
        f"{merged_average_equilibria:.2f}"
    )

    print()

    print("DATASET SAVED")
    print("-" * 60)

    print(RESULTS_FILE)


if __name__ == "__main__":
    main()