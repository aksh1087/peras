from game import build_game
from information import collect_information_sets
from strategy import generate_pure_strategies


def get_player_1_strategies(root):
    """
    Player 1 has one decision at the root.

    Each available action is a pure strategy
    for Player 1.
    """

    return list(root.actions.keys())


def get_p2_action_at_node(
    node,
    p2_strategy
):
    """
    Determine which action Player 2 takes at a
    particular decision node.

    The strategy is defined over information sets,
    not individual nodes.
    """

    information_set = node.information_set

    return p2_strategy.choices[information_set]


def get_terminal_payoff(
    root,
    p1_action,
    p2_strategy
):
    """
    Follow the game tree using Player 1's action
    and Player 2's information-set strategy.
    """

    p2_node = root.actions[p1_action]

    p2_action = get_p2_action_at_node(
        p2_node,
        p2_strategy
    )

    terminal_node = p2_node.actions[p2_action]

    return terminal_node.payoff


def evaluate_strategy_profile(
    root,
    p1_action,
    p2_strategy
):
    """
    Evaluate a complete pure-strategy profile.
    """

    return get_terminal_payoff(
        root,
        p1_action,
        p2_strategy
    )


def is_pure_nash_equilibrium(
    root,
    p1_action,
    p2_strategy,
    all_p2_strategies
):
    """
    Check whether neither player can improve
    their payoff through unilateral deviation.
    """

    current_payoff = evaluate_strategy_profile(
        root,
        p1_action,
        p2_strategy
    )

    # -----------------------------------------
    # Player 1 deviations
    # -----------------------------------------

    for alternative_p1_action in get_player_1_strategies(root):

        if alternative_p1_action == p1_action:
            continue

        alternative_payoff = evaluate_strategy_profile(
            root,
            alternative_p1_action,
            p2_strategy
        )

        if alternative_payoff[0] > current_payoff[0]:
            return False

    # -----------------------------------------
    # Player 2 deviations
    # -----------------------------------------

    for alternative_p2_strategy in all_p2_strategies:

        if (
            alternative_p2_strategy.choices
            == p2_strategy.choices
        ):
            continue

        alternative_payoff = evaluate_strategy_profile(
            root,
            p1_action,
            alternative_p2_strategy
        )

        if alternative_payoff[1] > current_payoff[1]:
            return False

    return True


def find_pure_nash_equilibria(
    root,
    p2_strategies
):
    """
    Enumerate all pure strategy profiles
    and return the pure Nash equilibria.
    """

    equilibria = []

    p1_strategies = get_player_1_strategies(root)

    for p1_action in p1_strategies:

        for p2_strategy in p2_strategies:

            if is_pure_nash_equilibrium(
                root,
                p1_action,
                p2_strategy,
                p2_strategies
            ):

                payoff = evaluate_strategy_profile(
                    root,
                    p1_action,
                    p2_strategy
                )

                equilibria.append(
                    (
                        p1_action,
                        p2_strategy,
                        payoff
                    )
                )

    return equilibria


def main():

    # -----------------------------------------
    # Test the merged-information game
    # -----------------------------------------

    game = build_game("merged")

    information_sets = collect_information_sets(game)

    p2_strategies = generate_pure_strategies(
        player=2,
        information_sets=information_sets
    )

    print("INFORMATION-AWARE PURE STRATEGY SOLVER")
    print("=" * 55)

    print("\nLegal Player 2 strategies:")

    for strategy in p2_strategies:
        print(f"  {strategy}")

    equilibria = find_pure_nash_equilibria(
        game,
        p2_strategies
    )

    print("\nPURE NASH EQUILIBRIA")
    print("=" * 55)

    for p1, p2, payoff in equilibria:

        print(
            f"P1: {p1} | "
            f"P2: {p2.choices} | "
            f"Payoff: {payoff}"
        )


if __name__ == "__main__":
    main()