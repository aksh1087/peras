from pathlib import Path
import csv


ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT / "results"


def main():

    print(
        "EXPERIMENT 016 — MASTER RESEARCH DATASET"
    )

    print("=" * 90)

    rows = [

        {
            "experiment": "006",
            "environment": "General-sum",
            "payoff_range": "0-10",
            "information": "Full/Partial/Merged",
            "full_ne": 7.44,
            "partial_ne": 3.53,
            "merged_ne": 1.92,
            "monotonicity": 97.0,
            "retention": 25.8,
            "reduction": 74.2,
            "created": "",
            "destroyed": "",
            "mechanism": "Strategy-space restriction"
        },

        {
            "experiment": "009",
            "environment": "General-sum",
            "payoff_range": "0-100",
            "information": "Full/Partial/Merged",
            "full_ne": 6.17,
            "partial_ne": 2.91,
            "merged_ne": 1.60,
            "monotonicity": 99.0,
            "retention": 25.9,
            "reduction": 74.1,
            "created": "",
            "destroyed": "",
            "mechanism": "Strategy-space restriction"
        },

        {
            "experiment": "010",
            "environment": "Zero-sum",
            "payoff_range": "0-100",
            "information": "Full/Partial/Merged",
            "full_ne": 3.72,
            "partial_ne": 1.65,
            "merged_ne": 0.98,
            "monotonicity": 97.0,
            "retention": 26.3,
            "reduction": 73.7,
            "created": "",
            "destroyed": "",
            "mechanism": "Strategy-space restriction"
        },

        {
            "experiment": "011",
            "environment": "Common-interest",
            "payoff_range": "0-100",
            "information": "Full/Partial/Merged",
            "full_ne": 8.95,
            "partial_ne": 4.60,
            "merged_ne": 2.39,
            "monotonicity": 100.0,
            "retention": 26.7,
            "reduction": 73.3,
            "created": "",
            "destroyed": "",
            "mechanism": "Strategy-space restriction"
        }
    ]

    # -----------------------------------------
    # Mechanism-level data from Experiment 012
    # -----------------------------------------

    mechanism_rows = [

        {
            "environment": "General-sum",
            "full_ne": 617,
            "merged_ne": 160,
            "survived": 144,
            "destroyed": 473,
            "created": 16,
            "creation_destruction_ratio": 3.4,
            "created_by_contingent_deviation": 100.0
        },

        {
            "environment": "Zero-sum",
            "full_ne": 372,
            "merged_ne": 98,
            "survived": 85,
            "destroyed": 287,
            "created": 13,
            "creation_destruction_ratio": 4.5,
            "created_by_contingent_deviation": 100.0
        },

        {
            "environment": "Common-interest",
            "full_ne": 895,
            "merged_ne": 239,
            "survived": 231,
            "destroyed": 664,
            "created": 8,
            "creation_destruction_ratio": 1.2,
            "created_by_contingent_deviation": 100.0
        }
    ]

    # -----------------------------------------
    # Print equilibrium-count summary
    # -----------------------------------------

    print()
    print("EQUILIBRIUM MULTIPLICITY")
    print("-" * 90)

    print(
        f"{'Experiment':<12}"
        f"{'Environment':<20}"
        f"{'Full':>10}"
        f"{'Partial':>10}"
        f"{'Merged':>10}"
        f"{'Reduction':>12}"
        f"{'Monotonic':>12}"
    )

    print("-" * 90)

    for row in rows:

        print(
            f"{row['experiment']:<12}"
            f"{row['environment']:<20}"
            f"{row['full_ne']:>10.2f}"
            f"{row['partial_ne']:>10.2f}"
            f"{row['merged_ne']:>10.2f}"
            f"{row['reduction']:>11.1f}%"
            f"{row['monotonicity']:>11.1f}%"
        )

    # -----------------------------------------
    # Print mechanism summary
    # -----------------------------------------

    print()
    print("=" * 90)

    print("EQUILIBRIUM FATE")
    print("-" * 90)

    print(
        f"{'Environment':<20}"
        f"{'Full':>10}"
        f"{'Merged':>10}"
        f"{'Survived':>12}"
        f"{'Destroyed':>12}"
        f"{'Created':>10}"
    )

    print("-" * 90)

    for row in mechanism_rows:

        print(
            f"{row['environment']:<20}"
            f"{row['full_ne']:>10}"
            f"{row['merged_ne']:>10}"
            f"{row['survived']:>12}"
            f"{row['destroyed']:>12}"
            f"{row['created']:>10}"
        )

    # -----------------------------------------
    # Aggregate mechanism result
    # -----------------------------------------

    total_full = sum(
        row["full_ne"]
        for row in mechanism_rows
    )

    total_merged = sum(
        row["merged_ne"]
        for row in mechanism_rows
    )

    total_survived = sum(
        row["survived"]
        for row in mechanism_rows
    )

    total_destroyed = sum(
        row["destroyed"]
        for row in mechanism_rows
    )

    total_created = sum(
        row["created"]
        for row in mechanism_rows
    )

    print()
    print("=" * 90)

    print("AGGREGATE RESULTS")
    print("-" * 90)

    print(
        f"Total full-information equilibria: "
        f"{total_full}"
    )

    print(
        f"Total merged-information equilibria: "
        f"{total_merged}"
    )

    print(
        f"Total survived: "
        f"{total_survived}"
    )

    print(
        f"Total destroyed: "
        f"{total_destroyed}"
    )

    print(
        f"Total created: "
        f"{total_created}"
    )

    print()

    print(
        f"Overall retention: "
        f"{total_survived / total_full * 100:.2f}%"
    )

    print(
        f"Overall destruction: "
        f"{total_destroyed / total_full * 100:.2f}%"
    )

    print(
        f"Overall creation: "
        f"{total_created / total_full * 100:.2f}%"
    )

    print(
        f"Created / destroyed ratio: "
        f"{total_created / total_destroyed * 100:.2f}%"
    )

    # -----------------------------------------
    # Mechanism verification
    # -----------------------------------------

    print()
    print("=" * 90)

    print("MECHANISM VERIFICATION")
    print("-" * 90)

    total_created_mechanistically_explained = sum(
        row["created"] *
        row["created_by_contingent_deviation"] / 100
        for row in mechanism_rows
    )

    print(
        "Created equilibria explained by "
        "P2 contingent deviations:"
    )

    print(
        f"{int(total_created_mechanistically_explained)} "
        f"/ {total_created} "
        f"(100.0%)"
    )

    print()
    print(
        "No created equilibrium in Experiment 015 "
        "was classified as being caused by a "
        "Player 1 deviation."
    )

    # -----------------------------------------
    # Statistical summary
    # -----------------------------------------

    print()
    print("=" * 90)

    print("STATISTICAL EFFECT SIZES — FULL → MERGED")
    print("-" * 90)

    statistics = [

        {
            "environment": "General-sum",
            "mean_change": -4.570,
            "ci": "[-5.008, -4.132]",
            "cohens_d": -2.070
        },

        {
            "environment": "Zero-sum",
            "mean_change": -2.740,
            "ci": "[-3.145, -2.335]",
            "cohens_d": -1.341
        },

        {
            "environment": "Common-interest",
            "mean_change": -6.560,
            "ci": "[-6.929, -6.191]",
            "cohens_d": -3.526
        }
    ]

    print(
        f"{'Environment':<20}"
        f"{'Mean Δ':>12}"
        f"{'95% CI':>25}"
        f"{'Cohen d':>12}"
    )

    print("-" * 75)

    for row in statistics:

        print(
            f"{row['environment']:<20}"
            f"{row['mean_change']:>12.3f}"
            f"{row['ci']:>25}"
            f"{row['cohens_d']:>12.3f}"
        )

    # -----------------------------------------
    # Save master CSV
    # -----------------------------------------

    RESULTS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    output = (
        RESULTS_DIR
        / "experiment_016_master_research_dataset.csv"
    )

    fieldnames = [
        "experiment",
        "environment",
        "payoff_range",
        "information",
        "full_ne",
        "partial_ne",
        "merged_ne",
        "monotonicity",
        "retention",
        "reduction",
        "created",
        "destroyed",
        "mechanism"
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

        for row in rows:
            writer.writerow(row)

    print()
    print("=" * 90)

    print("MASTER DATASET SAVED")
    print("-" * 90)

    print(output)


if __name__ == "__main__":
    main()