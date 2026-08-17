# Experiment 006 — Information Coarsening Intensity

## Research question

Does progressively greater information coarsening produce progressively greater changes in pure Nash equilibrium multiplicity?

---

## Experimental design

Experiment 006 extends the previous two-node game to a larger extensive-form game containing three Player 2 decision nodes:

- P2_1
- P2_2
- P2_3

Player 1 has two decision nodes:

- P1_root
- P1_after_RU

Therefore, Player 1 has:

\[
2^2 = 4
\]

pure strategies.

Player 2's strategy space varies with the information structure.

### Information conditions

| Condition | P2 information sets | P2 pure strategies |
|---|---:|---:|
| Full | 3 | 8 |
| Partial | 2 | 4 |
| Merged | 1 | 2 |

The strategy-space progression is therefore:

\[
8 \rightarrow 4 \rightarrow 2
\]

The total number of pure strategy profiles evaluated in each condition is:

| Condition | P1 strategies | P2 strategies | Profiles |
|---|---:|---:|---:|
| Full | 4 | 8 | 32 |
| Partial | 4 | 4 | 16 |
| Merged | 4 | 2 | 8 |

The underlying game tree and payoffs remain identical across the three information conditions. Only the information partition changes.

---

## Payoff generation

Each game contains six terminal outcomes.

Payoffs are independently generated using integers from:

\[
0-10
\]

Each game uses its game ID as its random seed, making the experiments reproducible.

Number of games:

\[
100
\]

Equilibrium concept:

> Pure-strategy Nash equilibrium.

Every possible pure strategy profile is exhaustively evaluated.

---

# Results

## Average pure Nash equilibria

| Information condition | Average pure NE |
|---|---:|
| Full | 7.44 |
| Partial | 3.53 |
| Merged | 1.92 |

The average number of pure Nash equilibria declined substantially as information was progressively coarsened:

\[
\boxed{
7.44 \rightarrow 3.53 \rightarrow 1.92
}
\]

---

## Full → Partial

| Change | Games |
|---|---:|
| Decreased | 96 (96%) |
| Unchanged | 4 (4%) |
| Increased | 0 (0%) |

Thus, moving from three P2 information sets to two reduced equilibrium multiplicity in 96% of games.

No games experienced an increase.

---

## Partial → Merged

| Change | Games |
|---|---:|
| Decreased | 77 (77%) |
| Unchanged | 20 (20%) |
| Increased | 3 (3%) |

The second stage of information coarsening also generally reduced equilibrium multiplicity, although three games showed an increase.

---

## Full → Merged

| Change | Games |
|---|---:|
| Decreased | 98 (98%) |
| Unchanged | 1 (1%) |
| Increased | 1 (1%) |

Across the full information range, 98% of games experienced a decrease in pure Nash equilibrium count.

---

## Monotonicity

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

Therefore, the relationship between information coarsening and equilibrium multiplicity was monotonic in 97% of the experimental games.

---

# Interpretation

The results provide strong empirical evidence that progressive information coarsening is generally associated with a reduction in pure Nash equilibrium multiplicity.

The average equilibrium count declined at each stage:

\[
7.44 \rightarrow 3.53 \rightarrow 1.92
\]

Furthermore:

- 96% of games decreased from Full to Partial.
- 77% decreased from Partial to Merged.
- 98% decreased from Full to Merged.
- 97% satisfied the monotonic relationship:

\[
NE_{\text{Full}}
\ge
NE_{\text{Partial}}
\ge
NE_{\text{Merged}}
\]

This is consistent with the mechanism identified in Experiments 004 and 005:

\[
\text{Information coarsening}
\rightarrow
\text{fewer feasible contingent strategies}
\rightarrow
\text{smaller strategy space}
\rightarrow
\text{fewer equilibrium profiles}
\]

---

# Important exception

The relationship is not universally monotonic.

Three games showed:

\[
NE_{\text{Merged}}
>
NE_{\text{Partial}}
\]

and one game showed:

\[
NE_{\text{Merged}}
>
NE_{\text{Full}}
\]

Therefore, the experiment does NOT establish that information coarsening must always reduce the number of pure Nash equilibria.

Instead, it establishes a strong empirical tendency within this experimental environment.

---

# Important theoretical possibility

The exceptions may reveal a second mechanism.

Information coarsening does two potentially competing things:

### Effect 1 — Strategy restriction

Some contingent strategies become infeasible.

This can eliminate equilibria:

\[
\text{Fewer feasible strategies}
\rightarrow
\text{fewer equilibria}
\]

### Effect 2 — Deviation restriction

Information coarsening can also remove some profitable unilateral deviations.

A strategy profile that was not an equilibrium under full information may become an equilibrium after coarsening because a previously available deviation is no longer feasible.

Therefore:

\[
\text{Information coarsening}
\]

can potentially:

\[
\boxed{
\text{eliminate some equilibria}
}
\]

while also:

\[
\boxed{
\text{create some new equilibria}
}
\]

This may explain the small number of non-monotonic cases.

---

# Limitations

1. The experiment uses one fixed extensive-form game structure with three P2 decision nodes.

2. Only 100 games were generated.

3. Payoffs were independently sampled from the range 0–10.

4. Only pure-strategy Nash equilibria were examined.

5. The experiment measures equilibrium multiplicity rather than broader equilibrium properties such as welfare, efficiency, or stability.

6. The 97% monotonicity result is empirical and should not be interpreted as a general theorem.

---

# Preliminary conclusion

Experiment 006 provides stronger evidence than Experiments 001–005 that the effect of information coarsening scales with the degree of information restriction.

Within the experimental environment:

\[
\boxed{
\text{More information coarsening}
\Rightarrow
\text{fewer pure Nash equilibria in most games}
}
\]

The 97% monotonicity rate and the decline in average equilibrium multiplicity from 7.44 to 1.92 support this conclusion.

However, the existence of non-monotonic cases indicates that information coarsening can sometimes create equilibria by eliminating profitable deviations.

This motivates the next experiment.

---

# Next research question

## Experiment 007 — Exception Analysis

Investigate the games in which equilibrium multiplicity increased after information coarsening.

Specifically, determine whether these cases arise because:

1. coarsening removes a profitable deviation;
2. a previously unstable strategy profile becomes a Nash equilibrium;
3. particular payoff configurations produce the effect;
4. or another structural feature of the game tree is responsible.

The objective is to identify the mechanism behind the exceptions rather than simply treating them as statistical noise.