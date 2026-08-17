class Node:
    """
    A node in the Experiment 006 game tree.
    """

    def __init__(
        self,
        name,
        player=None,
        information_set=None
    ):
        self.name = name
        self.player = player
        self.information_set = information_set
        self.actions = {}
        self.payoff = None

    def add_action(self, action, child):
        self.actions[action] = child

    def set_payoff(self, payoff):
        self.payoff = payoff


def build_game_006(
    payoffs,
    information_structure="full"
):
    """
    Build the Experiment 006 game.

    Information structures:

    full:
        P2_1, P2_2, P2_3

    partial:
        P2_1 and P2_2 are merged.
        P2_3 remains separate.

    merged:
        All three P2 nodes are merged.
    """

    # -----------------------------------------
    # Terminal nodes
    # -----------------------------------------

    LU = Node("LU")
    LU.set_payoff(payoffs["LU"])

    LD = Node("LD")
    LD.set_payoff(payoffs["LD"])

    RUD = Node("RUD")
    RUD.set_payoff(payoffs["RUD"])

    RDB = Node("RDB")
    RDB.set_payoff(payoffs["RDB"])

    RAAU = Node("RAAU")
    RAAU.set_payoff(payoffs["RAAU"])

    RAAD = Node("RAAD")
    RAAD.set_payoff(payoffs["RAAD"])

    # -----------------------------------------
    # Information-set labels
    # -----------------------------------------

    if information_structure == "full":

        p2_1_set = "P2_1"
        p2_2_set = "P2_2"
        p2_3_set = "P2_3"

    elif information_structure == "partial":

        p2_1_set = "P2_12"
        p2_2_set = "P2_12"
        p2_3_set = "P2_3"

    elif information_structure == "merged":

        p2_1_set = "P2_all"
        p2_2_set = "P2_all"
        p2_3_set = "P2_all"

    else:

        raise ValueError(
            f"Unknown information structure: "
            f"{information_structure}"
        )

    # -----------------------------------------
    # P2 decision node 3
    # -----------------------------------------

    p2_3 = Node(
        "P2_3",
        player=2,
        information_set=p2_3_set
    )

    p2_3.add_action("U", RAAU)
    p2_3.add_action("D", RAAD)

    # -----------------------------------------
    # P1 second decision
    # -----------------------------------------

    p1_after_RU = Node(
        "P1_after_RU",
        player=1
    )

    p1_after_RU.add_action(
        "A",
        p2_3
    )

    p1_after_RU.add_action(
        "B",
        RDB
    )

    # -----------------------------------------
    # P2 decision node 2
    # -----------------------------------------

    p2_2 = Node(
        "P2_2",
        player=2,
        information_set=p2_2_set
    )

    p2_2.add_action(
        "U",
        p1_after_RU
    )

    p2_2.add_action(
        "D",
        RUD
    )

    # -----------------------------------------
    # P2 decision node 1
    # -----------------------------------------

    p2_1 = Node(
        "P2_1",
        player=2,
        information_set=p2_1_set
    )

    p2_1.add_action("U", LU)
    p2_1.add_action("D", LD)

    # -----------------------------------------
    # P1 root
    # -----------------------------------------

    root = Node(
        "P1_root",
        player=1
    )

    root.add_action(
        "L",
        p2_1
    )

    root.add_action(
        "R",
        p2_2
    )

    return root