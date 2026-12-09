# Research status and open problems

This is a **research ledger**, not an additional submitted manuscript. Claims developed after the five arXiv submissions have heterogeneous proof and verification status; no unimported manuscript is represented as reviewed, published, or included in this repository.

The [open-problem register](OPEN_PROBLEMS.md) tracks which conjectures survive the later audits, along with new questions about bankroll risk and betting markets.

The [second-pass register](../research/2026-12-open-problems/pass-2/README.md) gives the current result for each question, including exact target time, risk, and rank-one place betting. The [first December conjecture pass](../research/2026-12-open-problems/README.md) updates the status of the questions below. It includes exact sign and pruning counterexamples, quantile optimization with cash, signed-set geometry, and separate analyses of actual floor risk and endogenous pool payouts.

## Submitted papers

| arXiv | Topic | State |
| --- | --- | --- |
| [2603.13581](https://arxiv.org/abs/2603.13581) | Implicit cash and single-event support | Original v1 imported, PDF built from source |
| [2603.24064](https://arxiv.org/abs/2603.24064) | Simultaneous independent-event utility-invariant support | Original v1 imported, PDF built from source |
| [2603.26620](https://arxiv.org/abs/2603.26620) | Parlays and Whitrow asymptotics | Original v1 imported, PDF built from source |
| [2604.11577](https://arxiv.org/abs/2604.11577) | Risk-constrained CRRA support | Original v1 imported, PDF built from source |
| [2604.17577](https://arxiv.org/abs/2604.17577) | Finite-horizon quantile Kelly | Original v1 imported, PDF built from source |

The listed publication status means a public arXiv preprint, **not** journal acceptance.

## Unpublished results and developing manuscripts

The October 16, 2026 Kelly master research record, version 1.5, is the more comprehensive mathematical and evidence ledger. The [complete v1.5 checkpoint](../research/master-v1.5/kelly_master_research_2026-10-16_v1_5.md), [working reference](../research/master-reference.md), and [dated follow-up notes](../research/README.md) are available here. The older checkpoint archives include their original research code and recorded results.

### Information geometry of overround Kelly

The [dedicated information-theory track](../research/information-theory/README.md), [foundations working manuscript](../research/information-theory/foundations.tex), [theorem ledger](../research/information-theory/THEOREMS.md) and [five-paper roadmap](../research/information-theory/ROADMAP.md) now provide a canonical entry point. Historical recovered documents and their qualifications are [archived separately](../research/information-theory/archive/README.md). No new external submission or independent review is claimed.

- Capped-shadow representation with $s_i^{\ast}=\min(q_i,p_i/c^{\ast})$, where the normalizer satisfies $\sum_i\min(q_i,p_i/c^{\ast})=1$.
- Reverse-KL projection over the price-capped simplex; active/inactive coarsening, exact regret identities, projection inequalities, Pinsker-style estimates, and model-versus-allocation regret.
- Median-based deterministic $O(n)$ arithmetic active-set selection using cumulative active price and inactive probability masses. Distinguish the classical optimizer from the later algorithmic presentation and specialized consequences.
- **Status:** derivations and audit material in the master record; not an added public paper. The classical Kelly–entropy relation and general selection ingredients have antecedents.

### Independent markets and laminar utilities

- Two-event contraction and symmetric M-matrix Jacobian for singles-only independent events; cash-plus-event block updates and transform oracles.
- Laminar capped-shadow recursion, with a meldable-heap arithmetic implementation.
- Level-set replication criteria for utility-independent shadow laws; positive-polar polymatroid and fixed-price effective-rank criteria; all-positive-price indicator universality/laminar classification.
- **Status:** research results with explicit hypotheses, counterexamples, and priority qualifications recorded in the master. The classification theorems merit independent theorem-level and literature review before promotion to final manuscripts.
- **Open:** uniformly fast certified optimization for arbitrary heterogeneous independent singles menus of three or more events; a general near-linear overlapping-menu solver.

### Utility, robustness, and hedging

- CRRA, Rényi, CARA/DARA completion, bid–ask projection, proportional fairness and majorization, robust no-trade thresholds, model uncertainty, and new-claim reservation prices.
- Cash-aware first-order finite-IID quantile asymptotics are developed; the **finite-horizon simultaneous-event chamber extension** is not established.
- An older wealth-profile/hedging research draft covers endowments, convex trading costs, and dynamic rehedging; its [LaTeX source](../research/manuscripts/hedging_framework_manuscript_revised.tex) and [compiled working draft](../research/manuscripts/hedging_framework_manuscript_revised.pdf) are available. A [counterexample and repair](../research/manuscripts/README.md) qualify the static existence proposition in §2.3.
- **Status:** overlapping result packages with different assumptions; avoid treating them as one universal utility theorem.

### Parimutuel self-impact

- A specified idealized nonlinear single-winner pool admits exact mixture/two-KL identities, convex final-pool coordinates, a two-scalar solve, and exact-rational global gap certificates.
- Large-pool liquidity loss has a chi-square leading term. The unadjusted benchmark has second-order allocation regret; a rank-two correction gives fourth-order regret under strict support separation and other stated hypotheses.
- **Critical boundary:** affine fixed-price shadow normalization and support transfer do **not** hold unchanged for endogenous payouts.
- **Open:** multi-winner pool payout models, impact-corrected place/show/WPS, and a sufficiently general certified end-to-end implementation.

### Fixed-dividend place, show, and WPS

- State-wealth incidence/hypergraph formulation; active-pattern coarsening and sparse inclusion-marginal oracles; structured product-weight and low-rank ordered-finish kernels; small correlated examples.
- Exactly checked counterexamples refute an overgeneralized greedy no-pruning conjecture. Narrower support hypotheses remain to be investigated.
- **Status:** the [progress manuscript](../research/manuscripts/place_show_wps_kelly_progress_updated.pdf), [later audit](../research/master-v1.5/AUDIT_v1_5.md), [reference kernels](../research/master-v1.5/verification/structured_oracles.py) and [exact counterexample](../research/master-v1.5/verification/counterexample.py) are archived. A fully benchmarked, certified end-to-end optimizer remains open.

## Follow-up results after the October 16 checkpoint

- The [sharp Whitrow and restricted-parlay draft](../research/2026-12-whitrow/README.md) proves an optimal total-exposure bound, including rational six-state sharpness at exactly prescribed cash, and sharp harmonic moment/range envelopes. It gives new finite restricted-menu loss certificates and a dimension-uniform leading interaction coefficient through support changes. Exact dependence and price counterexamples identify the limits of a theorem based only on isolated opportunities. The [PDF](../output/pdf/whitrow-restricted-parlays-2026-12.pdf) and source are an unsubmitted working draft with internal proof review and rational certificates; no general closed formula for every restricted optimizer or independent refereeing is claimed.
- The [parlay follow-up](../research/independent-singles.md) gives an exact contraction identity under strict overround and independent events, a within-event ordering and shadow marginals. It also gives a boundary correction for the v1 statement.
- The [convergence audit](../research/october-22/convergence/kelly_convergence_audit_and_strengthenings_2026-10-22.md) derives market-dependent outer rates and separates exact correction from the cost of its implementation.
- The [quantile reassessment](../research/october-22/quantile-audit/reassessment.md) and [optimizer correction note](../research/october-22/quantile-correction/proof_note.md) document a self-child defect in the original boundary recursion, develop an alternative finite critical-count method, and study lattice-dependent asymptotics. Their authors’ derivations and numerical evidence are available for theorem-level review. The [one-period complexity proof and ternary example](../research/quantile-targets.md) spell out the variable-outcome hardness and provide an exact finite-horizon check.
- The [overround settlement-volume identity](../research/overround-volume.md) concerns expected absolute settlement under shadow prices.

## Publication policy

1. Preserve the original five arXiv v1 source packages unchanged.
2. Introduce revised drafts alongside those frozen snapshots; distinguish established theorems, conditional results, evidence, and open problems.
3. Make source and compiled PDF available for every active manuscript.
4. Associate each paper with its exact external publication versions. Add hexagonmath.org or other links only after verifying the corresponding public deposit.
5. Keep cross-paper research notes and shared code in dedicated directories, without silently modifying independent submissions.

The repository PDF build checks compilation and provenance, **not** independent mathematical review, novelty, or peer review.
