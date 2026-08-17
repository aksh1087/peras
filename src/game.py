class Node:
    """
    A node in an extensive-form game tree.

    A node can be:
    - a decision node, where a player chooses an action
    - a terminal node, where the game ends and a payoff is assigned
    """

    def __init__(self, name, player=None, information_set=None):
        self.name = name
        self.player = player
        self.information_set = information_set
        self.actions = {}
        self.payoff = None

    def add_action(self, action, child):
        """Add an action leading to a child node."""
        self.actions[action] = child

    def set_payoff(self, payoff):
        """Assign a payoff to a terminal node."""
        self.payoff = payoff

    def is_terminal(self):
        """Return True if this node is terminal."""
        return self.payoff is not None


def build_game(
    information_structure="merged",
    payoffs=None
):

    if payoffs is None:
        payoffs = {
            ("L", "U"): (3,2),
            ("L", "D"): (0,0),
            ("R","U"): (1,1),
            ("R", "D"): (2,3),
        }
    """
    Build our toy sequential game.

    Player 1 chooses L or R.

    Player 2 then chooses U or D.

    information_structure can be:

        "full"
            Player 2 knows whether P1 chose L or R.

        "merged"
            Player 2 cannot distinguish L from R.
    """

    if information_structure not in ["full", "merged"]:
        raise ValueError(
            "information_structure must be "
            "'full' or 'merged'"
        )

    # -----------------------------
    # Terminal nodes
    # -----------------------------

    LU = Node("LU")
    LU.set_payoff(payoffs[("L", "U")])

    LD = Node("LD")
    LD.set_payoff(payoffs[("L", "D")])

    RU = Node("RU")
    RU.set_payoff(payoffs[("R", "U")])

    RD = Node("RD")
    RD.set_payoff(payoffs[("R", "D")])

    # -----------------------------
    # Determine information sets
    # -----------------------------

    if information_structure == "full":
        info_after_L = "P2_after_L"
        info_after_R = "P2_after_R"

    else:
        info_after_L = "P2_decision"
        info_after_R = "P2_decision"

    # -----------------------------
    # Player 2 after L
    # -----------------------------

    p2_after_L = Node(
        "P2_after_L",
        player=2,
        information_set=info_after_L
    )

    p2_after_L.add_action("U", LU)
    p2_after_L.add_action("D", LD)

    # -----------------------------
    # Player 2 after R
    # -----------------------------

    p2_after_R = Node(
        "P2_after_R",
        player=2,
        information_set=info_after_R
    )

    p2_after_R.add_action("U", RU)
    p2_after_R.add_action("D", RD)

    # -----------------------------
    # Player 1
    # -----------------------------

    root = Node(
        "P1_root",
        player=1
    )

    root.add_action("L", p2_after_L)
    root.add_action("R", p2_after_R)

    return root


def print_tree(node, indent=""):
    """
    Print the game tree in a readable format.
    """

    if node.is_terminal():
        print(
            f"{indent}{node.name}: "
            f"payoff={node.payoff}"
        )
        return

    print(
        f"{indent}{node.name}: "
        f"Player {node.player}"
    )

    for action, child in node.actions.items():
        print(
            f"{indent}Action '{action}':"
        )

        print_tree(
            child,
            indent + "  "
        )


def backward_induction(node):
    """
    Solve the game using backward induction.

    This solver is valid for perfect-information games.
    It does NOT enforce information-set constraints.

    Returns:
        payoff:
            The resulting payoff.

        strategy:
            The complete contingent strategy.
    """

    if node.is_terminal():
        return node.payoff, {}

    outcomes = {}

    for action, child in node.actions.items():

        payoff, strategy = backward_induction(child)

        outcomes[action] = {
            "payoff": payoff,
            "strategy": strategy
        }

    best_action = max(
        outcomes,
        key=lambda action:
        outcomes[action]["payoff"][node.player - 1]
    )

    best_payoff = outcomes[best_action]["payoff"]

    strategy = {}

    for result in outcomes.values():
        strategy.update(
            result["strategy"]
        )

    strategy[node.name] = best_action

    return best_payoff, strategy


def main():

    print("FULL INFORMATION VERSION")
    print("=" * 50)

    full_game = build_game("full")

    payoff, strategy = backward_induction(
        full_game
    )

    print("Optimal strategy:")

    for node, action in strategy.items():
        print(f"{node} -> {action}")

    print(f"Predicted outcome: {payoff}")

    print()
    print("MERGED INFORMATION VERSION")
    print("=" * 50)

    merged_game = build_game("merged")

    print_tree(merged_game)


if __name__ == "__main__":
    main()