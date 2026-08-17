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


def main():

    game_data = generate_game_instance(
        game_id=1,
        seed=42,
        payoff_min=0,
        payoff_max=10
    )

    p1_strategies = (
        generate_p1_strategies()
    )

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

    print(
        "EXPERIMENT 006 — SOLVER VERIFICATION"
    )

    print("=" * 60)

    for condition, information_sets in conditions.items():

        game = build_game_006(
            payoffs=game_data["payoffs"],
            information_structure=condition
        )

        p2_strategies = (
            generate_p2_strategies(
                information_sets
            )
        )

        equilibria = (
            find_pure_nash_equilibria(
                game,
                p1_strategies,
                p2_strategies
            )
        )

        print()
        print(condition.upper())

        print("-" * 60)

        print(
            f"P1 strategies: "
            f"{len(p1_strategies)}"
        )

        print(
            f"P2 strategies: "
            f"{len(p2_strategies)}"
        )

        print(
            f"Strategy profiles checked: "
            f"{len(p1_strategies) * len(p2_strategies)}"
        )

        print(
            f"Pure Nash equilibria: "
            f"{len(equilibria)}"
        )

        for (
            p1_strategy,
            p2_strategy,
            payoff
        ) in equilibria:

            print(
                f"  P1={p1_strategy} | "
                f"P2={p2_strategy} | "
                f"Payoff={payoff}"
            )


if __name__ == "__main__":
    main()