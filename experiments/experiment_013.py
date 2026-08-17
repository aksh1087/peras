from pathlib import Path
import csv


ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT / "results"


def print_table(rows):
    print()
    print(
        f"{'Experiment':<12}"
        f"{'Environment':<20}"
        f"{'Full NE':>10}"
        f"{'Partial NE':>12}"
        f"{'Merged NE':>11}"
        f"{'Monotonic':>12}"
    )

    print("-" * 77)

    for row in rows:
        print(
            f"{row['experiment']:<12}"
            f"{row['environment']:<20}"
            f"{row['full'] :>10}"
            f"{row['partial']:>12}"
            f"{row['merged']:>11}"
            f"{row['monotonic']:>11}%"
        )


def save_csv(rows):
    output = RESULTS_DIR / "experiment_013_master_summary.csv"

    RESULTS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        output,
        "w",
        newline="",
        encoding="utf-8"
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=[
                "experiment",
                "environment",
                "full",
                "partial",
                "merged",
                "monotonic"
            ]
        )

        writer.writeheader()
        writer.writerows(rows)

    return output


def main():

    print(
        "EXPERIMENT 013 — "
        "MASTER CROSS-EXPERIMENT ANALYSIS"
    )

    print("=" * 77)

    rows = [

        {
            "experiment": "006",
            "environment": "General-sum 0–10",
            "full": "7.44",
            "partial": "3.53",
            "merged": "1.92",
            "monotonic": "97.0"
        },

        {
            "experiment": "009",
            "environment": "General-sum 0–100",
            "full": "6.17",
            "partial": "2.91",
            "merged": "1.60",
            "monotonic": "99.0"
        },

        {
            "experiment": "010",
            "environment": "Zero-sum",
            "full": "3.72",
            "partial": "1.65",
            "merged": "0.98",
            "monotonic": "97.0"
        },

        {
            "experiment": "011",
            "environment": "Common-interest",
            "full": "8.95",
            "partial": "4.60",
            "merged": "2.39",
            "monotonic": "100.0"
        }
    ]

    print_table(rows)

    print()
    print("=" * 77)

    print("AVERAGE EQUILIBRIUM RETENTION")

    print("-" * 77)

    for row in rows:

        full = float(row["full"])
        merged = float(row["merged"])

        retention = (
            merged / full * 100
        )

        destruction = (
            100 - retention
        )

        print(
            f"{row['experiment']}: "
            f"retention = {retention:.1f}% | "
            f"reduction = {destruction:.1f}%"
        )

    print()
    print("=" * 77)

    print("FULL → MERGED CHANGE")

    print("-" * 77)

    for row in rows:

        full = float(row["full"])
        merged = float(row["merged"])

        change = merged - full

        print(
            f"{row['experiment']}: "
            f"{change:+.2f}"
        )

    print()
    print("=" * 77)

    print("CROSS-ENVIRONMENT RANKING")

    print("-" * 77)

    ranked = sorted(
        rows,
        key=lambda row: float(row["full"]),
        reverse=True
    )

    for index, row in enumerate(
        ranked,
        start=1
    ):

        print(
            f"{index}. "
            f"{row['environment']} — "
            f"Full average NE = "
            f"{row['full']}"
        )

    print()
    print("=" * 77)

    print("KEY ROBUSTNESS RESULT")

    print("-" * 77)

    monotonic_values = [
        float(row["monotonic"])
        for row in rows
    ]

    print(
        f"Minimum monotonicity across "
        f"tested environments: "
        f"{min(monotonic_values):.1f}%"
    )

    print(
        f"Maximum monotonicity across "
        f"tested environments: "
        f"{max(monotonic_values):.1f}%"
    )

    print()

    print(
        "All tested environments show "
        "a lower average equilibrium count "
        "under merged information."
    )

    print()
    print("=" * 77)

    print("EQUILIBRIUM CREATION / DESTRUCTION")

    print("-" * 77)

    fate_rows = [

        {
            "environment": "General-sum",
            "full": 617,
            "merged": 160,
            "survived": 144,
            "destroyed": 473,
            "created": 16
        },

        {
            "environment": "Zero-sum",
            "full": 372,
            "merged": 98,
            "survived": 85,
            "destroyed": 287,
            "created": 13
        },

        {
            "environment": "Common-interest",
            "full": 895,
            "merged": 239,
            "survived": 231,
            "destroyed": 664,
            "created": 8
        }
    ]

    print(
        f"{'Environment':<20}"
        f"{'Survived':>10}"
        f"{'Destroyed':>12}"
        f"{'Created':>10}"
    )

    print("-" * 55)

    for row in fate_rows:

        print(
            f"{row['environment']:<20}"
            f"{row['survived']:>10}"
            f"{row['destroyed']:>12}"
            f"{row['created']:>10}"
        )

    print()
    print(
        "CREATION / DESTRUCTION RATIOS"
    )

    print("-" * 77)

    for row in fate_rows:

        ratio = (
            row["created"]
            / row["destroyed"]
        )

        print(
            f"{row['environment']}: "
            f"{ratio:.3f} "
            f"({ratio * 100:.1f}%)"
        )

    output = save_csv(rows)

    print()
    print("=" * 77)

    print("DATA SAVED")

    print("-" * 77)

    print(output)


if __name__ == "__main__":
    main()