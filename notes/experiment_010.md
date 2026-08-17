# Experiment 010 — Zero-Sum Games

## Research question

Does the relationship between information coarsening and pure Nash equilibrium multiplicity remain present when the players have strictly opposed incentives?

Experiment 009 tested robustness to a wider payoff range.

Experiment 010 instead changes the payoff structure by imposing:

\[
u_2=-u_1
\]

at every terminal node.

The purpose is to determine whether the effect of information coarsening persists in zero-sum games.

---

## Experimental design

The underlying extensive-form game is the same three-P2-node structure used in Experiments 006 and 009.

Player 1 has two decision nodes:

- P1_root
- P1_after_RU

Therefore:

\[
2^2=4
\]

pure strategies for Player 1.

Player 2 has three decision nodes under full information.

### Information conditions

| Condition | P2 information sets | P2 pure strategies |
|---|---:|---:|
| Full | 3 | 8 |
| Partial | 2 | 4 |
| Merged | 1 | 2 |

Thus, information coarsening follows:

\[
8\rightarrow4\rightarrow2
\]

---

## Payoff environment

Payoffs were initially generated from:

\[
0-100
\]

For every terminal node, the generated Player 1 payoff was retained and Player 2's payoff was set to its negative:

\[
u_2=-u_1
\]

Therefore every terminal outcome satisfies:

\[
u_1+u_2=0
\]

This creates a strictly zero-sum game.

---

## Zero-sum verification

All terminal payoffs were checked to ensure:

\[
u_1+u_2=0
\]

Result:

\[
\boxed{\text{True}}
\]

All 100 generated games satisfied the zero-sum condition.

---

## Sample

- Games analyzed: 100
- Payoff range: 0–100
- Payoff structure: \(u_2=-u_1\)
- Random seed: game ID
- Equilibrium concept: pure-strategy Nash equilibrium
- Strategy profiles: exhaustively evaluated

---

# Results

## Average pure Nash equilibria

| Information condition | Average pure NE |
|---|---:|
| Full | 3.72 |
| Partial | 1.65 |
| Merged | 0.98 |

The average number of pure Nash equilibria declined as information was progressively coarsened:

\[
\boxed{
3.72\rightarrow1.65\rightarrow0.98
}
\]

Therefore, the direction of the effect observed in earlier experiments remains present under zero-sum incentives.

---

# Full → Partial

| Change | Games |
|---|---:|
| Decreased | 68 (68%) |
| Unchanged | 32 (32%) |
| Increased | 0 (0%) |

No games experienced an increase in equilibrium count when moving from Full to Partial information.

However, the reduction occurred less frequently than in Experiment 009.

---

# Partial → Merged

| Change | Games |
|---|---:|
| Decreased | 41 (41%) |
| Unchanged | 56 (56%) |
| Increased | 3 (3%) |

The second stage of information coarsening produced a smaller and less consistent change.

Most games experienced no change in equilibrium count.

---

# Full → Merged

| Change | Games |
|---|---:|
| Decreased | 88 (88%) |
| Unchanged | 11 (11%) |
| Increased | 1 (1%) |

Across the complete information-coarsening range, 88% of games experienced a decrease in pure Nash equilibrium count.

Only one game experienced an increase.

---

# Monotonicity

A game was classified as monotonic if:

\[
NE_{\text{Full}}
\ge
NE_{\text{Partial}}
\ge
NE_{\text{Merged}}
\]

97 out of 100 games satisfied this condition:

\[
\boxed{97\%}
\]

This is identical to the monotonicity rate observed in Experiment 006.

---

# Comparison with previous experiments

| Measure | Exp. 006 | Exp. 009 | Exp. 010 |
|---|---:|---:|---:|
| Payoff range | 0–10 | 0–100 | 0–100 |
| Incentive structure | General-sum | General-sum | Zero-sum |
| Full avg NE | 7.44 | 6.17 | 3.72 |
| Partial avg NE | 3.53 | 2.91 | 1.65 |
| Merged avg NE | 1.92 | 1.60 | 0.98 |
| Full→Merged decrease | 98% | 98% | 88% |
| Monotonic games | 97% | 99% | 97% |

---

# Interpretation

