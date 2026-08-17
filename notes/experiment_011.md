# Experiment 011 — Common-Interest Games

## Research question

Does the relationship between information coarsening and pure Nash equilibrium multiplicity remain present when the players have completely aligned incentives?

Experiment 010 tested zero-sum games, where:

\[
u_2=-u_1
\]

Experiment 011 tests the opposite incentive environment by imposing:

\[
u_2=u_1
\]

at every terminal node.

The purpose is to determine whether the equilibrium-reducing effect of information coarsening persists when both players have identical preferences over outcomes.

---

## Experimental design

The underlying extensive-form game is the same three-P2-node game structure used in Experiments 006, 009, and 010.

Player 1 has two decision nodes:

- P1_root
- P1_after_RU

Therefore:

\[
2^2=4
\]

pure strategies for Player 1.

Player 2 has three decision nodes under Full information.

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

For every terminal node, Player 2's payoff was set equal to Player 1's payoff:

\[
u_2=u_1
\]

Therefore both players have identical preferences over all terminal outcomes.

This creates a common-interest game.

---

## Common-interest verification

Every terminal payoff was checked to ensure:

\[
u_1=u_2
\]

Result:

\[
\boxed{\text{True}}
\]

All generated games satisfied the common-interest condition.

---

## Sample

- Games analyzed: 100
- Payoff range: 0–100
- Payoff structure: \(u_2=u_1\)
- Random seed: game ID
- Equilibrium concept: pure-strategy Nash equilibrium
- Strategy profiles: exhaustively evaluated

---

# Results

## Average pure Nash equilibria

| Information condition | Average pure NE |
|---|---:|
| Full | 8.95 |
| Partial | 4.60 |
| Merged | 2.39 |

The average number of pure Nash equilibria declined as information was progressively coarsened:

\[
\boxed{
8.95\rightarrow4.60\rightarrow2.39
}
\]

Thus, the equilibrium-reducing effect observed in previous experiments persists under completely aligned incentives.

---

# Full → Partial

| Change | Games |
|---|---:|
| Decreased | 100 (100%) |
| Unchanged | 0 (0%) |
| Increased | 0 (0%) |

Every game experienced a decrease in pure Nash equilibrium count when moving from Full to Partial information.

---

# Partial → Merged

| Change | Games |
|---|---:|
| Decreased | 97 (97%) |
| Unchanged | 3 (3%) |
| Increased | 0 (0%) |

The second stage of information coarsening also strongly reduced equilibrium multiplicity.

No games experienced an increase.

---

# Full → Merged

| Change | Games |
|---|---:|
| Decreased | 100 (100%) |
| Unchanged | 0 (0%) |
| Increased | 0 (0%) |

Every game experienced a decrease in equilibrium count between Full and Merged information.

No games remained unchanged or increased.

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

All 100 games satisfied this condition:

\[
\boxed{100\%}
\]

This is the strongest monotonicity result observed across the experiments so far.

---

# Comparison with Experiments 006, 009, and 010

| Measure | Exp. 006 | Exp. 009 | Exp. 010 | Exp. 011 |
|---|---:|---:|---:|---:|
| Payoff range | 0–10 | 0–100 | 0–100 | 0–100 |
| Incentive structure | General-sum | General-sum | Zero-sum | Common-interest |
| Full avg NE | 7.44 | 6.17 | 3.72 | **8.95** |
| Partial avg NE | 3.53 | 2.91 | 1.65 | **4.60** |
| Merged avg NE | 1.92 | 1.60 | 0.98 | **2.39** |
| Full→Merged decrease | 98% | 98% | 88% | **100%** |
| Monotonic games | 97% | 99% | 97% | **100%** |

---

# Interpretation

Experiment 011 provides evidence that information coarsening continues to reduce pure Nash equilibrium multiplicity even when both players have perfectly aligned incentives.

The average equilibrium count falls from:

\[
8.95
\]

under Full information to:

\[
4.60
\]

under Partial information and:

\[
2.39
\]

under Merged information.

Therefore:

\[
\boxed{
NE_{\text{Full}}
>
NE_{\text{Partial}}
>
NE_{\text{Merged}}
}
\]

on average.

---

# Strong monotonicity result

The most notable result is the game-level monotonicity.

All 100 games satisfied:

\[
NE_{\text{Full}}
\ge
NE_{\text{Partial}}
\ge
NE_{\text{Merged}}.
\]

Furthermore:

\[
100\%
\]

of games experienced a Full → Merged decrease.

This means that no common-interest game in the sample exhibited:

