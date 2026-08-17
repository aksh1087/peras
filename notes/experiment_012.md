# Experiment 012 — Creation vs Destruction Across Incentive Structures

## Research question

Does the relative balance between equilibrium creation and equilibrium destruction under information coarsening depend on the players' incentive structure?

Experiment 008 established that information coarsening has two competing effects:

1. It destroys existing equilibria by removing feasible contingent strategies.
2. It can create new equilibria by removing profitable deviations.

Experiment 012 tests whether the relative strength of these mechanisms changes across three incentive environments:

- General-sum
- Zero-sum
- Common-interest

---

# Experimental design

The same three-P2-node extensive-form game structure was used across all environments.

Player 2's information structure was compared between:

- Full information
- Merged information

Under Full information:

\[
2^3=8
\]

P2 pure strategies are available.

Under Merged information:

\[
2^1=2
\]

P2 pure strategies are available.

Player 1 has:

\[
2^2=4
\]

pure strategies in both conditions.

---

# Incentive environments

## General-sum

Player payoffs were independently generated from:

\[
0-100
\]

No restriction was imposed on the relationship between the players' payoffs.

This corresponds to the environment tested in Experiment 009.

---

## Zero-sum

Payoffs were transformed according to:

\[
u_2=-u_1
\]

Therefore:

\[
u_1+u_2=0
\]

at every terminal node.

This corresponds to the environment tested in Experiment 010.

---

## Common-interest

Payoffs were transformed according to:

\[
u_2=u_1
\]

Therefore both players have identical preferences over terminal outcomes.

This corresponds to the environment tested in Experiment 011.

---

# Sample

Each environment contained:

\[
100
\]

generated games.

Therefore:

\[
300
\]

game instances were analyzed across the three incentive environments.

Payoff range:

\[
0-100
\]

Equilibrium concept:

> Pure-strategy Nash equilibrium.

---

# Method

For every game and incentive environment:

1. Generate the terminal payoffs.
2. Transform the payoffs according to the incentive environment.
3. Construct the Full-information game.
4. Construct the Merged-information game.
5. Enumerate all pure strategies.
6. Identify all pure Nash equilibria.
7. Represent merged strategies using their equivalent full-information action profile.
8. Compare the two equilibrium sets.

Each equilibrium was classified as:

### Survived

Present under both Full and Merged information.

\[
E_F\cap E_M
\]

### Destroyed

Present under Full information but absent under Merged information.

\[
E_F-E_M
\]

### Created

Present under Merged information but absent under Full information.

\[
E_M-E_F
\]

---

# Results

## General-sum

| Measure | Result |
|---|---:|
| Full-information equilibria | 617 |
| Merged-information equilibria | 160 |
| Survived | 144 |
| Destroyed | 473 |
| Created | 16 |

### Rates

Survival:

\[
\frac{144}{617}=23.3\%
\]

Destruction:

\[
\frac{473}{617}=76.7\%
\]

Creation:

\[
\frac{16}{617}=2.6\%
\]

Created-to-destroyed ratio:

\[
\frac{16}{473}=0.034
\]

or approximately:

\[
\boxed{3.4\%}
\]

Net equilibrium change:

\[
16-473=-457
\]

---

# Zero-sum

| Measure | Result |
|---|---:|
| Full-information equilibria | 372 |
| Merged-information equilibria | 98 |
| Survived | 85 |
| Destroyed | 287 |
| Created | 13 |

### Rates

Survival:

\[
\frac{85}{372}=22.8\%
\]

Destruction:

\[
\frac{287}{372}=77.2\%
\]

Creation:

\[
\frac{13}{372}=3.5\%
\]

Created-to-destroyed ratio:

\[
\frac{13}{287}=0.045
\]

or approximately:

\[
\boxed{4.5\%}
\]

Net equilibrium change:

\[
13-287=-274
\]

---

# Common-interest

| Measure | Result |
|---|---:|
| Full-information equilibria | 895 |
| Merged-information equilibria | 239 |
| Survived | 231 |
| Destroyed | 664 |
| Created | 8 |

### Rates

Survival:

\[
\frac{231}{895}=25.8\%
\]

Destruction:

\[
\frac{664}{895}=74.2\%
\]

Creation:

\[
\frac{8}{895}=0.9\%
\]

Created-to-destroyed ratio:

\[
\frac{8}{664}=0.012
\]

or approximately:

\[
\boxed{1.2\%}
\]

Net equilibrium change:

\[
8-664=-656
\]

---

# Cross-environment comparison

| Environment | Full NE | Merged NE | Survived | Destroyed | Created |
|---|---:|---:|---:|---:|---:|
| General-sum | 617 | 160 | 144 | 473 | 16 |
| Zero-sum | 372 | 98 | 85 | 287 | 13 |
| Common-interest | 895 | 239 | 231 | 664 | 8 |

---

# Destruction vs creation

The dominant pattern across all three environments is:

\[
\boxed{
\text{Equilibrium destruction}
\gg
\text{Equilibrium creation}
}
\]

The destruction rates were:

- General-sum: 76.7%
- Zero-sum: 77.2%
- Common-interest: 74.2%

Thus, approximately three-quarters of full-information equilibria were lost after merging information sets in all three environments.

---

# Creation-to-destruction comparison

