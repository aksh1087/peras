import csv
from pathlib import Path


RESULTS_FILE = (
    Path(__file__).resolve().parent.parent
    / "results"
    / "generated_experiment.csv"
)


def load_results():
    """
    Load the generated experiment results.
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


def parse_payoffs(payoff_string):
    """
    Convert the CSV payoff representation into
    a set of payoff tuples.

    Example:

        "[(3, 2), (2, 3)]"

    becomes:

        {(3, 2), (2, 3)}
    """

    if not payoff_string:
        return set()

    payoff_string = payoff_string.strip()

    payoff_string = (
        payoff_string
        .replace("[", "")
        .replace("]", "")
    )

    if not payoff_string:
        return set()

    payoffs = set()

    for item in payoff_string.split("),"):

        item = (
            item
            .replace("(", "")
            .replace(")", "")
            .strip()
        )

        if not item:
            continue

        parts = item.split(",")

        if len(parts) != 2:
            continue

        payoff = (
            int(parts[0].strip()),
            int(parts[1].strip())
        )

        payoffs.add(payoff)

    return payoffs


def analyze_overlap(games):
    """
    Compare equilibrium payoff sets between
    full and merged information.
    """

    games_with_overlap = 0
    games_without_overlap = 0

    full_positive_games = 0
    full_positive_zero_overlap = 0

    retention_rates = []

    for game_id, conditions in games.items():

        full = conditions["full"]
        merged = conditions["merged"]

        full_payoffs = parse_payoffs(
            full["equilibrium_payoffs"]
        )

        merged_payoffs = parse_payoffs(
            merged["equilibrium_payoffs"]
        )

        overlap = (
            full_payoffs
            & merged_payoffs
        )

        if overlap:
            games_with_overlap += 1

        else:
            games_without_overlap += 1

        if full_payoffs:

            full_positive_games += 1

            if not overlap:
                full_positive_zero_overlap += 1

            retention_rate = (
                len(overlap)
                / len(full_payoffs)
            )

            retention_rates.append(
                retention_rate
            )

    return {
        "total_games": len(games),
        "games_with_overlap": games_with_overlap,
        "games_without_overlap":
            games_without_overlap,
        "full_positive_games":
            full_positive_games,
        "full_positive_zero_overlap":
            full_positive_zero_overlap,
        "retention_rates":
            retention_rates
    }


def main():

    results = load_results()

    games = group_by_game(results)

    analysis = analyze_overlap(games)

    total = analysis["total_games"]

    print(
        "EQUILIBRIUM OUTCOME OVERLAP ANALYSIS"
    )

    print("=" * 60)

    print(
        f"Games analyzed: {total}"
    )

    print()

    print(
        "EQUILIBRIUM PAYOFF OVERLAP"
    )

    print("-" * 60)

    print(
        f"Games with at least one "
        f"shared equilibrium payoff: "
        f"{analysis['games_with_overlap']} "
        f"({analysis['games_with_overlap'] / total * 100:.1f}%)"
    )

    print(
        f"Games with no shared "
        f"equilibrium payoff: "
        f"{analysis['games_without_overlap']} "
        f"({analysis['games_without_overlap'] / total * 100:.1f}%)"
    )

    print()

    print(
        "FULL INFORMATION → ZERO OVERLAP"
    )

    print("-" * 60)

    positive = analysis[
        "full_positive_games"
    ]

    zero_overlap = analysis[
        "full_positive_zero_overlap"
    ]

    print(
        f"{zero_overlap} of {positive} "
        f"games with full-information "
        f"equilibria had zero shared "
        f"equilibrium payoffs."
    )

    if positive > 0:

        print(
            f"Percentage: "
            f"{zero_overlap / positive * 100:.1f}%"
        )

    print()

    print(
        "AVERAGE EQUILIBRIUM PAYOFF RETENTION"
    )

    print("-" * 60)

    retention_rates = analysis[
        "retention_rates"
    ]

    if retention_rates:

        average_retention = (
            sum(retention_rates)
            / len(retention_rates)
        )

        print(
            f"{average_retention * 100:.1f}%"
        )

    else:

        print("No full-information equilibria found.")


if __name__ == "__main__":
    main()