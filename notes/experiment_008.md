# Experiment 008 — Equilibrium Creation vs Destruction

## Research question

When information sets are merged, are changes in equilibrium multiplicity caused only by the destruction of existing equilibria, or can information coarsening also create new pure Nash equilibria?

---

## Experimental design

Experiment 008 compares the equilibrium sets under:

- Full information
- Merged information

The underlying game tree and payoffs are identical across both conditions.

Only Player 2's information structure changes.

### Strategy spaces

Under full information, Player 2 has three separate information sets:

\[
\{P2_1\},\{P2_2\},\{P2_3\}
\]

giving:

\[
2^3=8
\]

pure strategies.

Under merged information, all three decision nodes belong to one information set:

\[
\{P2_1,P2_2,P2_3\}
\]

giving:

\[
2^1=2
\]

pure strategies.

Player 1 has:

\[
2^2=4
\]

pure strategies in both conditions.

---

## Sample

- Games analyzed: 100
- Payoff range: 0–10
- Payoffs: independently generated
- Random seed: game ID
- Equilibrium concept: pure-strategy Nash equilibrium

Every pure strategy profile was exhaustively evaluated.

---

# Method for classifying equilibria

To compare equilibrium sets across different information structures, merged-information strategies were expanded into their equivalent full-information representation.

For example:

\[
P2_{\text{all}}=U
\]

was represented as:

\[
(P2_1,P2_2,P2_3)=(U,U,U)
\]

Similarly:

\[
P2_{\text{all}}=D
\]

was represented as:

\[
(D,D,D)
\]

This ensures that the comparison concerns the same underlying strategic behavior rather than treating different information-set labels as different strategies.

---

# Equilibrium categories

Each full-information equilibrium was classified as either:

### Survived

The equilibrium is present under both full and merged information.

\[
E_F\cap E_M
\]

### Destroyed

The equilibrium exists under full information but not under merged information.

\[
E_F-E_M
\]

### Created

The equilibrium exists under merged information but was not an equilibrium under full information.

\[
E_M-E_F
\]

Therefore:

\[
E_F
=
\text{Survived}
+
\text{Destroyed}
\]

and:

\[
E_M
=
\text{Survived}
+
\text{Created}
\]

---

# Results

## Aggregate equilibrium counts

| Measure | Count |
|---|---:|
| Full-information equilibria | 744 |
| Merged-information equilibria | 192 |
| Survived | 174 |
| Destroyed | 570 |
| Created | 18 |

The totals reconcile exactly:

\[
744=174+570
\]

and:

\[
192=174+18
\]

---

# Equilibrium fate

### Survived

\[
174
\]

full-information equilibria remained equilibria after information merging.

### Destroyed

\[
570
\]

full-information equilibria were no longer equilibria after information merging.

### Created

\[
18
\]

new equilibria appeared under merged information that were not equilibria under full information.

---

# Rates relative to full information

## Survival rate

\[
\frac{174}{744}
=
23.4\%
\]

## Destruction rate

\[
\frac{570}{744}
=
76.6\%
\]

## Creation rate

\[
\frac{18}{744}
=
2.4\%
\]

Therefore:

\[
\boxed{
\text{Survival}=23.4\%
}
\]

\[
\boxed{
\text{Destruction}=76.6\%
}
\]

\[
\boxed{
\text{Creation}=2.4\%
}
\]

The destruction effect substantially exceeds the creation effect.

---

# Game-level results

### Games with at least one created equilibrium

\[
16/100=16.0\%
\]

### Games with at least one destroyed equilibrium

\[
100/100=100.0\%
\]

Every game experienced at least one equilibrium being destroyed.

### Games with both creation and destruction

\[
16/100=16.0\%
\]

Every game containing newly created equilibria also experienced equilibrium destruction.

---

# Net equilibrium change

Across the 100 games:

\[
744\rightarrow192
\]

Therefore:

\[
192-744=-552
\]

The aggregate net change was:

\[
\boxed{-552}
\]

This can also be decomposed as:

\[
18-570=-552
\]

so the net decline is exactly explained by the difference between equilibrium creation and destruction.

---

## Game-level net changes

| Net result | Games |
|---|---:|
| Net increase | 1 (1%) |
| Net decrease | 98 (98%) |
| Unchanged | 1 (1%) |