- equilibrium creation large enough to produce a net Full → Merged increase, or
- an unchanged Full → Merged equilibrium count.

---

# Comparison with zero-sum games

Experiment 010 found:

\[
3.72\rightarrow1.65\rightarrow0.98
\]

under zero-sum incentives.

Experiment 011 found:

\[
8.95\rightarrow4.60\rightarrow2.39
\]

under common-interest incentives.

Thus, common-interest games had substantially more pure Nash equilibria at every information level.

This suggests that incentive alignment affects the overall abundance of pure equilibria.

However, the direction of the information-coarsening effect remains the same.

---

# Incentive structure and equilibrium multiplicity

Across Experiments 009–011:

### General-sum

\[
6.17\rightarrow2.91\rightarrow1.60
\]

### Zero-sum

\[
3.72\rightarrow1.65\rightarrow0.98
\]

### Common-interest

\[
8.95\rightarrow4.60\rightarrow2.39
\]

This suggests the following empirical ordering:

\[
\boxed{
\text{Common-interest}
>
\text{General-sum}
>
\text{Zero-sum}
}
\]

in terms of average pure Nash equilibrium multiplicity within the tested environment.

However, this ordering is an empirical observation from the generated sample rather than a general theorem.

---

# Interpretation of the mechanism

The results remain consistent with the two competing effects identified in Experiments 007 and 008.

## Mechanism 1 — Strategy restriction

Merging information sets reduces Player 2's ability to condition actions on the specific decision node reached.

Therefore:

\[
\text{Information coarsening}
\rightarrow
\text{fewer feasible contingent strategies}
\rightarrow
\text{equilibrium destruction}
\]

This remains the dominant observed effect.

---

## Mechanism 2 — Deviation restriction

Merging information sets can also prevent certain contingent deviations.

Therefore:

\[
\text{Information coarsening}
\rightarrow
\text{fewer feasible deviations}
\rightarrow
\text{potential equilibrium creation}
\]

Experiment 011's perfect monotonicity suggests that this second effect did not generate any net equilibrium-count increases in the tested common-interest games.

However, Experiment 011 measured equilibrium counts rather than directly decomposing equilibrium creation and destruction.

Experiment 012 performs that decomposition.

---

# Relationship to Experiment 012

Experiment 012 directly compares equilibrium survival, destruction, and creation across:

- General-sum
- Zero-sum
- Common-interest

For the common-interest environment, Experiment 012 found:

- Full-information equilibria: 895
- Merged-information equilibria: 239
- Survived: 231
- Destroyed: 664
- Created: 8

Therefore, despite the 100% monotonicity observed in Experiment 011, some individual equilibria were still created under merged information.

This is important:

\[
\boxed{
\text{No net increase}
\neq
\text{no equilibrium creation}
}
\]

The newly created equilibria were simply outweighed by the much larger number of destroyed equilibria.

---

# Limitations

1. Only 100 games were analyzed.

2. The underlying extensive-form game structure remains fixed.

3. The common-interest structure was created by setting Player 2's payoff equal to Player 1's payoff.

4. Only pure-strategy Nash equilibria were examined.

5. Mixed-strategy equilibria were not analyzed.

6. The 100% monotonicity result is an empirical observation within this sample and should not be interpreted as a universal theorem.

7. The experiment does not independently vary game structure or information-set topology.

---

# Preliminary conclusion

Experiment 011 demonstrates that the equilibrium-reducing effect of information coarsening persists under completely aligned incentives.

Under:

\[
u_2=u_1
\]

the average pure Nash equilibrium count declined from:

\[
8.95
\]

to:

\[
4.60
\]

and finally:

\[
2.39.
\]

All 100 games satisfied:

\[
\boxed{
NE_{\text{Full}}
\ge
NE_{\text{Partial}}
\ge
NE_{\text{Merged}}
}
\]

and every game experienced a Full → Merged decrease.

Thus, within the experimental environment, information coarsening appears to reduce equilibrium multiplicity even when the players' preferences are perfectly aligned.

The result also suggests that incentive alignment affects the **number of equilibria**, while the information structure independently affects the **size and composition of the equilibrium set**.

---

# Next research question

Experiment 012 should compare the equilibrium fate across incentive structures:

\[
\text{Survived},
\quad
\text{Destroyed},
\quad
\text{Created}.
\]

The key question is whether the dominance of equilibrium destruction over equilibrium creation remains stable across:

\[
\text{General-sum},
\quad
\text{Zero-sum},
\quad
\text{Common-interest}.
\]