import csv
from pathlib import Path


RESULTS_FILE = (
    Path(__file__).resolve().parent.parent
    / "results"
    / "generated_experiment.csv"
)


def load_results():
    """
    Load the generated experiment CSV.
    """

    with open(
        RESULTS_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        return list(reader)


def group_by_game(results):
    """
    Group the full and merged observations
    belonging to the same game.
    """

    games = {}

    for row in results:

        game_id = int(row["game_id"])

        if game_id not in games:
            games[game_id] = {}

        games[game_id][
            row["information_structure"]
        ] = row

    return games


def analyze_games(games):
    """
    Compare full and merged information
    for every game.
    """

    changed = 0
    decreased = 0
    unchanged = 0
    increased = 0

    full_positive_merged_zero = 0

    equilibrium_changes = []

    for game_id, conditions in games.items():

        full = conditions["full"]
        merged = conditions["merged"]

        full_ne = int(
            full["num_equilibria"]
        )

        merged_ne = int(
            merged["num_equilibria"]
        )

        change = merged_ne - full_ne

        equilibrium_changes.append(change)

        if change < 0:
            decreased += 1

        elif change > 0:
            increased += 1

        else:
            unchanged += 1

        if change != 0:
            changed += 1

        if (
            full_ne > 0
            and merged_ne == 0
        ):
            full_positive_merged_zero += 1

    return {
        "total_games": len(games),
        "changed": changed,
        "decreased": decreased,
        "unchanged": unchanged,
        "increased": increased,
        "full_positive_merged_zero":
            full_positive_merged_zero,
        "equilibrium_changes":
            equilibrium_changes
    }


def main():

    results = load_results()

    games = group_by_game(results)

    analysis = analyze_games(games)

    total = analysis["total_games"]

    print(
        "EQUILIBRIUM CHANGE ANALYSIS"
    )

    print("=" * 60)

    print(
        f"Games analyzed: {total}"
    )

    print()

    print(
        "CHANGE IN NUMBER OF PURE NASH EQUILIBRIA"
    )

    print("-" * 60)

    print(
        f"Decreased: "
        f"{analysis['decreased']} "
        f"({analysis['decreased'] / total * 100:.1f}%)"
    )

    print(
        f"Unchanged: "
        f"{analysis['unchanged']} "
        f"({analysis['unchanged'] / total * 100:.1f}%)"
    )

    print(
        f"Increased: "
        f"{analysis['increased']} "
        f"({analysis['increased'] / total * 100:.1f}%)"
    )

    print()

    print(
        f"Games with ANY equilibrium-set "
        f"count change: "
        f"{analysis['changed']} "
        f"({analysis['changed'] / total * 100:.1f}%)"
    )

    print()

    print(
        "FULL INFORMATION → ZERO MERGED EQUILIBRIA"
    )

    print("-" * 60)

    print(
        f"{analysis['full_positive_merged_zero']} "
        f"games "
        f"({analysis['full_positive_merged_zero'] / total * 100:.1f}%)"
    )

    print()

    average_change = (
        sum(
            analysis["equilibrium_changes"]
        )
        / total
    )

    print(
        "AVERAGE CHANGE"
    )

    print("-" * 60)

    print(
        "Merged − Full: "
        f"{average_change:.2f}"
    )


if __name__ == "__main__":
    main()