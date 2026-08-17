class InformationSet:
    """
    Represents a collection of decision nodes that
    a player cannot distinguish between.
    """

    def __init__(self, name, player):
        self.name = name
        self.player = player
        self.nodes = []

    def add_node(self, node):
        self.nodes.append(node)

    def describe(self):
        print(f"Information set: {self.name}")
        print(f"Player: {self.player}")
        print("Nodes:")

        for node in self.nodes:
            print(f"  - {node.name}")


def collect_information_sets(node, information_sets=None):
    """
    Walk through the game tree and group decision nodes
    according to their information-set ID.
    """

    if information_sets is None:
        information_sets = {}

    # If this is a decision node with an information-set ID,
    # add it to the appropriate information set.
    if node.player is not None and node.information_set is not None:

        info_id = node.information_set

        if info_id not in information_sets:
            information_sets[info_id] = InformationSet(
                name=info_id,
                player=node.player
            )

        information_sets[info_id].add_node(node)

    # Continue through every child node.
    for child in node.actions.values():
        collect_information_sets(child, information_sets)

    return information_sets