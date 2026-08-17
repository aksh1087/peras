# Experiment 002 — Wider Payoff Range

## Research question

Does the effect of information merging persist when the payoff range is substantially increased?

## Experimental design

- Number of games: 100
- Game structure: fixed four-terminal-node sequential game
- Payoffs: independently generated integers from 0–100
- Random seed: game ID
- Conditions:
  - Full information
  - Merged information
- Equilibrium concept: pure-strategy Nash equilibrium

## Results

| Metric | Result |
|---|---:|
| Games analyzed | 100 |
| Full-information average pure NE | 2.08 |
| Merged-information average pure NE | 1.08 |
| Games with decreased equilibrium count | 86% |
| Games with unchanged equilibrium count | 14% |
| Games with increased equilibrium count | 0% |
| Average equilibrium-count difference | -1.00 |

## Comparison with Experiment 001

Experiment 001 used payoffs from 0–10 and found a decrease in equilibrium count in 87% of games.

Experiment 002 used payoffs from 0–100 and found a decrease in 86% of games.

The qualitative effect therefore persisted across both payoff-scale conditions.

## Preliminary interpretation

Within the fixed game structure and independent random-payoff framework used in these experiments, the reduction in pure Nash equilibrium multiplicity appears robust to a tenfold increase in the payoff range.

This does not establish generality across different game structures or payoff-generating processes.

## Next experiment

Test the effect under zero-sum payoffs.