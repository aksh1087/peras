import sys
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src"

sys.path.insert(0, str(SRC_DIR))

from generator_006 import generate_game_instance
from game_006 import build_game_006
from strategy_006 import generate_p2_strategies
from strategy_006_p1 import generate_p1_strategies
from solver_006 import (
    find_pure_nash_equilibria,
    evaluate_strategy_profile
)


CONDITIONS = {
    "full": [
        "P2_1",
        "P2_2",
        "P2_3"
    ],
    "merged": [
        "P2_all"
    ]
}


def transform_payoffs(payoffs, environment):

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


def equilibrium_key(p1, p2):

    p1_key = (
        p1["P1_root"],
        p1["P1_after_RU"]
    )

    if "P2_all" in p2:

        action = p2["P2_all"]

        p2_key = (
            action,
            action,
            action
        )

    else:

        p2_key = (
            p2["P2_1"],
            p2["P2_2"],
            p2["P2_3"]
        )

    return (
        p1_key,
        p2_key
    )


def expand_merged_strategy(p2):

    action = p2["P2_all"]

    return {
        "P2_1": action,
        "P2_2": action,
        "P2_3": action
    }


def get_equilibria(
    game,
    condition,
    p1_strategies
):

    p2_strategies = generate_p2_strategies(
        CONDITIONS[condition]
    )

    return find_pure_nash_equilibria(
        game,
        p1_strategies,
        p2_strategies
    )


def find_p1_deviations(
    game,
    p1_strategy,
    p2_strategy,
    current_payoff
):

    deviations = []

    actions = ["L", "R"]

    for root_action in actions:

        if root_action == p1_strategy["P1_root"]:
            continue

        deviation = dict(p1_strategy)
        deviation["P1_root"] = root_action

        payoff = evaluate_strategy_profile(
            game,
            deviation,
            p2_strategy
        )

        if payoff[0] > current_payoff[0]:

            deviations.append({
                "player": "P1",
                "strategy": deviation,
                "payoff": payoff
            })

    actions_after_ru = ["A", "B"]

    for action in actions_after_ru:

        if action == p1_strategy["P1_after_RU"]:
            continue

        deviation = dict(p1_strategy)
        deviation["P1_after_RU"] = action

        payoff = evaluate_strategy_profile(
            game,
            deviation,
            p2_strategy
        )

        if payoff[0] > current_payoff[0]:

            deviations.append({
                "player": "P1",
                "strategy": deviation,
                "payoff": payoff
            })

    return deviations


def find_p2_deviations(
    game,
    p1_strategy,
    p2_strategy,
    current_payoff
):

    deviations = []

    actions = ["U", "D"]

    for information_set in [
        "P2_1",
        "P2_2",
        "P2_3"
    ]:

        for action in actions:

            if action == p2_strategy[information_set]:
                continue

            deviation = dict(p2_strategy)
            deviation[information_set] = action

            payoff = evaluate_strategy_profile(
                game,
                p1_strategy,
                deviation
            )

            if payoff[1] > current_payoff[1]:

                deviations.append({
                    "player": "P2",
                    "information_set": information_set,
                    "strategy": deviation,
                    "payoff": payoff
                })

    return deviations


