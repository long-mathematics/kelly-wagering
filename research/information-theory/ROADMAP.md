# Research and publication plan

The titles are working titles. The program is a coordinated five-paper series, not five completed manuscripts or a claim of five distinct novel theorems.

| Paper | Proposed title | Main results and dependencies | Current state |
| --- | --- | --- | --- |
| I | Information Geometry of Constrained Kelly Wagering: Foundations and Shadow Measures | IT-01–07, elementary subfair proof, three pricing regimes, exact gaps, coarsening; selected IT-08–12 as consequences | [Working LaTeX draft](foundations.tex); original arXiv v1 unchanged |
| II | Market-Dependent Information, Sufficiency, and Statistical Regret | IT-08–14; proper scores, equivalence fibers, conditional signals, robust and vig effects; compare decision-theoretic information and safe testing | Substantial proofs in [master §6](../master-reference.md) and foundations draft; separate manuscript pending |
| III | Tensorization and Interaction Information in Simultaneous Wagering Markets | IT-15–18; independent full menus, restricted-menu loss, missing interactions, support changes; use latest Whitrow sharp bounds | Existing arXiv paper and [December draft](../2026-12-whitrow/README.md); separate synthesis pending |
| IV | Generalized Entropy and Utility in Incomplete Wagering Markets | IT-18–20; Rényi, utility universality, majorization, risk constraints, boundaries | [S2](../master-v1.5/sources/S2_shadow_generalizations.md) and master §§12,14,21–24; manuscript pending |
| V | Certified Information-Projection Algorithms for Large Wagering Markets | IT-07, IT-21; certificates, exact special cases, structured oracles, convergence, complexity obstructions and benchmarks | [October convergence audit](../october-22/convergence/kelly_convergence_audit_and_strengthenings_2026-10-22.md) and December checks; manuscript pending |

## Priority order

1. Independently audit Paper I against the archived proofs, original arXiv source and Cover–Thomas comparison. Determine whether to revise arXiv:2603.13581 or publish a distinct foundations paper; avoid redundant publication. The new draft is deliberately separate from the frozen submission.
2. Develop Paper II's market-comparison and sufficiency theory: classify fibers, determine when one market score dominates another, and quantify approximate loss of information. The exact signal and regret identities are a starting point.
3. Integrate the December Whitrow results with the product-shadow viewpoint in Paper III. Avoid duplicating the already prepared Whitrow manuscript; emphasize new information-theoretic results.
4. Check all power-utility results against the prior numeraire and Rényi literature, then consolidate utility classification, risk qualifications and genuinely new consequences.
5. Benchmark certified algorithms with precise assumptions, exact references and independent numerical verification. Include failure modes rather than extrapolating fixed-market rates.

## Literature and attribution gates

- J. L. Kelly Jr., *A New Interpretation of Information Rate* (1956), [DOI](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x): classical log-growth and information rate.
- Cover and Thomas, *Elements of Information Theory*, 2nd edition, Chapter 6; solutions manual dated 17 October 2006, Problem 2, printed pp. 140–145. The exact comparison and checked equations are recorded in the [master reference §4.6 and §19.6](../master-reference.md).
- Larsson, Ramdas and Ruf, *The numeraire e-variable and reverse information projection*, [arXiv:2402.18810](https://arxiv.org/abs/2402.18810), [DOI](https://doi.org/10.1214/24-AOS2487): general reverse projection, subprobabilities, power utility. Do not claim abstract duality as novel.
- Grünwald and Dawid, *Game theory, maximum entropy, minimum discrepancy and robust Bayesian decision theory*, [arXiv:math/0410076](https://arxiv.org/abs/math/0410076), and Gneiting and Raftery, *Strictly Proper Scoring Rules, Prediction, and Estimation* (2007): decision-theoretic entropy and scoring-rule geometry.
- Grant, Johnstone and Kwon (2008), [DOI](https://doi.org/10.1287/deca.1080.0106): multibet/sequential equivalence; product factorization is not claimed as first discovery.
- Beuoy, *Kelly Betting as Bayesian Model Evaluation*: historical research notes [archived with qualifications](archive/README.md). Verify the source and version before a formal literature comparison; no collaboration or coauthorship is implied.

## Release policy

Keep source, proof-status labels, exact checks and counterexamples versioned. Do not alter the imported arXiv v1 trees. No arXiv, journal or Hexagon submission is authorized or implied by this roadmap. A standalone manuscript should be promoted only after theorem-level review, appropriate literature comparison and successful typesetting. The dated source files remain the record of what was known when.
