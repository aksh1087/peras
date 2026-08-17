from pathlib import Path
import csv
import math
import statistics


ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT / "results"


def load_experiment_009():
    """
    Load Experiment 009 if a game-level CSV exists.

    Expected columns:
        game_id, full, partial, merged
    """

    path = RESULTS_DIR / "experiment_009.csv"

    if not path.exists():
        return None

    rows = []

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as f:

        reader = csv.DictReader(f)

        for row in reader:

            rows.append({
                "game_id": int(row["game_id"]),
                "full": float(row["full"]),
                "partial": float(row["partial"]),
                "merged": float(row["merged"])
            })

    return rows


def generate_game_counts(environment):
    """
    Reconstruct the 100 game-level equilibrium counts
    for Experiments 009, 010, and 011.

    This uses the existing experiment infrastructure.
    """

    import sys

    SRC_DIR = ROOT / "src"

    if str(SRC_DIR) not in sys.path:
        sys.path.insert(0, str(SRC_DIR))

    from generator_006 import generate_game_instance
    from game_006 import build_game_006
    from strategy_006 import generate_p2_strategies
    from strategy_006_p1 import generate_p1_strategies
    from solver_006 import find_pure_nash_equilibria

    conditions = {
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

    def transform_payoffs(
        payoffs,
        environment
    ):

        if environment == "general_sum":
            return payoffs

        if environment == "zero_sum":
            return {
                node: (p1, -p1)
                for node, (p1, p2)
                in payoffs.items()
            }

        if environment == "common_interest":
            return {
                node: (p1, p1)
                for node, (p1, p2)
                in payoffs.items()
            }

        raise ValueError(environment)

    p1_strategies = (
        generate_p1_strategies()
    )

    rows = []

    for game_id in range(1, 101):

        game_data = generate_game_instance(
            game_id=game_id,
            seed=game_id,
            payoff_min=0,
            payoff_max=100
        )

        payoffs = transform_payoffs(
            game_data["payoffs"],
            environment
        )

        result = {
            "game_id": game_id
        }

        for condition in conditions:

            game = build_game_006(
                payoffs=payoffs,
                information_structure=condition
            )

            p2_strategies = (
                generate_p2_strategies(
                    conditions[condition]
                )
            )

            equilibria = (
                find_pure_nash_equilibria(
                    game,
                    p1_strategies,
                    p2_strategies
                )
            )

            result[condition] = len(
                equilibria
            )

        rows.append(result)

    return rows


def confidence_interval(values):
    """
    Approximate 95% confidence interval
    using the t critical value 1.984 for n=100.
    """

    n = len(values)

    mean = statistics.mean(values)

    if n <= 1:
        return mean, mean

    sd = statistics.stdev(values)

    standard_error = (
        sd / math.sqrt(n)
    )

    t_critical = 1.984

    margin = (
        t_critical
        * standard_error
    )

    return (
        mean - margin,
        mean + margin
    )


def cohens_d(values):
    """
    Cohen's d for paired differences.

    d = mean difference / SD of differences
    """

    if len(values) <= 1:
        return 0.0

    mean = statistics.mean(values)
    sd = statistics.stdev(values)

    if sd == 0:
        return 0.0

    return mean / sd


def analyze_transition(
    rows,
    first,
    second
):

    differences = [
        row[second] - row[first]
        for row in rows
    ]

    mean = statistics.mean(
        differences
    )

    median = statistics.median(
        differences
    )

    sd = (
        statistics.stdev(differences)
        if len(differences) > 1
        else 0
    )

    minimum = min(differences)
    maximum = max(differences)

    lower, upper = (
        confidence_interval(
            differences
        )
    )

    effect_size = cohens_d(
        differences
    )

    decreased = sum(
        1
        for x in differences
        if x < 0
    )

    unchanged = sum(
        1
        for x in differences
        if x == 0
    )

    increased = sum(
        1
        for x in differences
        if x > 0
    )

    return {
        "transition":
            f"{first} → {second}",

        "mean_change":
            mean,

        "median_change":
            median,

        "sd":
            sd,

        "minimum":
            minimum,

        "maximum":
            maximum,

        "ci_lower":
            lower,

        "ci_upper":
            upper,

        "cohens_d":
            effect_size,

        "decreased":
            decreased,

        "unchanged":
            unchanged,

        "increased":
            increased
    }


def print_analysis(
    environment,
    results
):

    print()
    print("=" * 80)

    print(
        environment.upper()
    )

    print("-" * 80)

    for result in results:

        print()
        print(
            result["transition"]
        )

        print("-" * 80)

        print(
            f"Mean change: "
            f"{result['mean_change']:.3f}"
        )

        print(
            f"Median change: "
            f"{result['median_change']:.3f}"
        )

        print(
            f"Standard deviation: "
            f"{result['sd']:.3f}"
        )

        print(
            f"Minimum change: "
            f"{result['minimum']:.3f}"
        )

        print(
            f"Maximum change: "
            f"{result['maximum']:.3f}"
        )

        print(
            f"95% CI: "
            f"[{result['ci_lower']:.3f}, "
            f"{result['ci_upper']:.3f}]"
        )

        print(
            f"Cohen's d: "
            f"{result['cohens_d']:.3f}"
        )

        print()

        print(
            f"Decreased: "
            f"{result['decreased']} "
            f"({result['decreased']}%)"
        )

        print(
            f"Unchanged: "
            f"{result['unchanged']} "
            f"({result['unchanged']}%)"
        )

        print(
            f"Increased: "
            f"{result['increased']} "
            f"({result['increased']}%)"
        )


def save_results(all_results):

    output = (
        RESULTS_DIR
        / "experiment_014_statistics.csv"
    )

    RESULTS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    fieldnames = [
        "environment",
        "transition",
        "mean_change",
        "median_change",
        "sd",
        "minimum",
        "maximum",
        "ci_lower",
        "ci_upper",
        "cohens_d",
        "decreased",
        "unchanged",
        "increased"
    ]

    with open(
        output,
        "w",
        newline="",
        encoding="utf-8"
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for environment, results in (
            all_results.items()
        ):

            for result in results:

                row = {
                    "environment":
                        environment
                }

                row.update(result)

                writer.writerow(row)

    return output


def main():

    print(
        "EXPERIMENT 014 — "
        "STATISTICAL SIGNIFICANCE "
        "AND EFFECT SIZE"
    )

    print("=" * 80)

    print(
        "Games per environment: 100"
    )

    print(
        "Analysis: paired equilibrium-count differences"
    )

    print(
        "Confidence level: 95%"
    )

    all_results = {}

    environments = [
        "general_sum",
        "zero_sum",
        "common_interest"
    ]

    for environment in environments:

        rows = generate_game_counts(
            environment
        )

        results = [
            analyze_transition(
                rows,
                "full",
                "partial"
            ),

            analyze_transition(
                rows,
                "partial",
                "merged"
            ),

            analyze_transition(
                rows,
                "full",
                "merged"
            )
        ]

        all_results[environment] = (
            results
        )

        print_analysis(
            environment,
            results
        )

    output = save_results(
        all_results
    )

    print()
    print("=" * 80)

    print(
        "DATA SAVED"
    )

    print("-" * 80)

    print(output)


if __name__ == "__main__":
    main()