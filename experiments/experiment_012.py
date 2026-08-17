import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(SRC_DIR))

from generator_006 import generate_game_instance
from game_006 import build_game_006
from strategy_006 import generate_p2_strategies
from strategy_006_p1 import generate_p1_strategies
from solver_006 import find_pure_nash_equilibria


CONDITIONS = {
    "full": ["P2_1", "P2_2", "P2_3"],
    "merged": ["P2_all"]
}


def transform_payoffs(payoffs, environment):
    if environment == "general_sum":
        return payoffs

    if environment == "zero_sum":
        return {
            node: (p1, -p1)
            for node, (p1, p2) in payoffs.items()
        }

    if environment == "common_interest":
        return {
            node: (p1, p1)
            for node, (p1, p2) in payoffs.items()
        }

    raise ValueError(
        f"Unknown environment: {environment}"
    )


def equilibrium_key(p1, p2):
    p1_key = (
        p1["P1_root"],
        p1["P1_after_RU"]
    )

    if "P2_all" in p2:
        action = p2["P2_all"]
        p2_key = (action, action, action)
    else:
        p2_key = (
            p2["P2_1"],
            p2["P2_2"],
            p2["P2_3"]
        )

    return (p1_key, p2_key)


def get_equilibrium_set(
    payoffs,
    condition,
    p1_strategies
):

    game = build_game_006(
        payoffs=payoffs,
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

    return {
        equilibrium_key(p1, p2)
        for p1, p2, payoff in equilibria
    }


def main():

    number_of_games = 100

    environments = [
        "general_sum",
        "zero_sum",
        "common_interest"
    ]

    p1_strategies = generate_p1_strategies()

    totals = {
        environment: {
            "full": 0,
            "merged": 0,
            "survived": 0,
            "destroyed": 0,
            "created": 0
        }
        for environment in environments
    }

    print(
        "EXPERIMENT 012 — "
        "CREATION VS DESTRUCTION ACROSS INCENTIVE STRUCTURES"
    )

    print("=" * 70)

    print(
        f"Games per environment: {number_of_games}"
    )

    for environment in environments:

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

            payoffs = transform_payoffs(
                game_data["payoffs"],
                environment
            )

            full_set = get_equilibrium_set(
                payoffs,
                "full",
                p1_strategies
            )

            merged_set = get_equilibrium_set(
                payoffs,
                "merged",
                p1_strategies
            )

            survived = (
                full_set & merged_set
            )

            destroyed = (
                full_set - merged_set
            )

            created = (
                merged_set - full_set
            )

            totals[environment]["full"] += len(
                full_set
            )

            totals[environment]["merged"] += len(
                merged_set
            )

            totals[environment]["survived"] += len(
                survived
            )

            totals[environment]["destroyed"] += len(
                destroyed
            )

            totals[environment]["created"] += len(
                created
            )

    for environment in environments:

        data = totals[environment]

        print()
        print("=" * 70)

        print(environment.upper())

        print("-" * 70)

        print(
            f"Full-information equilibria: "
            f"{data['full']}"
        )

        print(
            f"Merged-information equilibria: "
            f"{data['merged']}"
        )

        print()

        print("EQUILIBRIUM FATE")

        print(
            f"Survived:  {data['survived']}"
        )

        print(
            f"Destroyed: {data['destroyed']}"
        )

        print(
            f"Created:   {data['created']}"
        )

        print()

        if data["full"] > 0:

            print(
                f"Survival rate: "
                f"{data['survived'] / data['full'] * 100:.1f}%"
            )

            print(
                f"Destruction rate: "
                f"{data['destroyed'] / data['full'] * 100:.1f}%"
            )

            print(
                f"Creation rate: "
                f"{data['created'] / data['full'] * 100:.1f}%"
            )

        print()

        if data["destroyed"] > 0:

            ratio = (
                data["created"]
                / data["destroyed"]
            )

            print(
                f"Created / Destroyed ratio: "
                f"{ratio:.3f}"
            )

        print()

        print(
            f"Net change: "
            f"{data['created'] - data['destroyed']}"
        )

    print()
    print("=" * 70)

    print("CROSS-ENVIRONMENT COMPARISON")

    print("-" * 70)

    print(
        f"{'Environment':<22}"
        f"{'Full':>8}"
        f"{'Merged':>10}"
        f"{'Destroyed':>12}"
        f"{'Created':>10}"
    )

    print("-" * 70)

    for environment in environments:

        data = totals[environment]

        print(
            f"{environment:<22}"
            f"{data['full']:>8}"
            f"{data['merged']:>10}"
            f"{data['destroyed']:>12}"
            f"{data['created']:>10}"
        )


if __name__ == "__main__":
    main()