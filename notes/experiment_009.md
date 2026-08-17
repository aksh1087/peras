# Experiment 009 — Wider Payoff Range

## Research question

Does the relationship between information coarsening and pure Nash equilibrium multiplicity remain stable when the range of possible payoffs is substantially increased?

Experiment 006 used independently generated payoffs from 0–10.

Experiment 009 repeats the same experimental structure using a wider payoff range:

\[
0-100
\]

The purpose is to test whether the observed equilibrium effects are dependent on the relatively narrow baseline payoff distribution.

---

## Experimental design

The underlying extensive-form game is identical to Experiment 006.

The game contains three Player 2 decision nodes:

- P2_1
- P2_2
- P2_3

Player 1 has two decision nodes:

- P1_root
- P1_after_RU

Player 1 therefore has:

\[
2^2=4
\]

pure strategies.

Player 2's strategy space depends on the information structure.

### Information conditions

| Condition | P2 information sets | P2 pure strategies |
|---|---:|---:|
| Full | 3 | 8 |
| Partial | 2 | 4 |
| Merged | 1 | 2 |

Thus:

\[
8\rightarrow4\rightarrow2
\]

as information is progressively coarsened.

---

## Payoff environment

Unlike Experiment 006, which used:

\[
0-10
\]

Experiment 009 uses:

\[
\boxed{0-100}
\]

Payoffs remain independently generated.

The game structure and information partitions remain unchanged.

This isolates the effect of changing payoff magnitude and dispersion while preserving the strategic environment.

---

## Sample

- Games analyzed: 100
- Payoff range: 0–100
- Payoff structure: independently generated
- Random seed: game ID
- Equilibrium concept: pure-strategy Nash equilibrium
- Strategy profiles: exhaustively evaluated

---

# Results

## Average pure Nash equilibria

| Information condition | Average pure NE |
|---|---:|
| Full | 6.17 |
| Partial | 2.91 |
| Merged | 1.60 |

The average equilibrium count declined as information was progressively coarsened:

\[
\boxed{
6.17\rightarrow2.91\rightarrow1.60
}
\]

The qualitative pattern observed in Experiment 006 therefore remains present under the wider payoff range.

---

# Full → Partial

| Change | Games |
|---|---:|
| Decreased | 96 (96%) |
| Unchanged | 4 (4%) |
| Increased | 0 (0%) |

Information coarsening from three P2 information sets to two reduced equilibrium multiplicity in 96% of games.

No games experienced an increase.

---

# Partial → Merged

| Change | Games |
|---|---:|
| Decreased | 72 (72%) |
| Unchanged | 27 (27%) |
| Increased | 1 (1%) |

The second stage of information coarsening also generally reduced equilibrium multiplicity.

Only one game experienced an increase.

---

# Full → Merged

| Change | Games |
|---|---:|
| Decreased | 98 (98%) |
| Unchanged | 2 (2%) |
| Increased | 0 (0%) |

Across the complete information-coarsening range, 98% of games experienced a decrease in pure Nash equilibrium count.

No games experienced a net increase.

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

99 out of 100 games satisfied this condition:

\[
\boxed{99\%}
\]

This is higher than the 97% monotonicity observed in Experiment 006.

---

# Comparison with Experiment 006

Experiment 006 used a payoff range of 0–10.

Experiment 009 uses a payoff range of 0–100.

| Measure | Experiment 006 | Experiment 009 |
|---|---:|---:|
| Payoff range | 0–10 | 0–100 |
| Full average NE | 7.44 | 6.17 |
| Partial average NE | 3.53 | 2.91 |
| Merged average NE | 1.92 | 1.60 |
| Full → Merged decrease | 98% | 98% |
| Monotonic games | 97% | 99% |

The absolute average number of equilibria differs between the two payoff environments, but the qualitative relationship remains highly consistent.

In both experiments:

\[
NE_{\text{Full}}
>
NE_{\text{Partial}}
>
NE_{\text{Merged}}
\]

on average.

Furthermore, 98% of games experienced a Full → Merged equilibrium-count decrease in both experiments.

---

# Interpretation

Experiment 009 provides a robustness check for the main equilibrium-count result.

Increasing the payoff range from:

\[
0-10
\]

to:

\[
0-100
\]

did not remove the strong relationship between information coarsening and equilibrium multiplicity.

The average number of pure Nash equilibria continued to decline at each stage:

\[
6.17\rightarrow2.91\rightarrow1.60
\]

and 99% of games satisfied:

\[
NE_{\text{Full}}
\ge
NE_{\text{Partial}}
\ge
NE_{\text{Merged}}.
\]

Therefore, the observed tendency for information coarsening to reduce pure Nash equilibrium multiplicity does not appear to depend specifically on the narrow 0–10 payoff range used in Experiment 006.

---

# Important qualification

Experiment 009 changes only the payoff range.

It does not establish that the mechanism is robust to every possible payoff distribution or game structure.

In particular, the experiment does not test:

- correlated payoffs,
- zero-sum incentives,
- common-interest games,
- alternative game trees,
- or continuous payoff distributions.

Those require separate experiments.

---

# Relationship to Experiment 008

Experiment 008 showed that under the baseline 0–10 environment:

- 570 equilibria were destroyed.
- 174 survived.
- 18 were created.

Experiment 009 only examines equilibrium counts.

Therefore, it does not yet establish whether the same creation/destruction asymmetry persists under the wider 0–100 payoff range.

A future robustness analysis could repeat the equilibrium-fate decomposition under this payoff distribution.

---

# Limitations

1. Only 100 games were analyzed.

2. The underlying extensive-form game structure remains fixed.

3. Payoffs are independently generated.

4. Only pure-strategy Nash equilibria are considered.

5. The wider payoff range changes both payoff magnitude and dispersion, so the experiment does not isolate these two effects separately.

6. The experiment establishes robustness within the tested payoff environment, not universal robustness across all possible games.

---

# Preliminary conclusion

Experiment 009 supports the robustness of the main equilibrium-count finding.

Even after increasing the payoff range by an order of magnitude:

\[
0-10\rightarrow0-100
\]

progressive information coarsening continued to produce a strong reduction in pure Nash equilibrium multiplicity:

\[
\boxed{
6.17\rightarrow2.91\rightarrow1.60
}
\]

and:

\[
\boxed{
99\%
}
\]

of games satisfied:

\[
NE_{\text{Full}}
\ge
NE_{\text{Partial}}
\ge
NE_{\text{Merged}}.
\]

The Full → Merged decrease occurred in 98% of games in both Experiments 006 and 009.

This suggests that the observed equilibrium-reduction effect is not an artifact of the narrow baseline payoff range.

---

# Next research question

## Experiment 010 — Zero-Sum Games

The next robustness test will change the relationship between the players' incentives rather than simply changing payoff magnitude.

The experiment will impose:

\[
u_2=-u_1
\]

at every terminal node.

The objective is to determine whether the effect of information coarsening persists under strictly opposed incentives.