Experiment 010 provides evidence that the relationship between information coarsening and equilibrium multiplicity is not restricted to general-sum games.

Even when:

\[
u_2=-u_1
\]

the average number of pure Nash equilibria declined:

\[
3.72\rightarrow1.65\rightarrow0.98
\]

and 97% of games satisfied:

\[
NE_{\text{Full}}
\ge
NE_{\text{Partial}}
\ge
NE_{\text{Merged}}.
\]

Thus, the qualitative direction of the information-coarsening effect appears robust to a change in incentive structure.

---

# Important difference from Experiments 006 and 009

The absolute number of pure Nash equilibria is substantially lower in the zero-sum environment.

Full-information average equilibrium count:

\[
7.44\rightarrow6.17\rightarrow3.72
\]

across Experiments 006, 009, and 010.

This suggests that the incentive structure itself affects equilibrium multiplicity.

However, the information-coarsening effect remains:

\[
\text{Full}>\text{Partial}>\text{Merged}
\]

on average.

---

# Information-coarsening sensitivity

The Full → Partial transition was less frequently associated with an equilibrium-count decrease:

\[
68\%
\]

compared with:

\[
96\%
\]

in Experiment 009.

Similarly, the Partial → Merged transition produced:

\[
41\%
\]

decreases and:

\[
56\%
\]

unchanged cases.

This indicates that zero-sum incentives may make equilibrium multiplicity less sensitive to some intermediate information restrictions.

Nevertheless, the overall Full → Merged comparison remained strongly negative:

\[
88\%
\]

of games decreased.

---

# Interpretation of the zero-sum result

The results suggest two distinct effects:

### Incentive structure effect

Changing the game to zero-sum reduced the overall number of pure Nash equilibria.

### Information structure effect

Within the zero-sum environment, progressively coarsening information still generally reduced equilibrium multiplicity.

Therefore:

\[
\boxed{
\text{Incentive structure affects equilibrium multiplicity}
}
\]

while:

\[
\boxed{
\text{Information structure continues to affect equilibrium multiplicity}
}
\]

These appear to be distinct dimensions of the game.

---

# Important qualification

The experiment does not establish a universal theorem that information coarsening always reduces pure Nash equilibria in zero-sum games.

The evidence is based on:

- one extensive-form game structure,
- 100 generated games,
- one zero-sum payoff construction,
- and pure-strategy Nash equilibria.

The result should therefore be interpreted as an empirical finding within the experimental environment.

---

# Limitations

1. Only 100 games were analyzed.

2. The underlying game tree remains fixed.

3. The zero-sum construction uses Player 1's generated payoff and sets Player 2's payoff equal to its negative.

4. Only pure-strategy Nash equilibria were examined.

5. The experiment does not analyze mixed-strategy equilibria.

6. The experiment does not determine whether the same pattern holds for every possible zero-sum extensive-form game.

---

# Preliminary conclusion

Experiment 010 demonstrates that the main information-coarsening effect persists under strictly opposed incentives.

Under zero-sum payoffs:

\[
u_2=-u_1
\]

the average number of pure Nash equilibria decreased from:

\[
3.72
\]

under Full information to:

\[
1.65
\]

under Partial information and:

\[
0.98
\]

under Merged information.

Furthermore:

\[
\boxed{97\%}
\]

of games satisfied:

\[
NE_{\text{Full}}
\ge
NE_{\text{Partial}}
\ge
NE_{\text{Merged}}.
\]

Thus, the qualitative relationship between information coarsening and equilibrium multiplicity survives a major change in incentive structure.

However, the lower equilibrium counts and greater frequency of unchanged games indicate that the magnitude of the effect depends on the underlying payoff structure.

---

# Next research question

## Experiment 011 — Common-Interest Games

The next experiment will examine the opposite incentive environment.

Instead of:

\[
u_2=-u_1
\]

the players will have aligned incentives.

A common-interest payoff structure will allow us to test whether information coarsening behaves differently when both players prefer the same outcomes.

This creates an incentive-spectrum comparison:

\[
\boxed{
\text{Zero-sum}
\quad\leftrightarrow\quad
\text{General-sum}
\quad\leftrightarrow\quad
\text{Common-interest}
}
\]

The objective is to determine whether the information-coarsening effect is robust across fundamentally different strategic environments.