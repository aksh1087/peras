# Experiment 005 — Equilibrium Survival and Strategic Legality

## Research question

When information sets are merged, do the full-information equilibria that disappear specifically depend on contingent strategies?

---

## Experimental design

- Number of games: 100
- Game structure: fixed four-terminal-node sequential game
- Payoffs: independently generated integers from 0–10
- Random seed: game ID
- Information conditions:
  - Full information
  - Merged information
- Equilibrium concept: pure-strategy Nash equilibrium

Player 2 has two decision nodes under full information:

- P2_after_L
- P2_after_R

Therefore, Player 2 can use four pure strategies:

- (U,U)
- (U,D)
- (D,U)
- (D,D)

After merging the information sets, Player 2 must choose the same action at both nodes. Only:

- (U,U)
- (D,D)

remain legally representable.

The contingent strategies:

- (U,D)
- (D,U)

become infeasible.

---

# Experiment 005A — Equilibrium Outcome Support

## Results

| Metric | Result |
|---|---:|
| Total full-information pure NE | 241 |
| Contingent equilibria | 116 |
| Non-contingent equilibria | 125 |
| Contingent share | 48.1% |
| Non-contingent share | 51.9% |
| Contingent equilibrium outcomes supported after merging | 86 |
| Contingent outcome-support rate | 74.1% |
| Non-contingent equilibrium outcomes supported after merging | 125 |
| Non-contingent outcome-support rate | 100.0% |
| Games with at least one contingent equilibrium | 87% |
| Games where all contingent equilibrium outcomes disappeared | 11% |
| Games with partial contingent outcome elimination | 17% |

## Interpretation

The original contingent strategies themselves cannot be represented after information merging. However, some of their realized action outcomes can still be supported by a different, non-contingent strategy under the merged information structure.

Therefore:

> Destruction of a strategic contingency does not necessarily imply destruction of the corresponding equilibrium outcome.

This distinction separates strategic survival from outcome survival.

---

# Experiment 005B — Strategic Survival

## Results

| Metric | Result |
|---|---:|
| Total full-information pure NE | 241 |
| Contingent equilibria | 116 |
| Non-contingent equilibria | 125 |
| Contingent strategies legally representable after merging | 0 |
| Non-contingent strategies legally representable after merging | 125 |
| Contingent strategy survival | 0.0% |
| Non-contingent strategy survival | 100.0% |
| Games with contingent equilibria | 87% |
| Games with non-contingent equilibria | 94% |

## Interpretation

The strategic survival result follows directly from the information structure.

Merging P2's information sets forces P2 to select the same action at both decision nodes. Therefore:

- (U,U) remains legal.
- (D,D) remains legal.
- (U,D) becomes illegal.
- (D,U) becomes illegal.

Consequently, every contingent full-information strategy becomes unavailable after merging, while every non-contingent strategy remains representable.

---

# Combined Interpretation

The two analyses establish an important distinction:

| Full-information equilibrium type | Original strategy remains legal? | Same outcome can be supported after merging? |
|---|---:|---:|
| Non-contingent | 100% | 100% |
| Contingent | 0% | 74.1% |

Thus:

> Information merging destroys contingent strategies, but does not necessarily destroy the outcomes associated with those strategies.

This provides a possible mechanism for the reduction in equilibrium multiplicity observed in Experiments 001–003.

---

## Relationship to Earlier Results

The earlier experiments showed:

- Experiment 001: equilibrium count decreased in 87% of games.
- Experiment 002: equilibrium count decreased in 86% of games.
- Experiment 003: equilibrium count decreased in 70% of zero-sum games.

Experiment 004 found:

- 48.1% of full-information equilibria were contingent.
- 87% of games contained at least one contingent equilibrium.

Experiment 005B establishes that these contingent strategies are structurally eliminated when information sets are merged.

Together, these findings support the following mechanism:

\[
\text{Information coarsening}
\rightarrow
\text{loss of contingent strategies}
\rightarrow
\text{smaller feasible strategy space}
\rightarrow
\text{potential loss of equilibrium profiles}
\]

However, some equilibrium outcomes remain supportable through non-contingent strategies.

---

## Important methodological limitation

Experiment 005A measured whether the same realized action profile could be supported under the merged information structure.

It did NOT establish that the original full-information equilibrium strategy itself survived.

Experiment 005B measures strategic legality directly.

Therefore, the two experiments should not be combined into a single "equilibrium survival" statistic.

They measure different concepts:

- **Strategic survival:** whether the original strategy remains feasible.
- **Outcome support:** whether the realized outcome remains an equilibrium under the new information structure.

---

## Preliminary conclusion

The results provide evidence that information coarsening affects equilibrium multiplicity partly by eliminating contingent strategies that depend on distinctions between information sets.

At the same time, information loss does not imply that all equilibrium outcomes supported under full information disappear.

This suggests that the effect of information coarsening should be studied at both the strategic and outcome levels.

---

## Next experiment

Experiment 006 will vary the degree of information coarsening rather than considering only a single transformation from two information sets to one.

The objective will be to test whether greater information coarsening produces systematically greater changes in equilibrium structure.