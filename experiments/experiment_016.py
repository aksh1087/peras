from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT / "results"

# Experiment 013: equilibrium multiplicity across information structures.
MULTIPLICITY = [
    {
        "experiment": "006",
        "environment": "General-sum",
        "payoff_range": "0-10",
        "full_ne": 7.44,
        "partial_ne": 3.53,
        "merged_ne": 1.92,
        "monotonicity": 97.0,
        "retention": 25.8,
        "reduction": 74.2,
    },
    {
        "experiment": "009",
        "environment": "General-sum",
        "payoff_range": "0-100",
        "full_ne": 6.17,
        "partial_ne": 2.91,
        "merged_ne": 1.60,
        "monotonicity": 99.0,
        "retention": 25.9,
        "reduction": 74.1,
    },
    {
        "experiment": "010",
        "environment": "Zero-sum",
        "payoff_range": "0-100",
        "full_ne": 3.72,
        "partial_ne": 1.65,
        "merged_ne": 0.98,
        "monotonicity": 97.0,
        "retention": 26.3,
        "reduction": 73.7,
    },
    {
        "experiment": "011",
        "environment": "Common-interest",
        "payoff_range": "0-100",
        "full_ne": 8.95,
        "partial_ne": 4.60,
        "merged_ne": 2.39,
        "monotonicity": 100.0,
        "retention": 26.7,
        "reduction": 73.3,
    },
]

# Experiment 012: full -> merged equilibrium fate.
FATE = [
    {
        "environment": "General-sum",
        "full_total": 617,
        "merged_total": 160,
        "survived": 144,
        "destroyed": 473,
        "created": 16,
        "creation_destruction_ratio": 3.4,
        "created_by_contingent_deviation": 100.0,
    },
    {
        "environment": "Zero-sum",
        "full_total": 372,
        "merged_total": 98,
        "survived": 85,
        "destroyed": 287,
        "created": 13,
        "creation_destruction_ratio": 4.5,
        "created_by_contingent_deviation": 100.0,
    },
    {
        "environment": "Common-interest",
        "full_total": 895,
        "merged_total": 239,
        "survived": 231,
        "destroyed": 664,
        "created": 8,
        "creation_destruction_ratio": 1.2,
        "created_by_contingent_deviation": 100.0,
    },
]

# Experiment 014: full -> merged paired effect sizes.
STATISTICS = [
    {
        "environment": "General-sum",
        "mean_change": -4.570,
        "ci_95": "[-5.008, -4.132]",
        "cohens_d": -2.070,
    },
    {
        "environment": "Zero-sum",
        "mean_change": -2.740,
        "ci_95": "[-3.145, -2.335]",
        "cohens_d": -1.341,
    },
    {
        "environment": "Common-interest",
        "mean_change": -6.560,
        "ci_95": "[-6.929, -6.191]",
        "cohens_d": -3.526,
    },
]


def main():
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # Long-form master dataset: each row represents one evidence block
    # rather than incorrectly mixing incompatible aggregates into one row.
    fieldnames = [
        "section",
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
        "full_total",
        "merged_total",
        "survived",
        "destroyed",
        "created",
        "creation_destruction_ratio",
        "created_by_contingent_deviation",
        "mean_change",
        "ci_95",
        "cohens_d",
    ]

    rows = []

    for r in MULTIPLICITY:
        rows.append({
            "section": "equilibrium_multiplicity",
            "experiment": r["experiment"],
            "environment": r["environment"],
            "payoff_range": r["payoff_range"],
            "information": "Full/Partial/Merged",
            "full_ne": r["full_ne"],
            "partial_ne": r["partial_ne"],
            "merged_ne": r["merged_ne"],
            "monotonicity": r["monotonicity"],
            "retention": r["retention"],
            "reduction": r["reduction"],
        })

    for r in FATE:
        rows.append({
            "section": "equilibrium_fate",
            "experiment": "012",
            "environment": r["environment"],
            "payoff_range": "0-100",
            "information": "Full/Merged",
            "full_total": r["full_total"],
            "merged_total": r["merged_total"],
            "survived": r["survived"],
            "destroyed": r["destroyed"],
            "created": r["created"],
            "creation_destruction_ratio": r["creation_destruction_ratio"],
            "created_by_contingent_deviation": r["created_by_contingent_deviation"],
        })

    for r in STATISTICS:
        rows.append({
            "section": "full_to_merged_statistics",
            "experiment": "014",
            "environment": r["environment"],
            "payoff_range": "0-100",
            "information": "Full/Merged",
            "mean_change": r["mean_change"],
            "ci_95": r["ci_95"],
            "cohens_d": r["cohens_d"],
        })

    total_full = sum(r["full_total"] for r in FATE)
    total_merged = sum(r["merged_total"] for r in FATE)
    total_survived = sum(r["survived"] for r in FATE)
    total_destroyed = sum(r["destroyed"] for r in FATE)
    total_created = sum(r["created"] for r in FATE)

    rows.append({
        "section": "aggregate",
        "experiment": "016",
        "environment": "All mechanism environments",
        "payoff_range": "0-100",
        "information": "Full/Merged",
        "full_total": total_full,
        "merged_total": total_merged,
        "survived": total_survived,
        "destroyed": total_destroyed,
        "created": total_created,
        "retention": round(total_survived / total_full * 100, 2),
        "reduction": round(total_destroyed / total_full * 100, 2),
        "creation_destruction_ratio": round(total_created / total_destroyed * 100, 2),
        "created_by_contingent_deviation": 100.0,
    })

    output = RESULTS_DIR / "experiment_016_master_research_dataset.csv"

    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print("EXPERIMENT 016 — MASTER RESEARCH DATASET")
    print("=" * 90)
    print(f"Saved: {output}")
    print(f"Rows: {len(rows)}")
    print()
    print("Aggregate mechanism totals:")
    print(f"  Full:      {total_full}")
    print(f"  Merged:    {total_merged}")
    print(f"  Survived:  {total_survived}")
    print(f"  Destroyed: {total_destroyed}")
    print(f"  Created:   {total_created}")
    print()
    print("The CSV is long-form and keeps multiplicity, fate, statistics,")
    print("and aggregate evidence explicitly separated by 'section'.")


if __name__ == "__main__":
    main()
