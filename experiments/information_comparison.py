import sys
from pathlib import Path
import csv

# Add the project's src/ directory to Python's import path.
SRC_DIR = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(SRC_DIR))

from game import build_game
from information import collect_information_sets
from strategy import generate_pure_strategies
from solver import find_pure_nash_equilibria


RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"
RESULTS_FILE = RESULTS_DIR / "information_comparison.csv"


def analyze_game(information_structure):
    """
    Analyze one version of the game.

    Returns structural and equilibrium statistics.
    """

    game = build_game(information_structure)

    information_sets = collect_information_sets(game)

    p2_strategies = generate_pure_strategies(
        player=2,
        information_sets=information_sets
    )

    equilibria = find_pure_nash_equilibria(
        game,
        p2_strategies
    )

    return {
        "information_structure": information_structure,
        "num_information_sets": len(information_sets),
        "num_p2_strategies": len(p2_strategies),
        "equilibrium_concept": "pure_nash",
        "num_equilibria": len(equilibria),
        "equilibrium_payoffs": [
            payoff
            for _, _, payoff in equilibria
        ]
    }


def save_results(results):
    """
    Save experiment results to a CSV file.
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

        writer = csv.writer(file)

        writer.writerow([
            "information_structure",
            "num_information_sets",
            "num_p2_strategies",
            "equilibrium_concept",
            "num_equilibria",
            "equilibrium_payoffs"
        ])

        for result in results:

            writer.writerow([
                result["information_structure"],
                result["num_information_sets"],
                result["num_p2_strategies"],
                result["equilibrium_concept"],
                result["num_equilibria"],
                result["equilibrium_payoffs"]
            ])


def print_results(results):
    """
    Print experiment results in a readable format.
    """

    print("INFORMATION STRUCTURE COMPARISON")
    print("=" * 60)

    for result in results:

        print(
            f"\n{result['information_structure'].upper()} "
            "INFORMATION"
        )

        print("-" * 60)

        print(
            f"Information sets: "
            f"{result['num_information_sets']}"
        )

        print(
            f"P2 pure strategies: "
            f"{result['num_p2_strategies']}"
        )

        print(
            f"Equilibrium concept: "
            f"{result['equilibrium_concept']}"
        )

        print(
            f"Pure Nash equilibria: "
            f"{result['num_equilibria']}"
        )

        print(
            f"Equilibrium payoffs: "
            f"{result['equilibrium_payoffs']}"
        )

    print("\nDATA SAVED")
    print("-" * 60)
    print(RESULTS_FILE)


def main():

    results = []

    # Run both controlled conditions.
    for information_structure in [
        "full",
        "merged"
    ]:

        result = analyze_game(
            information_structure
        )

        results.append(result)

    save_results(results)

    print_results(results)


if __name__ == "__main__":
    main()