# Experiment 003 — Zero-Sum Games

## Research question

Does the effect of information merging persist in zero-sum games?

## Experimental design

- Number of games: 100
- Game structure: fixed four-terminal-node sequential game
- Payoffs: Player 1 sampled uniformly from 0–100
- Player 2 payoff: u2 = -u1
- Random seed: game ID
- Conditions:
  - Full information
  - Merged information
- Equilibrium concept: pure-strategy Nash equilibrium

## Results

| Metric | Result |
|---|---:|
| Games analyzed | 100 |
| Full-information average pure NE | 1.38 |
| Merged-information average pure NE | 0.65 |
| Games with decreased equilibrium count | 70% |
| Games with unchanged equilibrium count | 30% |
| Games with increased equilibrium count | 0% |
| Full-information games with >=1 NE but merged with 0 NE | 37% |
| Average equilibrium-count difference | -0.73 |

## Comparison

Information merging continued to reduce pure Nash equilibrium multiplicity in zero-sum games, although the reduction occurred less frequently than in the independent-payoff experiments.

The probability of complete elimination of pure equilibrium was substantially higher in the zero-sum environment.

## Preliminary interpretation

The effect of information coarsening appears to persist across different payoff structures, but its magnitude depends on the strategic environment.

The zero-sum experiment therefore provides evidence against interpreting the effect as being specific only to independently sampled positive payoffs.

## Next analysis

Classify games according to whether equilibrium multiplicity is preserved, reduced, eliminated, or increased, and compare equilibrium retention across payoff regimes.