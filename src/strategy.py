from itertools import product

from information import collect_information_sets
from game import build_game


class Strategy:
    """
    Represents a pure strategy for one player.

    A strategy assigns exactly one action to
    every information set belonging to that player.
    """

    def __init__(self, player, choices):
        self.player = player
        self.choices = choices

    def __repr__(self):
        return f"Player {self.player}: {self.choices}"


def get_player_information_sets(
    player,
    information_sets
):
    """
    Return only the information sets belonging
    to the specified player.
    """

    return [
        info_set
        for info_set in information_sets.values()
        if info_set.player == player
    ]


def get_available_actions(info_set):
    """
    Get the actions available at an information set.

    All nodes in a valid information set should
    have the same action labels.
    """

    actions = set()

    for node in info_set.nodes:
        actions.update(node.actions.keys())

    return sorted(actions)


def generate_pure_strategies(
    player,
    information_sets
):
    """
    Generate every legal pure strategy for a player.

    One action is selected for each information set.
    """

    player_information_sets = (
        get_player_information_sets(
            player,
            information_sets
        )
    )

    if not player_information_sets:
        return []

    names = []
    action_lists = []

    for info_set in player_information_sets:

        names.append(info_set.name)

        actions = get_available_actions(
            info_set
        )

        action_lists.append(actions)

    strategies = []

    for action_combination in product(
        *action_lists
    ):

        choices = dict(
            zip(
                names,
                action_combination
            )
        )

        strategies.append(
            Strategy(
                player,
                choices
            )
        )

    return strategies


def main():

    game = build_game()

    information_sets = (
        collect_information_sets(game)
    )

    strategies = generate_pure_strategies(
        player=2,
        information_sets=information_sets
    )

    print("LEGAL PURE STRATEGIES")
    print("=" * 50)

    for strategy in strategies:
        print(strategy)


if __name__ == "__main__":
    main()