| Environment | Created | Destroyed | Created / Destroyed |
|---|---:|---:|---:|
| General-sum | 16 | 473 | 3.4% |
| Zero-sum | 13 | 287 | 4.5% |
| Common-interest | 8 | 664 | 1.2% |

Zero-sum games exhibited the highest relative amount of equilibrium creation.

Common-interest games exhibited the lowest.

Therefore, the results suggest that incentive alignment may affect the frequency of equilibrium creation, although the present experiment does not establish a causal relationship.

---

# Important finding

The absolute number of equilibria varies substantially by incentive structure:

\[
895 > 617 > 372
\]

for common-interest, general-sum, and zero-sum games respectively under Full information.

However, the proportional destruction effect remains remarkably similar:

\[
74.2\%-77.2\%
\]

across all three environments.

This suggests that incentive structure strongly affects **equilibrium abundance**, while the effect of information coarsening on the equilibrium set remains comparatively stable.

---

# Mechanism interpretation

The results support the existence of two competing mechanisms.

## Mechanism 1 — Strategy restriction

Merging information sets removes contingent strategies from Player 2's strategy space.

Therefore:

\[
\text{Information coarsening}
\rightarrow
\text{fewer feasible strategies}
\rightarrow
\text{equilibrium destruction}
\]

This is the dominant mechanism.

---

## Mechanism 2 — Deviation restriction

Merging information sets can also make some unilateral deviations impossible.

Therefore:

\[
\text{Information coarsening}
\rightarrow
\text{fewer feasible deviations}
\rightarrow
\text{equilibrium creation}
\]

This mechanism is present but substantially weaker in the experimental sample.

---

# Interpretation

Experiment 012 demonstrates that the creation/destruction asymmetry is not confined to a single incentive environment.

Across:

\[
\text{General-sum},
\]

\[
\text{Zero-sum},
\]

and:

\[
\text{Common-interest},
\]

information coarsening produced substantially more equilibrium destruction than equilibrium creation.

The relative destruction rates remained within a narrow range:

\[
74.2\%-77.2\%.
\]

At the same time, the creation rate varied:

\[
0.9\%-3.5\%.
\]

This indicates that incentive structure may influence the secondary equilibrium-creation mechanism more strongly than the dominant equilibrium-destruction mechanism.

---

# Relationship to Experiments 009–011

Experiment 009 established that the equilibrium-reduction effect survives a wider payoff range.

Experiment 010 established that the effect survives zero-sum incentives.

Experiment 011 established that the effect survives common-interest incentives and produced 100% monotonicity.

Experiment 012 extends these findings by decomposing the Full → Merged change into:

\[
\text{survival},
\quad
\text{destruction},
\quad
\text{creation}.
\]

Thus, 012 provides a mechanism-level comparison across the three incentive structures.

---

# Important distinction

The number of created equilibria should not be interpreted as the number of games experiencing equilibrium creation.

For example, 16 created equilibria in the general-sum environment does not mean that exactly 16 games contained creation.

Multiple created equilibria can occur within the same game.

The statistic here is an equilibrium-level count.

---

# Limitations

1. Each incentive environment contains only 100 generated games.

2. All environments use the same underlying game-tree structure.

3. Payoffs are based on the same initial random payoff generation.

4. Only pure-strategy Nash equilibria are examined.

5. The experiment does not analyze mixed equilibria.

6. The observed differences in creation rates across incentive structures are descriptive and do not establish causality.

7. The result may depend on the particular information partition used.

8. The results should not be generalized to arbitrary extensive-form games without further testing.

---

# Preliminary conclusion

Experiment 012 provides evidence that the dominant effect of information coarsening is robust across fundamentally different incentive structures.

Across general-sum, zero-sum, and common-interest environments:

\[
\boxed{
\text{equilibrium destruction}
\gg
\text{equilibrium creation}
}
\]

Destruction rates were:

\[
76.7\%,\quad77.2\%,\quad74.2\%
\]

respectively.

Creation rates were much smaller:

\[
2.6\%,\quad3.5\%,\quad0.9\%.
\]

The results therefore support the broader empirical claim:

> Information coarsening substantially restructures pure Nash equilibrium sets, with the dominant effect being the elimination of equilibria supported by contingent strategies. It can also create equilibria by eliminating profitable deviations, but this effect is substantially smaller in the tested environments.

---

# Stage 2 conclusion

Experiments 009–012 collectively provide robustness evidence across:

1. Payoff scale:
   \[
   0-10\rightarrow0-100
   \]

2. Zero-sum incentives:
   \[
   u_2=-u_1
   \]

3. Common-interest incentives:
   \[
   u_2=u_1
   \]

4. Equilibrium creation/destruction mechanisms.

Across these environments, the qualitative effect of information coarsening remains stable.

---

# Next stage

The next step should not simply generate more random games.

A cross-experiment synthesis should now consolidate Experiments 001–012 and determine:

1. The central empirical finding.
2. The mechanisms supported by the experiments.
3. The strongest robustness results.
4. The observed exceptions.
5. Claims that are empirically supported.
6. Claims that cannot yet be made.
7. Potential theoretical propositions.
8. Remaining limitations.
9. Whether another experiment is actually necessary.
10. How the results can be organized into a formal research paper.