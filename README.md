# PERAS



## Computational Studies of Information, Strategy, and Equilibrium



PERAS is a computational research framework for studying how changes in information structure reshape strategic behavior and equilibrium in finite extensive-form games.



The project investigates what happens when players are required to make decisions under progressively coarser information partitions while the underlying game and terminal payoffs remain fixed.



---



## Research Question



> How does deterministic coarsening of information partitions reshape the pure Nash equilibrium set of finite extensive-form games?



The central object of study is the set of pure Nash equilibria supported by a game under different information structures.



PERAS compares the same underlying game under:



- **Full information**

- **Partial information**

- **Merged information**



This allows equilibrium changes to be attributed directly to changes in the information structure.



---



## Core Idea



Information coarsening changes the set of strategies available to players.



This produces two competing effects:



### 1. Strategy-space contraction



Some contingent strategies become infeasible when players can no longer distinguish between previously distinguishable decision situations.



This can **destroy existing equilibria**.



### 2. Deviation-space contraction



Some profitable unilateral deviations also become infeasible when information is coarsened.



This can **create new equilibria**.



PERAS therefore treats information coarsening not simply as an equilibrium-destroying process, but as a structural transformation that can simultaneously destroy and create equilibria.



---



## Method



PERAS uses exhaustive enumeration of feasible pure strategy profiles.



For each game:



1\. Generate the underlying game and terminal payoffs.

2\. Construct the relevant information structures.

3\. Generate the feasible pure strategy spaces under each information condition.

4\. Enumerate feasible pure strategy profiles.

5\. Test each profile for pure Nash equilibrium.

6\. Compare equilibrium sets across information structures.

7\. Classify equilibria as:

&#x20;  - **Survived**

&#x20;  - **Destroyed**

&#x20;  - **Created**

8\. Aggregate results across experimental conditions.



The same underlying game is evaluated under different information structures so that the effect of information coarsening can be measured directly.



---



## Experimental Program



The repository contains a sequence of computational experiments investigating different aspects of information coarsening and equilibrium restructuring.



| Experiment | Focus |

|---|---|

| 006 | Baseline equilibrium restructuring under information coarsening |

| 007 | Non-monotonic equilibrium behavior |

| 008 | Equilibrium creation and destruction |

| 009 | Robustness under a wider payoff range |

| 010 | Zero-sum games |

| 011 | Common-interest games |

| 012 | Equilibrium survival, destruction, and creation |

| 013 | Cross-experiment analysis |

| 014 | Statistical effects and effect sizes |

| 015 | Mechanism-oriented analysis |

| 016 | Master research dataset |



The experiments build progressively from baseline enumeration toward robustness checks, cross-environment comparisons, and mechanism analysis.



---



## Main Results



The final master dataset contains:



- **1,884** full-information equilibria

- **497** merged-information equilibria

- **460** equilibria that survived

- **1,424** equilibria that were destroyed

- **37** equilibria that were created



Across the aggregate dataset:



| Metric | Result |

|---|---:|

| Full-information equilibria | 1,884 |

| Merged-information equilibria | 497 |

| Survived | 460 |

| Destroyed | 1,424 |

| Created | 37 |

| Retention | 24.42% |

| Destruction | 75.58% |



The results show that equilibrium restructuring is dominated by equilibrium destruction, while equilibrium creation remains possible when information coarsening removes profitable contingent deviations.



---



## Cross-Environment Results



The project evaluates multiple strategic environments.



| Environment | Full NE | Merged NE | Survived | Destroyed | Created |

|---|---:|---:|---:|---:|---:|

| General-sum | 617 | 160 | 144 | 473 | 16 |

| Zero-sum | 372 | 98 | 85 | 287 | 13 |

| Common-interest | 895 | 239 | 231 | 664 | 8 |



The framework therefore tests whether the effects of information coarsening persist across different payoff structures rather than appearing only in a single game class.



---



## Statistical Results



The full-to-merged comparison also measures the change in equilibrium counts.



| Environment | Mean Change | Cohen's d |

|---|---:|---:|

| General-sum | -4.57 | -2.070 |

| Zero-sum | -2.74 | -1.341 |

| Common-interest | -6.56 | -3.526 |



These results quantify the magnitude of equilibrium restructuring under information coarsening.



---



## Repository Structure



```text

peras/

â”‚

â”œâ”€â”€ experiments/

â”‚   â”œâ”€â”€ experiment_002.py

â”‚   â”œâ”€â”€ experiment_003.py

â”‚   â”œâ”€â”€ ...

â”‚   â”œâ”€â”€ experiment_016.py

â”‚   â””â”€â”€ analysis scripts

â”‚

â”œâ”€â”€ figures/

â”‚   â”œâ”€â”€ equilibrium_count_change.png

â”‚   â””â”€â”€ equilibrium_count_distribution.png

â”‚

â”œâ”€â”€ notes/

â”‚   â””â”€â”€ experiment-specific research notes

â”‚

â”œâ”€â”€ results/

â”‚   â”œâ”€â”€ experiment outputs

â”‚   â”œâ”€â”€ experiment_016_master_research_dataset.csv

â”‚   â””â”€â”€ experiment_016_summary.csv

â”‚

â”œâ”€â”€ src/

â”‚   â”œâ”€â”€ game.py

â”‚   â”œâ”€â”€ strategy.py

â”‚   â”œâ”€â”€ strategy_space.py

â”‚   â”œâ”€â”€ information.py

â”‚   â”œâ”€â”€ equilibrium.py

â”‚   â”œâ”€â”€ solver.py

â”‚   â””â”€â”€ supporting modules

â”‚

â”œâ”€â”€ .gitignore

â”œâ”€â”€ README.md

â””â”€â”€ requirements.txt


