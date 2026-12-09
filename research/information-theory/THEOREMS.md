# Theorem and evidence ledger

Updated 2026-12-09. The symbols in this ledger are standardized in the [foundations draft](foundations.tex). A proof in a working note is not independent refereeing, and a numerical check is not a proof. IDs below are stable research identifiers, not claims of publication or priority.

## I. Foundations: finite convex markets

| ID | Statement and scope | Evidence |
| --- | --- | --- |
| IT-01 | Log-growth/reverse-KL duality on a nonnegative compact convex wealth set containing cash; strictly positive physical probabilities. Use the raw entropy for subprobabilities. | [Foundations](foundations.tex); [S2 §3](../master-v1.5/sources/S2_shadow_generalizations.md); [master §5](../master-reference.md) |
| IT-02 | Capped shadow normalization and elementary Gibbs certificate in one strict-overround event; unique cash, wealth, stakes and shadow even at threshold ties if all probabilities are positive. | [S4 §§2–3, 9](../master-v1.5/sources/S4_single_event_information.md); [Foundations](foundations.tex) |
| IT-03 | Three-regime theorem: full investment if underround; identical optimal payoff with nonunique representations if fair; positive optimal cash if overround. | [S5 §§3, 8](../master-v1.5/sources/S5_cross_paper_extensions.md); [Foundations](foundations.tex) |
| IT-04 | Exact primal–dual gap: KL mismatch plus shadow budget leakage; three-term split on the optimal inactive aggregate. | [S4 §§3, 6](../master-v1.5/sources/S4_single_event_information.md); [Foundations](foundations.tex) |
| IT-05 | Reverse-projection remainder: dual excess equals cash times shadow KL plus active quote slack; Pinsker stability. | [S4 §5](../master-v1.5/sources/S4_single_event_information.md); [Foundations](foundations.tex) |
| IT-06 | Fixed-support fair embedding is a constrained simplex, not an unconstrained equivalence; tightness on optimal support; inactive-cell sufficiency for the binary experiment. | [S4 §4](../master-v1.5/sources/S4_single_event_information.md); [Foundations](foundations.tex) |
| IT-07 | Linear-time selection and equivalent weighted quadratic projection; use the master reference's exact hypotheses and arithmetic-complexity interpretation. | [master §4.8–4.12](../master-reference.md) |

## II. Market information and statistical regret

| ID | Statement and scope | Evidence |
| --- | --- | --- |
| IT-08 | For the same market under two positive laws, model regret is a Bregman divergence and is bounded above by ordinary KL; exact deficit is a shadow projection gap. | [master §6.1–6.3](../master-reference.md); [Foundations](foundations.tex) |
| IT-09 | Within a common strict-overround support cell, model regret is exactly coarsened KL. Across support changes use the general identity, not a fixed-support approximation. | [master §6.2](../master-reference.md); [Foundations](foundations.tex) |
| IT-10 | Signal value is nonnegative and at most mutual information; its information loss equals the mean shadow projection gap. Common-support signal value is the mutual information of the coarsened outcome. | [S5 §10.2](../master-v1.5/sources/S5_cross_paper_extensions.md); [master §6.4](../master-reference.md); [Foundations](foundations.tex) |
| IT-11 | Economic equivalence fibers are convex; for a finite menu they are relative polyhedral cells, characterized by the positive polar and equality at the common optimal payoff. Zero regret iff wealth optimizers agree. | [Foundations, economic equivalence section](foundations.tex) |
| IT-12 | Signal bound equality iff every posterior optimizer agrees with the prior (zero value), or every posterior shadow equals the prior (full value). For nested signals, increments telescope and are individually bounded by conditional mutual information. | [Foundations, signals section](foundations.tex); elementary consequences of IT-08 and IT-10 |
| IT-13 | Robust growth as joint KL minimization for compact convex ambiguity sets uniformly bounded away from zero, with a fixed compact convex market containing cash. | [master §6.4](../master-reference.md); [S5 §10.3](../master-v1.5/sources/S5_cross_paper_extensions.md) |
| IT-14 | Price sensitivity, proportional vig, and shadow settlement volume (hockey-stick divergence); preserve the respective fixed-market and differentiability hypotheses. | [master §6.5–6.7](../master-reference.md); [settlement volume](../overround-volume.md) |

## III. Products, interactions, and partial market completeness

| ID | Statement and scope | Evidence |
| --- | --- | --- |
| IT-15 | Tensorization of optimal wealth and shadow measure for independent laws and complete product menus at product prices. | [S5 §9.1](../master-v1.5/sources/S5_cross_paper_extensions.md); [Foundations](foundations.tex); [arXiv paper](../../papers/2603.26620-parlays-whitrow/arxiv-v1/optimal_parlay_whitrow_revised.tex) |
| IT-16 | Singles-only marginal constraints and coarsening; general optimizer need not tensorize. | [master §§7–9, 15](../master-reference.md); [independent singles](../independent-singles.md) |
| IT-17 | Finite and sharp small-exposure loss from restricted downward-closed parlay menus, uniform through support changes under the December hypotheses. | [December restricted-parlay proof](../2026-12-whitrow/restricted-parlays.md); [audit](../2026-12-whitrow/AUDIT.md) |
| IT-18 | Laminar indicator markets, fixed-price utility-universality and all-positive-price classification; keep baseline and positivity assumptions. | [master §§11–12, 21–23](../master-reference.md); [geometry follow-up](../2026-12-open-problems/pass-2/geometry.md) |

## IV. Generalized entropy and computation

| ID | Statement and scope | Evidence |
| --- | --- | --- |
| IT-19 | CRRA/Rényi shadow duality and exact Rényi gap for positive optimal payoffs under the stated hypotheses. | [S2 §7](../master-v1.5/sources/S2_shadow_generalizations.md); [master §14](../master-reference.md) |
| IT-20 | Drawdown negative-moment feasibility for CRRA risk aversion at least one and exponent at most that risk aversion; do not equate moment risk with exact floor risk. | [S2 §7.3](../master-v1.5/sources/S2_shadow_generalizations.md); [December floor-risk counterexamples](../2026-12-open-problems/pass-2/quantile.md) |
| IT-21 | General primal–dual certificates, multiplicative updates, screening, Laplace and sparse-support oracles; distinguish fixed-market rates from universal complexity. | [oracle note](../october-22/convergence/kelly_information_projection_oracles.md); [later convergence audit](../october-22/convergence/kelly_convergence_audit_and_strengthenings_2026-10-22.md) |
| IT-22 | Complete-market rebalance with endowment; state-budget shares give exact KL regret. Price-dependent-budget market clearing is a stochastic fixed-point problem under unit aggregate supplies. | [recovered April manuscripts](archive/README.md); [hedging draft](../manuscripts/README.md) |

## Scope and research gaps

- Positive physical laws are used throughout the foundations draft to ensure uniqueness, differentiability and finite entropy. Zero-probability states need separate boundary statements.
- General duality and utility–entropy correspondence are established in the numeraire/reverse-projection literature. The classical stake formula, Cover–Thomas fair-odds identity, decision-theoretic scoring/Bregman connections, and product-menu factorization have known antecedents.
- Cover–Thomas's particular normalized-implicit-position entropy argument fails to resolve subfair odds directly; the capped-shadow construction repairs that argument. This is not a claim that information-theoretic duality was unknown.
- Characterize global information equivalence, exact comparison of market divergences under menu inclusion, approximate coarsening error, dependent-event interaction hierarchies and continuous/infinite or dynamic market extensions. These are research questions, not established theorems here.
- A complete literature priority audit and independent proof review remain necessary before external submissions.
