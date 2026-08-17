import csv
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent

EXPERIMENTS = {
    "Experiment 001": PROJECT_ROOT / "results" / "generated_experiment.csv",
    "Experiment 002": PROJECT_ROOT / "results" / "experiment_002.csv",
    "Experiment 003": PROJECT_ROOT / "results" / "experiment_003.csv",
}


def load_results(file_path):
    with open(
        file_path,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        return list(csv.DictReader(file))


def group_by_game(results):

    games = {}

    for row in results:

        game_id = int(row["game_id"])

        if game_id not in games:
            games[game_id] = {}

        games[game_id][
            row["information_structure"]
        ] = row

    return games


def analyze_experiment(results):

    games = group_by_game(results)

    preserved = 0
    reduced = 0
    eliminated = 0
    increased = 0

    retention_ratios = []

    for conditions in games.values():

        full = conditions["full"]
        merged = conditions["merged"]

        full_ne = int(
            full["num_equilibria"]
        )

        merged_ne = int(
            merged["num_equilibria"]
        )

        if merged_ne == full_ne:

            preserved += 1

        elif merged_ne > full_ne:

            increased += 1

        elif (
            full_ne > 0
            and merged_ne == 0
        ):

            eliminated += 1

        else:

            reduced += 1

        if full_ne > 0:

            retention_ratios.append(
                merged_ne / full_ne
            )

    total = len(games)

    average_retention = (
        sum(retention_ratios)
        / len(retention_ratios)
        if retention_ratios
        else 0
    )

    return {
        "games": total,
        "preserved": preserved,
        "reduced": reduced,
        "eliminated": eliminated,
        "increased": increased,
        "average_retention":
            average_retention
    }


def main():

    print(
        "CROSS-EXPERIMENT ANALYSIS"
    )

    print("=" * 70)

    for experiment_name, file_path in EXPERIMENTS.items():

        results = load_results(file_path)

        analysis = analyze_experiment(
            results
        )

        total = analysis["games"]

        print()
        print(experiment_name)
        print("-" * 70)

        print(
            f"Games: {total}"
        )

        print(
            f"Preserved: "
            f"{analysis['preserved']} "
            f"({analysis['preserved'] / total * 100:.1f}%)"
        )

        print(
            f"Reduced but not eliminated: "
            f"{analysis['reduced']} "
            f"({analysis['reduced'] / total * 100:.1f}%)"
        )

        print(
            f"Completely eliminated: "
            f"{analysis['eliminated']} "
            f"({analysis['eliminated'] / total * 100:.1f}%)"
        )

        print(
            f"Increased: "
            f"{analysis['increased']} "
            f"({analysis['increased'] / total * 100:.1f}%)"
        )

        print(
            f"Average NE retention ratio: "
            f"{analysis['average_retention'] * 100:.1f}%"
        )


if __name__ == "__main__":
    main()