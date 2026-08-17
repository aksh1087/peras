import random


def generate_payoffs(
    seed=None,
    payoff_min=0,
    payoff_max=10,
    payoff_mode="independent"
):
    """
    Generate terminal payoffs for the game.

    payoff_mode:
        "independent" -> both players receive independently
                         generated payoffs.

        "zero_sum"    -> Player 2's payoff is the negative
                         of Player 1's payoff.
    """

    rng = random.Random(seed)

    outcomes = {}

    action_profiles = [
        ("L", "U"),
        ("L", "D"),
        ("R", "U"),
        ("R", "D")
    ]

    for action_profile in action_profiles:

        player_1_payoff = rng.randint(
            payoff_min,
            payoff_max
        )

        if payoff_mode == "independent":

            player_2_payoff = rng.randint(
                payoff_min,
                payoff_max
            )

        elif payoff_mode == "zero_sum":

            player_2_payoff = -player_1_payoff

        else:

            raise ValueError(
                f"Unknown payoff mode: {payoff_mode}"
            )

        outcomes[action_profile] = (
            player_1_payoff,
            player_2_payoff
        )

    return outcomes


def generate_game_instance(
    game_id,
    seed=None,
    payoff_min=0,
    payoff_max=10,
    payoff_mode="independent"
):
    """
    Generate one reproducible game instance.
    """

    payoffs = generate_payoffs(
        seed=seed,
        payoff_min=payoff_min,
        payoff_max=payoff_max,
        payoff_mode=payoff_mode
    )

    return {
        "game_id": game_id,
        "seed": seed,
        "payoff_mode": payoff_mode,
        "payoffs": payoffs
    }


def main():

    game = generate_game_instance(
        game_id=1,
        seed=42,
        payoff_min=0,
        payoff_max=10,
        payoff_mode="independent"
    )

    print("GENERATED GAME")
    print("=" * 40)

    print(
        f"Game ID: {game['game_id']}"
    )

    print(
        f"Seed: {game['seed']}"
    )

    print(
        f"Payoff mode: {game['payoff_mode']}"
    )

    print("\nPayoffs:")

    for outcome, payoff in game["payoffs"].items():

        print(
            f"  {outcome}: {payoff}"
        )


if __name__ == "__main__":
    main()