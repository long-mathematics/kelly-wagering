# v1.5 audit: fixed-dividend place, show and WPS

**Date:** 16 October 2026. **Parent:** `kelly_master_research_2026-10-16_v1_4.md`.

This is an incremental mathematical/content audit of the present context, not a new audit of every inherited theorem. The updated master retains its organization and appends §26, with narrowly targeted index, correction, evidence and research-queue changes. Its only current entry point is the v1.5 master.

## Scope and provenance

The current v1.4 upload is the authoritative parent. The available v1.1 upload is preserved only as an older checkpoint, not used to overwrite v1.4. The named prior WPS LaTeX file was located in Library and recovered unchanged as S10. The newer conversation is inventoried separately as C-WPS, not presented as a verbatim original note. The earlier packages/code/benchmarks described inside inherited masters were unavailable and were not rerun.

No historical citation token or conversational claim that a test was performed is treated as a raw result. New code and outputs in this bundle are fresh executions. Mathematical derivation, exact finite regression, floating diagnostics and publication priority remain separate.

## Claim-by-claim disposition

| Addition from this context | Decision | Reason / qualification |
|---|---|---|
| General finite-menu KL duality, Cover gap/update, generic conditional divergence loss and log-price sensitivity | Already present | Reference §§5–6 and the older S10 draft; do not duplicate novelty claims. |
| Active-horse membership coarsening | Accepted as TK-1 | Exact for every restricted portfolio; include only realizable positive-mass cells. It does not alone price omitted horses. |
| Coarsened model-regret and signal bounds | Accepted with common restricted-market hypothesis | All compared full optima must be implementable inside A. Overlapping cells do not generally give equality with coarsened KL. |
| Correlated two-horse cubic | Accepted as TK-5 | Four positive cells and positive cash/two funded tickets; unique feasible scalar minimizer; check nonnegative increments and all omitted quotes. |
| One-horse nested WPS formulas and universal shadow | Accepted as WP-1 | Strict cell price differences, decreasing wealth levels and full-menu price checks are required. Utility transfer is an existing laminar theorem. |
| Four-point CRRA obstruction | Accepted as TK-6 | Two active/two inactive horses, n>=k+2 and positive state probabilities. It proves shadow difference, not necessary support change. |
| Unqualified greedy/rank-one no-pruning counterexample | Accepted as TK-7 after a new certificate | All stages certified with rational arithmetic. Only raw-degree greedy; example is underround. |
| 'Marginal viability' and cyclic-support conclusions | Narrowed | Initial positive edge does not protect the pruned horse. Undefined stronger viability and precise cyclic dynamical questions remain open. |
| General sparse place/show oracle bounds | Accepted as TK-2, with input-cost correction | Dense probabilities must first be read/preprocessed. Costs depend on fixed k and support size, not just n. |
| Rank-one/product-weight O(nk) inactive scan | Accepted as TK-3 | F_r and polynomial preprocessing excluded from the scan count and explicitly costed. Full model is product-weight fixed-cardinality, not arbitrary racing probabilities. |
| Rank-one Laplace derivative oracle | Accepted as TK-4 | Exact transform; K-node integration is approximate. Include cash's budget derivative, minimum-wealth boundary, root/precision costs. |
| Low-rank WPS O(KRn) oracle | Accepted as WP-2 under a supplied decomposition | Normalize on distinct triples; factor fitting and approximation errors are additional. Signed decomposition is algebraically possible but not the preferred numerical model. |
| Nearly linear fast Cauchy solver | Lead only | Primary Pan record confirms relevant algorithms, not an implementation or uniform applicability theorem for this problem. |
| Finished fast optimizer, global rate, speed benchmark, certified full quadrature | Not established | Only reference kernels, exact checks and a proposed architecture are supplied. |

## Most consequential corrections

**Cash boundaries.** Strict top-k overround does not imply positive optimal cash. A new exact example with Q=43/20>2 has c=0 and every terminal state positive. Finite differences involving log c or 1/c remain invalid at c=0 even when formal cancellation would leave a finite result. Occupied-cell sums and transforms using the actual minimum wealth provide the appropriate route.

**Actual constrained derivatives.** The indicator score E(1_i/W) differentiates in the payoff increment with cash held fixed. On the budget c=1-sum q_i*g_i, the gradient is E(1_i/W)-q_i E(1/W). WPS rank-position scores must also be mapped back to W/P/S increments. Missing these terms changes the optimization algorithm.

