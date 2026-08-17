import csv
from pathlib import Path

import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parent.parent

RESULTS_FILE = (
    PROJECT_ROOT
    / "results"
    / "generated_experiment.csv"
)

FIGURES_DIR = (
    PROJECT_ROOT
    / "figures"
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
    Group full and merged observations
    by game ID.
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


def plot_equilibrium_counts(games):
    """
    Plot the distribution of pure Nash
    equilibrium counts under each condition.
    """

    full_counts = []
    merged_counts = []

    for conditions in games.values():

        full_counts.append(
            int(
                conditions["full"][
                    "num_equilibria"
                ]
            )
        )

        merged_counts.append(
            int(
                conditions["merged"][
                    "num_equilibria"
                ]
            )
        )

    max_count = max(
        max(full_counts),
        max(merged_counts)
    )

    values = list(
        range(0, max_count + 1)
    )

    full_frequency = [
        full_counts.count(value)
        for value in values
    ]

    merged_frequency = [
        merged_counts.count(value)
        for value in values
    ]

    plt.figure(figsize=(8, 5))

    width = 0.4

    full_positions = [
        value - width / 2
        for value in values
    ]

    merged_positions = [
        value + width / 2
        for value in values
    ]

    plt.bar(
        full_positions,
        full_frequency,
        width=width,
        label="Full information"
    )

    plt.bar(
        merged_positions,
        merged_frequency,
        width=width,
        label="Merged information"
    )

    plt.xlabel(
        "Number of pure Nash equilibria"
    )

    plt.ylabel(
        "Number of games"
    )

    plt.title(
        "Distribution of Pure Nash Equilibria"
    )

    plt.xticks(values)

    plt.legend()

    plt.tight_layout()

    output_file = (
        FIGURES_DIR
        / "equilibrium_count_distribution.png"
    )

    plt.savefig(
        output_file,
        dpi=300
    )

    plt.close()

    print(
        f"Saved: {output_file}"
    )


def plot_equilibrium_changes(games):
    """
    Plot the distribution of the change in
    equilibrium count caused by information merging.

    ΔNE = merged NE - full NE
    """

    changes = []

    for conditions in games.values():

        full_count = int(
            conditions["full"][
                "num_equilibria"
            ]
        )

        merged_count = int(
            conditions["merged"][
                "num_equilibria"
            ]
        )

        changes.append(
            merged_count - full_count
        )

    values = sorted(
        set(changes)
    )

    frequencies = [
        changes.count(value)
        for value in values
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(
        values,
        frequencies
    )

    plt.axvline(
        0,
        linestyle="--"
    )

    plt.xlabel(
        "Change in pure Nash equilibria (Merged − Full)"
    )

    plt.ylabel(
        "Number of games"
    )

    plt.title(
        "Effect of Information Merging on Equilibrium Count"
    )

    plt.xticks(values)

    plt.tight_layout()

    output_file = (
        FIGURES_DIR
        / "equilibrium_count_change.png"
    )

    plt.savefig(
        output_file,
        dpi=300
    )

    plt.close()

    print(
        f"Saved: {output_file}"
    )


def main():

    FIGURES_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    results = load_results()

    games = group_by_game(results)

    print(
        "VISUALIZING EXPERIMENT 001"
    )

    print("=" * 60)

    plot_equilibrium_counts(
        games
    )

    plot_equilibrium_changes(
        games
    )


if __name__ == "__main__":
    main()