def main():

    environments = [
        "general_sum",
        "zero_sum",
        "common_interest"
    ]

    p1_strategies = (
        generate_p1_strategies()
    )

    total_created = 0

    classification_counts = Counter()

    print(
        "EXPERIMENT 015 — "
        "MECHANISM ANALYSIS"
    )

    print("=" * 80)

    print(
        "Question:"
    )

    print(
        "Why do newly created merged-information "
        "equilibria become stable?"
    )

    for environment in environments:

        print()
        print("=" * 80)
        print(environment.upper())
        print("-" * 80)

        environment_created = 0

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

            full_game = build_game_006(
                payoffs=payoffs,
                information_structure="full"
            )

            merged_game = build_game_006(
                payoffs=payoffs,
                information_structure="merged"
            )

            full_equilibria = get_equilibria(
                full_game,
                "full",
                p1_strategies
            )

            merged_equilibria = get_equilibria(
                merged_game,
                "merged",
                p1_strategies
            )

            full_keys = {
                equilibrium_key(p1, p2)
                for p1, p2, payoff
                in full_equilibria
            }

            for (
                p1,
                merged_p2,
                merged_payoff
            ) in merged_equilibria:

                key = equilibrium_key(
                    p1,
                    merged_p2
                )

                if key in full_keys:
                    continue

                total_created += 1
                environment_created += 1

                expanded_p2 = (
                    expand_merged_strategy(
                        merged_p2
                    )
                )

                current_payoff = evaluate_strategy_profile(
                    full_game,
                    p1,
                    expanded_p2
                )

                p1_deviations = (
                    find_p1_deviations(
                        full_game,
                        p1,
                        expanded_p2,
                        current_payoff
                    )
                )

                p2_deviations = (
                    find_p2_deviations(
                        full_game,
                        p1,
                        expanded_p2,
                        current_payoff
                    )
                )

                # ---------------------------------
                # Classify the mechanism
                # ---------------------------------

                if p2_deviations:

                    classification = (
                        "P2_CONTINGENT_DEVIATION"
                    )

                elif p1_deviations:

                    classification = (
                        "P1_DEVIATION"
                    )

                else:

                    classification = (
                        "NO_PROFITABLE_FULL_DEVIATION"
                    )

                classification_counts[
                    (environment, classification)
                ] += 1

                print()
                print(
                    f"CREATED EQUILIBRIUM "
                    f"#{total_created}"
                )

                print(
                    f"Environment: {environment}"
                )

                print(
                    f"Game ID: {game_id}"
                )

                print(
                    f"Merged strategy: "
                    f"{merged_p2}"
                )

                print(
                    f"Expanded strategy: "
                    f"{expanded_p2}"
                )

                print(
                    f"P1 strategy: "
                    f"{p1}"
                )

                print(
                    f"Full-information payoff: "
                    f"{current_payoff}"
                )

                print(
                    f"Classification: "
                    f"{classification}"
                )

                if p2_deviations:

                    print(
                        "Profitable P2 deviations:"
                    )

                    for deviation in p2_deviations:

                        print(
                            f"  {deviation}"
                        )

                if p1_deviations:

                    print(
                        "Profitable P1 deviations:"
                    )

                    for deviation in p1_deviations:

                        print(
                            f"  {deviation}"
                        )

        print()
        print(
            f"{environment.upper()} "
            f"created equilibria: "
            f"{environment_created}"
        )

    # -----------------------------------------
    # Aggregate summary
    # -----------------------------------------

    print()
    print("=" * 80)

    print(
        "AGGREGATE MECHANISM CLASSIFICATION"
    )

    print("-" * 80)

    for environment in environments:

        total = sum(
            count
            for (
                env,
                classification
            ), count
            in classification_counts.items()
            if env == environment
        )

        print()
        print(environment.upper())
        print(
            f"Created equilibria: {total}"
        )

        for classification in [
            "P2_CONTINGENT_DEVIATION",
            "P1_DEVIATION",
            "NO_PROFITABLE_FULL_DEVIATION"
        ]:

            count = classification_counts[
                (environment, classification)
            ]

            percentage = (
                count / total * 100
                if total
                else 0
            )

            print(
                f"  {classification}: "
                f"{count} "
                f"({percentage:.1f}%)"
            )

    print()
    print("=" * 80)

    print(
        "INTERPRETATION"
    )

    print("-" * 80)

    print(
        "P2_CONTINGENT_DEVIATION:"
    )

    print(
        "The profile was destabilized under "
        "full information by a profitable "
        "P2 deviation at a specific information set."
    )

    print()

    print(
        "P1_DEVIATION:"
    )

    print(
        "The profile was destabilized by a "
        "Player 1 deviation. This would indicate "
        "that the creation mechanism cannot be "
        "attributed solely to P2 information coarsening."
    )

    print()

    print(
        "NO_PROFITABLE_FULL_DEVIATION:"
    )

    print(
        "The expanded profile was already a "
        "full-information equilibrium. Such a "
        "profile should normally have been classified "
        "as survived, so this category is a diagnostic check."
    )


if __name__ == "__main__":
    main()