import random


def generate_payoffs(
    seed=None,
    payoff_min=0,
    payoff_max=10
):
    """
    Generate payoffs for the six terminal
    outcomes in Experiment 006.
    """

    rng = random.Random(seed)

    terminal_nodes = [
        "LU",
        "LD",
        "RUD",
        "RDB",
        "RAAU",
        "RAAD"
    ]

    payoffs = {}

    for node in terminal_nodes:

        payoffs[node] = (
            rng.randint(
                payoff_min,
                payoff_max
            ),
            rng.randint(
                payoff_min,
                payoff_max
            )
        )

    return payoffs


def generate_game_instance(
    game_id,
    seed=None,
    payoff_min=0,
    payoff_max=10
):
    """
    Generate one reproducible Experiment 006
    game instance.
    """

    payoffs = generate_payoffs(
        seed=seed,
        payoff_min=payoff_min,
        payoff_max=payoff_max
    )

    return {
        "game_id": game_id,
        "seed": seed,
        "payoffs": payoffs
    }


def main():

    game = generate_game_instance(
        game_id=1,
        seed=42,
        payoff_min=0,
        payoff_max=10
    )

    print(
        "EXPERIMENT 006 — GENERATED GAME"
    )

    print("=" * 60)

    print(
        f"Game ID: {game['game_id']}"
    )

    print(
        f"Seed: {game['seed']}"
    )

    print()

    print("Payoffs:")

    for node, payoff in game["payoffs"].items():

        print(
            f"  {node}: {payoff}"
        )


if __name__ == "__main__":
    main()