Thus, although information coarsening can create equilibria, the destructive effect dominates strongly in the experimental sample.

---

# Interpretation

Experiment 008 demonstrates that information coarsening has two opposing effects on pure Nash equilibrium sets.

## Effect 1 — Equilibrium destruction

Merging information sets removes contingent strategies from Player 2's strategy space.

This eliminates some strategy profiles that were equilibria under full information.

The experiment found:

\[
570
\]

destroyed equilibria.

This provides the dominant mechanism behind the reduction in equilibrium multiplicity observed in earlier experiments.

---

## Effect 2 — Equilibrium creation

Information coarsening can also remove profitable deviations.

A strategy profile that was not a Nash equilibrium under full information may become one under merged information if the deviation that previously made it unstable is no longer feasible.

Therefore:

\[
\text{Information coarsening}
\rightarrow
\text{fewer feasible deviations}
\rightarrow
\text{new equilibrium}
\]

The experiment found:

\[
18
\]

new equilibria under merged information.

---

# Combined mechanism

The overall process can therefore be represented as:

\[
\boxed{
\text{Information coarsening}
}
\]

leading simultaneously to:

\[
\begin{array}{cc}
\downarrow & \downarrow\\
\text{feasible strategies} &
\text{feasible deviations}\\
\downarrow & \downarrow\\
\text{equilibrium destruction} &
\text{equilibrium creation}
\end{array}
\]

The empirical results indicate:

\[
\boxed{
\text{equilibrium destruction}
\gg
\text{equilibrium creation}
}
\]

within this experimental environment.

---

# Relationship to Experiment 006

Experiment 006 found:

\[
744/100=7.44
\]

average full-information equilibria and:

\[
192/100=1.92
\]

average merged-information equilibria.

Experiment 008 explains this decline at the individual-equilibrium level.

The 744 full-information equilibria were divided into:

\[
174\text{ survived}
\]

and:

\[
570\text{ destroyed}.
\]

The merged condition then contained:

\[
174\text{ surviving}
+
18\text{ newly created}
=
192.
\]

Therefore, Experiment 008 provides a mechanism-level decomposition of the aggregate result from Experiment 006.

---

# Relationship to Experiment 007

Experiment 007 identified non-monotonic games where:

\[
NE_{\text{Full}}
<
NE_{\text{Merged}}
\]

or:

\[
NE_{\text{Partial}}
<
NE_{\text{Merged}}.
\]

Experiment 008 shows why such cases are possible.

Information coarsening can create new equilibria by eliminating profitable deviations.

However, these newly created equilibria are relatively uncommon compared with destroyed equilibria.

---

# Important conclusion

The results should NOT be interpreted as:

> "Information loss always destroys equilibria."

Instead, the evidence supports:

> Information coarsening substantially restructures the pure Nash equilibrium set. It destroys many equilibria by removing feasible contingent strategies, while occasionally creating new equilibria by eliminating profitable deviations. In the experimental environment, equilibrium destruction overwhelmingly dominates equilibrium creation.

---

# Limitations

1. The experiment uses the specific three-P2-node game structure introduced in Experiment 006.

2. Only 100 randomly generated games were analyzed.

3. Payoffs were independently generated from 0–10.

4. Only pure-strategy Nash equilibria were examined.

5. The experiment does not establish that the same proportions would occur for other game structures or payoff distributions.

6. The creation rate is measured relative to the full-information equilibrium count, so it should not be interpreted as the probability that an arbitrary strategy becomes an equilibrium.

---

# Preliminary conclusion

Experiment 008 provides a mechanism-level explanation for the strong reduction in equilibrium multiplicity observed under information coarsening.

The dominant effect is equilibrium destruction:

\[
570
\]

equilibria destroyed versus:

\[
18
\]

created.

Nevertheless, equilibrium creation is a genuine phenomenon rather than statistical noise: 16% of games contained at least one newly created merged-information equilibrium.

Thus, information coarsening should be understood as a **restructuring of the equilibrium set**, rather than simply a one-directional elimination process.

---

# Next research question

Before conducting another simulation, the next stage should determine whether the observed effects are robust to changes in:

- payoff range,
- payoff correlation,
- game structure,
- and potentially zero-sum versus general-sum incentives.

This would establish whether the creation/destruction asymmetry is specific to the current experimental environment or represents a broader pattern.