**Counterexample proof.** The final rational portfolio was correct, but the old intermediate residual/curvature assertion had no available proof artifact. This audit uses an exact scalar sign bracket for {1,3} and a rational contraction box for {1,3,4}. For the latter, the radius is 10^(-8), the induced infinity-norm derivative bound is below 2.9471221e-7, and the center shift is below 2.9e-13. The map stays inside its cube and is contractive, establishing a true root. Cash slack and the next positive pricing violation are bounded on the whole cube. This replaces—not retroactively reproduces—the earlier reported verification.

**Pricing-rule scope.** Ranking by d_i-q_i is not the same as ranking by d_i/q_i-1. The counterexample concerns the former, as S10 states. It does not refute strict-overround-only or positive-cash-throughout variants, and it does not establish nonconvergence of an unspecified balancing sweep.

**Numerical algebra.** Exact inclusion-exclusion is not a stability guarantee. Two audit-derived alternatives preserve the desired arithmetic cost: a nonnegative reverse elementary-symmetric scan and an eight-mask WPS assignment recurrence. Overflow, underflow, rounding, quadrature and model uncertainty still require separate control.

**Error sources.** A log-L gap for the fitted probability model is not automatically a gap for the true law. Exact misspecified optimization has the inherited KL regret bound. Inexact optimization can instead use the stated common-wealth-range TV bound; epsilon cannot simply be added to the exact-optimizer KL inequality without justification.

## Fresh verification actually executed

All tests use seed **2026101605**. The output includes Python/library versions. `counterexample.py` uses Fraction and exact rational matrix inversion; it calls no approximate optimizer. `structured_oracles.py` contains reference kernels, not a complete wagering application.

| Test family | Number | What was checked |
|---|---:|---|
| Arbitrary dependent top-k fixtures, k=2,3,4 | 72 | Formal log-coefficient identity, inclusion inversion, all inactive scores, coarsened gradient and Hessian-vector, rational complete-score bound, eligible zero-cash occupied cells. |
| Product-weight top-k fixtures | 48 | Exact coarsened probabilities, two independent inactive-pricing implementations, elementary-symmetric value/gradient/Hessian-vector versus enumeration. |
| Ordered WPS kernel fixtures | 36 | Distinct-index inclusion-exclusion and eight-mask DP agree; exact gradient and Hessian-vector agree with permutation enumeration. |
| Explicit zero-cash finite-difference regression | 1 | Positive actual wealth; singular finite-difference route rejects c=0. |
| Strict-overround zero-cash counterexample | 1 | Exact budget, degree constraints, cash slack and positive wealth. |
| Two-horse cubic/example fixtures | 2 | Symbolic cubic degree/leading coefficient and exact rational global example. |
| Nested WPS power implementations | 4 | Exact positive increments/budget for powers 1,2,3,4; the common-shadow ratios. |
| Four-point power signs | 48 | Strict rectangle difference for two rational powers on 24 fixtures. |
| Full rank-one greedy counterexample | 1 | All five stages, exact final optimizer, scalar root enclosure, rational contraction enclosure. |
| 65-digit top-k Laplace integrations | 3 | Value/cash score versus direct sums, including zero cash. Largest observed error below 3.5e-64; not an interval certificate. |
| 65-digit nested model-regret identity | 1 | Rank-cell regret equals its coarsened KL expression in the specified common regime. |

The exact checks are finite regressions supplementing the proofs; they do not prove universal complexity. There is no benchmark, complete solver implementation, statistically fitted tensor experiment or certified adaptive quadrature in this revision. Older tests are not newly counted.

## Literature check boundary

A targeted primary-source check, not a broad new literature survey, verified Yaming Yu's 2012 rejective/conditional-Poisson model and elementary-symmetric inclusion formula (primary HTML), and Victor Pan's primary record/abstract for approximate Cauchy computations. These establish relevant prior machinery, not priority for the particular Kelly kernels. S10's relevant claims and open questions were checked against its recovered source. No third-party PDF is redistributed and no PDF page was needed for these HTML/metadata checks.

## Reproduction and validation

Run `OPENBLAS_NUM_THREADS=1 python verification/v1_5_checks.py` from the bundle root. The counterexample can also be verified separately with `python verification/counterexample.py`. Structural validation checks parent hashes, section anchors, display-math/code-fence balance, new claim IDs, source-copy hashes and new relative artifact links. These syntax/file checks do not certify mathematics.

The exact text diff and manifest show every changed byte and every archived/new file. No external Library object, repository or original manuscript was modified.
