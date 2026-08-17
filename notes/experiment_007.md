# Experiment 007 — Exception and Deviation Analysis

## Research question

Why do some games violate the general pattern observed in Experiment 006?

Experiment 006 found that:

\[
NE_{\text{Full}}
\ge
NE_{\text{Partial}}
\ge
NE_{\text{Merged}}
\]

in 97% of games.

However, 3 games were non-monotonic.

Experiment 007 investigates these exceptions and determines whether information coarsening can sometimes CREATE equilibria by removing profitable deviations.

---

# Experiment 007A — Exception Analysis

## Experimental design

The same 100 generated games from Experiment 006 were analyzed.

For each game, the number of pure Nash equilibria was calculated under:

1. Full information
2. Partial information
3. Merged information

A game was classified as non-monotonic if:

\[
NE_{\text{Full}}
<
NE_{\text{Partial}}
\]

or:

\[
NE_{\text{Partial}}
<
NE_{\text{Merged}}
\]

In other words, the condition:

\[
NE_{\text{Full}}
\ge
NE_{\text{Partial}}
\ge
NE_{\text{Merged}}
\]

had to be violated.

---

## Results

### Number of exceptions

\[
\boxed{3/100=3.0\%}
\]

Three games were non-monotonic.

---

## Exception 1 — Game 5

### Payoffs

| Terminal | Payoff |
|---|---|
| LU | (9, 4) |
| LD | (5, 10) |
| RUD | (8, 0) |
| RDB | (7, 3) |
| RAAU | (10, 0) |
| RAAD | (2, 1) |

### Equilibrium counts

\[
1\rightarrow0\rightarrow2
\]

| Condition | Pure NE |
|---|---:|
| Full | 1 |
| Partial | 0 |
| Merged | 2 |

Full-information equilibrium:

```text
P1 = {'P1_root': 'R', 'P1_after_RU': 'B'}

P2 = {
    'P2_1': 'D',
    'P2_2': 'U',
    'P2_3': 'D'
}

Payoff = (7, 3)