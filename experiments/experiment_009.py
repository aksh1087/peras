import sys
from pathlib import Path

SRC_DIR = (
    Path(__file__).resolve().parent.parent
    / "src"
)

sys.path.insert(0, str(SRC_DIR))

from generator_006 import generate_game_instance
from game_006 import build_game_006
from strategy_006 import generate_p2_strategies
from strategy_006_p1 import generate_p1_strategies
from solver_006 import find_pure_nash_equilibria


CONDITIONS = {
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


def analyze_game(
    game_data,
    condition,
    p1_strategies
):

    game = build_game_006(
        payoffs=game_data["payoffs"],
        information_structure=condition
    )

    p2_strategies = generate_p2_strategies(
        CONDITIONS[condition]
    )

    equilibria = find_pure_nash_equilibria(
        game,
        p1_strategies,
        p2_strategies
    )

    return len(equilibria)


def main():

    number_of_games = 100

    p1_strategies = (
        generate_p1_strategies()
    )

    totals = {
        "full": 0,
        "partial": 0,
        "merged": 0
    }

    games = {
        game_id: {}
        for game_id in range(
            1,
            number_of_games + 1
        )
    }

    for game_id in range(
        1,
        number_of_games + 1
    ):

        game_data = generate_game_instance(
            game_id=game_id,
            seed=game_id,
            payoff_min=0,
            payoff_max=100
        )

        for condition in CONDITIONS:

            count = analyze_game(
                game_data,
                condition,
                p1_strategies
            )

            games[game_id][condition] = count
            totals[condition] += count

    print(
        "EXPERIMENT 009 — WIDER PAYOFF RANGE"
    )

    print("=" * 70)

    print(
        f"Games analyzed: {number_of_games}"
    )

    print(
        "Payoff range: 0–100"
    )

    print()

    print(
        "AVERAGE PURE NASH EQUILIBRIA"
    )

    print("-" * 70)

    for condition in CONDITIONS:

        average = (
            totals[condition]
            / number_of_games
        )

        print(
            f"{condition.capitalize():<10}"
            f"{average:.2f}"
        )

    print()

    print(
        "FULL → PARTIAL"
    )

    print("-" * 70)

    decreased = 0
    unchanged = 0
    increased = 0

    for result in games.values():

        full = result["full"]
        partial = result["partial"]

        if partial < full:
            decreased += 1

        elif partial == full:
            unchanged += 1

        else:
            increased += 1

    print(f"Decreased: {decreased}")
    print(f"Unchanged: {unchanged}")
    print(f"Increased: {increased}")

    print()

    print(
        "PARTIAL → MERGED"
    )

    print("-" * 70)

    decreased = 0
    unchanged = 0
    increased = 0

    for result in games.values():

        partial = result["partial"]
        merged = result["merged"]

        if merged < partial:
            decreased += 1

        elif merged == partial:
            unchanged += 1

        else:
            increased += 1

    print(f"Decreased: {decreased}")
    print(f"Unchanged: {unchanged}")
    print(f"Increased: {increased}")

    print()

    print(
        "FULL → MERGED"
    )

    print("-" * 70)

    decreased = 0
    unchanged = 0
    increased = 0

    for result in games.values():

        full = result["full"]
        merged = result["merged"]

        if merged < full:
            decreased += 1

        elif merged == full:
            unchanged += 1

        else:
            increased += 1

    print(f"Decreased: {decreased}")
    print(f"Unchanged: {unchanged}")
    print(f"Increased: {increased}")

    print()

    monotonic = sum(
        1
        for result in games.values()
        if (
            result["full"]
            >= result["partial"]
            >= result["merged"]
        )
    )

    print(
        "MONOTONICITY"
    )

    print("-" * 70)

    print(
        f"Full ≥ Partial ≥ Merged: "
        f"{monotonic} "
        f"({monotonic / number_of_games * 100:.1f}%)"
    )


if __name__ == "__main__":
    main()