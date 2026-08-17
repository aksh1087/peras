# Experiment 001 — Information Structure and Pure Nash Equilibria

## Research question

How does merging two decision nodes into a single information set affect the pure-strategy Nash equilibrium set?

## Experimental design

- Number of games: 100
- Game structure: fixed four-terminal-node sequential game
- Payoffs: independently generated integers from 0–10
- Random seed: game ID
- Conditions:
  - Full information
  - Merged information
- Equilibrium concept: pure-strategy Nash equilibrium

## Results

| Metric | Result |
|---|---:|
| Games analyzed | 100 |
| Games with decreased equilibrium count | 87% |
| Games with unchanged equilibrium count | 13% |
| Games with increased equilibrium count | 0% |
| Full-information games with ≥1 NE but merged with 0 NE | 6% |
| Average equilibrium change (merged − full) | −1.16 |

## Preliminary interpretation

Under this experimental setup, merging Player 2's information sets generally reduced the number of pure-strategy Nash equilibria.

This result is preliminary and conditional on the fixed game structure, payoff-generation process, information-set transformation, and equilibrium concept.

## Next analysis

Measure equilibrium-set overlap rather than only equilibrium counts.