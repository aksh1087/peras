from itertools import product


def evaluate_strategy_profile(
    game,
    p1_strategy,
    p2_strategy
):
    """
    Follow the game tree using the strategies
    and return the resulting terminal payoff.
    """

    node = game

    while node.payoff is None:

        if node.player == 1:

            action = p1_strategy[
                node.name
            ]

        elif node.player == 2:

            action = p2_strategy[
                node.information_set
            ]

        else:

            raise ValueError(
                f"Node {node.name} has no player."
            )

        if action not in node.actions:

            raise ValueError(
                f"Invalid action '{action}' "
                f"at node '{node.name}'."
            )

        node = node.actions[action]

    return node.payoff


def get_player_payoff(
    payoff,
    player
):
    """
    Return one player's payoff.
    """

    return payoff[player - 1]


def is_nash_equilibrium(
    game,
    p1_strategy,
    p2_strategy,
    p1_strategies,
    p2_strategies
):
    """
    Check whether a strategy profile is a
    pure-strategy Nash equilibrium.

    A profile is a Nash equilibrium if neither
    player can obtain a strictly higher payoff
    by unilaterally switching to another
    available pure strategy.
    """

    current_payoff = (
        evaluate_strategy_profile(
            game,
            p1_strategy,
            p2_strategy
        )
    )

    current_p1_payoff = (
        get_player_payoff(
            current_payoff,
            1
        )
    )

    current_p2_payoff = (
        get_player_payoff(
            current_payoff,
            2
        )
    )

    # -----------------------------------------
    # Check Player 1 deviations
    # -----------------------------------------

    for alternative_p1_strategy in p1_strategies:

        if (
            alternative_p1_strategy
            == p1_strategy
        ):
            continue

        alternative_payoff = (
            evaluate_strategy_profile(
                game,
                alternative_p1_strategy,
                p2_strategy
            )
        )

        alternative_p1_payoff = (
            get_player_payoff(
                alternative_payoff,
                1
            )
        )

        if (
            alternative_p1_payoff
            > current_p1_payoff
        ):

            return False

    # -----------------------------------------
    # Check Player 2 deviations
    # -----------------------------------------

    for alternative_p2_strategy in p2_strategies:

        if (
            alternative_p2_strategy
            == p2_strategy
        ):
            continue

        alternative_payoff = (
            evaluate_strategy_profile(
                game,
                p1_strategy,
                alternative_p2_strategy
            )
        )

        alternative_p2_payoff = (
            get_player_payoff(
                alternative_payoff,
                2
            )
        )

        if (
            alternative_p2_payoff
            > current_p2_payoff
        ):

            return False

    return True


def find_pure_nash_equilibria(
    game,
    p1_strategies,
    p2_strategies
):
    """
    Exhaustively search all pure strategy
    profiles and return the Nash equilibria.
    """

    equilibria = []

    for p1_strategy in p1_strategies:

        for p2_strategy in p2_strategies:

            if is_nash_equilibrium(
                game,
                p1_strategy,
                p2_strategy,
                p1_strategies,
                p2_strategies
            ):

                payoff = (
                    evaluate_strategy_profile(
                        game,
                        p1_strategy,
                        p2_strategy
                    )
                )

                equilibria.append(
                    (
                        p1_strategy,
                        p2_strategy,
                        payoff
                    )
                )

    return equilibria