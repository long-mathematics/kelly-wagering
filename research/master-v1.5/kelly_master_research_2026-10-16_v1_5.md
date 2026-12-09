# Kelly wagering: master research record
## Implicit cash, shadow information geometry, structured algorithms, universal utility, proportional fairness, parimutuel impact, and fixed-dividend WPS

**Author/research program:** Christopher D. Long  
**Checkpoint:** 16 October 2026  
**Version:** 1.5 — audited fixed-dividend place/show/WPS coarsening, structured oracles and support counterexamples; not a publication-ready manuscript  
**Basis:** the supplied v1.4 master, preserved unchanged as the authoritative parent; the available v1.1 master; the recovered unchanged earlier place/show/WPS LaTeX draft; the present context's three substantive place/show/WPS answers; targeted primary HTML/metadata checks; and newly executed exact-rational, symbolic and high-precision verification. Only additions missing from v1.4 and their necessary local repairs are integrated. Inherited v1.0–v1.4 results retain their earlier provenance and are not represented as newly rerun.

**Version 1.5 highlights:** added exact active-pattern and inclusion-marginal oracles; O(nk) product-weight inactive pricing after explicit preprocessing; Laplace/elementary-symmetric and low-rank distinct-triple WPS kernels; correlated two-horse cubic and nested-chain formulas; a four-point CRRA obstruction; and a fresh exact certificate for the raw-greedy rank-one pruning counterexample. Corrected cash/budget derivative, input-cost, stability, approximation and convergence overclaims. Added an exact strict-overround zero-cash example and nonnegative reverse/mask recurrences. See §§17.11, 19.10, 20.9 and 26, `CHANGELOG_v1_5.md` and `AUDIT_v1_5.md`.

**Archive scope (v1.5):** this incremental bundle preserves the supplied v1.4 and available v1.1 masters plus the recovered S10 LaTeX file unchanged. It contains a new C-WPS claim inventory, new reference kernels/checkers/results, the text diff and manifest. The v1.0/v1.2/v1.3 masters and prior S1–S9 implementation packages are not present or rerun. Historical archive statements below refer to their original bundles. No complete fast optimizer, runtime benchmark or certified full quadrature implementation is supplied.

**Version 1.4 highlights:** integrated the idealized endogenous single-winner pool; exact KL/mixture and shadow-shortfall identities; convex final-pool coordinates, positive cash and explicit support boundaries; a bracketed two-scalar solver; a closed-form O(n) tangent gap and an exact-rational certifier; the optimized first-order chi-square impact loss; and the rank-two stake correction with qualified fourth-order growth regret. Corrected divergence orientation, unsupported support transfer, archival/evidence claims and complexity wording. See §§17.10, 19.9, 20.8 and 25, `CHANGELOG_v1_4.md` and `AUDIT_v1_4.md`.

**Historical archive scope (v1.4):** this incremental bundle contains the unchanged supplied v1.3 and available v1.1 masters, a newly written conversation-claim inventory, new code/results, diff and manifest. The v1.2/v1.0 masters, S1–S9 source packages and all older verification artifacts are not present or rerun. Inherited descriptions of those earlier bundles remain historical. See `BUNDLE_README.md` and `revision_manifest_v1_4.json`.

**Version 1.3 highlights:** integrated the general utility/Fenchel and proportional-fairness framework; audited the nonnegative unshifted majorization characterization and the all-beliefs/all-quotes shadow classifications; added cumulative-load tests and sharp feasible dilation; established the stated DARA/CARA completion results, two-sided projection/robustness formulas and conditional price expansion; and supplied a first-order cash-aware quantile proof. New qualifications and counterexamples are explicit. See §§16.4–16.5, 17.9, 19.7–19.8, 20.7 and 21–24, `CHANGELOG_v1_3.md` and `AUDIT_v1_3.md`.

**Version 1.2 highlights:** confirmed the precise Cover–Thomas passage; made the entropy equality/support certificate explicit; added the exact weighted-quadratic/chi-square shadow equivalence; proved deterministic linear breakpoint selection and guarded immediate admission; retained an exact quadratic adversary for unguarded scans; and supplied a coupled-market counterexample limiting the quadratic equivalence. See `CHANGELOG_v1_2.md`, §§4.6, 4.8–4.12, 17.8, 19.6 and 20.6.

**Historical v1.3 archive scope:** the v1.3 checkpoint described an incremental v1.3 bundle, not a reconstruction of earlier archives. It contains unchanged v1.2/v1.1 masters and S9, plus the new audit artifacts. The prior S1–S8 implementation archives, v1.0 master and earlier verification artifacts are not supplied here. Inherited relative references and old bundle descriptions remain historical. See `BUNDLE_README.md` and `revision_manifest_v1_3.json`.

**Version 1.1 highlights:** corrected parlay-complement quotes; general log-price convexity and expenditure comparative statics; subalgebra-cell model regret with the full/coarsened shadow distinction; first- and second-order identical-binary cash expansions; a qualified two-level fractional-Kelly theorem and an exact counterexample to its unqualified extension; reproduced scripts and corrected certificate reporting. See §20.5 and `CHANGELOG_v1_1.md` in the earlier project archive.

> **Use this file as the current entry point. Do not treat the older handoffs as five independent confirmations.** They overlap, contain different stages of the same derivations, and sometimes retain claims that later work corrects. This master records the mathematical reason for each status decision. Publication novelty is a separate question from correctness. An AI-generated proof checked by another AI is not independent human peer review.

---

## 0. Executive decision and current priorities

Create and maintain **one canonical master record**, backed by immutable copies of the original notes and reproducible verification artifacts. Do not concatenate the notes and call the result an audit. Use stable claim identifiers, explicit assumptions, a correction ledger, and a clear distinction between mathematical proof, numerical evidence, and literature priority.

The research has seven main branches:

1. **Single-event information theory and manuscript repairs.** The capped shadow law, fair coarsening with its implementability inequalities, and exact allocation/model regret identities are ready to be organized into a coherent mathematical exposition. The optimal wagering formula and general Kelly–entropy duality are classical; priority must be assessed for the particular presentation and refinements. The v1.2 additions give an exact quadratic characterization of the same single-event shadow and an O(n) arithmetic active-set solver; these are structured applications of established projection/selection methods, not claims of a new general optimization theory.
2. **Laminar and more general utility-universal markets.** The capped-shadow recursion has a precise meldable-heap implementation and an arithmetic-operation bound. The level-set replication theorem characterizes utility-independent shadows in arbitrary finite menus. Laminar active families are sufficient, not necessary. The v1.3 all-beliefs theorem characterizes the positive polar as a polymatroid; fixed-price indicator menus use effective-rank submodularity, and all-positive-quote indicator universality is equivalent to laminarity (§22).
3. **Independent singles-only algorithms.** The new fast-algorithm handoff materially advances the earlier state of the project: it supplies a two-event contraction theorem, a symmetric M-matrix Jacobian, and exact cash-plus-event block updates. These deserve priority over another general search for a cash-only closed form.
4. **Cross-paper extensions.** CRRA parlay factorization, risk constraints, a conditional quartic interaction formula, information value, robust Kelly, and cash-aware quantile Kelly should remain distinct, with their own hypotheses and proof obligations. First-order finite-IID cash-aware quantile convergence is now proved in §16.4; the finite-horizon chamber extension remains open. DARA/CARA completion and the finite finance extensions have separate assumptions (§§23–24).
5. **General utility, economics and weighted proportional fairness.** Use the supporting-price/Fenchel viewpoint to make known results transparent and to expose exact regret, universality, and approximation consequences. The nonnegative unshifted characterization answers a stated restricted literature question; it is not a claim that the foundations or every application are new (§§21–22).
6. **Parimutuel liquidity and algorithms.** Keep endogenous single-winner dividends distinct from fixed prices. The exact mixture/shadow losses, convex pool-coordinate solver, rational gap and rank-two large-pool correction form a focused note (§25). Fixed-price support and positive-cash shadow normalization do not transfer unchanged. Multi-winner and interacting-pool extensions remain separately open.

7. **Fixed-dividend place/show/WPS algorithms.** Exact active-pattern coarsening and inclusion-marginal pricing reduce repeated dense-law work when the funded horse set is small. Product-weight subset laws and supplied low-rank ordered laws permit faster structured expectation/derivative kernels. Keep input construction, quadrature, support evolution, optimizer iterations and numerical certification separate. The unqualified raw-greedy rank-one no-pruning conjecture is now refuted by an exactly certified underround fixture; stricter variants remain open (§26).

**Latest-context priority:** implement and benchmark a safeguarded sparse-support solver using the audited kernels and complete all-ticket/cash certificates. Use occupied-cell sums for numerical robustness, with structured transforms as a separately checked alternative. The present revision establishes oracle identities and their arithmetic costs, not a fastest-known or uniformly near-linear complete Kelly solver.

**Recommended next mathematical tasks:** preserve the repairs-first manuscript policy; give MJ-1/MJ-3 and UN-6/UN-7 an independent theorem-level review and exact historical comparison in a focused note; formalize the two-event inverse-Stieltjes theorem and the laminar heap implementation with certified error handling. The core single-event and proportional-fair results are valuable explanatory foundations, not targets to rediscover as unknown theorems. Single-event linear preprocessing does not solve heterogeneous simultaneous stakes, and a polymatroid classification does not by itself give a near-linear general solver. For the new parimutuel branch, compare the scalar solver and pool oracle at theorem level with the classical chapters, preserve the rational checker, and test actual payout-rule extensions before transferring win-pool formulas.

**What this compilation does not claim:** exhaustive review of every cited publication; blanket interval certification of floating-point tests; a globally fast complexity bound for heterogeneous singles with three or more events; a completed cash-aware quantile boundary algorithm; novelty for the slope-trick/heap technique; or a completed/benchmarked fast place/show/WPS optimizer. The new rational counterexample enclosures are explicit per-fixture certificates, not a certification of all numerical kernels.

### 0.1 Research-evaluation principles

Evaluate contributions on separate dimensions: **simplification, explanation, unification, strengthening/generalization, and new consequences**. Information theory, convex duality, majorization and KKT conditions are established tools. A transparent equality-case or supporting-price proof can still be valuable when it explains an opaque calculation, exposes necessary hypotheses, or makes a useful extension immediate. Historical priority, mathematical validity, computational evidence and usefulness are different judgments.

The working progression is to simplify a proof, identify its real dependencies, abstract the mechanism, and test what survives in another model. Do not make novelty of the ingredients a condition for retaining a useful result; equally, do not promote an analogy or a checked example into a theorem. Broad economics material belongs in the master and focused research notes unless a concise addition directly strengthens an existing wagering manuscript.

### Navigation

- [1. Provenance and status system](#sec-provenance)
- [2. Models and notation](#sec-models)
- [3. Corrections and superseded claims](#sec-corrections)
- [4. Single-event information theory, quadratic equivalence, and linear algorithms](#sec-single)
- [5. General markets, certificates, and screening](#sec-general)
- [6. Model error, signals, robust Kelly, and vig](#sec-statistical)
- [7. Independent-event support and canonical cash](#sec-support)
- [8. Independent singles: duals and transforms](#sec-singles)
- [9. Two-event contraction and general block algorithms](#sec-algorithms)
- [10. Exact special cases and small-cash asymptotics](#sec-special)
- [11. Laminar optimization and heap pseudocode](#sec-laminar)
- [12. Utility universality and level-set replication](#sec-universal)
- [13. Rationality and algebraic obstructions](#sec-algebraic)
- [14. CRRA, Rényi duality, and risk constraints](#sec-risk)
- [15. Parlays and interaction loss](#sec-parlays)
- [16. Quantile Kelly and remaining extensions](#sec-quantile)
- [17. Reproducible audit evidence](#sec-tests)
- [18. Manuscript plan and research queue](#sec-plan)
- [19. Primary-source and novelty ledger](#sec-literature)
- [20. Maintenance protocol and receiving-AI prompt](#sec-maintenance)
- [21. General utility and proportional fairness](#sec-economics)
- [22. Universal projections, majorization and classification](#sec-majorization)
- [23. Shadow dependence, risk aversion and completion](#sec-shadow-dependence)
- [24. Two-sided prices, robustness and financial applications](#sec-finance-extensions)
- [25. Parimutuel self-impact, divergence losses, and fast algorithms](#sec-parimutuel)
- [26. Fixed-dividend place/show/WPS: coarsening, fast oracles and support obstructions](#sec-wps-algorithms)

<a id="sec-provenance"></a>
## 1. Provenance and status system

### 1.1 Five distinct source notes

| ID | Archived file | Main contribution |
|---|---|---|
| S1 | [Support geometry](sources/S1_support_geometry.md) | Repairs to 2603.24064; canonical cheapest baseline; support invariance; information theory; early algorithm questions |
| S2 | [Shadow generalizations](sources/S2_shadow_generalizations.md) | General payoff duality; certificates; laminar recursion; Rényi gap; drawdown theorem |
| S3 | [Fast independent singles](sources/S3_fast_independent_singles.md) | Reciprocal-Stieltjes bounds; two-event contraction; M-matrix; exact blocks; algebraic cases and cash asymptotics |
| S4 | [Single-event information theory](sources/S4_single_event_information.md) | Detailed elementary proof; Cover–Thomas comparison; exact feasible coarsening; corrections to 2603.13581 |
| S5 | [Cross-paper extensions](sources/S5_cross_paper_extensions.md) | Five-paper repair map; parlay gap; proposed quartic coefficient; signals; robust Kelly; cash-aware quantiles |

**Filename collision:** S4 and S5 were uploaded under the same original filename, `implicit_cash_kelly_information_theory_research_handoff.md`, but are different documents. S4 has 855 physical file lines; S5 has 1006. Their original bytes are separately archived and their SHA-256 digests appear in `source_manifest.json`. Neither is discarded as a duplicate. Displayed extraction line numbers may differ by a final blank line from physical file line counts.

**S6/S7 — supplied independent implementations (v1.1):** `sources/claude/heap.py` and `sources/claude/cd.py` are archived byte-for-byte. Their supplied provenance is an independent Claude implementation, not independent human review. Actual execution outputs, checksums, and the strengthened certificate calculation are in `verification/revision_results.json`.

**S8 — supplied single-event algorithm package (v1.2):** `sources/kelly_linear_algorithms_2026-10-16.zip` and its seven byte-identical extracted files under `sources/single_event_algorithms/`. The separate README is identical to its archived counterpart. New reruns and additional exact audits are separate files under `verification/`; no source code was silently repaired. The recovered Cover–Thomas PDF is a primary-text check [L-CT06], not redistributed source content.

**Availability distinction (v1.3):** the S1–S8 descriptions preserve the earlier checkpoints' provenance. Those code/source packages are not part of the present bundle and were not rerun. The available parent masters are preserved at `previous/`; their content describes the earlier archives but does not recreate them.

**S9 — proportional-fairness/majorization note and exact package (v1.3):** the prior conversation generated `pf_unshifted_majorization_research_2026-10-16.md` and `pf_majorization_research_2026-10-16.zip`. The original zip and its three byte-identical extracted files are archived at `sources/`. The separate Markdown matches the zipped note. Its prior proof/source statements were treated as claims to audit, not independent confirmations. Its exact script and archived output were available and reproduced separately; new broader regressions are in `verification/v1_3_checks.py`. No third-party article files are redistributed.

**C-PM — parimutuel conversation integration (v1.4):** `sources/parimutuel_conversation_claims.md` is a newly prepared claim/provenance inventory, not a verbatim transcript or a supplied original manuscript. No prior parimutuel code or raw outputs accompanied the conversation. The implementation and checks in `verification/parimutuel.py` and `verification/v1_4_checks.py` are new audit artifacts, not recovered older scripts.

**S10 — earlier fixed-dividend WPS source recovered for v1.5:** `sources/place_show_wps_kelly_progress_updated.tex`, 45,316 bytes, was located in Library and materialized unchanged. It is the earlier progress draft discussed in this context, not a new manuscript written by this revision. Its relevant definitions, support proof, coordinate claims and conjectures were checked. Its full source is archived; no original LaTeX or external Library file was edited.

**C-WPS — this context's incremental claims (v1.5):** `sources/wps_conversation_claims.md` is a new provenance/disposition inventory, not a verbatim transcript. The preceding answers supplied formulas and a counterexample but no original scripts or raw computation files. All v1.5 code and test results are newly prepared audit artifacts. The current v1.4 parent already includes the independent-singles, general information, utility and nonlinear single-winner material; that content is not reintegrated from the older v1.1 checkpoint.

**C — conversation additions:** the material after the first two notes includes the wrong-belief identities, vig path, active-laminar universality, level-set criterion, fractional exact covers, crossing examples, heap implementation, and several rejected conjectures. This file preserves their mathematical content and status; it is not a verbatim transcript.

### 1.2 Status labels

- **[A] Audited derivation:** a proof or complete derivation is included here and has been checked in this compilation. Not a claim of peer review or novelty.
- **[AC] Audited conditional theorem:** the proof is valid under the displayed additional conditions. Those conditions must not be dropped in a manuscript.
- **[N] Numerical evidence:** reproduced by the bundled harness, with the numerical/exact distinction stated.
- **[R] Reported only:** an earlier note or message reports a computation; its original script and raw run are not available here.
- **[O] Open:** a specified theorem, implementation guarantee, or priority question remains unresolved in this record.
- **[X] Rejected/superseded:** do not reuse the earlier statement without the recorded correction.
- **[L] Literature:** a result or framework attributed to a primary source. Metadata verification and theorem-level comparison are distinguished in §19.

Different labels can coexist: a derivation may be [A] and have [N] checks while its novelty remains [O]. “Established in the original paper” is a historical attribution, not a substitute for auditing its proof. Exact-rational or symbolic regressions are identified explicitly inside the computational record; [N] alone never implies exactness, a proof of a universal statement, or interval certification. The v1.3 [A] labels mean re-derived arguments recorded here, not independent human verification. Contribution type (expository, structural, quantitative, algorithmic, or conjecture-related) is recorded separately from these status labels.

### 1.3 Main claim index

| Claim | Current status | Location |
|---|---|---|
| SE-1: three pricing regimes and uniqueness | A, classical formula | §4.1 |
| SE-2: capped-shadow elementary duality | A; novelty of exact exposition open | §4.2 |
| SE-3: constrained fair coarsening and exact regret | A | §§4.3–4.5 |
| SE-4: entropy equality determines the strict active set | A; classical threshold made explicit | §4.8 |
| SE-5: identical KL and weighted-quadratic shadow minimizers | A, exact-rational N; coordinate-cap theorem; broader fixed-mass-base case in MJ-3 | §§4.9, 22.3 |
| SE-6: deterministic O(n) breakpoint selection | A, N; general algorithmic technique L | §4.10 |
| SE-7: guarded immediate admission and unguarded quadratic adversary | A, N; implementation priority not established | §4.11 |
| GM-1: finite-menu shadow duality | A, L | §5.1 |
| GM-2: Cover update and log L stopping bound | A, L | §5.2 |
| GM-3: relative Bregman screening | A; exact precedence open | §5.3 |
| ST-1: model-regret decomposition and KL upper bound | A; precedence open | §6.1 |
| ST-2: same-support coarsened model regret | A | §6.2 |
| ST-3: single-event vig sensitivity and nested supports | A under proportional scaling | §6.5 |
| ST-4: general log-price convexity, subgradients, and comparative statics | A; classical convexity/envelope ingredients | §6.6 |
| ST-5: subalgebra-cell model regret and information value | A under the common-support/algebra hypotheses | §6.7 |
| SP-1: strict-overround support theorem | A; original statement repaired | §7.1 |
| SP-2: cheapest-baseline extension | A | §7.2 |
| SI-1: marginal-cap and fixed-marginal duals | A in their different stated models | §8.1 |
| SI-2: reciprocal-Stieltjes bounds | A | §8.3 |
| SI-3: two-event contraction and M-matrix | A, N | §9.1 |
| SI-4: cash-plus-event block ascent | A for exact updates; inexact rates O | §9.2 |
| SI-5: identical-binary cash, through second relative order | A, N; fixed 0 < q < p < 1 | §10.3 |
| LA-1: laminar capped-shadow recursion | A, exact-rational N | §11.1 |
| LA-2: meldable-heap arithmetic complexity | A in explicit tree model; technique prior art | §11.2 |
| UN-1: one-utility binding-cone criterion | A | §12.1 |
| UN-2: all-Inada upper-level-set criterion | A; precedence open | §12.2 |
| UN-3: active-laminar sufficient condition and menu-wide corollary | A | §12.3 |
| UN-4: fractional exact-cover certificates | A; exact input caveat | §12.4 |
| AL-1: subalgebra sufficient condition | AC; converse rejected as broadly worded | §13 |
| CR-1: Rényi dual and exact gap | A, L at general-framework level | §14.1 |
| CR-2: automatic risk feasibility for gamma >= 1 | A; extension to all gamma rejected | §14.2 |
| FK-1: exact fractional Kelly for two wealth levels | A for gamma >= 1 with tight cash; gamma < 1 requires feasibility | §14.5 |
| FK-2: three-level obstruction on a common-shadow market | A; one gamma suffices | §14.5 |
| PA-1: CRRA parlay factorization | A under stated product model | §15.1 |
| PA-2: quartic interaction coefficient | AC in explicit regular finite regime | §15.2 |
| QK-1: unrestricted empirical-Kelly chamber candidate | A as an unrestricted subproblem only | §16.1 |
| QK-2: cash-aware quantile extension (umbrella) | Split: first order A, finite-horizon boundary/higher order O | §§16.1, 16.4 |
| QK-2a: finite-IID fixed-profile first-order quantile convergence | A; positive compact-set proof | §16.4 |
| QK-2b: cash-polytope chamber/pruning and higher-order theory | O | §16.1 |
| SQ-1: finite-tree conditional shadow/entropy construction | AC; numeraire framework L | §16.5 |
| EC-1: multi-resource utility dual and exact three-part gap | A; framework L | §21.1 |
| PF-1: WPF, exact welfare gaps and weight-error bound | A; basic results L | §21.2 |
| PF-2: packing mixture dual, feasible certificate and update | A; mechanism/dual L | §21.3 |
| PF-3: cumulative-load universality and necessary row rigidity | A; exact precedence O | §21.4 |
| PF-4: sharp feasible dilation and CRRA transfer | A; not a general solver rate | §21.5 |
| UN-5: convex-set digital/decreasing-convex projection equivalence | A | §22.3 |
| MJ-1: nonnegative unshifted decreasing-convex sandwich characterization | A; restricted published-question answer; priority O | §22.2 |
| MJ-2: nonnegative all-convex fixed-base characterization | A; signed extension excluded | §22.2 |
| MJ-3: all-beliefs universal shadows iff positive polar is a polymatroid | A; exact precedence O | §22.3 |
| UN-6: fixed-price effective-rank submodularity criterion | A | §22.4 |
| UN-7: all-positive-quote indicator universality iff laminarity | A; stated finite-menu Q3 resolved | §22.4 |
| DP-1: log-convex marginal-utility tilt is MTP2 | A; close classical antecedent | §23.1 |
| DP-2: strict DARA valuable double; CARA no gain from product completion | AC; positive-cash/model qualifications | §§23.2–23.3 |
| DP-3: all-prescribed-additive-tilt factorization characterizes CARA | A; optimum-only quantifier not settled | §23.4 |
| BX-1: simultaneous convex projections on a bid–ask bounded simplex | A; scalar normalization may be nonunique | §24.1 |
| BX-2: common utility shadow in the specified complete Arrow bid–ask model | AC | §24.2 |
| RB-1: robust no-trade detection and divergence thresholds | A; no full robust-value formula asserted at boundary | §24.3 |
| FV-1: new-claim reservation price and local residual-curvature expansion | A/AC; classical pricing/sensitivity ingredients | §24.4 |
| PM-1: endogenous single-winner model and two-KL identity | A; stipulated gross-pool payout | §§25.1–25.2 |
| PM-2: shadow shortfall, mixture divergence and price-taking upper bound | A; divergence family L; exact market precedence O | §25.3 |
| PM-3: convex pool coordinates, uniqueness, cash and support boundaries | A; classical concavity antecedents; exact counterexamples | §25.4 |
| PM-4: explicit fixed-exposure stakes and bracketed two-scalar solve | A; O(n) evaluation, no uniform tolerance bound | §25.5 |
| PM-5: explicit tangent gap and rational upper-gap certifier | A; generic Frank–Wolfe gap L | §25.6 |
| PM-6: first-order chi-square liquidity loss and second-order unadjusted regret | A; fixed positive data; no strict-complementarity requirement | §25.7 |
| PM-7: rank-two stake correction and fourth-order growth regret | AC; strict support separation and sufficiently large H | §25.8 |
| TK-1: active-pattern coarsening and information bounds | A; common restricted-market hypotheses | §26.2 |
| TK-2: inclusion-marginal sparse-support oracle | A, exact-rational N; fixed k and explicit input costs | §26.3 |
| TK-3: product-weight top-k cells and linear inactive scan | A, exact-rational N; polynomial machinery L | §26.4 |
| TK-4: Laplace/elementary-symmetric derivative oracle and tail bounds | A for identities/cost per node; full certified quadrature O | §26.5 |
| TK-5: correlated two-horse cubic | A, symbolic/exact-rational N; positivity/support checks | §26.8 |
| TK-6: four-point nonlog-CRRA shadow obstruction | A; not a necessary support-change theorem | §26.10 |
| TK-7: rank-one raw-greedy no-pruning counterexample | A; exact rational intermediate enclosures; underround scope | §26.11 |
| WP-1: nested one-horse WPS cell solution and utility transfer | A; full-menu omitted-claim checks | §26.9 |
| WP-2: low-rank distinct-triple transform and eight-mask recurrence | A, exact-rational N; supplied factorization and fixed three ranks | §26.6 |
| WP-3: approximation-error bookkeeping | AC; exact optimizer KL or common-wealth-range TV bound | §26.7 |
| OC-1: overlapping-menu certificate and repaired exact support argument | A; inherited certificate mechanism L; no uniform rate | §26.7 |

<a id="sec-models"></a>
## 2. Models and notation

### 2.1 General finite market

Let \(\Omega=\{1,\ldots,n\}\), \(p_i>0\), and \(\sum_i p_i=1\). Each security \(a_j\in[0,\infty)^n\) is quoted at **unit dollar cost**. Cash is \(a_0=\mathbf1\). Dollar weights satisfy

\[
x_j\ge0,\qquad \sum_jx_j=1,\qquad W_i=\sum_jx_ja_j(i).
\]

The attainable wealth set is compact and convex. Log-optimal wealth is positive, because a zero payoff in a positive-probability state gives expected log wealth \(-\infty\), whereas cash gives zero. The optimal wealth is unique; allocations need not be.

An event contract \(E\) at **payoff-unit price** \(q_E>0\) has unit-cost payoff \(a_E=\mathbf1_E/q_E\). Its dollar stake is \(x_E\); its payoff increment is \(g_E=x_E/q_E\).

### 2.2 Single event

\[
c+\sum_i x_i=1,\quad c,x_i\ge0,\quad
W_i=c+x_i/q_i,\quad Q=\sum_iq_i.
\]

Strict overround means \(Q>1\); fair means \(Q=1\); underround means \(Q<1\). The formulas allow arbitrary positive state prices, although ordinary decimal betting quotes usually impose \(q_i<1\).

### 2.3 Independent events, singles only

\[
P(\omega)=\prod_{\ell=1}^m p_{\ell,\omega_\ell},\qquad
W(\omega)=c+\sum_\ell g_{\ell,\omega_\ell},\qquad
c+\sum_{\ell i}q_{\ell i}g_{\ell i}=1.
\]

Every physical outcome has positive probability. Strict overround is assumed **for each original event book** unless §7.2 is invoked. Independence is a structural assumption, not an approximation.

### 2.4 Full parlay menu

Every partial ticket selecting at most one outcome from each event is offered, including singles and the empty cash ticket. Prices multiply over specified legs. This is a different market from singles only: wealth can factor multiplicatively instead of being restricted to an additive form.

### 2.5 Shadow notation and normalization

\[
\mathcal S=\{s>0:\langle s,a_j\rangle\le1\text{ for every offered }j\}.
\]

Cash imposes \(\sum_i s_i\le1\), **not necessarily equality**. Define

\[
\mathfrak D(P\Vert s)=\sum_i p_i\log(p_i/s_i).
\]

This is ordinary KL when \(s\) is a probability. For a subprobability it is the same log-ratio functional, equivalently KL after adding a cemetery state carrying zero physical mass. It is not the generalized finite-measure divergence with an additional \(\sum s-1\) term. Do not exchange those conventions.

For log utility, \(s_i^*=p_i/W_i^*\). For another utility use

\[
\lambda_U=\sum_i p_iW_i^U U'(W_i^U),\qquad
s_i^U=\frac{p_iU'(W_i^U)}{\lambda_U},\qquad
\langle s^U,W^U\rangle=1.
\]

Positive cash implies \(\lambda_U=E_PU'(W^U)\), hence \(\sum s^U=1\). Without positive cash that equality is unavailable.

Reserve \(\gamma\) for CRRA, \(\kappa\) for a drawdown exponent, \(\lambda\) for a utility/budget normalizer, \(r_{\ell i}=p_{\ell i}/q_{\ell i}\) for edge ratios, and \(L\) for the maximum unit-security marginal score. Use \(A\) for an active set, not simultaneously for a Rényi normalizing sum.

### 2.6 Endogenous parimutuel model boundary (v1.4)

Section 25 uses an idealized single-winner **nonlinear** dividend function, with normalized bankroll, deterministic public pool shares a, public-pool/bankroll ratio H>0 and gross payback D in (0,1). It is not the fixed unit-security simplex of §2.1. Its final-pool-share image is convex and its state wealths are concave, which supplies its own global certificate. Fixed-price q=a/D gives a benchmark and common upper-bound shadows, not the exact endogenous optimizer by substitution. In particular, positive cash does not force sum_i p_i/W_i=1 in this nonlinear model; §25.4 gives an exact counterexample. Keep all §2.5 affine-menu statements in their original scope.

### 2.7 Fixed-dividend top-k and WPS models (v1.5)

Section 26 is an affine overlapping-claim specialization of §2.1, with unordered k-element finish sets for place/show and ordered distinct triples for WPS. Prices are fixed payoff-unit quotes; dollar stakes and payoff increments remain different coordinates. Dependence within one race prevents invoking SP-1's independent-event support theorem. The product-weight subset and low-rank ordered probability assumptions are explicitly additional. A top-k complete book costs Q/k per unit constant payoff; Q>k alone does not imply positive optimal cash. The section supplies an exact counterexample and keeps actual positive wealth separate from cash positivity. None of its fixed-dividend oracles settles endogenous multi-winner pool mechanics.

<a id="sec-corrections"></a>
## 3. Corrections and superseded claims

This section is a rejection ledger, not a list of objections to every source theorem.

| ID | Earlier wording/problem | Current replacement |
|---|---|---|
| C01 | A fixed-cash Jensen optimization omits \(y_i\ge cq_i\) | It is a relaxation; prove attainment at the final candidate or use the exact constrained coarsening. |
| C02 | Prefix comparisons alone establish global support optimality | Supply the global shadow/Jensen certificate. It compares every feasible portfolio at once. |
| C03 | Cutoff ties cause nonuniqueness in strict overround | False. For a single event with positive probabilities, the optimal portfolio is unique iff \(Q\ne1\). |
| C04 | Restricted-support optimality implies reduced-cost inequalities for excluded wagers | False. Those directions are forbidden by the restriction. Apply them only at an unrestricted optimum. |
| C05 | Strictly concave utility plus affine wealth implies strict concavity in all portfolio coordinates | False with redundant securities. Prove unique wealth first, then prove allocation uniqueness separately. |
| C06 | General increasing strictly concave utilities automatically attain an optimum with \(W>0\) | False. Use an Inada-at-zero assumption or condition on an attained admissible optimum. |
| C07 | Divide by \(1-Q_A\) without a boundary condition | Keep the undivided stationarity identity; fully supported fair events give \(0/0\). |
| C08 | An arbitrary support is equivalent to an unrestricted fair simplex | False. Retain \(z_i\ge q_i z_\perp/(1-Q_A)\). |
| C09 | The bookmaker's \(q\) is a probability or KL “stops meaning anything” for overround | \(q\) is not normalized, but \(\sum p\log(p/q)\) remains a meaningful finite expression. It is not ordinary probability KL and is not by itself the cash-inclusive optimum. |
| C10 | Cash is literally a bet solely on the inactive aggregate | False. Cash pays every state. Its coarsened implicit-position component there is \(c(1-Q_A)\). |
| C11 | Impose \(\sum s=1\) in every market | False. Zero-cash/underround optima can have subprobability shadows. |
| C12 | \(P=cS^*+X\) for arbitrary portfolios | This is the single-event optimal decomposition, not a universal identity. |
| C13 | Pricing leakage vanishes only on the strictly positive optimal support | Tied inactive tickets can also be shadow-tight. |
| C14 | Independent physical events imply a product singles shadow | False. \(P/W\) has an additive denominator and generally introduces dependence. |
| C15 | Knowledge of total cash automatically gives all heterogeneous singles stakes | Not established. Conditional resolvent inversion is not scalar cash-only separation. |
| C16 | General joint KL duality is merely a conjectured upper bound | Superseded for finite menus by GM-1. S4's caution was appropriate before that proof, not a present open problem. |
| C17 | Subalgebra iff rational optimizer | Broad converse is false. State the parameters being varied; use only the sufficient result in §13. |
| C18 | Subalgebra automatically guarantees CRRA support invariance | False. A linear span is not a nonnegative portfolio cone. Power transforms can require negative cash. |
| C19 | Universality requires the whole menu to be laminar | Too strong. An active laminar representation suffices; the exact criterion uses all shadow-tight securities. |
| C20 | Laminarity is necessary even for the funded family | False. The three crossing-pair fractional-cover example is universal. |
| C21 | Positive subtree price sums justify ordinary weighted-L2 isotonic regression with negative node weights | False. The positive-weight L2 equivalence is restricted. The capped-shadow algorithm handles arbitrary positive quotes directly. |
| C22 | Generic multiplicative update, its KL improvement, or log L certificate is new | Cover (1984) contains these results. Cite it explicitly. |
| C23 | The heap/slope-trick technique is a new algorithmic invention | Unsupported. Treat it as a structured application pending precise comparison with tree-message-passing literature. |
| C24 | Complete monotonicity makes undamped Newton automatically safe | Unsupported. Use bracketed/safeguarded scalar solves; positivity and a derivative sign do not guarantee arbitrary-start Newton convergence. |
| C25 | A common mean-field transform is always accurate to \(O(1/m)\) | False without balance and no-dominant-exposure hypotheses. One profitable event plus inactive events is a counterexample. |
| C26 | CRRA drawdown feasibility holds for every \(\gamma>0\) and \(\kappa\le\gamma\) | False. The theorem needs \(\gamma\ge1\); see the explicit counterexample in §14.2. |
| C27 | CARA's condition \(a>H\) is independent of the wealth boundary convention | False. It characterizes a strictly positive canonical baseline. At \(a=H\), the same formulas have baseline zero on the closed domain; at \(a<H\) reoptimization is generally needed. |
| C28 | Independent exogenous endowment never alters support thresholds | Retain positive cash/baseline. Endowment can make zero investment cash admissible; cash stationarity can then fail. |
| C29 | Coarsened log-loss is the correct global score regardless of selected support | Only exact inside a common support cell. The global market score is realized optimized log wealth. |
| C30 | The displayed difference of two support KL benchmarks is a nonnegative support cost | Not necessarily. Use the nonnegative three-term decomposition or actual restricted optimization. |
| C31 | The earlier vig chart's decimals are authoritative | Several were wrong. Replace them with §17's recomputed table; the symbolic sensitivity formulas survive. |
| C32 | A reported \(10^{-16}\) floating residual proves a rigorous global error bound | No. Propagate interval/rounding/integration error; ordinary floating residuals are diagnostics. |
| C33 | The earlier reported 400/2000-tree tests are reproduced evidence in version 1.0 | At v1.0 they were [R]. In v1.1 the supplied 2000-tree implementation has been rerun and becomes [N], independent floating reimplementation; the other unavailable runs stay [R]. The 120-tree exact run stays separate. |
| C34 | Universality testing by LP is automatically a polynomial-time end-to-end algorithm from arbitrary approximate quotes/solutions | No. Exact wealth levels and tight constraints must first be known/certified. The finite LP reduction is conditional on that input. |
| C35 | Rational input forces every optimal ticket allocation to be rational | No with redundant tickets: irrational convex combinations of rational optima may exist. Unique wealth or a chosen rational canonical allocation is the correct claim. |
| C36 | Full-parlay factorization for all CRRA means universality for every Inada utility | Not implied. The one-parameter power family is smaller than all increasing transforms. |
| C37 | Original quantile Kelly automatically includes optional cash for overround | False. \(q\cdot W=1\) and the cash-option polytope are different feasible sets when \(Q\ne1\). |
| C38 | The all-CRRA/not-all-Inada parlay example does not specify complementary quotes | Set favorable quote 1/2 and complementary quote 11/20 in each event. At complementary quote 1/2 all nine tickets are tight and the counterexample fails. |
| C39 | Same subalgebra support implies the full-state shadow correction vanishes | False. Only the coarsened correction vanishes. The full correction is the weighted sum of within-cell conditional KL divergences. |
| C40 | Two log-wealth levels and tight cash imply the displayed fractional-CRRA formula for every gamma in every market | True automatically for gamma >= 1; for gamma < 1 the extrapolated payoff must be feasible in the tight cone. A three-state exact counterexample has a CRRA optimum off the fractional ray. |
| C41 | The supplied cd.py final score is a complete log L certificate | It omits the cash score and does not normalize its approximate total cost. Use cost times the maximum of every raw security score, including cash; floating arithmetic still requires error control for a rigorous bound. |
| C42 | Multiplying all risky-ticket quotes by t is the same as multiplying all underlying leg quotes by t | False for product-priced parlays: a d-leg ticket then scales by t^d. The envelope derivative is minus stake-weighted ticket degree, not minus total stake. |
| C43 | Observed positive cross-event price effects are established | Retain as a conjecture. Symmetry and negative semidefiniteness do not imply an entrywise cross-event sign. |
| C44 | Worse quotes literally make the exact attainable wealth polytope a subset of the old one | Not generally. Each new payoff is statewise dominated by the old payoff bought with the same dollars; monotonic value follows. Literal inclusion requires a free-disposal/solid-hull convention. |
| C45 | Cover–Thomas establishes that overround Kelly has no information-theoretic solution | No. The manual abandons its particular entropy argument and already supplies the classical water-filling algorithm; the exact text is now checked in §4.6. |
| C46 | Every saturated singleton cap identifies a positive wager | False at ties. Positive support is p_i>c*q_i; tied tight caps receive zero stakes. |
| C47 | Start with all outcomes active and discard failures | Under strict overround the formal cash value is zero and every p_i>0 passes. Initialize from cash or use positive-root breakpoint selection instead. |
| C48 | An exact finite active-set algorithm is literally noniterative | It can have several finite passes. It does not require an asymptotic/tolerance-driven nonlinear solve. No impossibility theorem about global closed forms is asserted. |
| C49 | A shrinking survivor set makes repeated admission scans O(n) | False: §4.11 gives an exact Theta(n^2) family. Guard cumulative inspections by beta*n before linear-time fallback. |
| C50 | Median pruning stays O(n) while rescanning every previously classified input each round | Not the proof here. Aggregate their slope/constant contributions; scan only undecided coordinates. |
| C51 | O(n) arithmetic operations or division-free comparisons imply linear bit time and exact floating decisions | False. Arbitrary rational bit costs and floating overflow/underflow/near-tie signs require separate analysis. |
| C52 | The quadratic optimum value is Kelly growth, or its chi-square identity has interchangeable arguments | No. J(s)=1+chi-square(s||P) on the simplex; only its minimizer equals the KL shadow minimizer. |
| C53 | Replace KL by this quadratic objective in every finite or independent-singles market | False. Coupled marginal constraints can give different minimizers; see the exact four-state counterexample in §4.9. |
| C54 | The guarded implementation is a new general projection algorithm or demonstrably fastest known | Unsupported. Record established CQK/selection antecedents and implementation-specific timing, keeping priority and correctness distinct. |
| C55 | Bid–ask bounded-simplex normalization has a unique scalar root under just strict total bid/ask inequalities | The clipped vector is unique, but its scalar can lie on a plateau. BX-1 gives an exact example; the original one-sided SE-1 root remains unique. |
| C56 | A unique or utility-common benefit shadow makes resource multipliers unique or numerically unchanged | Only the normalized benefit vector s is asserted common. Resource representations y and unnormalized utility multipliers can be nonunique or rescaled. |
| C57 | Identical positive-price resource rows suffice for all-utility invariance | They are only a necessary distinct-level consequence. Every zero-price row must also pass the cumulative test; §17.9 gives a slack-row counterexample. |
| C58 | The common shadow minimizes the positive quadratic on the entire downward polymatroid | Only on its fixed-total-mass base B(r). On P_+(r), that quadratic is minimized by zero. |
| C59 | The all-beliefs characterization says the benefit set itself is a polymatroid | It characterizes its positive polar. The free-disposal and positive-bipolar hypotheses must be stated. |
| C60 | The unshifted theorem resolves the unrestricted signed-set question | MJ-1/MJ-2 require nonnegative compact convex sets. A signed nonpolyhedral Jensen example rules out the same classification in general. |
| C61 | All positive belief vectors can be replaced by independent product beliefs in MJ-3 | No. That restricted quantifier is not proved equivalent to the theorem; pointwise, fixed-price, all-beliefs and all-quotes claims are distinct. |
| C62 | A hypergraph of event caps is automatically a polymatroid | Only when its effective subset rank is submodular. Raw quotes, coupled marginal caps and arbitrary crossing families need not satisfy this. |
| C63 | The beta-transfer result finds one allocation approximately optimizing every utility | Its feasible allocation varies with utility. Beta is the sharp uniform dilation factor, not a proved sharp welfare ratio or general approximate-majorization algorithm. |
| C64 | A structural characterization gives near-linear optimization or efficient recognition for arbitrary menus | Effective-rank subsets can be exponential and oracle costs matter. Only the stated explicit-tree/single-event/post-optimum tests have their recorded bounds. |
| C65 | Strict lattice inequalities alone justify every marginal strictness assertion | DP-2 supplies the pair-marginal strict log-convexity proof and requires full support and nonconstant increments. Weak DARA gives only weak inequalities. |
| C66 | IARA gives general negative association or MTP2 settles cross-price inverse-Hessian signs | Neither follows. Retain only the full reversed lattice inequality for IARA; Q9 remains open. |
| C67 | CARA product-priced completion never helps without qualification | DP-2 requires an actual positive-cash optimum in the stated independent finite market. Boundary, correlated and altered-quote models are not covered. |
| C68 | Exponential rigidity for all prescribed tilts resolves optimum-only utility rigidity | It does not. The realizability/optimality quantifier in Q7 and separate multiplicative-CRRA necessity remain open. |
| C69 | Box projection or a one-period marginal utility shadow solves general dynamic transaction-cost shadow-price existence | The Arrow bid–ask model and finite-tree SQ-1 have explicit separate assumptions. No general dynamic or market-wide risk-neutral claim follows. |
| C70 | The new-claim quadratic gain formula needs no active-face regularity | FV-1 requires positive cash, a locally free old tangent face, strict slack elsewhere and K>0. Extra tight one-sided directions require a cone formulation. |
| C71 | The first-order cash-aware quantile limit supplies the finite-horizon chamber algorithm | QK-2a only treats a fixed repeated profile, finite fixed probabilities and fixed upper-tail quantile level. QK-2b, growing-model uniformity and higher-order claims remain open. |
| C72 | A probability shadow or infinite-horizon martingale measure follows by multiplying arbitrary one-step solutions | SQ-1 uses conditional feasibility, tight cash, exogenous opportunities and a finite horizon. Without tight cash the density is generally only a supermartingale. |
| C73 | Robust edge detection with zero-probability plausible laws automatically extends every log-minimax identity | RB-1 proves detection separately by linear minimax and small cash mixing. The exact robust-value formula retains its own boundary/attainment assumptions. |
| C74 | Jensen alone proves the supporting-price inequality for an arbitrary proposed optimum | First construct or verify the shadow support condition, or obtain it from first-order optimality. Jensen then supplies the global certificate. |
| C75 | Known information/convex ingredients make the framework unimportant, or prove its priority | Usefulness, explanatory simplification, proof validity, computation and priority are separate. None is determined solely by familiar ingredients or an unsuccessful literature search. |
| C76 | Freeze the final self-influenced pool prices and apply single-event Kelly as the original optimizer | Both final pool and implicit-position distributions depend on the stakes; use the endogenous model and its own constraints. |
| C77 | The price-taking cap set gives exact endogenous KL duality, or positive endogenous cash normalizes P/W | PM3/PM4 give an upper-bound comparison. The exact rational optimum in §25.4 has shadow total 245/248 and violates a fixed-price cap. |
| C78 | The fixed-price active set can be reused as the exact finite-pool support | False. §25.4 gives a globally certified rational support-change example. Prefix ordering survives, not arbitrary support invariance in H. |
| C79 | The quadratic shadow, mixture discrepancy and liquidity chi-square have interchangeable arguments | They concern s relative to P, stake/public mixtures, and f^0 relative to a respectively. Keep the denominators and normalization factors explicit. |
| C80 | Sun–Boyd explicitly uses the forward Pearson uncertainty ball in the convention of this master | Its displayed generator is (t-1)^2/t, giving the reversed Pearson orientation; its horse-race numerical example uses box uncertainty. See §19.9. |
| C81 | The optimized chi-square coefficient may be differentiated as the perturbation objective for all portfolios | Its simplification uses funded equalities only at x^0. Differentiate the unreduced L(x) in PM15; PM18 is the audited gradient. |
| C82 | Fourth-order corrected regret needs no support/feasibility conditions, or clipping preserves it | PM7 requires strict inactive slack and sufficiently large H on the same face. Reject infeasible or tie-uncertain corrections; PM6's first-order value and second-order unadjusted regret do not require strict complementarity. |
| C83 | Linear work per scalar evaluation proves a uniform O(n log^2(1/epsilon)) or fastest-known solver bound | Only O(n) evaluations/correction/oracle are proved. Total root counts, numerical precision and conditioning remain separate; no historical solver benchmark was run. |
| C84 | A tangent-oracle maximizer is automatically a valid full replacement in log optimization | It can have zero terminal wealth. Use a positivity-preserving line search; do not import a full-domain bounded-curvature rate. |
| C85 | Earlier parimutuel numerical reports are reproducible evidence because their rounded examples agree | No original script/seed/output was supplied. The new checks are fresh, and failed comparison-solver flags remain recorded. |
| C86 | A tiny or negative floating tangent gap is itself a certified zero growth loss | Keep the raw diagnostic. PM13 separately supplies a rigorous rational upper bound for exact rational inputs/candidate stakes. It does not validate every floating call or unknown market data. |
| C87 | Known mixture-divergence geometry or a blocked historical chapter proves novelty or nonnovelty of the exact impact coefficient | The named divergence family is verified prior art; market-specific priority remains unresolved, with exact access/check scope in §19.9. |
| C88 | Single-winner impact formulas automatically extend to self-influenced place/show/WPS pools | Their actual multiple-winner/subdivision rules require a new model and proof. Fixed-dividend finite-menu duality remains valid in its original setting. |
| C89 | General graph/hypergraph KL duality and coordinate ascent are new results of this context | They already occur in S10 and GM-1/GM-2. Retain the new structured specializations, not duplicate discovery claims. |
| C90 | Cash availability makes every feasible portfolio positive, or permits transferring from cash at every restricted optimum | Cash is a reference, not always funded. Use the feasible mixture toward a new unit ticket and include cash's inequality at zero cash. |
| C91 | S10's increment coordinates share the unweighted dollar simplex | Use x_i=q_i*g_i and c+sum q_i*g_i=1; unique wealth is not automatically unique allocation. |
| C92 | Greedy degree excess and greedy relative score select the same entrant | Their positivity signs agree but their rankings differ. TK-7 refutes the original raw degree-minus-quote rule only. |
| C93 | The counterexample refutes strict-overround/positive-cash variants or proves nonconvergence of a naive sweep | The fixture is underround and certifies a restricted-optimum support sequence. Those stronger price/dynamical assertions remain open. |
| C94 | The old reported residual-to-root argument is already a reproducible proof of the greedy path | No original artifact was supplied. The new rational scalar bracket and contraction enclosure now certify the path independently of that report. |
| C95 | Strict top-k overround Q>k forces positive optimal cash | False. §26.1 gives Q=43/20>2 with c=0 and positive wealth; the cash score is 9/10. |
| C96 | Finite differences involving log c or 1/c remain valid at c=0 by cancellation | They are undefined. Use occupied-cell sums or positive-minimum-wealth transforms, omitting impossible cells before division. |
| C97 | Sparse marginal formulas remove the cost of reading an arbitrary dense finish law | Preprocess the law or supply an explicit marginal oracle. The stated savings concern repeated evaluations, with fixed k. |
| C98 | O(nk) rank-one pricing includes building F_r, or covers arbitrary racing laws | Explicitly cost F_r and symmetric preprocessing. The product-weight fixed-cardinality model is an extra hypothesis, not general successive sampling. |
| C99 | E(1_i/W) is the derivative after cash has been eliminated | The constrained increment derivative is d_i-q_i*d_0. WPS positional scores also require mapping to cumulative W/P/S tickets. |
| C100 | O(n) per root evaluation proves O(n) per completed scalar update or full optimizer | Root counts, optimization iterations, quadrature, precision and input/output work are separate. No full solver benchmark is supplied. |
| C101 | A low-rank WPS law is automatic, or can be normalized on triples with repeated horses | Require supplied/fitted factors and normalization on distinct triples. Obtaining factors and certifying their statistical error are additional tasks. |
| C102 | Exact subtractive formulas guarantee stable evaluation | Leave-one-out/inclusion-exclusion can cancel badly. Nonnegative reverse/mask recurrences are supplied as alternatives, without a blanket floating stability claim. |
| C103 | A fitted-model log-L bound automatically certifies true-law performance, or one may simply add epsilon to exact-optimizer KL regret | Keep model and optimizer errors separate. WP7 gives a qualified common-wealth-range TV bound; exact-optimizer KL retains its own hypotheses. |
| C104 | A Cauchy-matrix analogy establishes an implemented uniformly near-linear Kelly algorithm | The primary structured-matrix record is a lead. Parameter conditioning, precision, adaptation and actual timing remain unproved here. |
| C105 | Nonlog-CRRA shadow obstruction proves funded-horse support changes, or one-horse WPS cells fully classify general supports | TK-6 concerns shadows; WP-1 is a nested-chain subclass requiring omitted-ticket checks. Neither conclusion has the stronger scope. |



**Primary-text checks completed:** the fixed-cash missing floors and tie-uniqueness wording in 2603.13581; the restricted-support reduced-cost and strict-concavity wording in 2603.24064; the fully invested budget in 2604.17577. The other paper-specific editing suggestions remain a targeted repair list, not a certification that every theorem in all five papers has been line-audited.

<a id="sec-single"></a>
## 4. Single-event theorem and elementary information theory

**Sources:** S1 §5; S2 §§2–3; S4 §§1–10; S5 §§1–8. The formulas are classical; the current contribution under investigation is their explicit shadow/coarsening presentation and derived refinements.

### 4.1 SE-1 — all three pricing regimes [A]

For positive \(p,q\):

- If \(Q<1\), \(c^*=0\), \(x_i^*=p_i\), \(W_i^*=p_i/q_i\), and \(G^*=D(P\Vert q/Q)-\log Q\).
- If \(Q=1\), \(W_i^*=p_i/q_i\), with every optimal representation given by \(0\le c\le\min_i p_i/q_i\), \(x_i=p_i-cq_i\).
- If \(Q>1\), the unique \(c^*\in(0,1]\) solves

\[
\sum_i\min(q_i,p_i/c^*)=1,
\]

and

\[
x_i^*=(p_i-c^*q_i)_+,\qquad
W_i^*=\max(c^*,p_i/q_i),\qquad
s_i^*=\min(q_i,p_i/c^*).
\]

The scalar left side is continuous, starts at \(Q>1\), is at most one at \(c=1\), and decreases strictly after leaving its initial plateau. This proves uniqueness of the root. The budget follows from

\[
\sum_i x_i^*=1-c^*\sum_i\min(q_i,p_i/c^*)=1-c^*.
\]

Let \(A=\{i:p_i>c^*q_i\}\), \(B=A^c\). Then \(B\ne\varnothing\), \(Q_A<1\), and

\[
c^*=P_B/(1-Q_A).
\]

Ties belong to \(B\) and receive zero explicit stakes. All cash is optimal precisely when \(p_i\le q_i\) for every state.

Strict concavity gives unique wealth. For \(Q\ne1\), every budget-feasible wealth vector determines

\[
c=\frac{\sum_iq_iW_i-1}{Q-1},\qquad x_i=q_i(W_i-c),
\]

so the allocation is also unique. This proves the precise uniqueness statement without a no-ties assumption.

### 4.2 SE-2 — elementary capped-shadow proof [A]

In strict overround,

\[
\mathcal S_q=\{s>0:s_i\le q_i,\ \sum_i s_i=1\}.
\]

For any feasible wealth and \(s\in\mathcal S_q\),

\[
\langle s,W\rangle=c+\sum_i x_i s_i/q_i\le1.
\]

Jensen gives

\[
E_P\log W
= D(P\Vert s)+E_P\log(s_iW_i/p_i)
\le D(P\Vert s)+\log\langle s,W\rangle
\le D(P\Vert s).
\]

At the displayed candidate, \(s_i^*W_i^*=p_i\), so equality holds. Therefore

\[
G^*=\min_{s\in\mathcal S_q}D(P\Vert s)=D(P\Vert s^*).
\]

The additional identity

\[
P=c^*S^*+X^*
\]

is componentwise exact. It uses **shadow** implicit cash positions \(c^*s_i^*\). The actual bookmaker positions are \(c^*q_i\), whose total with explicit stakes is \(1+c^*(Q-1)\), not one.

The mass removed from quoted prices is

\[
Q-1=\sum_{i\in B}(q_i-s_i^*).
\]

This is a statement about quote mass, not an assertion that every economic effect of changing the vig is independent of the active quotes.

### 4.3 SE-3 — exact fair embedding for an arbitrary eligible support [A]

Fix \(T\subsetneq\Omega\), \(Q_T<1\). For portfolios with no explicit wagers outside \(T\), set

\[
P^T=(p_i)_{i\in T}\oplus P_{T^c},\quad
Q^T=(q_i)_{i\in T}\oplus(1-Q_T),
\]

\[
z_i=x_i+cq_i,\qquad z_\perp=c(1-Q_T).
\]

Then

\[
G(c,x)=D(P^T\Vert Q^T)-D(P^T\Vert Z).
\]

The exact feasible image is

\[
Z\in\Delta_{|T|+1},\qquad
z_i\ge\frac{q_i}{1-Q_T}z_\perp.
\]

The unrestricted fair optimum \(Z=P^T\) is implementable iff

\[
p_i\ge q_i\frac{P_{T^c}}{1-Q_T}\quad(i\in T).
\]

At the true support \(A\), these inequalities hold, hence

\[
G^*=D(P^A\Vert Q^A).
\]

**Do not replace \(1-Q_A\) by \(\sum_{i\in B}q_i\).** Their difference is exactly \(Q-1\).

### 4.4 Sufficiency and exact dual remainder [A]

On \(B\), \(P(\cdot\mid B)=S^*(\cdot\mid B)\), because \(p_i/s_i^*=c^*\). The coarsening that retains every active outcome and merges \(B\) is sufficient for the binary experiment \((P,S^*)\). It need not be sufficient for unrelated reference laws.

For every competing feasible shadow probability \(s\),

\[
D(P\Vert s)-G^*
=c^*D(S^*\Vert s)+\sum_{i\in A}x_i^*\log(q_i/s_i).
\]

All terms on the right are nonnegative. Consequently,

\[
D(P\Vert s)-G^*\ge c^*D(S^*\Vert s)
\ge\frac{c^*}{2}\|s-S^*\|_1^2.
\]

Equality in the first inequality occurs whenever all funded caps remain saturated by the competitor. Whether this gives a distinct competitor, and hence a nontrivial sharpness example, depends on the inactive block and its remaining caps.

### 4.5 Allocation regret [A]

For any positive feasible \(W\), set

\[
m=\langle s^*,W\rangle\le1,\qquad R_i=s_i^*W_i/m.
\]

Then

\[
G^*-G(W)=D(P\Vert R)-\log m.
\]

If \(\bar R\) is the active/inactive coarsening,

\[
G^*-G(W)=D(P^A\Vert\bar R)
+P_BD(P(\cdot\mid B)\Vert R(\cdot\mid B))-\log m.
\]

The three terms are separately nonnegative. Also

\[
1-m=\sum_{i\in B}x_i\left(1-\frac{p_i}{c^*q_i}\right).
\]

If wagers are confined to \(A\), the within-inactive term and pricing leakage vanish, giving pure coarsened KL regret \(D(P^A\Vert Z)\). If wagers include cutoff ties, pricing leakage still vanishes, but payoff differentiation inside the inactive block can remain.

### 4.6 Historical comparison and elementary repair strategy [L; checked in v1.2]

The previously uploaded **Cover and Thomas, *Elements of Information Theory*, second edition, *Solutions to Problems* (17 October 2006)** was recovered and inspected directly for this revision [L-CT06]. The relevant problem is Chapter 6, Problem 2, “Horse race with subfair odds,” printed pp. 140–145 (physical PDF pages 141–146). Selected page images and text were checked; this replaces v1.1's reported-only status for the historical comparison, not its accurate record that the web mirror failed at that earlier checkpoint.

The solution on printed p. 140 says: “the relative entropy approach breaks down, and we have to use the calculus approach.” This describes the particular argument used there. It is **not** a theorem that no information-theoretic solution exists. The manual already gives the classical sorted water-filling solution on printed pp. 144–145, equations (6.40)–(6.48).

In the master's notation, its equations (6.18)–(6.20) are

\[
K=1+c(Q-1),\qquad R_i=(cq_i+x_i)/K,
\]

\[
G(c,x)=\sum_i p_i\log(p_i/q_i)+\log K-D(P\Vert R).
\]

When Q<=1, c=0 maximizes K and permits R=P. At Q=1 this does not exclude the other optimal cash representations in SE-1. When Q>1, maximizing K favors c=1, which generally cannot also minimize the divergence term; the two objectives cannot simply be optimized separately. The identity remains valid. It is the attempted equality argument, not the meaning of relative entropy, that fails to finish the optimization.

Our repair chooses a **fair shadow probability dominated by the quoted prices**, rather than normalizing the actual cash-plus-stake positions. SE-2 supplies a bound with a simultaneously attainable equality case, and SE-4 explains how that equality case selects the support. The legitimate historical contrast is an elementary resolution of the manual's stated obstruction; it is not discovery of an unknown Kelly allocation, proof of universal priority, or correction of an asserted impossibility theorem.

A valid repair of the original single-event manuscript still needs no historical claim: state the missing floors, use the shadow/Jensen upper bound globally, and verify the algebraic equality case. This independently establishes the theorem. The historical comparison is best used as motivation for the standalone exposition.

### 4.7 Cash interest [A]

For deterministic cash gross return \(R_0>0\),

\[
W_i=R_0c+x_i/q_i
=R_0\left(c+x_i/(R_0q_i)\right).
\]

Replace quoted prices by \(R_0q_i\) and add \(\log R_0\) to log growth. Classify the pricing regime using \(R_0Q\), not \(Q\).

### 4.8 SE-4 — active sets from entropy equality; piecewise-rational solution [A]

**Provenance:** the 16 October 2026 conversation, audited against SE-1/SE-2 and the recovered Cover–Thomas passage. This section makes an existing consequence explicit; it does not claim that the classical threshold rule is new. Throughout §§4.8–4.12, assume a **single event**, positive probabilities and quotes, and strict overround, unless stated otherwise.

For a feasible shadow probability S and any portfolio, put Z=cS+X. Since Z is a probability,

\[
G(c,x)\le\sum_i p_i\log(c+x_i/s_i)
=D(P\Vert S)-D(P\Vert Z)\le D(P\Vert S).
\]

Equality requires both

\[
x_i>0\Longrightarrow s_i=q_i,\qquad P=cS+X.
\]

Because the optimum has positive cash, the two conditions give

\[
s_i^*=\min(q_i,p_i/c^*),\qquad
A^*=\{i:p_i/q_i>c^*\},\qquad x_i^*=(p_i-c^*q_i)_+.
\]

Thus the funded outcomes are those whose unconstrained shadow masses would **strictly exceed** their caps. A cap can also bind at a zero-stake tie: s_i^*=q_i and p_i=c^*q_i. Saturation alone does not identify the positive-stake set. This equality-case argument is not circular: SE-1 constructs the unique normalization root without knowing the support, and SE-2 certifies the resulting candidate globally.

For a proposed proper subset A with Q_A<1, define

\[
c_A=\frac{1-P_A}{1-Q_A}.
\]

It is the exact positive-stake set precisely when

\[
p_i>c_Aq_i\ (i\in A),\qquad p_j\le c_Aq_j\ (j\notin A).
\]

These tests imply shadow normalization and budget feasibility and so are a complete certificate, not merely a local stationarity check. They include A empty, for which c_A=1. Once the support is known, cash, stakes, wealth and shadow are rational functions of the inputs. With rational inputs they are rational numbers; optimal **log growth** need not be rational.

The appropriate description is **an exact piecewise-rational solution with finite active-set identification**. A sorted decreasing-ratio scan costs O(n log n) comparisons and a further O(n) scan; §§4.10–4.11 remove sorting. Finite deletion/pruning algorithms still have iterations. The point is exact finite termination rather than a tolerance-driven convergence process, not literal absence of iteration. No impossibility theorem for other meanings of “closed form” is asserted.

**Why all-active deletion cannot initialize the overround problem.** Substituting A=Omega into the formal cash ratio gives (1-1)/(1-Q)=0. Every positive p_i then passes p_i>cq_i, so nothing is deleted. This candidate is not covered by the eligible-support formula Q_A<1. For P=(4/5,1/5), q=(3/5,3/5), it gives c=0, X=P, whereas the optimum is c=1/2, X=(1/2,0). Likewise, c=0 is an extraneous root of the undivided budget equation c+sum_i(p_i-cq_i)_+=1; use the positive normalization root instead.

### 4.9 SE-5 — the same shadow is a weighted quadratic projection [A]

**Provenance:** quadratic observation in the conversation/source package; proof and scope checked in this revision. The explicit crossing counterexample below is an additional v1.2 audit safeguard, not a previously reported computation.

Let

\[
\overline{\mathcal S}_q=\{s\ge0:\ \sum_i s_i=1,\ s_i\le q_i\},\qquad
J(s)=\sum_i\frac{s_i^2}{p_i}.
\]

Then

\[
\boxed{
\operatorname*{argmin}_{s\in\overline{\mathcal S}_q}D(P\Vert s)
=\operatorname*{argmin}_{s\in\overline{\mathcal S}_q}J(s)
=\operatorname*{argmin}_{s\in\overline{\mathcal S}_q}\chi^2(s\Vert P)
=\{s^*\}.
}
\]

Here D(P||s)=+infinity when any s_i=0, while

\[
\chi^2(s\Vert P):=\sum_i\frac{(s_i-p_i)^2}{p_i}=J(s)-1.
\]

**Orientation matters:** this is chi-square **of s relative to P**, with fixed denominators p_i. Reversing the arguments does not give this quadratic objective. The claim equates minimizers, not the optimal objective values. It is an exact reformulation of the shadow problem, not a second-order or mean–variance approximation of expected log wealth.

**Elementary proof with a quantitative remainder.** Set tau^*=1/c^* and d_i=s_i-s_i^*. Since sum_i d_i=0,

\[
\begin{aligned}
J(s)-J(s^*)
&=\sum_i\frac{d_i^2}{p_i}
 +2\sum_i\left(\frac{s_i^*}{p_i}-\tau^*\right)d_i\\
&\ge\sum_i\frac{d_i^2}{p_i}\ge0.
\end{aligned}
\]

On an uncapped coordinate the coefficient in the second sum is zero. On a capped coordinate it is nonpositive, as is d_i because s_i<=q_i=s_i^*. Thus every term in that sum is nonnegative. The positive-definite squared term proves uniqueness. Equality in the first inequality requires the competitor to keep every **strictly funded** cap saturated; ties have zero coefficient.

For example, P=(4/5,1/5), q=(3/5,3/5) gives s^*=(3/5,2/5), with chi-square(s^*||P)=1/4, whereas G^*=(4/5)log(4/3)+(1/5)log(1/2). These values are not equal.

**Exact quadratic-knapsack parameter map.** In the density coordinates z_i=s_i/p_i, the problem is

\[
\min_z\sum_i p_i z_i^2,
\qquad \sum_i p_i z_i=1,\qquad 0\le z_i\le q_i/p_i.
\]

Its unique solution is z_i^*=min(q_i/p_i,tau^*), and

\[
\sum_i\min(q_i,\tau^*p_i)=1.
\]

This is a diagonal strictly convex quadratic program with one equality and box bounds: a direct specialization of continuous quadratic knapsack, not just an analogy. In [L-LXY26] problem (P), set its weights to p_i, upper bounds to q_i/p_i, and equality right-hand side to 1. Its upper-bound-only formulation has the same positive optimizer here; SE-5's expansion still proves optimality on that larger feasible set. For a conventional half-quadratic formulation in s, set its Hessian diagonal to 2/p_i, linear term to zero, equality coefficients to one, and bounds to [0,q_i].

The quadratic solver returns the shadow; recover cash as

\[
c^*=\left(\max_i s_i^*/p_i\right)^{-1},\qquad
x_i^*=(p_i-c^*q_i)_+.
\]

The maximum equals tau^* because Q>1 forces at least one genuinely uncapped coordinate. There is no need to evaluate logarithms to obtain the portfolio. Specialized breakpoint/variable-fixing solvers are more appropriate than treating the displayed quadratic as an unstructured dense problem. Relevant antecedents are recorded in §19.6.

**v1.4 orientation cross-reference.** The parimutuel impact coefficient in §25.7 is chi-square(f^0||a), not this chi-square(s||P) projection. Its small parameter is inverse relative pool size, and its quadratic quantity is a growth-loss coefficient rather than a replacement optimizer for the nonlinear finite-pool model.

**Scope boundary: not a general replacement for GM-1 or SI-1.** Consider the fixed-marginal four-state problem of §10.1, with

\[
P=(21/50,9/50,7/25,3/25),\qquad
s(u)=(u,1/2-u,3/5-u,u-1/10),\quad 1/10<u<1/2.
\]

The strictly convex quadratic J(s(u)) has its minimum at u=29/100. But

\[
\left.\frac{d}{du}D(P\Vert s(u))\right|_{u=29/100}
=-\frac{38200}{119567}\ne0.
\]

The KL minimizer is instead the admissible root of the irreducible cubic in §10.1. Therefore the equality of quadratic and KL shadows already fails with **two coupled marginal constraints**, even for independent physical binary events. This new exact regression is in `verification/v1_2_checks.py`. It does not contradict the single-event coordinate-cap theorem.

**v1.3 structural extension.** BX-1 extends the simultaneous-minimizer argument to a two-sided bounded simplex. MJ-3 identifies a wider valid quadratic replacement on the **fixed-mass base** of a polymatroid shadow set. Neither result permits replacing KL by the positive quadratic on an arbitrary coupled set or on the whole downward polar, whose quadratic minimum is zero. The exact counterexample above is unchanged.

### 4.10 SE-6 — deterministic linear-time breakpoint identification [A, N; technique L]

Use the reciprocal cash variable tau=1/c, reserving lambda for the master's utility/budget normalizers. Let

\[
a_i=q_i/p_i,\qquad
H(\tau)=\sum_i\min(q_i,\tau p_i).
\]

The function is continuous, nondecreasing, concave and piecewise linear; H(0)=0 and its final plateau is Q>1. It has one root H(tau^*)=1, with tau^*>=1. Positive wagers correspond to a_i<tau^*; equality gives a zero wager.

**Prune while aggregating discarded contributions.** Maintain an undecided set U, residual target d>0, and slope b>=0. Initially U=Omega, d=1, b=0. On the surviving root interval the equation is

\[
b\tau+\sum_{i\in U}\min(q_i,\tau p_i)=d.
\]

Fixed capped coordinates have been subtracted from d; fixed uncapped coordinates contribute their probability mass to b. After pruning, this representation is required on the surviving search interval, **not as a global identity for arbitrary tau outside it**. All later undecided breakpoints lie within that interval.

Choose a breakpoint pivot t=q_t/p_t, partition U into L, E, H with a_i<t, a_i=t, a_i>t, and form their probability/quote sums. The residual at t has the same sign as

\[
\boxed{\mathcal R=p_t(Q_L+Q_E-d)+q_t(b+P_H).}
\]

If R<0, the root exceeds t: L union E is strictly capped, set d<-d-Q_L-Q_E and U<-H. If R>0, the root is below t: E union H is uncapped, set b<-b+P_E+P_H and U<-L. If R=0, return c=p_t/q_t. With no undecided coordinates, return c=b/d. The positive-root invariant gives b,d>0 in this last case. Do not evaluate a second sum over previously discarded entries.

```text
BREAKPOINT_FINISH(U, d):               # initially d=1, or d=1-Q_A after admissions
    b = 0
    while U is nonempty:
        choose a balanced pivot item (p_t,q_t), ordered by q_i/p_i
        partition U into L,E,H; accumulate Q_L,Q_E,P_E,P_H
        R = p_t*(Q_L+Q_E-d) + q_t*(b+P_H)
        if R < 0:
            d = d-Q_L-Q_E
            U = H
        elif R > 0:
            b = b+P_E+P_H
            U = L
        else:
            return p_t/q_t            # cash, not reciprocal cash
    return b/d
```

All ordering comparisons can use cross products because p_i>0. The residual test also avoids division. The final cash value requires division; constructing the shadow or evaluating growth uses further arithmetic/logarithms as appropriate.

**An exact median is sufficient but unnecessary.** A linear-time exact median removes at least half the undecided entries per round. A cheaper valid pivot is obtained by sorting disjoint full groups of five, taking each group median, and selecting the **exact median of those medians** with a deterministic linear-time selection routine. Up to an absolute rounding constant, at least 3|U|/10 entries are weakly on each side. Equality groups are discarded with the certified side, or solve the root, so duplicates do not spoil the bound. The small remainder group can be left outside pivot construction but remains in the partition.

The cost to find this pivot and partition is O(|U|); at most 7|U|/10+O(1) entries survive. Hence

\[
T(n)\le T(7n/10+O(1))+O(n)=O(n).
\]

The selection subroutine itself uses the standard groups-of-five recurrence T_sel(m)<=T_sel(ceil(m/5))+T_sel(7m/10+O(1))+O(m). Merely recursively taking approximate group medians without the exact selection step is not the guarantee used here. The selection principle is classical [L-BFPRT73], and linear-time quadratic-knapsack solvers are established [L-Kiwiel07].

With genuinely uniform random pivots the corresponding method has expected O(n) work, not deterministic worst-case O(n). The supplied benchmark uses a fixed-seed pseudorandom stream for reproducibility; those timings are not a probabilistic complexity proof.

These bounds include an O(n) input-validation/output pass and count unit-cost arithmetic/comparison operations. They are not linear bit-complexity bounds for arbitrary rational inputs and do not imply correct floating-point decisions. On an explicit unrestricted input list, reading inputs and producing a dense result already costs Omega(n), so O(n) is asymptotically optimal in this model. This says nothing about the best constant or fastest published implementation.

### 4.11 SE-7 — guarded immediate admission and its exact worst case [A, N]

**Cheap fast path.** Start from cash, not from an all-active support. With A the admitted set and U its complement, maintain

\[
N=1-P_A=\sum_{i\in U}p_i,\qquad D=1-Q_A,\qquad c_A=N/D.
\]

Initialize N=D=1. Scan U in any order. When p_i D>q_i N, admit i and immediately replace N by N-p_i and D by D-q_i. Otherwise retain i for possible reconsideration. Update the threshold within the same scan, not only at the next pass.

**Invariant and exact threshold excess.** If A is a subset of the true positive-stake set A^*, then

\[
\boxed{N-c^*D=\sum_{i\in A^*\setminus A}x_i^*,\qquad
c_A-c^*=\frac{\sum_{i\in A^*\setminus A}x_i^*}{D}\ge0.}
\]

This follows by subtracting p_i=c^*q_i+x_i^* over A from the unit budget. Thus p_i/q_i>c_A guarantees i belongs to A^*: admissions are irreversible. The admission test and p_i<=N give q_i<D. The final remaining coordinate cannot be admitted, since this would imply Q<1. Hence N,D remain positive, and

\[
c_{A\cup\{i\}}-c_A
=\frac{Nq_i-Dp_i}{D(D-q_i)}<0.
\]

All admitted ratios stay above the decreasing threshold. A **failed test does not certify inactivity**: subsequent admissions can make a previously rejected outcome profitable. Track the largest ratio among survivors during the scan. If it is at most the final N/D, every support inequality is satisfied and the current threshold is optimal. Otherwise rescan the survivors, subject to the guard below. An unfinished pass must have admitted something, so the unguarded process terminates finitely.

**Why shrinking candidates do not establish linear time.** For n>=3 define

\[
\delta_k=(2n)^{-k},\quad \tau_0=1,\quad
\tau_k=1+\sum_{j=1}^k\delta_j,
\]

\[
a_k=\tau_{k-1}-(n-k)\delta_k\quad(1\le k<n),\qquad
a_n=\tau_{n-1}+1.
\]

Use uniform probabilities p_i=1/n and quotes q_i=a_i/n, presented in reverse order a_n,...,a_1. All quotes lie in (0,1), and telescoping gives sum_i a_i=n+1, so Q=1+1/n. For k>=2,

\[
\tau_{k-2}<a_k<\tau_{k-1}.
\]

After a_1,...,a_k have been admitted, their sum is n-(n-k)tau_k, so D/N=tau_k. In the reverse input order, each pass reaches the only newly eligible entry last. Exactly one outcome is admitted in each of n-1 passes, and the unguarded inspection count is

\[
\boxed{n+(n-1)+\cdots+2=n(n+1)/2-1=\Theta(n^2).}
\]

The geometric spacing uses growing rational precision. An absence of this pattern in fixed-precision random tests does not refute the exact-arithmetic counterexample.

**Linear-work guard.** Fix beta>=0 independently of n, such as beta=4. Count cumulative candidate inspections. Before starting a scan that would exceed beta*n, switch permanently to BREAKPOINT_FINISH(U,D). Previously admitted coordinates have already contributed Q_A, so the remaining equation is

\[
\sum_{i\in U}\min(q_i,\tau p_i)=D.
\]

Its root is tau^*: at tau_A=D/N the left side is at most D, while all admitted breakpoints are below tau_A. The reduced final plateau is Q-Q_A>D, ensuring a unique positive crossing. The fallback never needs to reconsider admitted coordinates.

```text
GUARDED_KELLY(p,q,beta=4):             # positive p,q; sum p=1; sum q>1
    U = all input pairs
    N = D = 1
    visits = 0
    while visits + size(U) <= beta*n:
        visits += size(U)
        survivors = empty
        best = absent
        for (p_i,q_i) in U:
            if p_i*D > q_i*N:
                N -= p_i
                D -= q_i
            else:
                append (p_i,q_i) to survivors
                update best to the largest surviving p_i/q_i, by cross products
        U = survivors
        if best.p*D <= best.q*N:
            c = N/D
            return c, ((p_i-c*q_i)_+ for every original input i)
    c = BREAKPOINT_FINISH(U,D)
    return c, ((p_i-c*q_i)_+ for every original input i)
```

The positivity/strict-overround proof guarantees a survivor, so best is defined. A scan limit in **number of passes** is not this work budget. The total cost is at most O(beta*n) fast-path work, O(n) fallback, and O(n) output: deterministic worst-case O(n) for fixed beta. The reference implementation uses O(n) auxiliary storage. Setting beta=n, used only to exhibit the unguarded adversary, does not carry the linear guarantee.

The immediate-update/variable-fixing idea has substantial prior art, including Condat-style methods and quadratic knapsack [L-Condat16, L-SS26, L-LXY26]. The contribution recorded here is the explicit Kelly invariant, elementary certificate, and carefully guarded implementation. Neither a novel general optimization paradigm nor fastest-known status is claimed. The benchmark supports a promising fast path, not a universal ranking.

### 4.12 Implementation boundary and downstream use

A rational implementation can perform exact cross-product comparisons and return exact cash and stakes. Rational bit lengths and arithmetic costs still matter. Floating-point cross products can overflow, underflow, or lose the sign near a tie; subtracting nearly equal masses can also corrupt N or D. Long-double accumulation and small residuals in the C++ prototype are useful diagnostics, not certified signs. Production use needs input normalization conventions, overflow-safe comparisons, and either exact/interval fallbacks or an explicitly approximate support policy. Do not silently discard a near-tied state or clip a negative denominator.

For a **correctly normalized feasible** floating portfolio, GM-2's all-security score bound can give a growth certificate after numerical errors are enclosed. Alternatively, certified primal and shadow-feasible dual values provide a gap. Neither certificate is supplied merely by agreement with a floating sorted reference. The exact Python tests, the floating benchmark, and the complexity proof remain separate evidence.

In independent strict-overround singles, SP-1 permits applying these algorithms independently to each original book. Eventwise supports and isolated thresholds can therefore be precomputed in O(sum_l n_l) arithmetic operations. This does **not** compute the simultaneous cash or positive stakes in linear time; those remain the coupled problems of §§8–10. No analogous O(n) result for the laminar tree solver or general crossing markets follows from this single-event corollary.

The historical/expository note and a compact statement of SE-5/SE-6 can naturally accompany the standalone shadow-information exposition. Keep implementation details, adversarial cases and benchmarks in the focused algorithm note/package rather than expanding the existing wagering manuscripts by default.

<a id="sec-general"></a>
## 5. General markets, certificates, and screening

**Sources:** S1 §5.6; S2 §§3–5; S5 §10.1; conversation. General duality is established background; Cover's update and certificate have a specific verified antecedent.

### 5.1 GM-1 — finite-menu shadow duality [A, L]

For the model in §2.1,

\[
\max_W E_P\log W
=\min_{s\in\mathcal S}\mathfrak D(P\Vert s),\qquad
s_i^*=p_i/W_i^*.
\]

**Proof.** The Jensen bound in §4.2 applies unchanged. At the log optimum, the directional derivative toward every pure security gives

\[
\sum_i \frac{p_i a_j(i)}{W_i^*}\le1.
\]

Thus \(s^*\in\mathcal S\), and equality of the objectives follows from \(s_i^*W_i^*=p_i\). Compactness, cash, and positive physical probabilities guarantee existence and positive optimal wealth. Strict concavity in wealth and strict convexity of the dual give uniqueness of those two vectors.

For any primal/dual candidates,

\[
\mathfrak D(P\Vert s)-E_P\log W
=D\left(P\middle\Vert\frac{s\odot W}{\langle s,W\rangle}\right)
-\log\langle s,W\rangle.
\]

This is the common proof/certificate behind the market-specific constructions. The general numeraire/RIPr framework, including subprobabilities and power utilities, is treated by Larsson–Ramdas–Ruf [L-RIPr]. Do not claim abstract duality as a new theorem.

### 5.2 GM-2 — Cover's update and stopping theorem [A, L]

For a budget-feasible portfolio \(x\), define

\[
v_j=E_P[a_j/W_x],\qquad L=\max_jv_j.
\]

Since \(\sum_jx_jv_j=1\), \(L\ge1\). The dual candidate \(\hat s_i=p_i/(LW_i)\) is feasible and proves

\[
0\le G^*-G(W)\le\log L.
\]

The multiplicative update

\[
x_j^+=x_jv_j
\]

preserves the simplex and satisfies

\[
G(x^+)-G(x)\ge D(x^+\Vert x)\ge0.
\]

These are directly anticipated by Cover (1984), especially his update, improvement theorem, and Theorem 4 stopping bound [L-Cover84]. Initial zero weights remain zero; either initialize every candidate security positively or add a pricing/column-generation step. A proof of monotonicity is not a uniform fast convergence rate.

For a restricted solve, an omitted security with \(v_j>1\) gives an improving direction. If all omitted scores are at most one, the restricted solution is globally optimal. Computing the most violated constraint can itself be difficult for an exponentially large menu.

### 5.3 GM-3 — relative Bregman screening [A]

Let \(F(s)=\mathfrak D(P\Vert s)\), \(\delta=\log L\), and \(\hat s=p/(LW)\). Convex optimality at \(s^*\) gives

\[
B_F(\hat s,s^*)
=\sum_i p_i\phi(\hat s_i/s_i^*)
\le F(\hat s)-F(s^*)\le\delta,
\qquad \phi(z)=z-1-\log z.
\]

This is the precise relative negative-log/Itakura–Saito-type bound. Let \(z_-(u)\le1\le z_+(u)\) solve \(\phi(z)=u\). Then

\[
\frac{\hat s_i}{z_+(\delta/p_i)}\le s_i^*
\le\frac{\hat s_i}{z_-(\delta/p_i)}.
\]

Take \(U_i\) to be a certified upper bound for \(s_i^*\), at least \(\hat s_i\), obtained from these intervals and known price caps. Along the segment between \(s^*\) and \(\hat s\), \(\nabla^2F\succeq\operatorname{diag}(p_i/U_i^2)\). Hence

\[
|\langle a,\hat s-s^*\rangle|
\le\sqrt{2\delta\sum_i a_i^2 U_i^2/p_i}.
\]

For an event indicator use \(a=\mathbf1_E\). If its estimated shadow mass plus this bound is strictly below \(q_E\), every optimal portfolio has zero stake in that event. Summing the individual upper intervals provides another safe, sometimes different, bound.

The old bound \(\sqrt{2\delta\sum_{i\in E}1/p_i}\) follows from the crude \(U_i=1\). Locally, \(U_i\approx s_i^*=p_i/W_i^*\), giving the favorable scale \(\sum_{i\in E}p_i/(W_i^*)^2\). The latter contains unknown optimal wealth and is not by itself a computable certificate. Rare-state improvement is not unconditional.

### 5.4 Security-wise dual-error decomposition [A]

For any optimal allocation \(x^*\), let, on a funded security,

\[
\nu_{j,i}^*=s_i^*a_j(i),\quad
m_j(s)=\langle s,a_j\rangle,\quad
\nu_{j,i}(s)=s_i a_j(i)/m_j(s).
\]

The \(\nu_j^*\) and \(\nu_j(s)\) are probability vectors on the security's support. Because \(p_i=s_i^*\sum_jx_j^*a_j(i)\),

\[
F(s)-F(s^*)=
\sum_{j:x_j^*>0}x_j^*\left[D(\nu_j^*\Vert\nu_j(s))-\log m_j(s)\right].
\]

Each summand is nonnegative. This can be more informative than a global bound, but exact literature precedence remains open.

### 5.5 Coarsening [A]

Two states with identical payoffs under every offered security can be merged before solving, adding their physical probabilities. This exact payoff-profile reduction works for every portfolio.

A partition on which only the **optimal** wealth is constant gives an a posteriori sufficient statistic for \((P,s^*)\). Those are different reduction mechanisms. For \(k\) laminar events there are at most \(k+1\) nonempty membership-profile atoms; arbitrary crossing indicators can create up to \(2^k\).

**v1.5 specialization:** §26.2 uses the exact restricted payoff statistic S cap A for fixed-dividend top-k wagers. Sections 26.3–26.4 give the additional marginal/product structure needed to construct its cells and price omitted horses efficiently; generic coarsening alone supplies neither oracle.

<a id="sec-statistical"></a>
## 6. Model error, signals, robust Kelly, and vig

**Sources:** conversation; S5 §§8, 10.2–10.3. These are applications of shadow duality, convex decision theory, and envelope arguments; novelty must be considered separately.

### 6.1 ST-1 — universal wrong-belief identity [A]

Fix the market, and let \(W_P\), \(s_P=P/W_P\) denote its log optima for a strictly positive law \(P\). Define

\[
\mathcal R(P,\hat P)=E_P\log(W_P/W_{\hat P}).
\]

Then

\[
\boxed{\mathcal R(P,\hat P)
=D(P\Vert\hat P)-\left[\mathfrak D(P\Vert s_{\hat P})-
\mathfrak D(P\Vert s_P)\right].}
\]

**Proof:** substitute \(W_P=P/s_P\), \(W_{\hat P}=\hat P/s_{\hat P}\) and expand the logarithm. The bracket is nonnegative by dual optimality. Primal optimality supplies the other inequality:

\[
0\le\mathcal R(P,\hat P)\le D(P\Vert\hat P).
\]

The market must be the same for both distributions. A model that changes the offered prices, constraints, or available contracts is not covered by this comparison.

### 6.2 ST-2 — same-support coarsened identity [A]

In one overround event, suppose \(P\) and \(\hat P\) select exactly the same positive-stake set \(A\). Then

\[
\boxed{\mathcal R(P,\hat P)=D(P^A\Vert\hat P^A).}
\]

Indeed, on active outcomes the two wealths are \(p_i/q_i\), \(\hat p_i/q_i\), and on the inactive block they are \(P_B/(1-Q_A)\), \(\hat P_B/(1-Q_A)\). Thus

\[
\mathcal R=D(P\Vert\hat P)
-P_BD(P(\cdot\mid B)\Vert\hat P(\cdot\mid B)).
\]

Only the aggregate inactive probability matters economically **while both supports stay fixed**. A change within the inactive block can cross an activation threshold; the hypothesis is substantive.

If the supports differ, with true support \(A\) and model support \(T\),

\[
\mathcal R=D(P^A\Vert Q^A)-D(P^T\Vert Q^T)+D(P^T\Vert\hat P^T).
\]

The first difference is not necessarily nonnegative, because \(P^T\) might fail the implementability constraints for the true distribution. For a genuinely nonnegative support/allocation split, let \(V_T(P)\) be the true optimum restricted to tickets in \(T\), then use

\[
\mathcal R=[V(P)-V_T(P)]+[V_T(P)-E_P\log W_{\hat P}].
\]

### 6.3 Independent-singles version and proper scores [A]

For product laws \(P=\bigotimes p_\ell\), \(\hat P=\bigotimes\hat p_\ell\), ST-1 yields

\[
\mathcal R=\sum_\ell D(p_\ell\Vert\hat p_\ell)-\Delta_{\rm shadow},
\quad \Delta_{\rm shadow}\ge0.
\]

If both models have the same eventwise support, coarsen each inactive block. Write the resulting laws as \(\bar P\), \(\bar{\hat P}\). On the common restricted market,

\[
\mathcal R=\sum_\ell D(\bar p_\ell\Vert\bar{\hat p}_\ell)
-\left[\mathfrak D(\bar P\Vert\bar s_{\hat P})-
\mathfrak D(\bar P\Vert\bar s_P)\right],
\]

so

\[
0\le\mathcal R\le\sum_\ell D(\bar p_\ell\Vert\bar{\hat p}_\ell).
\]

Unlike the single-event case, the coarsened shadow generally depends on the model, so equality with the coarsened KL sum need not hold. Models agreeing on all active probabilities and all inactive total probabilities, with common supports, generate the same optimal singles wealth and, in the strict-overround model, the same portfolio.

Let \(V(P)=\max_W E_P\log W\). It is convex as a supremum of linear functions of \(P\). At positive \(P\), unique optimal wealth gives the simplex gradient represented by \(\log W_P\). Hence

\[
\mathcal R(P,\hat P)=V(P)-V(\hat P)
-\langle\log W_{\hat P},P-\hat P\rangle.
\]

The market score \(S(\hat P,i)=\log W_{\hat P,i}\) is proper, generally not strictly proper. This is an application of the decision-theoretic scoring-rule/Bregman frameworks of Grünwald–Dawid and Gneiting–Raftery [L-GD04, L-GR07]. Coarsened log-loss is its local fixed-support form, not a universal replacement for full forecasting scores in other decisions or markets.

### 6.4 Signals and robust Kelly [A/AC]

For a pre-bet signal \(Z\), fixed market, posterior laws \(P_z\), and prior \(P=E P_Z\),

\[
\Delta=E_ZV(P_Z)-V(P),\qquad 0\le\Delta\le I(X;Z),
\]

and

\[
I(X;Z)-\Delta=E_Z[\mathfrak D(P_Z\Vert s_P)-\mathfrak D(P_Z\Vert s_{P_Z})].
\]

The proof holds for arbitrary finite menus with the common dual set; take positive posteriors for the simple finite-divergence statement. In a single event with \(Q\le1\), the shadow is always \(q\), so equality holds. In overround, genuine information can have no betting value: \(q=(.6,.6)\) and equiprobable posteriors \((.55,.45)\), \((.45,.55)\) always select cash.

**Additional fixed-support consequence:** if all posteriors and the prior select the same \(A\), then \(\Delta=I(T_A(X);Z)\), where \(T_A\) is the active/inactive coarsening. This follows directly by averaging the coarsened KL formula.

For a compact convex ambiguity set \(\mathcal P\) uniformly bounded away from zero and a fixed overround single-event market, finite-dimensional minimax gives

\[
V_{\rm rob}=\min_{p\in\mathcal P,\ s\in\mathcal S_q}D(p\Vert s).
\]

Thus

\[
V_{\rm rob}>0\iff\mathcal P\cap\mathcal S_q=\varnothing.
\]

One can justify minimax by restricting to a compact positive-wealth region containing all relevant optima: uniform physical positivity makes the zero-wealth boundary uniformly unattractive, while cash supplies a finite baseline. These compactness/positivity assumptions are part of the theorem. An optimizing \(p\) should be accompanied by a saddle-point argument when extracting a robust portfolio.

### 6.5 ST-3 — proportional vig and general price sensitivity [A]

Let \(q_i(t)=t w_i\), where \(w_i>0\), \(\sum_iw_i=1\), and \(t>1\). Set \(r_i=p_i/w_i\) and \(h(t)=tc(t)\). Then

\[
\sum_i\min(w_i,p_i/h(t))=1/t,
\qquad A(t)=\{i:r_i>h(t)\}.
\]

The threshold \(h(t)\) increases with \(t\), so supports can only shrink. The candidate exit times are

\[
t_j=\left[\sum_i\min(w_i,p_i/r_j)\right]^{-1}.
\]

Retain times in the chosen overround path; tied ratios exit together. The formula can also give values at/below the fair boundary, which are not interior overround breakpoints.

Within a support cell,

\[
c(t)=\frac{P_B}{1-tw_A},\qquad
G^*(t)=\sum_{i\in A}p_i\log\frac{p_i}{tw_i}
+P_B\log\frac{P_B}{1-tw_A}.
\]

Differentiation gives

\[
\boxed{\frac{dG^*}{dt}=-\frac{1-c(t)}t,\qquad
\frac{dG^*}{d\log t}=-(1-c(t)).}
\]

Also

\[
\frac{d^2G^*}{dt^2}=\frac{P_A}{t^2}
+\frac{P_Bw_A^2}{(1-tw_A)^2}\ge0.
\]

Cash and the first derivative fit continuously at overround support transitions. Therefore \(G^*\) is decreasing, convex, and \(C^1\) on \(t>1\), piecewise analytic, but generally not \(C^2\). Do not assert smoothness across \(t=1\), where fair-market allocation degeneracy can create a derivative change.

For a smooth arbitrary quote path in a regime where the envelope derivative is justified,

\[
\frac{dG^*}{dt}=-\sum_i x_i^*(t)\frac{d\log q_i(t)}{dt}.
\]

Thus the derivative with respect to an individual **log price** is \(-x_i^*\). This is an envelope-theorem application, not a new generic sensitivity principle. Componentwise increasing prices lower the wealth delivered by any fixed dollar allocation and cannot increase optimal growth. This is statewise dominance, not necessarily literal inclusion of the exact wealth polytopes. Support nesting need not survive nonproportional changes.

### 6.6 ST-4 — price comparative statics for every finite menu [A]

**Provenance:** proposed in the v1.1 Claude review; audited and sharpened here. These are applications of log-sum-exp convexity and the envelope/subgradient principle, not a claim of a new general convexity theorem. See [L-BV04].

Keep fixed nonnegative payoff-unit vectors \(b_j(i)\), fixed physical law \(P>0\), and cash price/payoff one. Let \(q_j=e^{u_j}>0\) be the price of risky security j. Unit-budget **dollar** stakes lie in the same simplex for every u, and

\[
W_i(c,x;u)=c+\sum_j x_j b_j(i)e^{-u_j},\qquad
\mathcal G(u)=\max_{c,x\ge0,\ c+\sum x_j=1}E_P\log W(c,x;u).
\]

For fixed dollars, each state log wealth is log-sum-exp of affine functions of u (zero terms are omitted). A portfolio with zero payoff in any positive-probability state has value minus infinity for every finite u and can be ignored. Taking the expectation and pointwise supremum proves that **\(\mathcal G\) is finite, jointly convex, and coordinatewise nonincreasing**.

For an optimal dollar vector \(x\), the derivative of its fixed-allocation value is

\[
\partial_{u_j}E_P\log W=-x_jE_P[a_j/W]=-x_j,
\qquad a_j=b_j/q_j.
\]

The last equality uses funded tightness when \(x_j>0\); both sides are zero otherwise. The identity \(\partial_{u_j}\mathcal G=-x_j\) is for the stated cash-plus-long-only-budget-simplex model. Additional binding stake limits or other portfolio constraints can change the marginal scores and require a separate envelope formula. Therefore \(-x\) is a subgradient of \(\mathcal G\). In fact

\[
\boxed{\partial\mathcal G(u)=\{-x_{\rm risky}:(c,x)\text{ is optimal at }u\}.}
\]

For completeness, optimal allocations form a compact convex set and all have the same positive wealth. Near a fixed u, maximizers remain uniformly away from zero state wealth: cash gives value zero, whereas positive state probabilities and uniformly bounded payoffs make any vanishing state wealth uniformly unattractive. The usual maximum directional-derivative argument is therefore applicable locally. It gives the convex hull of fixed-portfolio gradients; here that image is already convex. Consequently unique allocation implies differentiability; at degeneracies use the subgradient statement, not a selected allocation's purported unique derivative.

The subgradient inequality and its monotonicity give

\[
\mathcal G(v)\ge\mathcal G(u)-x(u)\cdot(v-u),
\qquad
\boxed{[x(v)-x(u)]\cdot(v-u)\le0.}
\]

These hold for any selections of optimal allocations at the two distinct price vectors.

**Own-price monotonicity.** If only u_j increases, its optimal dollar stake cannot increase. At a smooth point \(\partial x_j/\partial u_j\le0\). This is a dollar-expenditure statement; payoff-unit demand is \(x_j/q_j\), a different variable.

**Uniform risky-ticket scaling.** Put \(q_j(t)=tq_j^0\) for every risky ticket, leaving cash unchanged. For \(v=\log t\),

\[
\boxed{\frac{d}{dv}\mathcal G(u^0+v\mathbf1)=-(1-c^*)}
\]

whenever differentiable. The subgradient is the set of negatives of optimal total risky stakes. Convexity makes total risky stake nonincreasing in t, including the appropriate set-valued comparison at distinct parameter values. Cash is nondecreasing. Growth is convex in log t and also convex in t: a convex nonincreasing function composed with the concave log function is convex. On a twice differentiable interval, if \(B(v)=1-c(v)\),

\[
\frac{d^2G^*(t)}{dt^2}=\frac{B(v)-B'(v)}{t^2}\ge0.
\]

This does **not** assert nested individual supports in a general menu. The stronger nesting result in §6.5 is a single-event result.

**Joint convexity in ordinary quotes as well.** Since \(\mathcal G\) is convex and coordinatewise nonincreasing, \(q\mapsto\mathcal G(\log q)\) is convex on the positive orthant by the same composition inequality. Its smooth derivative is \(-x_j/q_j\).

**Weighted price paths and parlay convention.** For \(q_j(t)=q_j^0t^{d_j}\),

\[
\frac{dG^*}{d\log t}=-\sum_jd_jx_j^*,
\]

and the weighted exposure \(\sum_jd_jx_j^*\) is nonincreasing along that one-dimensional path. Scaling every underlying leg in a multiplicatively priced parlay menu gives \(d_j=\) ticket length. It does not give uniform scaling of ticket quotes. Thus no unweighted total-stake monotonicity is asserted for that distinct path solely from this argument.

**Reciprocity and curvature.** On any region where \(\mathcal G\in C^2\),

\[
\boxed{D_ux=-\nabla_u^2\mathcal G\preceq0,\qquad
\frac{\partial x_j}{\partial u_k}=\frac{\partial x_k}{\partial u_j}.}
\]

The matrix is negative semidefinite, not necessarily definite. Inactive positions, redundant contracts, and symmetries can create null directions. Nonsmooth support changes require subgradients instead of this Hessian formula.

**Signs beyond the diagonal.** In a single-event strict-overround support cell, distinct active outcomes satisfy

\[
\frac{\partial x_i}{\partial\log q_j}
=-\frac{c q_iq_j}{1-Q_A}<0.
\]

Across independent events, nonnegative cross effects in dollars are **conjectured**, not proved. Economic labels such as substitutes/complements can depend on whether demand means dollars or payoff units; state the actual derivative and convention. Numerical evidence is recorded in §17.7.

**An exact local reduction of the cross-sign conjecture.** On a fixed strict-overround singles support, index active contracts by j, let \(D_j=\mathbf1_{\{X_\ell=i\}}\), and set

\[
Z_j=D_j-q_j,\quad W=1+Z\cdot g,\quad x=q\odot g,\quad
M=E_P[ZZ^T/W^2].
\]

The coarsened independent full-product model with an inactive outcome in each event makes these centered additive payoffs linearly independent, so \(M\succ0\). Differentiating \(E[Z/W]=0\) gives

\[
\boxed{D_ux=\operatorname{diag}(x)-xx^T-
\operatorname{diag}(q)M^{-1}\operatorname{diag}(q).}
\]

Indeed \(E[Z/W^2]=-Mg\), and the derivative of g with respect to q_k is \(-M^{-1}e_k-g_kg\). For distinct events j,k, the conjectured sign is exactly

\[
(M^{-1})_{jk}+g_jg_k\le0.
\]

This identity is an audited derivative formula, not a proof of that inverse-matrix inequality. It gives a precise next target and an independent way to evaluate comparative statics without noisy price differencing.

### 6.7 ST-5 — model regret on a common subalgebra support cell [A]

**Provenance:** v1.1 Claude review; the claim about the full-state shadow correction is corrected here.

Fix prices and suppose both P and \(\hat P\) have globally optimal representations funded on the same support J. Assume its payoff span equals the functions constant on a partition \(\mathcal C\), as in AL-1. The binding equations determine the same positive **cell** Arrow prices \(\pi_C\) for both laws, independent of their masses. They can be subprobability prices when cash is not tight. Then

\[
W_P(i)=\frac{P_C}{\pi_C},\quad
W_{\hat P}(i)=\frac{\hat P_C}{\pi_C}\quad(i\in C),
\]

and direct subtraction yields

\[
\boxed{\mathcal R(P,\hat P)=D(P_{\mathcal C}\Vert\hat P_{\mathcal C}).}
\]

The full state shadows are generally **different**:

\[
s_P(i)=\pi_C P(i\mid C),\qquad
s_{\hat P}(i)=\pi_C\hat P(i\mid C).
\]

Thus the correction from ST-1 is

\[
\boxed{\Delta_{\rm shadow}^{\rm full}
=\sum_{C\in\mathcal C}P_C
 D(P(\cdot\mid C)\Vert\hat P(\cdot\mid C)).}
\]

Only the **coarsened** correction vanishes, because both cell shadows are \(\pi\). The full correction is zero iff the two conditional laws agree in every cell (positive P_C). This is exactly the information discarded by the market-specific partition.

A regression example is \(q=(.4,.7,.7)\), \(P=(.5,.3,.2)\), \(\hat P=(.5,.25,.25)\). Both bet only on state 1, have the same wealth \((1.25,5/6,5/6)\), and incur zero model regret. Nevertheless the full shadow correction equals the positive full KL, about 0.0100677567753444.

For a fixed-price signal model, if the **prior and every posterior** lie in this same support/algebra cell, averaging the value \(\sum_C P_C\log(P_C/\pi_C)\) gives

\[
\boxed{\Delta=I(T_{\mathcal C}(X);Z).}
\]

The common-support condition includes global feasibility and inactive inequalities; a generic collection of posteriors must not be assumed to satisfy it merely because one selected support spans an algebra.

Applications include single-event coarsening, appropriate laminar common-support cells, and the complete multiplicatively priced parlay market on common eventwise active/inactive cells. For independent true and model laws with the same event supports,

\[
\mathcal R_{\rm singles}\le\sum_\ell
D(\bar p_\ell\Vert\bar{\hat p}_\ell)
=\mathcal R_{\rm parlay}.
\]

This is a model-specific comparison, **not** a theorem that regret always increases whenever any arbitrary market is enlarged. In the binary example of §17.3 the parlay regret is 0.146741008039898, whereas the singles regret is 0.10905916703595606.


<a id="sec-support"></a>
## 7. Independent-event support and canonical cash

**Sources:** S1 §§2–4; S3 §§1–2; S5 §9.4. Repairs to the original support paper have been checked against its primary text.

### 7.1 SP-1 — strict-overround support theorem [A]

Assume independent finite full-support events, \(Q_\ell=\sum_iq_{\ell i}>1\), and an attained optimum for differentiable strictly increasing strictly concave \(U\), with positive wealth in every product state.

No event can have all payoff increments positive: reducing all its increments by \(\epsilon\) and adding \(Q_\ell\epsilon\) to cash raises every state's wealth by \((Q_\ell-1)\epsilon>0\). Thus each event has a zero increment. The all-inactive product state then forces \(c>0\).

At the **unrestricted** optimum, with \(R_\ell=c+\sum_{k\ne\ell}g_{k,X_k}\),

\[
\lambda=E U'(W),\quad
p_{\ell i}E_{-\ell}U'(R_\ell+g_{\ell i})=\lambda q_{\ell i}
\quad(i\in A_\ell),
\]

and inactive scores are at most \(\lambda q_{\ell i}\). Define \(K_\ell=E_{-\ell}U'(R_\ell)\). Conditioning cash stationarity on event \(\ell\) gives

\[
\lambda(1-Q_{\ell A})=P_{\ell B}K_\ell.
\]

Thus

\[
\theta_\ell=\frac{\lambda}{K_\ell}
=\frac{P_{\ell B}}{1-Q_{\ell A}},\qquad
A_\ell=\{i:p_{\ell i}/q_{\ell i}>\theta_\ell\}.
\]

The active inequality is strict because increasing a positive increment strictly decreases marginal utility. The inactive inequality is weak, including ties. Equivalently, \(\theta_\ell\) is the unique root

\[
\sum_i\min(q_{\ell i},p_{\ell i}/\theta_\ell)=1.
\]

It equals isolated-event log-optimal cash, **not simultaneous portfolio cash**. By SE-6/SE-7, all eventwise thresholds and supports can be precomputed in O(sum_l n_l) arithmetic operations on explicit books; no bound of that kind for the coupled optimal stakes follows.

Strict concavity gives unique wealth. Comparing product states differing in one event shows any two representations differ by eventwise constants. Each optimal representation has zero minimum in every event, so those constants vanish. Hence the entire strict-overround optimal portfolio is unique, even with threshold ties.

For existence, \(U'(0+)=\infty\) is sufficient: maximize the upper-semicontinuous extension on the closed compact budget simplex, then mix toward cash to exclude a zero-wealth optimum. Otherwise state the theorem conditional on admissible attainment.

### 7.2 SP-2 — cheapest constant-payoff baseline [A]

For arbitrary positive book prices, let

\[
\rho=\min(1,Q_1,\ldots,Q_m).
\]

Every additive wealth has a unique canonical representation

\[
W=b+\sum_\ell h_{\ell,X_\ell},\quad
b=\min_\omega W(\omega),\quad
h_{\ell i}\ge0,\quad\min_i h_{\ell i}=0.
\]

The cheapest cost of this representation is

\[
\rho b+\sum_{\ell i}q_{\ell i}h_{\ell i}.
\]

To see this, subtract each event's minimum increment from that event and buy the resulting constant wealth through a cheapest complete book or cash. At an increasing-utility optimum the cost is exactly one; otherwise buy more baseline with the savings.

When \(b>0\), the same stationarity decomposition gives

\[
\lambda(\rho-Q_{\ell A})=P_{\ell B}K_\ell.
\]

For \(Q_\ell>\rho\), solve

\[
\sum_i\min(q_{\ell i},p_{\ell i}/\theta_\ell)=\rho.
\]

For \(Q_\ell=\rho\), choose \(\theta_\ell=\min_i p_{\ell i}/q_{\ell i}\), not an arbitrary point on the normalization equation's plateau. The canonical support is \(r_{\ell i}>\theta_\ell\).

The canonical wealth representation is unique under strict concavity. Original allocations can distribute \(b\) among all cheapest baseline sources. With \(b>0\), original allocations are unique precisely when the cheapest baseline source is unique, ignoring exact duplicate securities. The associated utility shadow has total mass \(\rho\), not necessarily one.

### 7.3 Ranking, support cells, CARA, and endowment [A/AC]

The event response \(F_\ell(t)=E_{-\ell}U'(R_\ell+t)\) is strictly decreasing. Hence payoff increments are ordered by edge ratio. If \(0<\alpha\le -U''/U'\le\beta\) across the attained range,

\[
\frac1\beta\log(r_{\ell i}/\theta_\ell)
\le h_{\ell i}\le
\frac1\alpha\log(r_{\ell i}/\theta_\ell)
\]

for a positive top-up. Fixed-price support cells are polyhedral in probabilities, since

\[
(\rho-Q_A)p_i-q_iP_B>0
\]

characterizes active outcomes, with the corresponding weak inactive inequalities.

For CARA \(U(w)=-e^{-aw}\), canonical interior stationarity yields

\[
h_{\ell i}=a^{-1}[\log(r_{\ell i}/\theta_\ell)]_+,\quad
H=\sum_{\ell i}q_{\ell i}[\log(r_{\ell i}/\theta_\ell)]_+,\quad
b=(1-H/a)/\rho.
\]

An attained optimum with strictly positive wealth exists iff \(a>H\) in this canonical model. At \(a=H\), these formulas have zero baseline and may be optimal on the **closed** nonnegative-wealth domain. At \(a<H\), they are infeasible and a constrained boundary problem remains. CARA is not in the Inada-at-zero class.

An independent additive endowment can be included in the background random wealth **provided positive cash/baseline stationarity is retained**. It can otherwise permit zero investment cash while terminal wealth stays positive; do not transfer the threshold theorem without checking that change.

The weakest useful independence substitute is equality of the conditional background-wealth law across outcomes of the tested event. That condition can depend on the candidate optimum and is not a general theorem for arbitrary correlated events.

<a id="sec-singles"></a>
## 8. Independent singles: duals and transforms

**Sources:** S1 §6; S2 §8; S3 §§1–4; S5 §§9.2, 10.5. Support invariance and Laplace separation preceded the newer entropy interpretation in this project.

### 8.1 SI-1 — original capped dual and coarsened fixed-marginal dual [A]

In the original singles market, GM-1 gives

\[
G^*_{\rm sing}=\min_{s>0:\ \sum s\le1,\ s_\ell(i)\le q_{\ell i}}
\mathfrak D(P\Vert s).
\]

Under strict overround, optimal cash is positive and \(s^*\) is a probability. Its active marginals bind.

Now compute the isolated supports \(A_\ell\), and merge the inactive states into state 0:

\[
p_{\ell0}=P_{\ell B}>0,\quad
\bar q_{\ell0}=1-Q_{\ell A}>0,\quad
g_{\ell0}=0,
\]

with \(\bar q_{\ell i}=q_{\ell i}\) on active states. The **coarsened** price vector sums to one. Its state 0 is not a newly offered outcome wager.

For the coarsened physical product law \(\bar P\), the optimal joint shadow has exact marginals \(s_\ell^*=\bar q_\ell\). Therefore

\[
\boxed{G^*_{\rm sing}
=\min_{s>0:\ s_\ell=\bar q_\ell\ \forall\ell}
D(\bar P\Vert s).}
\]

**Justification of equality:** every coupling with those marginals prices any supported singles wealth at exactly its dollar cost, so Jensen supplies an upper bound. The actual optimum's shadow \(\bar P/W^*\) has the required marginals by cash stationarity and the active equations, so equality is attained. One need not assume that every coupling's likelihood ratio is additively implementable.

This is not a replacement of the original capped constraints by equalities for arbitrary proposed supports. It uses the already justified optimal support. An event with no active wagers can be removed.

### 8.2 Mixture primal and parlay benchmark [A]

Set \(Q_0=\bigotimes_\ell\bar q_\ell\). For every supported singles portfolio, \(E_{Q_0}W=1\), so \(R=Q_0W\) is a probability and

\[
G(W)=D(\bar P\Vert Q_0)-D(\bar P\Vert R).
\]

Writing \(x_{\ell i}=q_{\ell i}g_{\ell i}\),

\[
R=cQ_0+\sum_{\ell,i\in A_\ell}x_{\ell i}Q_0(\cdot\mid X_\ell=i).
\]

Thus supported singles correspond to a particular finite mixture family, not the whole simplex. The full correctly priced parlay optimum has value

\[
G^*_{\rm par}=D(\bar P\Vert Q_0)=\sum_\ell D(\bar p_\ell\Vert\bar q_\ell).
\]

Consequently,

\[
G^*_{\rm par}-G^*_{\rm sing}
=\min_{R\text{ in the singles mixture family}}D(\bar P\Vert R).
\]

Keep \(Q_0\), the product of the isolated/coarsened fair laws, distinct from the generally dependent **singles-optimal** shadow \(s^*=\bar P/W^*\).

### 8.3 SI-2 — reciprocal-Stieltjes geometry and stake bounds [A]

Let \(Y_{-\ell}=\sum_{k\ne\ell}g_{k,X_k}\) and

\[
H_\ell(z)=E_{-\ell}\frac1{z+Y_{-\ell}},\qquad h_\ell=1/H_\ell.
\]

At the optimum, Euler's identity for log utility makes the budget multiplier one. Hence

\[
H_\ell(c^*)=1/\theta_\ell,\qquad
H_\ell(c^*+g_{\ell i}^*)=1/r_{\ell i}.
\]

Because the all-other-inactive event has positive probability, \(H_\ell\) decreases continuously from infinity to zero. Thus

\[
g_{\ell i}^*=H_\ell^{-1}(1/r_{\ell i})-H_\ell^{-1}(1/\theta_\ell).
\]

For \(Z=(z+Y_{-\ell})^{-1}\),

\[
h_\ell'(z)=\frac{EZ^2}{(EZ)^2}\ge1,
\qquad
h_\ell''(z)=\frac{2[(EZ^2)^2-(EZ)(EZ^3)]}{(EZ)^3}\le0.
\]

The second inequality is Cauchy–Schwarz. Thus \(h_\ell^{-1}\) is increasing, convex, and 1-Lipschitz, giving

\[
0<g_{\ell i}^*\le r_{\ell i}-\theta_\ell.
\]

The deficit is exactly

\[
(r_{\ell i}-\theta_\ell)-g_{\ell i}^*
=\int_{c^*}^{c^*+g_{\ell i}^*}
\frac{\operatorname{Var}[(z+Y_{-\ell})^{-1}]}{(E[(z+Y_{-\ell})^{-1}])^2}\,dz.
\]

It is strict if other events produce nonconstant background wealth. Differences between active increments are at most the corresponding differences of ratios. Convexity of the inverse shows that the attenuation ratio \(g_i/(r_i-\theta)\) is nondecreasing in \(r_i\). It need not be common across outcomes.

Cash bounds include

\[
\max\left(0,1-\sum_{\ell i\in A_\ell}(p_{\ell i}-\theta_\ell q_{\ell i})\right)
\le c^*\le\min_\ell\theta_\ell,
\]

and the strictly positive bound

\[
\boxed{c^*\ge\max_\ell\left(\theta_\ell\prod_{k\ne\ell}p_{k0}\right).}
\]

These may be exponentially small in the number of events. They do not imply uniformly well-conditioned computation.

### 8.4 Laplace oracle and Hessian-vector products [A]

Let \(F_\ell(t)=p_{\ell0}+\sum_{i\in A_\ell}p_{\ell i}e^{-tg_{\ell i}}\). Then

\[
G=\int_0^\infty\frac{e^{-t}-e^{-ct}\prod_\ell F_\ell(t)}t\,dt,
\qquad
H_\ell(z)=\int_0^\infty e^{-zt}\prod_{k\ne\ell}F_k(t)\,dt.
\]

For a budget-feasible direction \(\delta c=-\sum q_{\ell i}\delta g_{\ell i}\), let

\[
M_\ell=E e^{-tg_{\ell,X_\ell}},\quad
B_\ell=E[e^{-tg_{\ell,X_\ell}}\delta g_{\ell,X_\ell}],\quad
C_\ell=E[e^{-tg_{\ell,X_\ell}}(\delta g_{\ell,X_\ell})^2].
\]

Then

\[
-\delta^2G=\int_0^\infty t e^{-ct}\prod_\ell M_\ell
\left[\left(\delta c+\sum_\ell B_\ell/M_\ell\right)^2
+\sum_\ell(C_\ell/M_\ell-B_\ell^2/M_\ell^2)\right]dt.
\]

Shared quadrature and prefix/suffix products cost approximately \(O(K(N+m))\) per full derivative evaluation for \(K\) nodes and \(N\) active outcomes. This is **not** a total solver complexity theorem. Tail truncation, near-zero cancellation, underflow, small cash, and inexact scalar inversions require certified error control.

A completely monotone resolvent does not justify arbitrary unsafeguarded Newton steps. Use brackets, sorted-target reuse, and explicit error tolerances.

<a id="sec-algorithms"></a>
## 9. Two-event contraction and general block algorithms

### 9.1 SI-3 — two arbitrary multinomial events [A, N]

**Source:** S3 §§5–6. The proof below was re-derived and checked numerically in this compilation.

Use coarsened laws \(p=(p_0,\ldots,p_a)\), \(q=(q_0,\ldots,q_a)\) and \(\pi=(\pi_0,\ldots,\pi_b)\), \(\rho=(\rho_0,\ldots,\rho_b)\). Both price vectors sum to one. Set \(r_i=p_i/q_i\), \(s_j=\pi_j/\rho_j\); active ratios exceed their state-0 ratio. Write

\[
W_{ij}=c+u_i+v_j,\qquad u_0=v_0=0.
\]

For any \(v\ge0\), define

\[
H_v(z)=\sum_{j=0}^b\frac{\pi_j}{z+v_j},\qquad
a_i(v)=H_v^{-1}(1/r_i),
\]

\[
c(v)=a_0(v),\qquad u_i(v)=a_i(v)-a_0(v)>0,
\qquad K_v(z)=\sum_i\frac{p_i}{a_i(v)+z}.
\]

Define a map on \([0,\infty)^b\):

\[
T_j(v)=\begin{cases}
0,&K_v(0)\le1/s_j,\\
K_v^{-1}(1/s_j),&K_v(0)>1/s_j.
\end{cases}
\]

The unique fixed point is the optimal second-event increment vector. No separate budget solve is needed.

**Contraction proof.** Implicit differentiation gives

\[
\frac{\partial a_i}{\partial v_k}=-\omega_{ik},\quad
\omega_{ik}=\frac{\pi_k/(a_i+v_k)^2}{\sum_j\pi_j/(a_i+v_j)^2}.
\]

Since \(v_j\ge0\), \(\omega_{i0}\ge\pi_0\), so \(\sum_{k\ge1}\omega_{ik}\le1-\pi_0\). On a positive branch,

\[
\frac{\partial T_j}{\partial v_k}
=\frac{\sum_i p_i\omega_{ik}/(a_i+T_j)^2}
{\sum_i p_i/(a_i+T_j)^2}\ge0.
\]

Each Jacobian row sum is at most \(1-\pi_0\). At the zero-branch interface the map remains continuous and the same bound extends along line segments, yielding

\[
\boxed{\|T(v)-T(w)\|_\infty\le(1-\pi_0)\|v-w\|_\infty.}
\]

Banach's theorem proves a unique fixed point and geometric convergence. The true optimizer supplies a fixed point through its stationarity equations, identifying the fixed point with the global optimum. The row equations give \(E_P(1/W)=\sum_iq_i=1\); combining them with the positive second-event equations and \(E_P(W/W)=1\) gives the unit budget.

The a posteriori bound is

\[
\|v-v^*\|_\infty\le\|T(v)-v\|_\infty/\pi_0.
\]

For an approximate map \(\tilde T\) with certified \(\|\tilde T(v)-T(v)\|_\infty\le\eta\), replace the numerator by \(\|\tilde T(v)-v\|_\infty+\eta\).

The map is order-preserving and \(c(v)\) is decreasing. Since \(0\le v_j^*\le s_j-s_0\), iterating ordered lower and upper starting vectors brackets \(v^*\) and reversely brackets cash. The ordering and geometric width reduction are enough; an upper sequence is not asserted to be monotone without an additional argument.

**Reduced Newton system.** Let

\[
F_j(v)=\pi_jK_v(v_j)-\rho_j,\quad
w_{ij}=\pi_j/(a_i+v_j)^2,\quad D_i=\sum_jw_{ij}.
\]

Then

\[
J_{jk}=-\delta_{jk}\sum_i p_iw_{ij}
+\sum_i p_i\frac{w_{ij}w_{ik}}{D_i}.
\]

It is symmetric, has negative diagonal and nonnegative off-diagonal entries, and

\[
-J_{jj}-\sum_{k\ne j}J_{jk}
=\sum_i p_iw_{ij}w_{i0}/D_i>0.
\]

Thus \(-J\) is a symmetric positive-definite strictly diagonally dominant M-matrix. This supports safeguarded Newton acceleration, not an unconditional arbitrary-start Newton convergence claim.

**Computational qualification:** the contraction factor is dimension-independent, but per-iteration work, scalar inversion accuracy, and bit conditioning are not. Choosing the second event with larger inactive probability improves the worst-case factor; choosing fewer active outcomes reduces reduced-system dimension.

### 9.2 SI-4 — exact cash-plus-event blocks for any number of events [A]

**Source:** S3 §7. This is stronger than updating cash and individual wagers separately.

Drop the budget temporarily and maximize

\[
\mathcal L(c,g)=E\log\left(c+\sum_\ell g_{\ell,X_\ell}\right)
-c-\sum_{\ell i}q_{\ell i}g_{\ell i}+1.
\]

On the canonical coarsened variables, the wealth map is injective, so the objective is strictly concave. Scaling by \(t\) changes the objective by \(\log t-(t-1)C\), where \(C=c+\sum qg\). At an optimum, the scale derivative forces \(C=1\). The unnormalized problem therefore has the same unique solution as the original one.

Fix the other event increments and put \(a_i=c+g_{\ell i}\), including \(a_0=c\). The block cost is

\[
c+\sum_{i\in A_\ell}q_{\ell i}g_{\ell i}
=\bar q_{\ell0}a_0+\sum_{i\in A_\ell}q_{\ell i}a_i.
\]

The block objective separates in the \(a_i\). Its unconstrained roots are already ordered because \(r_i>r_0=\theta_\ell\), so \(a_i>a_0\). The exact block update is

\[
\boxed{c_{\rm temp}=H_\ell^{-1}(1/\theta_\ell),\qquad
 g_{\ell i,\rm temp}=H_\ell^{-1}(1/r_{\ell i})-c_{\rm temp}.}
\]

Other event increments are unchanged during that maximization. If the temporary cost is \(C\), normalize **all** coordinates by \(1/C\). Then

\[
\mathcal L((c,g)/C)-\mathcal L(c,g)=C-1-\log C\ge0.
\]

Since \(\mathcal L=G\) on normalized portfolios, each completed normalized block improves actual expected log growth.

**Exact convergence argument.** Let \(P_0=\prod_\ell p_{\ell0}>0\). A normalized feasible portfolio has a fixed finite upper wealth bound \(M\). On a superlevel set \(G\ge G_0\),

\[
G\le P_0\log c+(1-P_0)\log M
\]

bounds cash away from zero. Thus the iterates stay in a compact positive-wealth set. Each exact block/normalization map is continuous there. Strict concavity means equality of the old and new objective occurs only at a fixed block. As objective improvements tend to zero, every cluster point is fixed by each block in a cyclic sweep. It is therefore stationary in cash and every selected increment, hence globally optimal by concavity. Uniqueness gives convergence of the whole sequence.

This argument is for **exact** block solves and a fixed, correctly preselected support. A practical inexact algorithm needs an error model; neither a uniform global rate for \(m\ge3\) nor a general weighted-norm contraction is established here.

```text
precompute isolated supports and thresholds; coarsen inactive outcomes
initialize c > 0, g >= 0, with total dollar cost 1
repeat:
    for each event l in a cyclic order:
        construct H_l from the other event increments
        a0 = solve H_l(a0) = 1/theta_l
        ai = solve H_l(ai) = 1/r_li, independently for active outcomes
        c = a0; g_li = ai - a0
        C = c + sum_all_events(q*g)
        divide c and every event increment by C
    compute a rigorous upper bound L_upper on all security scores
until log(L_upper) <= requested growth tolerance
```

The largest original inactive ratio per event suffices to check all omitted inactive outcome scores, because their background continuation factor is common.

### 9.3 Solver architecture and unresolved complexity

Use the contractive two-event solver for two events, and exact block ascent as a global warm start for many events. Compare both with shared-transform Newton–CG and Cover's update. Reuse the same support preprocessing, quadrature, derivative, and certificate code. The support module can now use the exact linear single-event algorithm of §4.10 or its guarded fast path (§4.11).

**Still open:** a rigorous practical quadrature oracle across tiny cash; explicit global linear rates for normalized multi-event blocks; a contraction norm for three or more events; and a total complexity theorem that includes root accuracy, iterations, and conditioning. A scalar outer cash value function is an exact characterization, not a demonstrated speedup.

<a id="sec-special"></a>
## 10. Exact special cases and small-cash asymptotics

**Source:** S3 §8, with symbolic and high-precision rechecks in this compilation.

### 10.1 Two binary events and a genuine cubic [A, N]

For favorable probabilities \(p_1,p_2\), active prices \(q_1,q_2\), and \(\theta_\ell=(1-p_\ell)/(1-q_\ell)\),

\[
g_1(c)=\frac{p_1\theta_2c}{c-(1-p_1)\theta_2}-c,\qquad
g_2(c)=\frac{p_2\theta_1c}{c-(1-p_2)\theta_1}-c.
\]

The budget produces a polynomial of degree at most three. Keep only positive-cash, positive-increment roots with valid denominators and all KKT inequalities.

For \((p_1,q_1,p_2,q_2)=(.6,.5,.7,.6)\),

\[
100c^3+385c^2-378c+72=0,
\quad c^*=0.569076376625846\ldots.
\]

Equivalently, the joint state probabilities \((.42,.18,.28,.12)\), with active marginal caps \(.5,.6\), give

\[
5000\sigma^3-4650\sigma^2+1165\sigma-63=0.
\]

This polynomial is irreducible over \(\mathbb Q\). It has **three real roots**, approximately .07440768, .31086800, .54472432. Only the middle root lies in the strict coupling interval \((.1,.5)\); it is the feasible shadow intersection mass. Do not describe it as having a unique real root.

### 10.2 Rational even-money formula and one-active-leg recovery [A]

At \(q_1=q_2=1/2\), define \(m_\ell=2p_\ell-1>0\). Then the dollar fractions are

\[
x_1=\frac{m_1(1-m_2^2)}{1-m_1^2m_2^2},\qquad
x_2=\frac{m_2(1-m_1^2)}{1-m_1^2m_2^2},\qquad c=1-x_1-x_2.
\]

These agree exactly with the rational formulas in S3 written using \(D=p_1+p_2-2p_1p_2\). The parlay paper already gives the equivalent Thorp form; this is not a new discovery from the information geometry.

For two events where event B has just one active outcome with probability \(b\), price \(v\), and increment \(h\),

\[
h(c)=\frac{b\theta_Ac}{c-(1-b)\theta_A}-c.
\]

For each active outcome in A with ratio \(r_i\),

\[
g_i(c)=\frac{r_i-h(c)+\sqrt{(h(c)-r_i)^2+4r_i(1-b)h(c)}}2-c.
\]

Then only the scalar budget equation remains. The physical domain and support assumptions must be enforced. For general two-event elimination, recovering A from a B vector with \(b\) active outcomes requires roots of degree at most \(b+1\), not necessarily radicals.

### 10.3 SI-5 — identical binary events [A, N]

For fixed \(0<q<p<1\), \(m\) identical one-active-leg binary events have common increment \(g=(1-c)/(mq)\). If \(K\sim\mathrm{Binomial}(m-1,p)\),

\[
E\frac1{c+K(1-c)/(mq)}=\frac{1-q}{1-p}.
\]

Clearing denominators gives degree at most \(m\), with a unique physically admissible solution.

The asymptotic cash is

\[
\boxed{c_m^*\sim\frac{p}{p-q}(1-p)^m.}
\]

**Proof details.** A subsequence with \(c_m\ge\epsilon>0\) would, by concentration of \(K/m\), make the left side tend along a further subsequence to \(1/[c+(1-c)p/q]\le1\), whereas the right side is greater than one. Thus \(c_m\to0\). Separate the \(K=0\) term. On \(K\ge1\), binomial concentration and the bound by \(mq/[(1-c_m)K]\) give convergence of the remaining expectation to \(q/p\); the small-K tail is exponentially negligible even after the factor m. Hence

\[
\frac{(1-p)^{m-1}}{c_m}\longrightarrow
\frac{1-q}{1-p}-\frac qp=\frac{p-q}{p(1-p)},
\]

which proves the equivalent.

**SI-5 refinement (v1.1): first and second relative orders.** For fixed \(0<q<p<1\), define

\[
\beta_1=\frac{q(1-p)}{p(p-q)},\qquad
\beta_2=\beta_1^2+\frac{q(1-p)(2-p)}{p^2(p-q)}.
\]

Then

\[
\boxed{c_m=\frac{p}{p-q}(1-p)^m
\left[1+\frac{\beta_1}{m}+\frac{\beta_2}{m^2}+O_{p,q}(m^{-3})\right].}
\]

Claude supplied the first-order term (called kappa in the review); the second-order coefficient is derived in this revision. The symbols beta_1,beta_2 avoid the master’s existing use of kappa for drawdown exponents.

**Proof.** Put n=m-1 and
\(B_m(c)=E[(c+K(1-c)/(mq))^{-1};K\ge1]\).
The already established leading equivalent makes c_m exponentially small. For c_m <= 1/2, subtracting denominators on K >= 1 bounds
\(B_m(c_m)-mqE[K^{-1};K\ge1]\) by \(O_{p,q}(m^2c_m)\), smaller than every fixed inverse power of m. The binomial inverse-moment expansion is

\[
E[K^{-1};K\ge1]=\frac1{np}
 +\frac{1-p}{n^2p^2}
 +\frac{(1-p)(2-p)}{n^3p^3}+O_p(n^{-4}).
\]

It follows by Taylor expansion about np, using binomial central moments and an exponentially small lower tail; it also occurs explicitly in [L-ZN05, equation (2.18)]. **The zero term is excluded, not conditioned away:** the expectation includes the K >= 1 indicator.

Replacing n by m-1 gives

\[
B_m(c_m)=\frac qp+\frac{q}{p^2m}
 +\frac{q(2-p)}{p^3m^2}+O_{p,q}(m^{-3}).
\]

The separated-zero equation therefore is

\[
\frac{(1-p)^{m-1}}{c_m}
=\frac{p-q}{p(1-p)}-\frac{q}{p^2m}
-\frac{q(2-p)}{p^3m^2}+O_{p,q}(m^{-3}).
\]

Expanding its reciprocal proves the formula. All constants here are for fixed parameters; they can be made uniform on compact subsets strictly inside 0 < q < p < 1. No uniformity is asserted as p-q tends to zero or probabilities approach endpoints. The large beta_1 when the edge is small quantitatively explains the delayed asymptotic accuracy; “nonuniform at small m” is not the appropriate technical description for a fixed-parameter sequence.

At p=3/5, q=1/2,

\[
\boxed{c_m=6(2/5)^m[1+10/(3m)+170/(9m^2)+O(m^{-3})].}
\]

The high-precision scaled-root checks are in §17.5. Asymptotic expansions need not be accurate at m=2,5,10; the exact scalar equation remains the benchmark.

### 10.4 Outer cash characterization and mean-field obstruction

At fixed cash, let \(\mu(c)\) be the multiplier for the remaining dollar budget. Homogeneity and the envelope theorem give

\[
V'(c)=\frac{1-\mu(c)}c.
\]

The optimum solves \(\mu(c)=1\), but evaluating \(\mu(c)\) generally requires solving the coupled inner problem.

The unconditional common-transform \(O(1/m)\) conjecture is false. One profitable binary event \(p=(.7,.3)\), \(q=(.5,.6)\), plus any number of all-inactive events \(p=(.5,.5)\), \(q=(.6,.6)\), gives the same optimal portfolio for every m. The profitable event's background transform at zero is \(1/.6=5/3\); an inactive event sees \(.3/.6+.7/1.4=1\). The discrepancy stays \(2/3\). A valid mean-field theorem needs quantitative exposure balance and lower-tail/wealth control.

<a id="sec-laminar"></a>
## 11. Laminar optimization and heap pseudocode

**Sources:** S2 §6 and the conversation. The recursion, invariant, and exact-arithmetic tests are now explicit. The general breakpoint-heap technique has close prior art; see §19.

### 11.1 LA-1 — capped-shadow recursion [A]

Assume an explicit inclusion tree for a finite laminar event family, with positive quotes. Include cash as root \(\Omega\), price 1, and enough state/residual-atom leaves to partition the root. An unoffered leaf has probability mass \(p_i>0\); offered singleton leaves also receive their own price cap. Internal nodes may have residual atoms or no residual atom.

For inherited wealth \(t>0\), define

\[
M_i(t)=p_i/t\quad\text{before a singleton cap},\qquad
M_E(t)=\min\left(q_E,\sum_{C\text{ child of }E}M_C(t)\right)
\]

at an offered node. At an unoffered internal node just sum. Let

\[
\tau_E=\inf\{t>0:\sum_C M_C(t)\le q_E\};
\]

use \(\tau_E=0\) when the cap is redundant even as \(t\downarrow0\). For an offered singleton, \(\tau_i=p_i/q_i\).

Top-down set

\[
t_E=\max(t_{\mathrm{parent}(E)},\tau_E),\qquad
 t_{\mathrm{parent}(\Omega)}=0.
\]

At leaves, \(W_i^*=t_i\). Dollar allocations are

\[
c^*=\tau_\Omega,\qquad
x_E^*=q_E(t_E-t_{\mathrm{parent}(E)}).
\]

No stake exists at an unoffered node. The recursively constructed \(s_i=p_i/W_i\) satisfies every event cap; a positive level increment means its cap binds. Positive cash similarly means total shadow mass one. Since

\[
1=\sum_i s_iW_i=c\sum_i s_i+\sum_E(x_E/q_E)s(E)
=c+\sum_Ex_E,
\]

the candidate is budget-feasible and attains the general dual bound. This proves optimality, including zero cash and arbitrary positive quotes with negative residual net prices.

**Duplicates and whole-space quotes:** discard more expensive exact duplicate payoffs. An extra whole-space event at price below one should be modeled as the cheapest constant-payoff source: use root price \(\rho_0\le1\), root payoff level \(b\), and dollar stake \(\rho_0b\). The ordinary cash-only root convention is a special case. Equal-price duplicate representations can be retained in a separate allocation-degeneracy record.

### 11.2 LA-2 — max-heap invariant and arithmetic complexity [A]

Use \(y=1/t\), \(H_E(y)=M_E(1/y)\). Then

\[
H_E(y)=\min(q_E,\sum_C H_C(y)).
\]

Every message is continuous, nondecreasing, concave, piecewise linear, and starts at zero. Represent it as

\[
\boxed{H(y)=P y-\sum_{j}d_j(y-b_j)_+,\qquad b_j,d_j>0.}
\]

Here \(P\) is the subtree's physical probability. Store breakpoints in a **meldable max-heap**, plus

\[
D=\sum_jd_j,\qquad B=\sum_jd_jb_j.
\]

Child sums are heap melds and additions of \(P,D,B\). Beyond the largest breakpoint, the line is \((P-D)y+B\).

```text
CAP(message(P,D,B,heap), q):
    if P-D == 0 and B <= q:
        return message, tau=0       # redundant, including equal final plateau

    loop:
        v = P-D
        if v > 0:
            y = (q-B)/v
            if y > 0 and (heap empty or y >= largest_breakpoint(heap)):
                break
        remove largest breakpoint (b,d)
        D = D-d
        B = B-d*b

    insert breakpoint (y,v)
    D = D+v
    B = B+v*y
    return message(P,D,B,heap), tau=1/y
```

**Invariant explanation.** Removing a largest breakpoint restores the affine segment immediately to its left. Once its candidate cap crossing is on or to the right of the largest remaining breakpoint, it is the true crossing. All deleted right-hand segments lie above the imposed cap and are irrelevant. Inserting the current slope as a new downward jump makes the tail exactly constant \(q\).

**Ties.** The comparison \(y\ge b_{\max}\) permits a cap at an existing kink. Coincident slope drops can be stored separately or combined. A cap equal to the final plateau is redundant and receives \(\tau=0\), preserving the descendant representation; “tight constraint” does not imply “positive stake.” No floating tolerance should decide an exact symbolic tie. Interval uncertainty should be reported rather than silently rounded into an exact active-set statement.

For an explicit compressed tree with \(N\) nodes, each cap inserts at most one heap item, each item is removed at most once, and there are \(O(N)\) melds. A leftist or other suitable meldable heap gives

\[
O(N\log N)\text{ arithmetic operations},\qquad O(N)\text{ space}.
\]

This bound is **after** the inclusion tree and residual-atom probabilities are supplied. Reading arbitrary event incidence lists, checking laminarity, constructing that tree, and computing event probabilities are separate input costs. It is not a complexity bound in an exponentially compressed input whose atom probabilities are inaccessible.

The included exact-rational implementation uses a leftist heap. Its small-instance recursive tree traversal is an audit implementation; a large production solver should also address traversal stack depth and input validation.

### 11.3 Explicit rational thresholds and bit-size qualification [A/AC]

On any affine segment the uncapped message can also be written

\[
H_E(y)=Q_{\mathcal F}+P_Ry,
\]

where \(\mathcal F\) is an antichain of saturated descendant caps and \(R\) is the remaining set of elementary states. Thus, at a genuine crossing with \(P_R>0\),

\[
y_E=\frac{q_E-Q_{\mathcal F}}{P_R},\qquad
\tau_E=\frac{P_R}{q_E-Q_{\mathcal F}}.
\]

Every threshold is a ratio of sums of original probabilities and signed sums of original quotes. Zero slopes and redundant caps are covered by the separate convention above, not by division by zero.

For rational input, thresholds and optimal wealth are rational; the displayed top-down allocation is rational. These expressions admit polynomial bit-size bounds in the total rational input encoding. Together with exact rational comparisons, this gives a polynomial bit-time implementation. The \(O(N\log N)\) statement counts arithmetic operations, not bit operations of unit cost. A manuscript should give its chosen integer-arithmetic model rather than label that bound as bit complexity.

### 11.4 Isotonic interpretation and novelty boundary

With residual-atom masses \(P_E\), monotone levels \(t_E\), and residual net prices

\[
w_E=q_E-\sum_{F\text{ quoted child of }E}q_F,
\]

the objective can be written \(\sum_E P_E\log t_E\) subject to the order and \(\sum_Ew_Et_E=1\). When weights are positive and the relevant residual atoms are present, its fitted block levels equal \(P_B/w_B\), as in weighted isotonic regression. Negative weights invalidate the ordinary weighted-L2 shortcut.

Telescoping gives positive total weight for an entire quoted subtree, but this alone is not a proof for every possible pooling operation. The capped-message proof avoids signed-node-weight difficulties altogether.

Kolmogorov–Pock–Rolínek's tree-TV algorithms use piecewise messages, clipping, and priority queues [L-KPR16]. This supports treating the heap technique as an application of established methods. This compilation has not proved an exact reduction to every assumption of that paper or established that the particular Kelly capped recursion was previously published.

<a id="sec-universal"></a>
## 12. Utility universality and level-set replication

**Source:** conversation, extending S2's CRRA observations. UN-1 and UN-2 concern a fixed market and fixed positive physical law. UN-3 gives laminar sufficiency for all beliefs and positive quotes. The v1.3 UN-5/MJ-3 and UN-6/UN-7 results in §22 now distinguish and settle the stated positive-polar, fixed-price, and all-positive-quote finite-indicator classifications. The pointwise proofs below remain the foundation, not superseded independent confirmations.

### 12.1 UN-1 — a one-utility necessary-and-sufficient condition [A]

Let \(W^*\) be log-optimal, \(s^*=P/W^*\), and define

\[
J^*=\{j:\langle s^*,a_j\rangle=1\},\qquad
C^*=\operatorname{cone}\{a_j:j\in J^*\}.
\]

Use **all shadow-tight securities**, not just those funded in a selected log representation.

Let \(U\in C^1(0,\infty)\) be strictly increasing and strictly concave, with continuous strictly decreasing marginal utility satisfying

\[
U'(0+)=\infty,\qquad U'(\infty)=0.
\]

Set \(f_\lambda(t)=(U')^{-1}(\lambda/t)\). There is a unique \(\lambda>0\) solving

\[
\langle s^*,f_\lambda(W^*)\rangle=1,
\]

because the left side decreases continuously from infinity to zero as \(\lambda\) increases. Then

\[
\boxed{s^U=s^*\iff f_\lambda(W^*)\in C^*.}
\]

**Sufficiency:** a conic representation using tight unit-cost securities has total coefficient cost equal to \(\langle s^*,f_\lambda(W^*)\rangle=1\). The utility gradient is \(p_iU'(W_i^U)=\lambda s_i^*\), so every security inequality and funded equality certifies optimality.

**Necessity:** equality of the normalized shadows forces \(U'(W_i^U)=\lambda/W_i^*\), hence the displayed transformed payoff. Every funded security is tight under that shadow, so the payoff belongs to \(C^*\).

This criterion allows zero optimal cash. Normalizing by \(\langle s^*,W\rangle\), not an assumed probability total, is essential.

### 12.2 UN-2 — universality for every Inada utility [A]

Let the distinct log-optimal wealth levels be \(0<w_1<\cdots<w_r\), and define

\[
S_k=\{i:W_i^*\ge w_k\},\qquad S_1=\Omega.
\]

Then

\[
\boxed{s^U=s^*\text{ for every utility in §12.1}
\iff \mathbf1_{S_k}\in C^*\text{ for every }k.}
\]

Call this **fair digital replicability**: every digital payoff \(\mathbf1_{\{W^*\ge w_k\}}\) is replicated using shadow-tight securities at its shadow cost \(s^*(S_k)\). The formal synonym is **shadow-tight upper-level-set representability**. These upper sets form a nested chain and hence a laminar family even when the offered menu crosses. “Fair” means priced at the possibly subprobabilistic shadow cost, not necessarily quoted at unit cost or normalized as a probability. “Exposed level set” is potentially misleading because an exposed face has a separate convex-geometric meaning.

**Sufficiency:** for any positive increasing transform,

\[
f(W^*)=f(w_1)\mathbf1_\Omega+
\sum_{k=2}^r[f(w_k)-f(w_{k-1})]\mathbf1_{S_k}.
\]

All coefficients are nonnegative. Apply UN-1.

**Necessity:** fix \(S_k\). On the finitely many wealth levels choose strictly increasing positive values converging to its step indicator, and normalize by \(s^*\) so their shadow cost is one. For every such vector \((u_1,\ldots,u_r)\), prescribe \(U'(u_j)=1/w_j\). These ordered positive values extend to a continuous strictly decreasing marginal utility with the Inada endpoint limits; integrating gives an admissible utility. Its common-shadow optimum must therefore be that normalized vector. The finitely generated cone \(C^*\) is closed, so the limiting vector \(\mathbf1_{S_k}/s^*(S_k)\) lies in it. Rescaling gives the indicator itself. Smoother utility classes can be handled by smooth approximating interpolation rather than an unsupported claim about arbitrary fixed analytic families.

The result is a characterization **at the given optimum**. Menu-wide classification requires it at all induced optimal wealths and tight faces. The following corollary gives laminar sufficiency. In v1.3, §22 proves the all-beliefs positive-polar classification and the fixed-price/all-positive-quote distinctions for finite indicator menus; these use stronger quantifiers than the present pointwise test.

### 12.3 UN-3 — active-laminar sufficient condition [A]

Suppose some log-optimal representation uses a laminar family of positive-stake event indicators, together with cash when positive. Applying \(f_\lambda\), extended by \(f_\lambda(0)=0\), preserves the ordering of the accumulated tree levels. Differences remain nonnegative, hence the transformed payoff lies in the same active cone. Other offered securities can cross arbitrarily: their shadow inequalities are unchanged.

If cash is zero, positivity of \(W^*\) ensures the funded outermost branches cover every state. Their indicators can replicate the minimum upper level set \(\Omega\). Thus zero cash is not an exception to the argument.

For CRRA \(U'(w)=w^{-\gamma}\),

\[
\boxed{W_i^{(\gamma)}=
\frac{(W_i^*)^{1/\gamma}}
{\sum_jp_j(W_j^*)^{1/\gamma-1}}.}
\]

The denominator is \(\sum_j s_j^*(W_j^*)^{1/\gamma}\). The normalization is valid for probability and subprobability shadows alike.

In a fixed active-laminar representation, strictly increasing transforms preserve its positive level jumps, so that representation's support persists. In a redundant general market, universal shadows do **not** imply uniqueness or invariance of every ticket allocation.

**UN-3 menu-wide corollary [A].** Every finite laminar event menu, with cash and arbitrary positive event quotes, has utility-independent normalized optimal shadows for every positive physical law and every utility in §12.1. Indeed every funded family in that menu is laminar, so UN-3 applies at every log optimum. Duplicate/whole-space contracts are handled as in §11.1. This includes zero optimal cash and underpriced complete covers. It settles the laminar case of the all-beliefs/all-quotes classification; no additional conjecture is needed for that case.

### 12.4 UN-4 — finite LP and fractional exact-cover certificates [A]

Given **exact/certified** \(W^*\), \(s^*\), and the tight menu, test each upper set by

\[
\sum_{j\in J^*}z_{kj}a_j=\mathbf1_{S_k},\qquad z_{kj}\ge0.
\]

There are at most \(|\Omega|\) linear feasibility problems. If all have solutions, store the replications. For any utility, after its one scalar solve,

\[
x_j^U=\sum_{k=1}^r[f_\lambda(w_k)-f_\lambda(w_{k-1})]z_{kj},
\qquad f_\lambda(w_0)=0.
\]

The cost is automatically one by tightness.

For event indicators, nonnegativity forces each used event to be contained in the target set. Rescaling coefficients gives

\[
\sum_{E\subseteq S_k:\ s^*(E)=q_E}\alpha_E\mathbf1_E
=\mathbf1_{S_k},\qquad\alpha_E\ge0.
\]

This is a fractional exact cover. Laminarity gives disjoint exact covers; crossing families can give fractional ones. Exact rational LP data permit standard polynomial-time feasibility, but approximate wealth ties and approximately binding inequalities cannot be treated as exact input without certification.

### 12.5 Nonlaminar universal example [A]

Take \(P=(.28,.28,.28,.16)\) and events \(E_{12},E_{13},E_{23}\), each quoted at .4. The dollar allocation

\[
c=.4,\qquad x_{12}=x_{13}=x_{23}=.2
\]

gives

\[
W^*=(1.4,1.4,1.4,.4),\qquad s^*=(.2,.2,.2,.4).
\]

Cash and all three crossing events are tight. The upper set \(S=\{1,2,3\}\) satisfies

\[
\mathbf1_S=\tfrac12(\mathbf1_{12}+\mathbf1_{13}+\mathbf1_{23}).
\]

Hence the shadow is universal for all utilities in §12.1. If \(u=f_\lambda(1.4)\), \(v=f_\lambda(.4)\), normalize \(.6u+.4v=1\), and use

\[
c^U=v,\qquad x_E^U=.2(u-v).
\]

### 12.6 Nonuniversality example and exact CRRA transition [A, N]

Take events \(E=\{1,2\}\), \(F=\{2,3\}\), prices \(q_E=q_F=3/4\), and

\[
P=(11,42,11)/64.
\]

The log optimum has

\[
W^*=(11/16,21/16,11/16),\quad s^*=(1/4,1/2,1/4),
\quad(c,x_E,x_F)=(1/16,15/32,15/32).
\]

The upper set \(\{2\}\) cannot be replicated in the tight nonnegative cone; it requires subtracting cash. For a CRRA transform, nonnegative cash is equivalent to

\[
(21/11)^{1/\gamma}\le2,
\quad\text{i.e.}\quad
\gamma\ge\gamma_c=\frac{\log(21/11)}{\log2}
=0.932885804141463\ldots.
\]

At equality cash is zero while the old shadow still works; below it the transform is infeasible. This refines the earlier approximate “between .95 and .9” description. The full active span is all of \(\mathbb R^3\), so an algebra condition alone cannot prevent this failure.

<a id="sec-algebraic"></a>
## 13. Rationality and algebraic obstructions

### 13.1 AL-1 — the valid subalgebra sufficient statement [AC]

Suppose the span of funded payoffs is the full space of functions constant on partition cells \(C_1,\ldots,C_r\), and all those cells have positive physical mass. This is the finite unital-subalgebra situation. Choose r independent funded unit-cost payoff columns, giving an invertible cell matrix \(B\). Their binding equations determine cell shadow prices:

\[
B^T\pi=\mathbf1,\qquad \pi=B^{-T}\mathbf1.
\]

At an actual optimum these prices must be positive, all other funded equalities must be consistent, all offered inequalities must hold, and the resulting wealth must have a nonnegative unit-budget representation. Then

\[
W_{C_k}^*=P(C_k)/\pi_k,\qquad
G^*=\sum_kP(C_k)\log[P(C_k)/\pi_k].
\]

If cash is tight, \(\sum\pi_k=1\); otherwise the expression uses subprobability shadow prices. Call it ordinary KL only in the normalized case.

Rational market data give rational optimal **wealth** on this support cell and a rational basic feasible allocation. Redundant securities can permit other, even irrational, allocations of the same wealth. Also, rationality of wealth is not rationality of its logarithmic growth value.

For another utility, the cell binding prices remain the same only if the inverse-marginal transform is feasible in the tight cone. This is exactly UN-1, not an automatic consequence of the linear span.

### 13.2 Rejected converse and parameter convention

With cash and a unit-cost security \(a=(0,1,2)\),

\[
W=(1-x,1,1+x),\qquad
x^*=\frac{p_2-p_0}{p_2+p_0}\quad(p_2>p_0>0).
\]

This is rational on an open probability region although \(\operatorname{span}\{1,a\}\) is not an algebra. It refutes the broad fixed-menu converse.

Even event-indicator menus can have rational exceptional price slices: the two even-money crossing-event formula in §10.2 is rational as a function of the probabilities, while its three-dimensional additive span on four states is not an algebra. Therefore a proposed “generic rational iff algebra” statement must say whether quotes are fixed or varied. No converse with unspecified genericity is retained here. A classification for genuinely generic probability **and price** parameters in indicator menus remains a research question.

### 13.3 Genuine algebraic obstruction

The irreducible crossing cubic in §10.1 shows that rational input can force algebraic degree three for optimal wealth/shadow coordinates, even with independent binary physical events. A generic solver cannot promise a rational formula for all overlapping or singles-only markets. This does not rule out special rational families, radicals in low degree, algebraic root isolation, or efficient numerical algorithms.

<a id="sec-risk"></a>
## 14. CRRA, Rényi duality, and risk constraints

**Sources:** S1 §4; S2 §7; S5 §9.5; conversation. These formulas must not be confused with log-optimality under misspecified probabilities.

### 14.1 CR-1 — dual and exact gap [A, L]

Let \(\gamma>0\), \(\gamma\ne1\), \(\alpha=1-\gamma\), \(r=1/\gamma\), and

\[
F_\alpha(W)=\alpha^{-1}\log E_PW^\alpha,\qquad
D_r(P\Vert s)=(r-1)^{-1}\log\sum_i p_i^r s_i^{1-r}.
\]

The certainty-equivalent objective has the same maximizers as CRRA utility, including when \(\alpha<0\). On the finite convex market containing cash,

\[
\sup_W F_\alpha(W)=\inf_{s\in\mathcal S}D_r(P\Vert s),\qquad
s_i^U=\frac{p_i(W_i^U)^{-\gamma}}{E_P(W^U)^{1-\gamma}}.
\]

For any feasible positive \(W,s\), define

\[
m=\langle s,W\rangle,\quad R_i=s_iW_i/m,\quad
A_r=\sum_i p_i^rs_i^{1-r},\quad T_i=p_i^rs_i^{1-r}/A_r.
\]

Direct algebra gives

\[
\boxed{D_r(P\Vert s)-F_\alpha(W)=D_\gamma(T\Vert R)-\log m.}
\]

Indeed,

\[
E_PW^\alpha=A_r^{1-\alpha}m^\alpha
\sum_iT_i^{1-\alpha}R_i^\alpha.
\]

Both gap terms are nonnegative. At the normalized marginal-utility shadow, \(m=1\), \(T=R\), proving the dual equality. The \(\gamma\to1\) limit gives the KL gap. General power-utility/Rényi reverse projection is prior literature [L-RIPr]; exact market-specific refinements require a separate precedence check.

### 14.2 CR-2 — automatic inverse-power risk feasibility [A]

If \(W^U\) is CRRA-optimal over a convex payoff set containing cash and \(\gamma\ge1\),

\[
E_P(W^U)^{-\kappa}\le1\qquad(0<\kappa\le\gamma).
\]

The derivative toward cash yields \(E W^{-\gamma}\le E W^{1-\gamma}\). For \(X=1/W\), Lyapunov gives

\[
E X^\gamma\le E X^{\gamma-1}\le(E X^\gamma)^{(\gamma-1)/\gamma},
\]

hence \(E X^\gamma\le1\); the lower moments follow. Nonconstant wealth gives the expected strictness when applying a strict moment inequality.

**Counterexample below one.** With \(p=(.5,.5)\), \(q=(.2,.85)\), the CRRA optima give:

| gamma | E W^(-gamma) | E W^(-gamma/2) |
|---:|---:|---:|
| .2 | 1.8133625378 | 1.2775078411 |
| .5 | 1.2500000000 | 1.0606601718 |
| .8 | 1.0582116909 | .9759049758 |

The all-positive-gamma extension is false, including the weaker half-gamma claim for the first two examples.

At a single-event **log** optimum with positive cash,

\[
E_P(W^*)^{-\kappa}
=\sum_i(s_i^*)^\kappa p_i^{1-\kappa}
=\exp[(\kappa-1)D_\kappa(S^*\Vert P)].
\]

For nonconstant optimal wealth, it is below one for \(0<\kappa<1\), equals one at \(\kappa=1\), and exceeds one for \(\kappa>1\). This classification is different from the general CRRA statement above.

### 14.3 Convex decreasing risk penalties and support [AC]

For constraints \(E\psi_j(W)\le B_j\), with differentiable convex nonincreasing \(\psi_j\), valid KKT multipliers \(\eta_j\ge0\) produce effective utility

\[
V_\eta(w)=U(w)-\sum_j\eta_j\psi_j(w),
\]

which is strictly increasing and strictly concave. At an admissible saddle/KKT optimum, the independent-singles support theorem applies. This establishes support invariance, not stake factorization or a generally KL-optimal utility shadow.

An inverse-power constraint yields the statewise bound

\[
W(\omega)\ge[P(\omega)/B]^{1/\kappa},
\]

so positivity and compactness are straightforward when the feasible set is nonempty.

**Useful constraint-qualification refinement:** for finitely many constraints \(E W^{-\kappa_j}\le1\), any available security with \(E_Pa>1\) gives a strictly feasible small mixture with cash, because each constraint's derivative at cash is \(-\kappa_j(E_Pa-1)<0\). If no security has expected payoff above one, all cash already maximizes every increasing concave utility by Jensen. Thus the familiar nontrivial inverse-power setting often supplies Slater directly; arbitrary convex decreasing constraints still require their own qualification.

### 14.4 Exact risk reparameterization [A]

Fix a feasible shadow \(s\), set \(m=\langle s,W\rangle\), \(R=sW/m\), \(\beta=1/(1+\kappa)\), and

\[
T_i=\frac{p_i^\beta s_i^{1-\beta}}{\sum_jp_j^\beta s_j^{1-\beta}}.
\]

Then

\[
\log E_PW^{-\kappa}
=\kappa\left[D_{1+\kappa}(T\Vert R)-D_\beta(P\Vert s)-\log m\right].
\]

This algebraic identity does not remove portfolio implementability constraints. On a known active single-event support, the reduced risk constraint is

\[
\sum_{\xi\in A\cup\{\perp\}}P^A_\xi(Q^A_\xi/z_\xi)^\kappa\le1,
\]

together with the fair-embedding inequalities in §4.3. It is an interpretation of the original calibration problem, not an automatic replacement algorithm.

### 14.5 FK-1/FK-2 — exact fractional Kelly versus CRRA [A/AC]

**Definition.** Given a fixed log-optimal implementation \((c^*,x^*)\), a fractional-Kelly scaling has

\[
x^{(f)}=fx^*,\quad c^{(f)}=1-f(1-c^*),\quad
W^{(f)}=1+f(W^*-1).
\]

Ordinary fractional Kelly has 0 <= f <= 1. Over-Kelly scaling permits f > 1 only while the displayed positions remain feasible; for that implementation, \(f\le1/(1-c^*)\) if it has a nonzero risky stake. In redundant markets it is useful to distinguish this ticket-scaling restriction from feasibility of the same wealth by another representation.

**FK-1: two nonconstant wealth levels with tight cash.** Suppose log-optimal \(W^*\) has exactly two values \(w_1<w_2\) and \(\sum s_i^*=1\). Write \(S_1,S_2\) for the shadow masses on the two levels. Since \(\langle s^*,W^*\rangle=1\), we have \(w_1<1<w_2\). For gamma > 0 define

\[
Z_\gamma=\langle s^*,(W^*)^{1/\gamma}\rangle,
\qquad
f_\gamma=\frac{w_2^{1/\gamma}-w_1^{1/\gamma}}
{(w_2-w_1)Z_\gamma}.
\]

The normalized power vector satisfies the **algebraic identity**

\[
\boxed{\frac{(W^*)^{1/\gamma}}{Z_\gamma}
=1+f_\gamma(W^*-1).}
\]

Both sides are affine functions on two points, have the same slope, and have shadow cost one; tight cash fixes the intercept.

For **gamma >= 1**, this vector is always feasible in every finite market: f_1=1, and strict concavity of t^(1/gamma) for gamma > 1 gives 0 < f_gamma < 1. It is a convex combination of cash and a log-optimal allocation, both shadow-tight. UN-1 then proves it is the CRRA optimum. No all-Inada universality assumption is needed.

For **0 < gamma < 1**, strict convexity gives f_gamma > 1. The same formula is optimal **iff its wealth is in the tight cone**. Nonnegative transformed cash in the selected log implementation is a sufficient condition, but is not automatic. A different representation could also provide feasibility. Therefore the unconditional “two levels and cash tight imply exact fractional CRRA in any market for every gamma” statement is false.

**Exact counterexample to the unqualified gamma < 1 statement.** Use three states, P=(11,42,11)/64, cash, and

\[
E=\{1,2\},\quad F=\{2,3\},\quad H=\{2\},\qquad
q_E=q_F=3/4,\quad q_H=21/40.
\]

The old log solution remains

\[
(c^*,x_E^*,x_F^*,x_H^*)=(1/16,15/32,15/32,0),
\quad W^*=(11/16,21/16,11/16),
\quad s^*=(1/4,1/2,1/4).
\]

The new H contract is log-slack because \(s^*(H)/q_H=20/21<1\). Thus there are precisely two log wealth levels and cash is tight.

At gamma=1/2, however, the optimum is

\[
\boxed{(c,x_E,x_F,x_H)=
(0,605/1497,605/1497,287/1497),}
\]

with

\[
W=(2420,6480,2420)/4491,
\qquad s^{(1/2)}=(9,21,9)/40.
\]

This is an exact certificate: the three funded wagers are tight, cash has score 39/40 < 1, the budget is one, and \(p_iW_i^{-1/2}/E_P\sqrt W=s_i^{(1/2)}\). Moreover

\[
\langle s^*,W\rangle=4450/4491<1.
\]

Every fractional ray payoff \(1+f(W^*-1)\) has old-shadow cost one, so **this CRRA optimum is not any fractional-Kelly wealth**, even allowing alternative ticket representations. The formula above would give f=512/281 and cash -199/281 in the log implementation, exposing its failure of feasibility. This strengthens the existing crossing-example warning by showing an optimum genuinely off the fractional wealth ray.

**FK-2: three or more distinct levels.** Fix gamma != 1. If the CRRA and log optima share the normalized shadow (UN-1), then \(W_\gamma=Z_\gamma^{-1}(W^*)^{1/\gamma}\). A strictly convex or strictly concave power cannot agree with any affine function at three distinct positive points. Thus no fractional-Kelly wealth equals \(W_\gamma\). Strict utility concavity and attainment on the feasible fractional segment imply a strictly positive utility gap from the best fractional allocation. **Only common shadow for this gamma is needed**, not universality for every Inada utility.

The constant-wealth case is excluded from the two/three-level classification. Non-tight cash also requires a different affine normalization and is not covered by FK-1.

**Prior-art boundary.** [L-MTZ10] explicitly explains that the familiar 1/gamma fraction is not a general discrete-outcome formula and gives the Bernoulli power-utility optimizer. Do not claim the binary nonlinear fraction or the failure of f=1/gamma as new. The contribution to check is the finite-menu/tight-shadow characterization, its feasibility boundary, and the multi-level obstruction.

<a id="sec-parlays"></a>
## 15. Parlays and interaction loss

### 15.1 PA-1 — log and CRRA factorization [A]

**Sources:** S1 §4.4; S5 §9.1; primary parlay paper. The normalized-shadow proof below slightly strengthens the source formulation by not requiring each isolated cash position to be positive.

For each independent event, solve its isolated CRRA problem with \(\gamma>0\), obtaining positive wealth \(W_\ell\), normalized marginal-utility shadow \(s_\ell\), and a unit-budget cash-plus-stake allocation. Form the outer product of those allocations across all partial tickets. Its total cost is one and its wealth is

\[
W(\omega)=\prod_\ell W_\ell(\omega_\ell).
\]

The product shadow \(s=\bigotimes_\ell s_\ell\) is feasible for every multiplicatively priced ticket: its score factors into isolated scores, each at most one, including the omitted-leg cash score \(\sum_i s_{\ell i}\le1\). Every funded ticket has all factors equal to one.

Moreover,

\[
\frac{P(\omega)W(\omega)^{-\gamma}}{E_PW^{1-\gamma}}
=\prod_\ell\frac{p_{\ell,\omega_\ell}W_\ell(\omega_\ell)^{-\gamma}}
{E_{p_\ell}W_\ell^{1-\gamma}}
=s(\omega).
\]

The utility gradient certificate proves optimality. For \(\gamma=1\), use the log shadows and obtain \(G^*_{\rm par}=\sum_\ell G_\ell^*\). Positivity of isolated cash is therefore sufficient but not necessary when one uses normalized shadows and the complete product menu. Do not transfer the theorem to missing parlays, nonmultiplicative loading, correlated physical events, or additional portfolio constraints.

**All CRRA is not all Inada — corrected complete quotation (v1.1).** Take two independent identical binary events with probabilities (3/5,2/5), favorable quote 1/2, and **complementary quote 11/20** in each event. Offer all nine partial product-priced tickets, including cash. Isolated log wealth is (6/5,4/5); the product log wealth has levels 16/25,24/25,36/25. The product shadow puts mass 1/4 in each of the four states.

Exactly four tickets are tight: cash, favorable E, favorable F, and E intersect F. Any ticket containing a losing leg has score at most (1/2)/(11/20)=10/11 < 1. Thus the tight cone is generated by 1, 1_E, 1_F, 1_(E intersect F). Powers of the factorized log wealth remain in that cone for all gamma > 0, so the normalized shadow is unchanged for every CRRA parameter. But the middle upper digital is 1_(E union F), whose unique expansion needs coefficient -1 on the intersection. It cannot be replicated in the nonnegative tight cone, and UN-2 fails.

**Why the complementary quote matters:** at complementary quote 1/2 both books are fair, all nine tickets are tight, and the four complete-state tickets generate the full nonnegative orthant. That different market is universal for every Inada utility. The underspecified v1.0 example must not be used without the explicit overpriced complements.

### 15.2 PA-2 — a precise conditional quartic theorem [AC]

**Source:** S5 §9.3 proposed this coefficient. The proof here supplies an explicit regular finite-state version. Matching every formulation in a revised manuscript still requires checking its parameterization and uniformity assumptions.

Assume a fixed finite number of independent events and a fixed supported singles model, with positive probability shadow laws \(S_\ell(\epsilon)\) uniformly bounded away from zero. Write isolated optimal wealth

\[
W_\ell=1+\delta_\ell,\qquad E_{S_\ell}\delta_\ell=0,
\qquad\|\delta_\ell\|_\infty=O(\epsilon).
\]

Let \(Q_0=\bigotimes S_\ell\), \(P=Q_0\prod_\ell(1+\delta_\ell)\). Assume the truncation

\[
W_0=1+\sum_\ell\delta_\ell
\]

is a feasible singles wealth; all feasible wealths have a common finite upper bound; and the considered global singles optimum lies in this same supported additive market. These conditions hold in the intended fixed-size, regular small-edge overround regime after checking prices, supports, and the cash budget. They are not uniform in an increasing number of events or vanishing reference probabilities.

Then

\[
\boxed{G^*_{\rm par}-G^*_{\rm sing}
=\frac12\sum_{\ell<k}
E_{S_\ell}\delta_\ell^2\ E_{S_k}\delta_k^2+O(\epsilon^5).}
\]

**Proof.** Put \(V=\prod(1+\delta_\ell)\), \(H_2=\sum_{\ell<k}\delta_\ell\delta_k\). Then \(V-W_0=H_2+O(\epsilon^3)\), and both wealths have \(Q_0\)-mean one. Taylor expansion of \(E_{Q_0}V\log(V/W_0)\), uniformly since \(W_0\) stays near one, gives

\[
G^*_{\rm par}-G(W_0)=\tfrac12E_{Q_0}H_2^2+O(\epsilon^5).
\]

Independence and mean zero make distinct pair interactions orthogonal, so the leading expectation is the sum in the box. For any zero-cost additive direction \(a\), \(E_{Q_0}aH_2=0\). Hence the restricted singles gradient at \(W_0\) is \(O(\epsilon^3)\). On the finite additive space, the log objective has a uniform strong-concavity bound in the \(L^2(Q_0)\) norm, using the positive reference probabilities, \(P/Q_0\) near one, and the common upper wealth bound. Optimizing away from \(W_0\) can therefore improve growth by only \(O(\epsilon^6)\). This does not change the quartic coefficient or the displayed remainder.

If the manuscript's local coordinates satisfy \(\delta_\ell=\epsilon\alpha_\ell^TZ_\ell^{(0)}+O(\epsilon^2)\), \(\alpha_\ell=C_\ell^{-1}a_\ell\), and \(E[Z_\ell^{(0)}Z_\ell^{(0)T}]=C_\ell\), this becomes

\[
\frac{\epsilon^4}{2}\sum_{\ell<k}
(a_\ell^TC_\ell^{-1}a_\ell)(a_k^TC_k^{-1}a_k)+O(\epsilon^5).
\]

The regularity assumptions are essential to that coordinate translation. This is not an all-prices, all-support-boundaries, or growing-m theorem.

### 15.3 Exact binary benchmark [A]

For two independent even-money bets with means \(m_1,m_2\in(0,1)\), put \(a=m_1m_2\). The exact Thorp fractions in §10.2 imply

\[
W_{\rm sing}=W_{\rm par}\frac{1-aZ_1Z_2}{1-a^2},\qquad Z_j\in\{-1,1\}.
\]

Since \(E_P Z_1Z_2=a\),

\[
\boxed{G^*_{\rm par}-G^*_{\rm sing}
=\frac{1+a}{2}\log(1+a)+\frac{1-a}{2}\log(1-a).}
\]

This is a binary KL divergence to the fair coin and expands as \(a^2/2+a^4/12+\cdots\). It exactly verifies the leading coefficient \(m_1^2m_2^2/2\). This identity is an elementary consequence of the known exact fractions; no independent novelty claim is made. The bundled high-precision checks reproduce the limiting coefficient.

<a id="sec-quantile"></a>
## 16. Quantile Kelly and remaining extensions

### 16.1 Cash-aware quantile Kelly [A for subproblem; first order in §16.4; O for finite-horizon extension]

**Source:** S5 §9.6. The primary quantile paper uses the fully invested Arrow–Debreu domain \(q\cdot W=1\). Optional cash instead gives

\[
\mathcal W_{\rm cash}=\operatorname{conv}\{\mathbf1,e_1/q_1,\ldots,e_n/q_n\},
\qquad q\cdot W=1+c(Q-1).
\]

The two domains are not interchangeable when \(Q\ne1\). Preserve the original theorem in its original domain.

For a count vector \(k\) of total N, set \(\hat p_i=k_i/N\), \(J=\{i:k_i>0\}\). Unrestricted maximization of the chamber monomial \(W^k\) on the cash polytope is empirical-law Kelly on J:

- If \(Q_J<1\), use zero cash and \(x_i=\hat p_i\) on J.
- If \(Q_J=1\), the same wealth is optimal, with the usual possible cash implementations.
- If \(Q_J>1\), solve \(\sum_{i\in J}\min(q_i,\hat p_i/c)=1\) and use clipped stakes on J, zero elsewhere.

Zero-count coordinates require the convention \(0\log(0/0)=0\) when writing the shadow entropy. This is an exact solution only to the **unrestricted monomial subproblem**. The optimizer can lie outside the relevant quantile chamber closure. Boundary intersections and chamber feasibility still require a new argument for the cash polytope.

The first-order fixed-profile, finite-IID extension is now proved as QK-2a in §16.4, including boundary exclusion and convergence of maximizing wealth to \(\max(c^*,p_i/q_i)\) in the single-event model. A complete cash-polytope chamber/boundary algorithm and higher-order or growing-model uniformity remain QK-2b; the original unrestricted monomial result above does not settle them.

### 16.2 Continuous outcomes and sequential models [O/AC]

For densities \(p,q>0\), \(\int p=1\), \(\int q>1\), the natural candidate is

\[
\int\min(q,p/c^*)=1,\qquad x^*=(p-c^*q)_+.
\]

The Gibbs argument suggests the result under suitable integrability and attainable-payoff assumptions. A full statement must specify the measure space, integrability of logarithms, finite/infinite values, and existence. In the fair infinite-state case, \(\operatorname*{ess\,inf}p/q\) can be zero, unlike the finite full-support cash interval.

Sequential conditional shadows suggest temporal KL decompositions and relative-wealth supermartingales. These require conditional feasibility, predictability, and integrability, and connect to established numeraire/e-variable theory. Do not multiply arbitrary unconditional one-step solutions and assume validity.

### 16.3 Other retained research directions

Approximate payoff coarsening; robust support cells under probability uncertainty; bounded-treewidth crossing menus; transaction limits; nonmultiplicative parlay prices; uniform lower-tail control for many events; and optimum-only rigidity of CARA additive or CRRA multiplicative factorization remain candidates. §23.4 proves the distinct all-prescribed-tilts CARA statement. Fixed transaction fees destroy convexity and require a different treatment. §22 supplies an exact criterion for a finite event-cap shadow set to be a polymatroid; arbitrary hypergraphs still do not qualify automatically.

### 16.4 QK-2a — first-order cash-aware quantile asymptotics [A]

**Scope and provenance (v1.3).** This supplies the first-order proof suggested in the conversation, extending the argument behind [L-QK], §8, to the actual compact cash-inclusive payoff set. It does not transfer the original chamber-boundary algorithm to that new set. The original **upper-tail** quantile convention is preserved:

\[
Q_\alpha^+(Y)=\sup\{t\ge0:\Pr(Y\ge t)\ge\alpha\},\qquad0<\alpha<1.
\]

Let W be any compact convex subset of R_+^n with a positive feasible vector, and let p>0 be a fixed finite state law. Repeat the **same** one-period profile w independently N times. Write Z_N(w)=sum_i hat p_{N,i} log w_i, with a positive count in a zero-payoff coordinate giving minus infinity. Let q_{N,alpha}(w)=N^(-1)log Q_alpha^+(exp(N Z_N(w))), with log0=-infinity. If w* is the unique log optimum, then

\[
\boxed{\max_{w\in\mathcal W}q_{N,\alpha}(w)\longrightarrow V(p),\qquad
w_N\longrightarrow w^*}
\]

for exact maximizers and for sequences whose scaled-log-quantile suboptimality tends to zero. Strict concavity already gives uniqueness under the displayed convex/full-support hypotheses.

**Proof.** Choose w0>0 in W, m0=min_i w0_i>0, and M>=max(1,max_{w in W,i}w_i). The reference q_{N,alpha}(w0)>=log m0 for every N. With probability tending to one, all empirical frequencies satisfy hat p_{N,i}>=p_i/2. On that common event, if w_i<=delta<M, then

\[
Z_N(w)\le (p_i/2)\log\delta+(1-p_i/2)\log M.
\]

Choose delta>0 so that the right side is below log m0-1 for every i. For large N the exceptional-event probability is less than alpha. Therefore the upper-tail quantile of any such boundary-near w is below log m0-1. All asymptotically optimal profiles eventually lie in the fixed compact positive region W_delta={w in W:min w_i>=delta}.

On W_delta, all log coordinates are uniformly bounded, so

\[
\sup_{w\in\mathcal W_\delta}|Z_N(w)-\sum_i p_i\log w_i|
\le K_\delta\|\hat p_N-p\|_1\longrightarrow0
\quad\text{in probability}.
\]

Once the failure probability is smaller than min(alpha,1-alpha), both quantile bounds follow uniformly: the upper-tail quantile is within any prescribed eta>0 of the deterministic log objective for every w in W_delta. This proves uniform objective convergence on the relevant region. Compactness and uniqueness then give value and argmax convergence. At each finite N a maximizing profile exists: the upper quantile of the finitely many continuous terminal monomials is a finite maximum of minima over subsets whose masses sum to at least alpha. Hence it is continuous and attains a maximum; the positive reference makes its maximal logarithm finite.

For a single overround event, the limiting profile is exactly max(c*,p_i/q_i). For any fixed finite simultaneous menu the same theorem applies to its compact attainable set, without assuming that the states are independent **within** a period. Across periods the fixed profile and IID law are essential. Adaptive strategies, a growing state space, horizon-dependent alpha, uniformity near vanishing probabilities, finite-horizon pruning, and higher-order optimizer expansions are not proved here. QK-2b and the corresponding portions of Q8 remain open.

### 16.5 SQ-1 — finite-tree conditional shadow construction [AC; numeraire framework L]

On a finite exogenous event tree of horizon T, suppose each node has a finite nonnegative menu containing cash, positive conditional probabilities, and a conditional log optimum R_t*>0 with **tight cash**. Opportunities do not depend on the chosen allocation or wealth level, and each period permits normalized reallocation without carryover frictions. The conditional shadow inequalities are

\[
E[1/R_t^*\mid\mathcal F_{t-1}]=1,
\qquad E[R_t/R_t^*\mid\mathcal F_{t-1}]\le1
\]

for every feasible predictable one-period return R_t. Therefore

\[
N_t=\prod_{k\le t}R_k^*,\qquad Z_t=1/N_t
\]

give a positive P-martingale Z with E Z_T=1, a probability Q_T with dQ_T/dP=Z_T, and

\[
\boxed{D(P_{0:T}\Vert Q_T)=E_P\log N_T.}
\]

The ratio of any admissible multiplicative wealth process to N is a P-supermartingale, by the second conditional inequality. Finite branching and horizon make the required integrability explicit. Log additivity and exogenous normalized opportunities make the nodewise log choices dynamically optimal in this model.

Under Q_T all feasible long-only one-period returns have conditional expectation at most one; equality holds on funded activities. Do not call Q_T a martingale measure for every unfunded security. Without tight cash, Z is only a supermartingale and need not define a probability without a cemetery-state or subprobability treatment. No infinite-horizon uniform integrability or dynamic transaction-cost theorem follows automatically. General numeraire/e-variable theory remains prior work [L-RIPr].



<a id="sec-tests"></a>
## 17. Reproducible audit evidence

### 17.1 Files and exact versus numerical meaning

**Historical v1.0 archive description.** The earlier bundle contained the following files; they are not supplied or rerun in the present v1.3 incremental bundle. The historical v1.3 artifacts are specified in §17.9; current v1.4 availability and executions are specified in §17.10.

- `verification/audit_checks.py`: the actual script used for this compilation.
- `verification/audit_results.json`: the recorded output, seed, and library versions.
- `source_manifest.json`: original-source titles, byte sizes, and SHA-256 digests.

Run from the bundle directory:

```bash
python verification/audit_checks.py --output verification/audit_results.json
```

The script uses Python's `Fraction` for exact laminar certificates and NumPy/SciPy/SymPy/mpmath for other checks. It enumerates **small** product state spaces intentionally; it is not the proposed scalable Laplace implementation.

### 17.2 Original v1.0 recorded run (preserved, not newly rerun in v1.1)

Seed: **20261015**.

| Check | Reproduced result | Evidentiary meaning |
|---|---|---|
| Laminar solver | 120 random trees, 3–24 states; 463 negative-net-price nodes; 3 zero-cash optima | Every budget equality, nonnegative stake, dual cap, and funded equality checked exactly with rational arithmetic |
| Explicit laminar regressions | Equal final plateau, existing-kink cap, and original four-state worked example | Three additional exact-rational passes |
| CRRA transforms on selected laminar examples | Maximum normalized-shadow discrepancy \(7.78\times10^{-16}\) | Floating algebraic consistency, not an interval bound |
| Single-event identities | 100 random examples; maximum tested discrepancy \(6.11\times10^{-15}\) | Floating sanity check alongside the proofs |
| Two-event contraction solver | 30 random cases; maximum budget discrepancy \(2.94\times10^{-14}\); maximum score excess \(3.47\times10^{-13}\) | Floating residual diagnostics |
| Direct two-event comparison | 12 independent constrained optimizations; max growth difference \(1.67\times10^{-14}\) | Independent algorithm comparison on small cases |
| M-matrix Jacobian | Positive definiteness and row dominance checked; max finite-difference discrepancy \(2.18\times10^{-10}\) | Numerical derivative check |
| Three-event normalized blocks | 8 random cases; monotone completed-block growth; at most 23 sweeps | Floating convergence examples, not a uniform rate theorem |
| Direct three-event comparison | Max growth difference \(8.98\times10^{-15}\) | Small-instance comparison |
| Crossing cubic | Exact polynomial and irreducibility over \(\mathbb Q\) | Symbolic calculation |
| Even-money formulas | Exact budget identity and equivalence to Thorp form | Symbolic calculation |

Floating score excesses are not interval-certified uses of the log L theorem. The theorem becomes a rigorous numerical bound only after arithmetic and any integration errors have been propagated into an upper score enclosure.

### 17.3 Reproduced misspecification example

True favorable probabilities \((.75,.72)\), model probabilities \((.55,.55)\), active prices \((.45,.42)\), and original complementary prices \((.65,.70)\) give the same active legs under both models. The computed values are

\[
\mathcal R=0.10905916703595606,
\]

\[
\sum_\ell D(p_\ell\Vert\hat p_\ell)=0.146741008039898,
\quad\Delta_{\rm shadow}=0.03768184100394195.
\]

These reproduce the conversation's rounded values.

### 17.4 Corrected vig table

For \(P=(.7,.3)\), base quotes \((.5,.5)\), and proportional multiplier t, use the maximal-cash fair representation at t=1 and the unique overround representation for t>1.

| t | Cash | Fraction wagered | Optimal log growth |
|---:|---:|---:|---:|
| 1.00 | .6000000000 | .4000000000 | .0822828785 |
| 1.05 | .6315789474 | .3684210526 | .0635177519 |
| 1.10 | .6666666667 | .3333333333 | .0471739073 |
| 1.15 | .7058823529 | .2941176471 | .0332051977 |
| 1.20 | .7500000000 | .2500000000 | .0216008541 |
| 1.25 | .8000000000 | .2000000000 | .0123870143 |
| 1.30 | .8571428571 | .1428571429 | .0056303766 |
| 1.35 | .9230769231 | .0769230769 | .0014445386 |
| 1.40 | 1 | 0 | 0 |
| 1.45 | 1 | 0 | 0 |

This replaces the earlier incorrect illustrative chart entries. The exact support exit is t=1.4.

### 17.5 Identical-binary cash at p=.6, q=.5

| Number of events | Optimal cash | Ratio to \(6(.4)^m\) |
|---:|---:|---:|
| 2 | .6153846153846154 | .6410256410 |
| 5 | .1730977056115817 | 2.8173454689 |
| 10 | .001148927918966316 | 1.8261717462 |
| 20 | \(8.147543066577415\times10^{-8}\) | 1.2350245419 |
| 50 | \(8.178411266796747\times10^{-20}\) | 1.0752714859 |

The fixed-parameter rate is now explicit in SI-5. The v1.0 values above are preserved. The v1.1 harness solves for the ratio to the exponentially small leading cash at 110 decimal working precision; these are high-precision diagnostics, not interval-certified enclosures.

| m | c_m / [6(.4)^m] | m times (ratio minus one) | m^2 times (ratio minus 1 minus 10/(3m)) |
|---:|---:|---:|---:|
| 10 | 1.8261717462004274 | 8.261717462004274 | 49.28384128670940 |
| 20 | 1.2350245419198192 | 4.700490838396384 | 27.34315010126102 |
| 50 | 1.0752714858658339 | 3.763574293291696 | 21.51204799791814 |
| 100 | 1.0353444293331594 | 3.534442933315935 | 20.11095999826021 |
| 200 | 1.0171536630408850 | 3.430732608177004 | 19.47985496873404 |

The last two columns tend to 10/3 and 170/9, respectively. Constants depend on p,q; no parameter-uniform approximation near zero edge is claimed.

### 17.6 Supplied independent floating implementations — rerun in v1.1 [N]

The reviewer supplied `heap.py` and `cd.py`. They are archived unchanged under `sources/claude/`; original stdout, checksums, and library versions are recorded by `verification/revision_checks.py`. Their status is now **independent floating reimplementation, supplied and reproduced**, not reported-only and not exact/interval-certified. The previous 100/400-tree claims whose code is still unavailable remain [R]. None of these counts is pooled with the v1.0 rational tests.

**heap.py:** the seed-7 run reproduces exactly 2000 trees, 2815 negative-net-price nodes, and 485 zero-cash solutions. The recorded worst budget/score/nonnegativity residual is 1.2878365041046891e-11. The print label says logL, but the code actually records L-1. The wrapper and this record do not silently reinterpret that number as a rigorous gap.

This program uses NumPy floats and a v <= 1e-15 slope heuristic. It uses `heapq` and pushes every item of each smaller child heap into the largest; it does not implement the genuine meld operation used in LA-2's O(N log N) proof. Treat it as a correctness prototype, not as empirical proof of that asymptotic complexity or of robustness for arbitrarily tiny positive slopes. The original exact-rational leftist-heap harness remains a separate, complementary check.

**cd.py:** the supplied seed-3, 4-event/4-outcome run reproduces cost 1.0000000000000089 and cash score about 0.9999999999999971. Every event's computed active support agrees with the isolated threshold. Its reported risky-only logL is 2.2204460492503128e-16. However the displayed code takes a maximum over risky scores and 1, not the actual cash score; and the approximate cost is not exactly one.

For an unnormalized candidate with cost C, the correct normalized-portfolio diagnostic is

\[
\boxed{L_{\rm unit}=C\max_j E_P[a_j/W],\qquad a_0=1.}
\]

The wrapper recomputes all scores, includes cash, and obtains log L_unit approximately **8.88e-15** (ordinary floating summation order changes the last few ulps). This does not indicate a material optimization error, but it is the correct object to report. A rounded maximum below one must trigger arithmetic/error analysis, not manufacture a zero-gap proof.

The supplied CD program explicitly enumerates 4^4 states, uses fixed root brackets and a fixed 200-sweep schedule, and updates cash separately from each event. It is not the scalable Laplace oracle, nor the exact overlapping cash-plus-event block U2/SI-4 implementation. An unused import of `minimize` is not an external-optimizer comparison.

### 17.7 New v1.1 exact regressions and comparative-statistics diagnostics

`verification/revision_checks.py` performs exact SymPy checks for: nine versus four tight tickets in the repaired parlay example; the three-state off-fractional-ray gamma=1/2 counterexample; its budget and every KKT score; and the rational old-shadow cost 4450/4491. The subalgebra full/coarse discrepancy example is also evaluated numerically against its exact derivation.

The comparative-statistics test constructs **10000 independent-product optimal fixtures**, seed 151026, with 2–4 events and 2–4 coarsened outcomes per event. It does not solve 10000 optimization problems: choose positive additive payoff increments and baseline one, rescale so E(1/W)=1, and define active prices by q_j=E(1_j/W). The budget then follows algebraically. Adding 0.1 to each synthetic inactive quote yields a strict-overround original book. This construction makes it possible to inspect the exact local derivative formula ST-4 at known interior optima.

No cross-event entry was below -1e-7; the smallest computed entry was about 1.27e-9. Maximum Jacobian asymmetry was 2.32e-13; the largest KKT residual was 5.65e-16; no negative-semidefiniteness check failed at tolerance 1e-7. A separate price-perturbation/root-solve finite-difference test differed from the analytic Jacobian by at most 5.07e-8 at step 1e-5. These are floating checks, not sign certificates, and **the cross-event sign conjecture remains open**.

The cash expansion in §17.5 was checked with 110 decimal working precision; its first-order observations reproduce Claude's reported values and its second-order scaled remainder is consistent with 170/9. The proof, not the numerical trend, establishes the asymptotic coefficients.

Run the revision checks from the bundle root:

```bash
OPENBLAS_NUM_THREADS=1 python verification/revision_checks.py
```

The original v1.0 harness and its recorded results are preserved unchanged. This revision does not relabel them as newly executed tests.

### 17.8 Version 1.2 single-event audit: archived source, exact reruns, and new checks

**Package boundary.** S8 is the supplied `kelly_linear_algorithms_2026-10-16.zip`; its original zip and all seven extracted files are preserved unchanged under `sources/`. The separately supplied README matches the zipped README byte-for-byte. The v1.2 bundle is an **incremental update bundle**, not a reconstruction of the full v1.0/v1.1 archive. It contains the unchanged uploaded v1.1 master but does not contain the old S1–S7 source files or their unavailable verification scripts. References to those inherited artifacts remain historical paths, not claims that they are newly present or rerun here. See `BUNDLE_README.md` and `revision_manifest_v1_2.json`.

**Archived exact suite, actually rerun.** `sources/single_event_algorithms/exact_reference.py`, seed 20261016, reproduced its saved JSON byte-for-byte: 1,000 random rational markets plus four edge cases, each solved with budgets 0, 2 and 4, for **3,012 principal solver calls**. All compared exactly with its sorted reference and passed exact budget and shadow-normalization checks. Fallback counts were 1,004, 51 and 0 respectively. Four additional staircase cases n=10,20,40,80 each compare an effectively unguarded call with a 4n-guarded call; these eight calls are outside the 3,012 count. The original script, saved result and rerun output remain distinct files.

**Additional v1.2 checks**, in `verification/v1_2_checks.py`, use Python Fraction and seed **2026101602**. The independent *oracle algorithm* enumerates every proposed support in small markets; it does not invoke the source's sorting or selection routines. This is algorithmic cross-checking, not independent human review.

| New check | Exact result | Limitation/meaning |
|---|---|---|
| Exhaustive-support oracle | 252 distinct fixtures, 1–9 states | 240 seeded random cases plus 12 explicit/extreme cases; the oracle itself is deliberately exponential |
| Solver comparisons | 756 input orders, each at budgets 0,1,2,4: **3,024 calls** | Every result agreed exactly with the exhaustive oracle |
| Threshold tie | All **120 permutations** of one five-state tie fixture | Additional calls, not part of the 3,024 count |
| Admission invariant | **1,656 admissions** checked individually | Checked positivity, strict threshold decrease, subset validity, and the exact omitted-stake identity |
| Deferred active outcomes | **280** visits failed an early test although the outcome was ultimately active | Confirms the implementation must retain failures for reconsideration; not a probability estimate |
| Quadratic certificate | **1,260** feasible-competitor gap identities | Exact equality and nonnegative remainder, including competitors with zero coordinates |
| Extreme arithmetic | Rational gaps as small as 10^(-50) | Checks tiny overround/cash and perturbations on both sides of a support tie; not a floating stability test |
| Input handling | **7** invalid model inputs rejected | Strict-overround model, positive entries, normalization and matching lengths |
| Nonextension to coupled markets | Quadratic u=29/100; nonzero exact KL derivative -38200/119567 | Confirms the scope boundary in SE-5 |

The new staircase audit covers n=3,10,40,80,160, checking the explicit reciprocal-cash formula and every unguarded admission. At n=160 the unguarded count is **12,879**, while the 4n fast path uses **634** inspections before the fallback. The fallback's recorded outer partition visits are 297. These counters do not equal total primitive operations: the Python `median_comparisons` field omits outer group sorting, and both languages' visit fields omit some comparison/summation work. Complexity follows from the proof, not from treating these counters as a full operation count.

**Floating C++ benchmark, actually rerun separately.** The unchanged `benchmark.cpp` was compiled with `g++ -O3 -std=c++17` and run at n=1,000,000 with five timing repetitions for each of five synthetic families and six methods. All non-timing output columns match the archived one-million-entry CSV exactly; timings differ. Maximum recorded cash discrepancy against its floating sorted reference is **1.0947027e-14** and maximum normalization residual is **5.1757643e-15**. These are diagnostics, not interval bounds. The old 200,000-entry CSV is archived but **not newly rerun**.

| Family | Balanced pivot, new ms | Pseudorandom pivot, new ms | Guarded 4n, new ms | Guarded 4n, archived ms |
|---|---:|---:|---:|---:|
| Mild price noise | 68.802920 | 41.508006 | 17.370554 | 34.519988 |
| Wide price noise | 71.864729 | 21.699208 | 10.585983 | 17.622346 |
| Independent probability/price weights | 73.610822 | 24.120996 | 18.909056 | 20.519260 |
| Sparse favorable outcomes | 7.426436 | 3.827900 | 3.045245 | 5.694387 |

The full CSV also includes all cash, full-median pruning, sorting and the 2n guard. There is one seeded input per family, not a many-dataset comparative study. Timing excludes copying the input and constructing the final stake vector consistently across methods. The all-cash case is trivial and its precheck can be added to any baseline. No published optimized quadratic-knapsack or radix/bucket implementation was benchmarked. Different repeated timings on identical arithmetic paths are a reason not to claim a universal constant-factor advantage or fastest-known status.

Environment, source hashes and fresh outputs are recorded separately. Reproduce the exact checks with:

```bash
python sources/single_event_algorithms/exact_reference.py > verification/v1_2_source_exact_rerun.json
python verification/v1_2_checks.py
```

To reproduce the illustrative timing (not its exact wall-clock values):

```bash
g++ -O3 -std=c++17 sources/single_event_algorithms/benchmark.cpp -o /tmp/kelly_v1_2_benchmark
/tmp/kelly_v1_2_benchmark 1000000 5 > verification/v1_2_benchmark_rerun_1m.csv
```

No inherited v1.0/v1.1 numerical claim is upgraded merely because the new single-event checks pass.

### 17.9 Version 1.3 integration audit and reproducible checks

**Available inputs.** This incremental bundle preserves the uploaded v1.2 master, the available v1.1 master, S9's original three-file zip, and its byte-identical extracted contents. The separate S9 Markdown matches its zipped counterpart. S1–S8 implementation archives and their old execution environments were not supplied here. Therefore no v1.0/v1.1/v1.2 test, benchmark, manual-recovery operation, or performance result is represented as newly rerun.

**S9 rerun.** The unchanged `pf_majorization_exact_checks.py` was inspected and run in a separate working directory. Its JSON output reproduced the archived JSON **byte-for-byte**. It verifies the three small examples described in S9: a universal crossing menu, a nonuniversal crossing menu with an infeasible power transform, and a rational packing-dilation fixture. This is an execution of available code, not independent peer review. Archived source and output files remain unchanged.

**New exact/symbolic tests.** `verification/v1_3_checks.py`, seed **2026101603**, uses Python `Fraction` and SymPy. It does not call an approximate optimizer and label the residual an exact result. The finite assertions supplement the analytic proofs; they do not establish their universal quantifiers.

| New test family | Actual successful checks | Meaning and scope |
|---|---:|---|
| Two-sided bounded-simplex projection | 48 fixtures; 696 exact gradient certificates | Several convex generators share the candidate; rational competitor and cap signs checked. |
| Common utility implementations | 144 exact power-utility implementations | Budget, sign of Arrow holdings, and supporting shadow checked. |
| Nonunique normalization plateau | 3 distinct parameter values | Same clipped vector at different normalizing scalars. |
| Robust TV threshold | 50 rational fixtures | Half-L1 threshold and clipped-law attainment checked. |
| Effective-rank/prefix geometry | 48 subset-cap fixtures; 288 permutation tests | 36 ranks submodular, 12 not; greedy-prefix feasibility compared in explicit small polytopes. |
| Polymatroid-base convex optimality | 32 coverage-polymatroid fixtures; 3,072 exact gradient certificates | Several generators compared against exact greedy bases. |
| Parametric rank minimizers | 94 exact threshold tests | Strict lower density sets minimize r(A)-t p(A). |
| Shadow MTP2 | 36 product-tilt fixtures; 3,024 lattice-pair inequalities | Exact rational CRRA powers; not a numerical proof of the all-utility theorem. |
| Strictly improving top doubles | 72 exact certificates | Full product support and two nonconstant funded event increments. |
| CARA product completion | 9 partial tickets in one exact fixture | All normalized ticket scores <=1 with cash 377/532. |
| Zero-price-row obstruction | 1 exact counterexample | Identical positive-price rows are not sufficient: a slack row overloads an upper digital by 11/10. |
| Packing dilation | 9 rational power transforms | Feasibility after the stated beta=3 dilation. |
| New-claim expansion | 2 symbolic fixtures | Unhedged K=2/3 and nontrivially hedged residual K=3/2; first stake and second value derivatives match FV-1. |
| Upper-tail quantile order statistics | 4 exact binomial fixtures | Uses alpha=9/10 at N=10,30,100,300; confirms the quantile convention, not general asymptotic convergence. |

The exact binary log shadow in DP-2 is also checked. The robust illustration uses TV=3/20 and chi-square=3/28; its displayed KL decimal is an ordinary floating evaluation of an exact logarithmic expression, not an interval enclosure. The quantitative source rerun is kept separate from the new counts.

**New zero-price-row regression.** Take C with rows (1,1), (1,1), (4/5,7/5); p=w*=(3/4,1/4); and y=(1/2,1/2,0). Then s=(1,1) certifies the log optimum, and the unpriced row's old load is 19/20. The all-user normalized digital (1/2,1/2) has load 11/10 in that row. Thus the two positive-price rows are identical but all-utility universality fails. This records the correct one-way use of PF-3's rigidity corollary.

**Fresh environment:** Python 3.13.5 and SymPy 1.14.0. The new script records its environment and limitations in `verification/v1_3_results.json`. No runtime speed comparison, numerical solver-convergence claim, or interval-certified approximate-support result is inferred from these tests.

Reproduce from the bundle root:

```bash
python verification/v1_3_checks.py
mkdir -p /tmp/pf_s9_rerun
cp sources/pf_majorization/pf_majorization_exact_checks.py /tmp/pf_s9_rerun/
(cd /tmp/pf_s9_rerun && python pf_majorization_exact_checks.py)
```

The archived rerun used `verification/source_rerun/`; its JSON and stdout are retained separately. The manifest records original/input hashes and new output hashes. Structural validation additionally checks section anchors, claim-index coverage, balanced Markdown/math delimiters, and the exact unchanged parent/source copies. Passing syntax checks is not a mathematical proof.



### 17.10 Version 1.4 parimutuel audit and reproducible checks

**Available inputs.** The uploaded v1.3 master and the earlier v1.1 master are preserved byte-for-byte under `previous/`. Only those master files and the present conversation were available; the v1.2 master, S1–S9 packages and all older verification scripts were not supplied in this revision. Earlier bundle descriptions retain their historical meaning. The conversation's claimed tests on 3, 5, 20 and 100 horses had no available script/seed/output; they remain reported-only. The fresh checks below are not labeled reproductions of those unknown runs.

**New code and seed.** `verification/parimutuel.py` implements a floating two-scalar reference, a sorted price-taking reference, a rank-two correction and a separate exact-rational upper-gap checker. `verification/v1_4_checks.py`, seed **2026101604**, records exact Fraction/SymPy assertions, approximate optimizer comparisons, rational certificates for the approximate stakes, and 90-digit asymptotic calculations. The source and outputs were actually executed in this revision. These are independent algebra/algorithm cross-checks within this audit, not independent human peer review.

| Test family | Actual checks | Meaning and scope |
|---|---:|---|
| Exact pool/mixture/shadow identities | 120 rational fixtures, 2–8 categories | PM1–PM5 normalization, wealth representation, discrepancy identity and nonnegative cap slack; zero stake components allowed. |
| Rational gaps at arbitrary candidates | 120 | Exact nonnegative global upper bounds from rational arithmetic and downward square-root enclosures. |
| Convex pool image and constant-share cash direction | 80 rational fixtures | Exact feasibility of convex pool-coordinate mixtures, statewise wealth concavity, and the common tau-epsilon improvement. |
| Quadratic root | 2 symbolic identities | The positive root satisfies PM8 and equals the rationalized PM9 expression. |
| Perturbation derivative/Hessian/Woodbury | 2 rational symbolic fixtures | Direct differentiation of the unreduced objectives agrees with PM17–PM20; exact linear-system checks. |
| Endogenous scalar solver | 64 fresh seeded fixtures, 2–8 categories | Positive cash, nonnegative stakes, ratio-prefix diagnostics and newly computed exact rational growth-gap upper bounds. |
| Separate transformed SLSQP comparisons | 16 attempts: 13 success flags, 3 line-search failures | Successful-run maximum growth difference 9.25e-13; failed runs are retained as failures, not quietly counted as successful verification. |
| Fresh size checks | 4 new fixtures: 3, 5, 20, 100 categories | New seeded computations and exact rational candidate gaps; not reconstructions of the old unarchived tests and not speed benchmarks. |
| Large-pool asymptotics | 6 roots at 90 decimal working precision | H=25,50,100,200,1000,10000; scaled loss and regret diagnostics, not interval root isolation. |
| Support-boundary guard | 1 | The floating correction routine deliberately rejects a near/exact inactive tie rather than claiming a same-face fourth-order expansion. |
| Nonlinear shadow normalization | 1 exact rational optimum | Positive cash but sum(P/W)=245/248<1 and a violated fixed-price cap; globally certified by Gamma=0. |
| Fixed-vs-finite support change | 1 exact rational optimum | Finite-pool support {1} versus price-taking support {1,2}, as in §25.4. |

Across the 64 seeded solutions and four fresh size fixtures, the largest unrounded rational certificate was below **8.60e-16 nats**. The JSON records an **outward-rounded rational upper bound** for each, together with the original rational model and exact dyadic candidate stakes. This statement concerns those finite candidates under those exact inputs. It does not certify unknown market probabilities, all floating arithmetic, or future solver calls.

The smallest raw floating tangent-gap diagnostic in the 64-case batch was approximately **-1.96e-15**. It was not clipped into a zero-gap proof. The exact checker independently produced a nonnegative bound. The three SLSQP failures reported “Positive directional derivative for linesearch”; their growth discrepancies were approximately 9.06e-10, 3.20e-10 and 1.39e-10. The direct scalar candidates still had their own rational certificates. An initial audit assertion requiring all comparison-solver success flags failed; the final record preserves the non-successes explicitly rather than dropping those test cases.

For P=(.45,.38,.17), a=(.28,.27,.45), D=.9, the exact leading liquidity coefficient is 3501853/13230000. The second-order unadjusted-regret coefficient is 1455381977720603/4750893000000000. Newly computed scaled values are:

| H | H times optimal liquidity loss | H^2 times unadjusted regret | H^4 times corrected regret |
|---:|---:|---:|---:|
| 25 | .2445698390 | .2768299970 | .2207548652 |
| 50 | .2542664038 | .2910168643 | .2301209392 |
| 100 | .2593827229 | .2985281638 | .2352247520 |
| 200 | .2620119877 | .3023949670 | .2378935455 |
| 1000 | .2641506697 | .3055436349 | .2400881443 |
| 10000 | .2646362690 | .3062589744 | .2405894616 |

The first two columns approach their independently derived exact coefficients. The last is numerical evidence consistent with the fourth-order upper bound, not a proof of its limit or a newly proved fourth-order coefficient. The earlier three-horse H=1 illustration is recomputed as x_1=0.11469537480420117, cash=0.8853046251957988, G=0.019929461601278595; its other stakes are zero. Additional floating support-change examples are recorded separately from the exact counterexample.

**Environment:** Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, mpmath 1.3.0. Reproduce from the bundle root:

```bash
OPENBLAS_NUM_THREADS=1 python verification/v1_4_checks.py
```

The symbolic/rational proofs, rational per-candidate bounds, ordinary floating solver outputs and high-precision root diagnostics retain different meanings. No runtime-performance table, interval-certified root algorithm, global tolerance-complexity theorem or empirical fastest-known comparison is supplied. No inherited experiment is newly rerun merely because these new checks pass.


### 17.11 Version 1.5 fixed-dividend WPS audit and fresh verification

**Inputs actually available.** The uploaded v1.4 master is the sole parent; the earlier v1.1 upload is also preserved unchanged. S10 was recovered from Library as its original LaTeX bytes. C-WPS is newly written from the current context. No older source-code/benchmark archive was supplied, and no inherited experiment is reported as newly rerun. This is not a line audit of every inherited mathematical section.

**New code.** `verification/structured_oracles.py` implements reference inclusion/coarsening, product-weight pricing, elementary-symmetric and distinct-rank dynamic-programming kernels, including exact gradients/Hessian-vector products. `verification/counterexample.py` gives a separate exact-rational certificate of the greedy path, using scalar bisection and a rational contraction cube instead of an approximate optimizer. `verification/v1_5_checks.py`, seed **2026101605**, executes the new regressions and records the environment. These are research kernels/checkers, not a complete fast wagering solver or production quadrature package.

| Test family | Actual successful fixtures/checks | Meaning |
|---|---:|---|
| Arbitrary dependent top-k | 72 fixtures, k=2,3,4 | Formal log coefficients, inclusion inversion, all omitted scores, gradient/Hessian-vector, rational complete-score bound; eligible zero-cash occupied cells. |
| Product-weight top-k | 48 fixtures | Coarsened law, leave-one-out and nonnegative reverse pricing, differentiated symmetric kernel versus exact enumeration. |
| Ordered WPS kernels | 36 fixtures | Inclusion-exclusion and nonnegative eight-mask recurrence agree; exact gradients/Hessian-vector products agree with ordered-state enumeration. |
| Explicit zero-cash boundary | 1 | Positive actual wealth but finite-difference route correctly rejects c=0. |
| Strict-overround zero-cash optimum | 1 | Exact Q=43/20, budget, degrees, cash score 9/10 and positive terminal wealth. |
| Correlated two-horse reduction | 2 symbolic/rational fixtures | Cubic degree/leading coefficient and exact four-horse global example. |
| Nested WPS transforms | 4 exact power implementations | Positive increments, budget and common-shadow ratios for powers 1,2,3,4. |
| Four-point CRRA obstruction | 48 exact sign checks | Quadratic/cubic power rectangle differences on 24 rational fixtures. |
| Rank-one raw-greedy counterexample | 1 complete path | Exact initial/final portfolios; rational scalar enclosure and contraction enclosure at intermediate faces. |
| Laplace integration | 3 fixtures at 65 decimal precision | Objective and cash scores versus direct sums, including zero cash; largest observed discrepancy below 3.5e-64, not an interval certificate. |
| Nested model regret | 1 high-precision identity | Common-chain coarsened KL identity; numerical rather than exact log evaluation. |

The exact greedy certificate has a three-dimensional radius 10^(-8) box, derivative norm below 2.9471221e-7 and center shift below 2.9e-13. Its actual rational bounds, all input fractions and price comparisons are in `verification/greedy_counterexample_certificate.json`. The new proof replaces the older unarchived residual/curvature assertion; it is not labeled a rerun of a nonexistent script. The underround/raw-greedy restriction is retained.

**Environment:** Python 3.13.5, SymPy 1.14.0, mpmath 1.3.0. Exact checks use Fraction or symbolic algebra. High precision is not outward interval certification. There is no runtime comparison, complete fast solver, fitted probability model or uniform convergence/precision theorem. Reproduce from the bundle root:

```bash
OPENBLAS_NUM_THREADS=1 python verification/v1_5_checks.py
python verification/counterexample.py
```

`AUDIT_v1_5.md` records claim dispositions and limitations. `changes_v1_4_to_v1_5.diff` and `revision_manifest_v1_5.json` preserve exact text/file changes. Structural validation checks anchors, delimiters, IDs and unchanged parent/source hashes; those checks are not mathematical proofs.

<a id="sec-plan"></a>
## 18. Manuscript plan and research queue

### 18.1 Recommended paper architecture

**A — implicit cash and information geometry.** Lead with the corrected elementary single-event theorem, the capped shadow construction, exact constrained coarsening, allocation/model regret, and vig sensitivity. Include signal value and robust geometry only if they do not overwhelm the exposition. General duality, decision-theoretic scores, and Cover's iteration are attributed background, not headline novelty. The confirmed Cover–Thomas comparison, a concise SE-5 quadratic lemma, and the SE-6 complexity corollary fit naturally here; keep the full guarded implementation and timing tables in a separate algorithm note.

**B — structured markets and utility-independent shadows.** Lead with the exact digital criterion and the new all-beliefs positive-polar classification, then separate fixed-price effective-rank submodularity from all-positive-quote laminarity. Present the laminar heap as an efficient application of established methods, with its actual computational model. Put the broader unshifted-majorization proof and detailed literature comparison in a focused note, rather than conflating classical sufficiency, the restricted converse, and priority.

**C — independent singles computation.** Lead with the two-event contraction, a posteriori bound, and M-matrix; then exact cash-plus-event blocks, shared transform evaluation, and certified error accounting. Benchmark against Newton and Cover updates. A proof of a uniform many-event contraction is an attractive extension, not a prerequisite to accurately publishing the two-event theorem.

**D — economic allocation and proportional fairness.** Organize the supporting-price explanation, exact Fenchel/KL loss decompositions, cumulative-load universality test and approximate CRRA transfer as an exposition with structural consequences. The objective is clarity and useful extension, not novelty of information theory itself. DARA/CARA completion and two-sided Arrow robustness can be separate short results with their own hypotheses.

**E — parimutuel impact and computation.** Lead with the exact finite-pool shadow loss, the convex pool-coordinate oracle/certificate, and the large-pool coefficient and rank-two correction. Keep physical payout rules, support boundaries, numerical evidence and historical comparison explicit. This is a separate note/implementation branch, not an automatic addition to the existing wagering papers.

**F — fixed-dividend place/show/WPS computation.** Organize the active-pattern/marginal oracles, product-weight symmetric-polynomial transform and supplied-low-rank WPS kernel as one focused algorithm note. Lead with exact input models and work per evaluation, then add a safeguarded optimizer and measured complete costs. Use the two-horse/nested-chain subclasses and exact greedy-pruning counterexample as structural tests. Keep the S10 repairs explicit and its archived source unchanged; do not conflate this affine branch with the nonlinear single-winner or unresolved self-influenced multi-winner models.

**Existing-paper revisions.** Repair 2603.13581 and 2603.24064 first. Add normalized-shadow parlay factorization and the carefully scoped quartic formula to the parlay work. Extend the risk paper with exact feasibility regimes and qualified multi-event support. Treat cash-aware quantile Kelly as a separate model extension, not an unnoticed replacement of its original domain. Preserve the repairs-first editorial policy: the new algorithms and quadratic interpretation do not automatically require lengthening the existing papers. Add only concise material that directly strengthens their original results; otherwise use the standalone exposition and implementation notes.

### 18.2 Priority queue with explicit completion tests

| Priority | Task | Completion criterion |
|---|---|---|
| P0 | Freeze this record and source archive | Distinct source identities, hashes, claim labels, and no silent overwrites |
| P1 | Repair the two elementary manuscript proofs | A short global certificate replaces invalid feasibility/reduced-cost steps; all fair/tie boundaries explicit |
| P2 | Formal two-event theorem | Complete positive-domain proof, inexact residual enclosure, and reproducible implementation |
| P3 | Formal laminar theorem | Heap invariant, plateau/tie policy, complexity model, and literature comparison stated exactly |
| P4 | Utility universality and unshifted-majorization note | Independently check MJ-1/MJ-3, UN-6/UN-7 and their exact literature scope; distinguish benefit shadows, resource multipliers and price quantifiers |
| P5 | Certified transform oracle | Explicit absolute/relative error over a wealth interval, including tails and small cash |
| P6 | Many-event rates | A proved contraction/linear-rate theorem with hypotheses, or a counterexample to the intended bound |
| P7 | Quartic theorem integration | Check the manuscript's local coordinates and all uniformity assumptions against §15.2 |
| P8 | Prior-art equivalence audit | Compare exact statements/proofs, not only abstracts or publication dates |
| P9 | Cash-aware quantile extension | Integrate the proved finite-IID first-order QK-2a; complete QK-2b chamber closure and boundary optimization for the actual cash polytope |
| P10 | Single-event implementation comparison and robust arithmetic | Compare specialized CQK/bucket methods on the same input/output model; add certified sign/error handling; do not reopen the now-proved O(n) arithmetic support result |
| P11 | Parimutuel solver and impact note | Compare PM-2–PM-7 with the closest primary chapters; retain rational candidate certificates; benchmark complete input/output costs; derive actual multi-winner payout models before generalizing |
| P12 | Fixed-dividend place/show/WPS fast implementation | Integrate the audited kernels with a safeguarded restricted solver and complete pricing; benchmark against direct enumeration/coordinate ascent; certify input, quadrature and optimization errors separately |

### 18.3 Retained conjectures and questions

**Q1.** Does the normalized multi-event block map admit a globally contractive weighted norm under quantitative lower bounds on inactive masses and appropriate balance? The naive unweighted cross-event row bound can exceed one.

**Q2.** Which nonlaminar event families admit both fast log optimization and efficient tight fractional replication of all relevant upper wealth sets?

**Q3 — resolved in the stated finite-indicator scope [A; priority O].** At fixed positive quotes, all-beliefs utility universality is equivalent to submodularity of the effective subset-price function (UN-6). Universality for every positive quote vector is equivalent to laminarity, after ignoring duplicates (UN-7). MJ-3 gives the general compact downward opportunity-set classification through its positive polar. Efficient recognition, restricted product-belief quantifiers, and models outside these hypotheses are separate questions; do not silently broaden the resolution.

**Q4.** What is the generic algebraic degree for crossing indicator menus when both probabilities and quotes vary? Exceptional even-money rational slices must be excluded from any generic claim.

**Q5.** Under balanced many-event scaling, can common-resolvent or cumulant approximations give a quantified error, including the exponentially small all-inactive tail?

**Q6.** How sharply can relative dual-error bounds certify supports near price/probability ties without requiring a lower bound on every elementary product-state probability?

**Q7 — partially clarified.** DP-3 proves that factorization of every prescribed positive additive binary marginal-utility tilt characterizes CARA. Necessity assuming factorization only on wealth vectors arising as optima in a specified market class remains open, as does the separate multiplicative-CRRA rigidity problem. DP-2 proves the stated positive-cash CARA no-completion-gain theorem without settling those stronger necessity questions.

**Q8 — split status.** QK-2a proves first-order value and optimizer convergence for fixed finite probabilities, a fixed upper-tail quantile level, IID repetition and a fixed repeated wealth profile. A complete cash-polytope finite-horizon chamber-boundary/pruning algorithm, higher-order expansions, and uniformity in growing state spaces or vanishing probabilities remain QK-2b [O].

**Q9.** On a fixed strict-overround independent-singles support, are all cross-event dollar responses \(\partial x_{\ell i}/\partial\log q_{kj}\) nonnegative for \(\ell\ne k\)? Equivalently, does ST-4 always give \((M^{-1})_{jk}+g_jg_k\le0\) across events? Numerical checks are favorable, but negative semidefiniteness alone does not imply this sign.

**Q10 — external unshifted characterization.** MJ-1/MJ-2 answer the nonnegative compact-convex scaling-only problem precisely formulated in §22, related to [L-SU25]'s published question. General signed sets are not characterized here. Exact precedence of the restricted converse is unresolved; the signed disk example prevents casually dropping nonnegativity.

**Q11 — efficient economic reuse.** Identify structured nonlaminar effective-price functions with practical rank/minimization oracles; compare beta-transfer with direct power-utility solves. PF-4 does not itself prove an end-to-end speedup, a small beta, or one approximate simultaneous minimizer. External scheduling, queueing and persuasion conjectures are tracked separately in §19.8.

**Q12 — parimutuel priority and practical complexity.** Which exact formulas/transformations in Kallberg–Ziemba and Levin coincide with PM-2–PM-7? Can a safeguarded implementation improve practical total work while enclosing derivative/certificate errors, including near-ties and small cash? O(n) per evaluation and a rank-two correction are not a uniform tolerance-complexity theorem.

**Q13 — non-win-pool impact.** For explicitly specified self-influenced place/show/WPS, stochastic late public money, or multiple interacting pools, which superpricing identities, convex transformations or low-rank perturbations survive? The single-winner results do not settle these questions by analogy.

**Q14 — place-only no-pruning: split status.** TK-7 refutes S10's unqualified raw-degree greedy and rank-one no-pruning conjectures by an exactly certified underround fixture. Strict-overround-only, positive-cash-throughout, alternative viability and relative-score variants remain distinct open questions. This is not a theorem about nonconvergence or finite-time boundary hits of every balancing sweep.

**Q15 — fixed-dividend oracle-to-solver gap.** Can the O((m+1)^k+n) product-weight pass or O(KRn) supplied-low-rank WPS oracle be incorporated into a robust solver with favorable measured and proved total work? Complete quadrature, support changes/re-entry, conditioning, probability-fit error and comparisons with existing methods remain part of the task. The exact kernel identities are already proved in §26.

**Q16 — overlapping restricted solves and WPS support structure.** TK-5/WP-1 settle correlated two-horse and nested one-horse subclasses. A general useful WPS support classification and the exactly specified naive cyclic-balancing convergence conjecture remain open. TK-6's CRRA shadow obstruction is not a classification of every funded support.

No claim in this section should acquire theorem status merely because it survives another round of numerical examples.

<a id="sec-literature"></a>
## 19. Primary-source and novelty ledger

The inherited references retain the check scopes/dates of their original checkpoints. The targeted v1.3 rechecks in §§19.7–19.8 were performed on 16 October 2026 and explicitly distinguish full-text, page-image, metadata-only and blocked-access evidence. Source URLs are given for later verification; this bundle does not redistribute third-party papers or relabel inherited source checks as newly performed.

### 19.1 Long manuscripts

| ID | Primary source | Check performed |
|---|---|---|
| L-SE | Christopher D. Long, *Single-Event Multinomial Full Kelly via Implicit State Positions*, arXiv:2603.13581v1 | Metadata and relevant full HTML passages checked: fixed-cash relaxation, greedy proof, and uniqueness wording |
| L-SP | Long, *Utility-Invariant Support Selection and Eventwise Decoupling for Simultaneous Independent Multi-Outcome Bets*, arXiv:2603.24064v1 | Metadata and Proposition 2/support assumptions checked |
| L-PA | Long, *Optimal Parlay Wagering and Whitrow Asymptotics: A State-Price and Implicit-Cash Treatment*, arXiv:2603.26620v1 | Metadata, asymptotic theorem statements, and exact even-money formula checked; not every proof line re-audited |
| L-RK | Long, *Risk-Constrained Kelly for Mutually Exclusive Outcomes: CRRA Support Invariance and Logarithmic One-Dimensional Calibration*, arXiv:2604.11577v1 | Metadata and scope checked; complete calibration proof audit remains separate |
| L-QK | Long, *Exact Finite-Horizon Quantile Kelly for Repeated Multi-Outcome Events*, arXiv:2604.17577v1 | Metadata and original \(q\cdot W=1\) domain checked; full chamber algorithm not re-audited |

Primary locations:

- L-SE: `https://arxiv.org/html/2603.13581v1`
- L-SP: `https://arxiv.org/html/2603.24064v1`
- L-PA: `https://arxiv.org/html/2603.26620v1`
- L-RK: `https://arxiv.org/html/2604.11577v1`
- L-QK: `https://arxiv.org/html/2604.17577v1`

### 19.2 Confirmed conceptual and algorithmic antecedents

**L-Cover84.** Thomas M. Cover, *An Algorithm for Maximizing Expected Log Investment Return*, IEEE Transactions on Information Theory 30(2), 369–373 (1984). Primary PDF examined, including the multiplicative update and Theorem 4 maximum-gradient stopping bound. Its improvement guarantee uses allocation KL. Do not relabel those results as a newly invented “EM-like” algorithm.

`https://isl.stanford.edu/~cover/papers/transIT/0369cove.pdf`

**L-RIPr.** Martin Larsson, Aaditya Ramdas, Johannes Ruf, *The numeraire e-variable and reverse information projection*, arXiv:2402.18810; Annals of Statistics (2025), DOI 10.1214/24-AOS2487. Primary abstract and publication record checked. It explicitly treats numeraire optimality, subprobability reverse projections, and power-utility/Rényi analogues. A theorem-by-theorem equivalence analysis with every special identity here is still needed.

`https://arxiv.org/abs/2402.18810`

**L-KPR16.** Vladimir Kolmogorov, Thomas Pock, Michal Rolínek, *Total Variation on a Tree*, SIAM Journal on Imaging Sciences 9(2), 605–636 (2016), DOI 10.1137/15M1010257; arXiv:1502.07770. Primary paper and author publication record checked. Its piecewise messages, clipping, and priority-queue operations are directly relevant antecedents. An exact earlier occurrence of the Kelly cap formulation was not established by this check.

`https://arxiv.org/abs/1502.07770`  
`https://pub.ista.ac.at/~vnk/papers/TV_TREE.html`

**L-GD04.** Peter D. Grünwald and A. Philip Dawid, *Game theory, maximum entropy, minimum discrepancy and robust Bayesian decision theory*, Annals of Statistics 32, 1367–1433 (2004), arXiv:math/0410076. Primary abstract/record checked. General decision-theoretic entropy and robust/minimax divergence framework.

`https://arxiv.org/abs/math/0410076`

**L-GR07.** Tilmann Gneiting and Adrian E. Raftery, *Strictly Proper Scoring Rules, Prediction, and Estimation*, JASA 102, 359–378 (2007). Primary paper §2.2 checked: proper scores induced by Bayes acts and their entropy/Bregman connections. The Kelly scoring rule is an application of this framework.

`https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf`

**L-Safe.** Peter Grünwald, Rianne de Heide, Wouter Koolen, *Safe Testing*, arXiv:1906.07801 and its published development. Primary record located. Exact precedence for the model-regret KL upper bound remains **unresolved here**; locating the title or a related growth-optimality theorem is not enough to attribute that exact inequality.

`https://arxiv.org/abs/1906.07801`

### 19.3 References requiring further exact comparison

**Cover–Thomas solutions manual — status updated in v1.2.** The mirror failed at the earlier checkpoint and again in this revision. The user's uploaded copy was nevertheless recovered and its relevant page text/images checked directly; see §4.6 and [L-CT06] in §19.6. The historical comparison no longer rests solely on S4's report. No claim of an exhaustive manual audit is made.

**Tree isotonic/resource allocation literature.** Preserve the source-note leads to Pardalos–Xue, generalized isotonic regression, Vidal–Gribel–Jaillet, Vidal–Jaillet–Maculan, and Wu–Nip–He. Exact applicability, positivity assumptions, and complexity comparisons were not all checked here. Do not collapse distinct weighted-L2, general convex, nested-resource, and piecewise-message results into one theorem.

**Recent information-projection papers.** Metadata was checked for Jan Vecer's *Numeraire Invariance of Entropy-Projected Martingale Measures*, arXiv:2609.08605, and Bo-Yu Yang/Michael Gastpar's *Single-Period Portfolio Selection via Information Projection*, arXiv:2605.03184. Full proof comparison remains pending. S4/S5 also cite Vecer's earlier multiple-outcome Kelly work, including a preprint predating the 2026 journal publication. Do not infer priority from journal year alone.

`https://arxiv.org/abs/2609.08605`  
`https://arxiv.org/abs/2605.03184`

**Other historical leads from the sources.** Kelly; Rosner; Smoczynski–Tomkins; Smoczynski–Miles; Whelan; Whitrow; Thorp; Busseti–Ryu–Boyd; Goll–Rüschendorf; He–Pearson; Goll–Kallsen; Schweizer; Harremoës; Bleuler–Lapidoth–Pfister. Retain them as a bibliography worklist with exact titles/pages verified before final citation. Smoczynski–Tomkins and Smoczynski–Miles are not interchangeable author lists.

### 19.4 Permissible novelty language

Safe current framing: **an explicit finite-market formulation; an elementary proof; a structured application; a market-specific identity; or a candidate theorem whose precise precedence remains to be checked.**

Unsafe current framing: **new general Kelly–KL duality; invention of the multiplicative update or log L bound; invention of the slope trick; first occurrence of utility/entropy duality; or guaranteed novelty inferred from an unsuccessful search.** Also unsupported: claiming the first linear-time algorithm for continuous quadratic knapsack or identifying this prototype as the fastest known Kelly solver.

The largest remaining originality questions concern the exact two-event contraction, the market-specific all-utility level-set criterion, the explicit cap formulation with arbitrary quotes, and the combined coarsened regret interpretation. Mathematical correctness does not settle those questions.

### 19.5 Additional targeted checks in v1.1

**[L-MTZ10] Leonard C. MacLean, Edward O. Thorp, William T. Ziemba, “Good and bad properties of the Kelly criterion,” author manuscript dated 1 January 2010, printed p. 4.** Directly checked the page image and text. It states the limited scope of the power-utility/1-gamma scaling formula and gives the Bernoulli power-utility optimum \((p^{1/\gamma}-(1-p)^{1/\gamma})/(p^{1/\gamma}+(1-p)^{1/\gamma})\), which is generally not 1/gamma times the log stake. This is clear prior art for the binary observation; exact precedence for FK-1's arbitrary-market shadow formulation and FK-2's level-count obstruction remains unestablished here.

`https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf`

**[L-ZN05] Marko Žnidarič, “Asymptotic expansion for inverse moments of binomial and Poisson distributions,” arXiv:math/0511226 (2005), equation (2.18).** Directly checked the inverse-binomial first terms. Its q denotes 1-p, not a wagering price. The binomial inverse-moment expansion is prior art; the substitution into the exact Kelly cash equation and the resulting beta_1,beta_2 coefficients are the derivations recorded in SI-5.

`https://arxiv.org/abs/math/0511226`

**[L-BV04] Stephen Boyd and Lieven Vandenberghe, *Convex Optimization*, Chapter 3; official convex-functions lecture notes.** Log-sum-exp convexity and pointwise-supremum preservation are standard convex analysis. ST-4 specializes these principles and the optimizer envelope to dollar wagers. No exhaustive search for the precise expenditure comparative-statics formulation has been completed.

`https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf`

`https://web.stanford.edu/class/ee364a/lectures/functions.pdf`

This limited literature audit does not certify novelty of the digital criterion, the general model-regret inequality, cross-event signs, or any other unresolved priority item.


### 19.6 Targeted primary checks for the v1.2 single-event additions

These checks were performed on **16 October 2026**. They establish relevant precedent and exact model connections to the extent specified, not an exhaustive priority search. Third-party PDFs are not redistributed in the update bundle.

**[L-CT06] Thomas M. Cover and Joy A. Thomas, *Elements of Information Theory*, second edition, *Solutions to Problems*, 17 October 2006, Chapter 6 Problem 2, printed pp. 140–145.** Recovered the user's uploaded 397-page PDF `Elements of information theory-solutions.pdf`; checked page text and images at physical pages 141,142,145,146. This confirms the stated entropy-method obstruction, equations (6.18)–(6.20), and the existing sorted water-filling solution (6.40)–(6.48). The public Georgia Tech mirror again failed, but is not the evidentiary basis of this revision. The manual has not been exhaustively audited for unrelated typographical or mathematical issues.

**[L-BFPRT73] Manuel Blum, Robert W. Floyd, Vaughan Pratt, Ronald L. Rivest and Robert E. Tarjan, “Time Bounds for Selection,” JCSS 7 (1973), 448–461.** Primary paper checked for deterministic linear selection and the constant-fraction elimination framework. The groups-of-five routine in SE-6 is a standard specialization, not a claim to reproduce the paper's optimized comparison constant or exact implementation.

`https://people.csail.mit.edu/rivest/pubs/BFPRT73.pdf`

**[L-Kiwiel07] K. C. Kiwiel, “On Linear-Time Algorithms for the Continuous Quadratic Knapsack Problem,” JOTA 134 (2007), 549–554; DOI 10.1007/s10957-007-9259-0.** Publisher record and abstract checked; they explicitly describe a linear-time algorithm. Full algorithm-level comparison and benchmarking against this implementation were not performed. Its existence is prior art; do not claim the first O(n) algorithm for this quadratic class.

`https://link.springer.com/article/10.1007/s10957-007-9259-0`

**[L-Condat16] Laurent Condat, “Fast Projection onto the Simplex and the l1 Ball,” Mathematical Programming 158 (2016), 575–585; 2014 preprint.** Primary preprint/landing page checked. The abstract explicitly gives a quadratic adversary for **Michelot's** method; do not silently attribute that particular construction to every variant. Immediate, Gauss–Seidel-style threshold updates are also explicitly described in [L-SS26]. Our weighted Kelly staircase and work guard have their own proofs in SE-7.

`https://optimization-online.org/2014/08/4498/`

**[L-PAGB22] G. Perez, S. Ament, C. Gomes and M. Barlaud, “Efficient projection algorithms onto the weighted l1 ball,” Artificial Intelligence 306 (2022), 103683.** Primary PDF, including printed pp. 7–8 and their page images, checked. The numeric equal-width bucket construction and the byte/radix variant have different complexity justifications; the latter uses finite number encoding. It does not supply a unit-cost O(n) **bit-time** result for arbitrary-precision rational breakpoints. Relevant implementation lead, not benchmarked here.

`https://www.cs.cornell.edu/gomes/pdf/2022_perez_jartint_projection.pdf`

**[L-SS26] Leonardo D. Secchin and Paulo J. S. Silva, “Parallel Newton methods for the continuous quadratic knapsack problem: A Jacobi and Gauss-Seidel tale,” arXiv:2603.15910v2 (19 May 2026).** Primary HTML checked for the diagonal-quadratic/box/equality model, clipped scalar normalization, immediate variable fixing, and the distinction between dense and sparse output costs. Provides relevant sequential/parallel solver precedent. Its implementation was not downloaded or benchmarked in this revision.

`https://arxiv.org/html/2603.15910v2`

**[L-LXY26] Yong-Jin Liu, Peicheng Xie and Chuan Yang, “Dynamic-Threshold Algorithms for the Continuous Quadratic Knapsack Problem: Reset Mechanisms and Complexity,” arXiv:2608.00740v2 (20 September 2026).** The source package cited v1; the current v2 was also checked. Problem (P), Theorem 1 and the positive-bound nonnegativity statement give the precise parameter match in SE-5. The paper distinguishes addition/reset/removal and quadratic worst-case guarantees from favorable observed scaling. SE-7 is not asserted to be verbatim DTA/NDTA, nor to inherit those algorithms' measured performance.

`https://arxiv.org/html/2608.00740v2`

**Updated priority boundary.** The quadratic reduction makes the link to existing resource-allocation algorithms exact. It strengthens the explanation of the wagering problem while weakening any case for treating linear-time scalar threshold solving as a new general algorithm. A careful contribution could be the elementary Kelly/shadow presentation, useful exact identities, or a verified implementation specialization. No named open conjecture is claimed resolved by these additions, and no priority conclusion is inferred from failure to locate an exact earlier Kelly wording.

### 19.7 Targeted primary checks for the v1.3 economics and universality additions

**Audit date: 16 October 2026.** S9's earlier search covered several preprint repositories; that search history is preserved in its unchanged note. This revision rechecked selected primary texts and publication records needed for the new claims. It did **not** repeat an exhaustive arXiv/SSRN/RePEc/HAL/Zenodo/MPRA survey. A source recorded as an antecedent is not automatically an antecedent for every refinement in §§21–24. No third-party papers are redistributed.

**[L-SU25] Martijn H. H. Schoot Uiterkamp, *A Characterization of Simultaneous Optimization, Majorization, and (Bi-)Submodular Polyhedra*.** Mathematics of Operations Research 50(1), 252–276 (2025); DOI `10.1287/moor.2023.0054`, published online 20 February 2024. The arXiv record is 2201.06596v2, revised 27 February 2023. The primary text, especially §7 future direction 1, was re-read: it explicitly asks about scaling without shifts, b=0. Its shifted characterization and its broader signed-set setting are not identical to MJ-1/MJ-2. The new nonnegative theorem is a proved restricted answer in this record; exact historical priority remains open. A date printed by an HTML conversion is not the arXiv submission or journal publication date.

`https://arxiv.org/html/2201.06596v2`

**[L-Veinott71] Arthur F. Veinott Jr., *Least d-Majorized Network Flows with Inventory and Statistical Applications*.** Management Science 17(9), 547–567 (1971); DOI `10.1287/mnsc.17.9.547`. **[L-Tamir95] Arie Tamir, *Least Majorized Elements and Generalized Polymatroids*.** Mathematics of Operations Research 20(3), 583–589 (1995). These are S9's established majorization/polyhedral antecedents. The prior note records publisher metadata for Veinott and page-image inspection for Tamir; those full-paper inspections were not newly repeated here. MJ-1 includes the needed greedy/subgradient sufficiency proof rather than treating a bibliographic lead as a proof. Weighted minimum-norm-base algorithms are not claimed as new inventions.

`https://pubsonline.informs.org/doi/10.1287/mnsc.17.9.547`  
`https://www.math.tau.ac.il/~atamir/least_95.pdf`

**[L-KMT98] Frank P. Kelly, Aman K. Maulloo and David K. H. Tan, *Rate control for communication networks: shadow prices, proportional fairness and stability*.** Journal of the Operational Research Society 49, 237–252 (1998); DOI `10.1057/palgrave.jors.2600523`. The primary publisher record was checked. This is foundational proportional-fairness, resource-price and decentralized-control precedent; no complete line audit of its dynamics is claimed.

`https://link.springer.com/article/10.1057/palgrave.jors.2600523`

**[L-UK09] Masato Uchida and Jim Kurose, *An Information-Theoretic Characterization of Weighted α-Proportional Fairness*.** IEEE INFOCOM 2009, 1053–1061; DOI `10.1109/INFCOM.2009.5062017`. Extended journal title: *An Information-Theoretic Characterization of Weighted α-Proportional Fairness in Network Resource Allocation*, Information Sciences 181(18), 4009–4023 (2011); DOI `10.1016/j.ins.2011.05.001`. Author and primary publication records confirm the antecedent. Full journal theorem-by-theorem comparison remains pending. Introducing information divergence or power utilities into fairness is not a novelty claim supported by this record.

`https://uchida-lab.jp/publication_international.html`  
`https://ieeexplore.ieee.org/document/5062017`

**[L-CMP22] Francisco Criado, David Martínez-Rubio and Sebastian Pokutta, *Fast Algorithms for Packing Proportional Fairness and its Dual*.** NeurIPS 2022; arXiv:2109.03678. The primary conference PDF was rechecked, including page images for its initial formulation, normalized dual, and algorithm-comparison table. The normalized resource-mixture geometry is an existing result; PF-2 gives a weighted transfer and elementary certificate, not a new generic dual or an improved accelerated rate. No implementation from that paper was benchmarked in this revision.

`https://arxiv.org/abs/2109.03678`  
`https://proceedings.neurips.cc/paper_files/paper/2022/file/a548ef984f30bca3abdc09f43743827f-Paper-Conference.pdf`

**[L-SST09] Walter Schachermayer, Mihai Sîrbu and Erik Taflin, *In which Financial Markets do Mutual Fund Theorems hold true?*** arXiv:0710.1909; Finance and Stochastics (2009). The primary Theorem 3.5, weak-completeness discussion and Remark 4.1 were rechecked. They connect replication of numeraire-measurable claims, stochastic ordering and a common utility dual under their market assumptions. Their stochastic order concerns densities/conditional expectations under the physical measure; it must not be identified without proof with our upper-wealth subset inequalities over a constrained positive polar. This is an important conceptual antecedent, not a theorem-level equivalence claim for every long-only result here.

`https://arxiv.org/html/0710.1909v1`

**[L-JNW08] Victor Richmond R. Jose, Robert F. Nau and Robert L. Winkler, *Scoring Rules, Generalized Entropy, and Utility Maximization*.** Operations Research 56(5), 1146–1157 (2008); DOI `10.1287/opre.1070.0498`. Primary university publication metadata was checked. This is a close broad utility/information/incomplete-market antecedent. The complete paper has not been newly compared against every exact identity here.

`https://scholars.duke.edu/publication/790187`

**[L-Jewitt91] Ian Jewitt, *Applications of likelihood ratio orderings in economics*.** IMS Lecture Notes–Monograph Series 19, 174–189 (1991); DOI `10.1214/lnms/1215459856`. Primary indexed text explicitly connects log-convex marginal utility of additive wealth and MTP2. Direct full-page access was blocked by the host during this revision. Record this as a **strong, closely matching antecedent lead**, not as a completed full-text audit or a source verified for the exact priced-double/CARA-completion corollaries. In particular, the general DARA/total-positivity mechanism should not be advertised as newly discovered on the basis of this conversation.

`https://projecteuclid.org/ebooks/institute-of-mathematical-statistics-lecture-notes-monograph-series/Stochastic-orders-and-decision-under-risk/chapter/Applications-of-likelihood-ratio-orderings-in-economics/10.1214/lnms/1215459856.pdf`

**[L-SB18] Qingyun Sun and Stephen Boyd, *Distributional Robust Kelly Gambling: Optimal Strategy under Uncertainty in the Long-Run*.** arXiv:1812.10371 (2018). Primary record/abstract checked for the robust finite-outcome formulation. RB-1's exact detection argument and box-divergence thresholds are compared as explicit finite specializations; a full algorithmic priority comparison has not been performed.

`https://arxiv.org/abs/1812.10371`

**[L-KS06] Dmitry Kramkov and Mihai Sîrbu, *Sensitivity analysis of utility-based prices and risk-tolerance wealth processes*.** Annals of Applied Probability 16(4), 2140–2194 (2006); DOI `10.1214/105051606000000529`; arXiv:math/0702413. Primary publication record and abstract were checked. Marginal utility pricing and second-order hedging/sensitivity are established themes. FV-1 includes its own finite-state derivation and local-face assumptions; it is not a claim to extend or supersede the general semimartingale theorem.

`https://arxiv.org/abs/math/0702413`

**Additional fresh checks.** [L-RIPr]'s primary publication record was revisited; its abstract duality remains attributed background. [L-QK]'s primary HTML was checked for Definition 2.2's **upper-tail** quantile convention, its original fully invested domain, §8's first-order theorem and §9's unresolved pruning/higher-order questions. QK-2a supplies a new-domain proof rather than silently changing the original paper's hypotheses. S9's Yang–Gastpar and Vecer preprints remain relevant leads; no new full proof comparison of those papers is claimed in v1.3.

### 19.8 External open-question status: evidence and exact scope

| Source and target | Primary check in v1.3 | Current conclusion of this record |
|---|---|---|
| [L-SU25], §7, unshifted simultaneous optimization | Exact b=0 question and surrounding generality re-read | MJ-1/MJ-2 prove the nonnegative compact-convex version. Signed sets and publication priority remain separate. |
| [L-JLM], proportional-fair unrelated-machine 2-competitiveness | Concluding preprint conjecture re-read | Not resolved. Static welfare certificates do not bound cumulative scheduling completion costs; retain the cited model's release-time/weight qualifications. |
| [L-VZZ26], general-distribution heavy-traffic insensitivity | Current journal text explicitly identifies general job-size laws and uncontrolled approximation error | Not resolved. The phase-type theorem is not automatically extended by density of phase-type distributions. |
| [L-JL], Massoulié large deviations conjecture | Primary abstract explicitly states its resolved Markovian case | Do not re-claim that already proved case as a new resolution. |
| [L-CDG], price of fairness | Primary record identifies tight bounds in its specified settings | No improvement proved here. Utilitarian price of fairness and weighted-log regret are different comparisons. |
| [L-BMSW], majorized persuasion/fair selection | Primary record and S9's retained discussion | Connection only. Our full-information convex-set theorem does not establish implementability under signaling/receiver constraints. |

**[L-JLM]** Sven Jäger, Alexander Lindermayr and Nicole Megow, *The Power of Proportional Fairness for Non-Clairvoyant Scheduling under Polyhedral Constraints*, arXiv:2408.14310; SODA 2025. The accessible preprint is the evidence for the conjecture statement. S9 additionally records a 2026 journal development; no claim that every formulation of those versions has been reconciled is made.

`https://arxiv.org/html/2408.14310`

**[L-VZZ26]** Maria Vlasiou, Jiheng Zhang and Bert Zwart, *Insensitivity of proportional fairness in critically loaded bandwidth sharing networks*, Queueing Systems 110, article 18 (2026); DOI `10.1007/s11134-026-09978-1`; arXiv:1411.4841.

`https://link.springer.com/article/10.1007/s11134-026-09978-1`

**[L-JL]** Matthieu Jonckheere and Sergio López, *Large deviations of the stationary measure of networks under proportional fair allocations*, arXiv:1207.5908; DOI `10.1287/moor.2013.0605`.

`https://arxiv.org/abs/1207.5908`

**[L-CDG]** Yifeng Cao, Yichuan Ding and Daniel Granot, *Tight Bounds for The Price of Fairness*, arXiv:2311.18339. **[L-BMSW]** Siddhartha Banerjee, Kamesh Munagala, Yiheng Shen and Kangning Wang, *Majorized Bayesian Persuasion and Fair Selection*, arXiv:2410.11798; SODA 2025.

`https://arxiv.org/abs/2311.18339`  
`https://arxiv.org/abs/2410.11798`

**Contribution assessment.** The useful contributions can be a transparent proof, an exact decomposition, a connection that exposes the right hypotheses, a structural characterization, or an algorithmic specialization. The foundations being classical do not erase these contributions. Equally, a self-contained proof of a restricted open case does not establish that it is the first proof, resolve a larger conjecture, or remove the need for independent mathematical review.



### 19.9 Targeted primary checks for the v1.4 parimutuel additions

**Audit date: 16 October 2026.** These checks concern the present conversation's new parimutuel claims. Earlier response citation tokens and purported computation histories are not evidence of a fresh source check. No exhaustive historical priority review or implementation comparison was completed. Third-party papers are not redistributed.

**[L-KZ08] Jarl G. Kallberg and William T. Ziemba, “Concavity Properties of Racetrack Betting Models,” in *Efficiency of Racetrack Betting Markets*, 2008 reprint, pp. 99–107, DOI `10.1142/9789812819192_0014`.** Publisher-indexed title/abstract snippets and bibliographic records identify a closely relevant classical chapter. Direct publisher abstract/PDF requests were blocked during this revision. Its exact transformation, hypotheses and algorithm have **not** been re-read here. The conversation's stronger theorem-level comparison remains a work item, not an audited equivalence. The reprint year must not be used as the original discovery date.

`https://www.worldscientific.com/doi/10.1142/9789812819192_0014`

**[L-Levin08] Nissan Levin, “Optimal Bets in Pari-Mutuel Systems,” same volume, 2008 reprint, pp. 109–125, DOI `10.1142/9789812819192_0015`.** The publisher-indexed abstract explicitly identifies general-utility models and an algorithm for logarithmic utility; the indexed PDF also cites an earlier 1984 working paper. Direct full-PDF access was blocked. This establishes a close algorithmic antecedent, not an exact equation-by-equation comparison or proof that the coefficient in PM14 was absent. Do not infer first priority from the later reprint.

`https://www.worldscientific.com/doi/10.1142/9789812819192_0015`

**[L-SM25] Peter Smoczynski and Stan Miles, “Utility-optimal infra-marginal pari-mutuel bets: Monotone utilities,” *Mathematical Methods in Economics and Finance*, 17/18(1), 2022/23 issue, published online 7 February 2025, pp. 87–124.** The primary PDF's title page and printed p. 89 were checked as page images and text. They establish the authors/date, scalar-algorithm context and explicit assumption that each bettor's wagers are small relative to public amounts. The paper is a price-taking antecedent; its support results are not evidence that endogenous supports equal the isolated fixed-price support. No complete proof audit of that paper was performed.

`https://www.unive.it/web/fileadmin/user_upload/dipartimenti/DEC/doc/Pubblicazioni_scientifiche/m2ef/17-18_2022_2023/Smoczynski_Miles_17-18_2022_2023.pdf`

**[L-NS20] Tomohiro Nishiyama and Igal Sason, “On Relations Between the Relative Entropy and Chi-Squared Divergence, Generalizations and Applications,” *Entropy* 22(5), 563 (2020), DOI `10.3390/e22050563`; arXiv:2004.11197v3.** Primary PDF Definitions 4/6, equations (17)–(20), and mixture relations were checked; physical pages 4 and 6 were inspected as images. The generator and normalization identify the known family in PM5. No parimutuel theorem is attributed to this paper.

`https://arxiv.org/pdf/2004.11197`

**[L-NN13] Frank Nielsen and Richard Nock, “On the Chi square and higher-order Chi distances for approximating f-divergences,” arXiv:1309.3029 (2013).** Primary record and PDF were located. This is a relevant general divergence-expansion lead; no detailed theorem-level comparison beyond that scope is asserted here. PM14 has small relative bettor size, not a hypothesis that the stake and public distributions are close.

`https://arxiv.org/abs/1309.3029`

**[L-SB18: v1.4 orientation correction].** Sun–Boyd's primary author PDF, §2.3, printed p. 6, was checked in text and as a page image. Its generator **f(t)=(t-1)^2/t** gives sum (pi-pi_nom)^2/pi, or chi-square(pi_nom||pi) under this master's convention—not the forward Pearson ball previously implied. Section 3's fixed-return horse-race example uses **box uncertainty**. This is model-uncertainty precedent, not the stake/public self-impact coefficient.

`https://web.stanford.edu/~boyd/papers/pdf/robust_kelly.pdf`

**[L-Jaggi13] Martin Jaggi, “Revisiting Frank–Wolfe: Projection-Free Sparse Convex Optimization,” ICML/PMLR 28 (2013), pp. 427–435.** Primary paper §2, equation (2), was checked for the generic tangent/duality-gap bound and its use with arbitrary candidate optimizers. PM12 is a specialization with an explicit pool linear oracle. General Frank–Wolfe certificates, line searches and their convergence framework are prior art; the log boundary and input-specific curvature still have to be handled in this application.

`https://proceedings.mlr.press/v28/jaggi13.pdf`

**[L-BM16] Erhan Bayraktar and Alexander Munk, “High-Roller Impact: A Large Generalized Game Model of Parimutuel Wagering,” arXiv:1605.03653 (2016 preprint).** Primary record/abstract checked as a strategic large-bettor/equilibrium antecedent. That is not the fixed-public-pool single-decision Kelly problem of §25. No full game-theoretic proof comparison was performed.

`https://arxiv.org/abs/1605.03653`

**Priority boundary.** The targeted search establishes classical optimization and divergence ingredients, including the exact named mixture-divergence family. It does not establish priority for the market-specific shadow decomposition, optimized first-order coefficient, closed-form pool oracle or rank-two correction. In particular, blocked access to the closest historical chapters prevents an absence-of-formula claim about their full texts. The new proofs are the evidentiary basis of the mathematical additions; originality remains separately unresolved.


### 19.10 Targeted primary/source checks for the v1.5 WPS additions

**Audit date: 16 October 2026.** This is a narrow source check supporting the incremental audit, not a new exhaustive survey. Existing references retain their original coverage. The prior responses' citation tokens and unarchived test claims are not treated as current evidence. No third-party paper is redistributed.

**[S10] Earlier progress draft, *Kelly Betting on Place, Show, and Win–Place–Show Markets: Duality, Exact Support Algorithms, Notes, and Open Problems*.** The named `place_show_wps_kelly_progress_updated.tex` was located in the user's Library and recovered unchanged (45,316 bytes). Its general model/support proof, place and WPS formulas, coordinate formulation, cash/Burg qualifications and final conjecture list were inspected in source form. It already contains the general KL duality and multiplier-coordinate algorithm; the v1.5 contribution is the structured specialization, audit repairs and the now-certified raw-greedy counterexample. 'Marginal viability' is not precisely defined in the displayed conjecture. The archived original is not a silently corrected manuscript.

**[L-Yu12] Yaming Yu, “On the inclusion probabilities in some unequal probability sampling plans without replacement,” Bernoulli 18(1), 279–289 (2012), DOI `10.3150/10-BEJ337`; arXiv:1005.4107v2.** Primary HTML, introductory model distinction and equation (13) were checked. They identify rejective/conditional-Poisson sampling and the elementary-symmetric inclusion formula pi_i e_(k-1)(pi_-i)/e_k(pi). The proof's product-weight subset density also distinguishes this model from successive sampling. This is prior probability/polynomial machinery, not a source for the new Kelly regret/kernel formulas or a claim that the paper supplies this full solver.

`https://arxiv.org/html/1005.4107v2`

**[L-Pan15] Victor Y. Pan, “Fast Approximate Computations with Cauchy Matrices and Polynomials,” arXiv:1506.02285.** The primary record and abstract were checked for approximate near-linear structured computations and the stated large class of Cauchy/Cauchy-like matrices. A full theorem-level applicability/stability comparison and implementation benchmark for the current positive-denominator Kelly kernels were **not** performed. This remains a qualified algorithmic lead, not a universal runtime or stability guarantee.

`https://arxiv.org/abs/1506.02285`

Boolean inversion, elementary-symmetric recurrences, reverse differentiation, fixed-size injective-assignment dynamic programming and the inherited Cover certificate are established tools. No first-invention claim is made for them. The precise market-specific formulations, combined oracle architecture and counterexample have not received an exhaustive priority audit. Proof validity, transparent derivation, computational usefulness and publication originality remain separate axes.

<a id="sec-maintenance"></a>
## 20. Maintenance protocol and receiving-AI prompt

### 20.1 How to update this record

The current entry point is `kelly_master_research_2026-10-16_v1_5.md`. This incremental bundle freezes the supplied v1.4 parent and available v1.1 master byte-for-byte under `previous/`, and the recovered S10 LaTeX under `sources/`. The v1.0/v1.2/v1.3 masters, S1–S9 implementation packages and their old verification archives are not present or reconstructed. C-WPS and every v1.5 kernel/check/result are explicitly new artifacts. For another revision, preserve this master under a new versioned filename, retain stable claim IDs and record exact changes. Historical archive claims below remain historical; do not imply missing artifacts were supplied or rerun.

Each substantive update should record: claim ID; exact old and new statements; assumptions added/removed; proof or counterexample; source and date; test script/seed/output when relevant; and effect on dependent claims. A correction is not removed from the ledger merely because the main text is fixed.

Maintain three separate status axes: **proof status**, **computational verification**, and **literature priority**. A peer reviewer may later upgrade one without upgrading the others.

Use one master entry point plus focused implementation/manuscript files. Avoid creating multiple competing “latest” master notes. A Git repository is a suitable later storage mechanism, but no repository has been created or modified by this compilation.

### 20.2 Important dependency chains

- SE-1 → SE-2 → SE-3 → coarsened model regret and proportional-vig formulas.
- SE-1/SE-2 → SE-4 equality/support certificate and SE-5 single-event quadratic equivalence → SE-6 breakpoint solver → SE-7 guarded fast path.
- SP-1 + SE-6/SE-7 → linear eventwise support preprocessing; **not** a linear solver for simultaneous stakes.
- GM-1 → general model regret, Cover-style candidate duals, and all finite-menu certificates.
- SP-1 → justified eventwise coarsening → SI-1/SI-2 → SI-3/SI-4.
- GM-1 + laminar cap recursion → LA-1 → LA-2.
- Normalized utility shadow + tight cone → UN-1 → UN-2 → active-laminar and fractional-cover corollaries.
- Isolated power-utility certificates + product menu → PA-1; **not** a general all-utility theorem.
- Product shadow + regular small-edge assumptions + feasible truncation → PA-2.
- Original quantile domain ≠ cash domain. QK-2a's compactness/boundary proof supplies only first-order finite-IID limits; QK-2b chamber/pruning remains separate.
- GM-1 → EC-1/PF-1 and the packing mixture PF-2 → UN-5/PF-3 → PF-4 feasible dilation.
- UN-2/UN-5 + unshifted MJ-1/MJ-2 → MJ-3 positive-polar classification → UN-6 effective prices and UN-7 all-price laminarity.
- Product physical laws + convex log marginal utility → DP-1; strict pair-marginal curvature + funded tightness → DP-2 valuable doubles; exponential factorization + tight cash → CARA completion.
- Fixed-mass coordinate bounds → BX-1 → BX-2 and RB-1 divergence thresholds; not arbitrary dynamic bid–ask markets.
- General shadow score → FV-1 marginal price; local face regularity and residual curvature are additional hypotheses for the expansion.
- SE-1/SE-2 + the stipulated single-winner payout → PM-1/PM-2 mixture and superpricing losses; not exact fixed-cap duality for endogenous odds.
- Convex pool-coordinate image PM-3 → scalar envelope PM-4 and explicit tangent/rational gap PM-5.
- Fixed-price strong concavity + smooth inverse-pool-size expansion → PM-6; strict support separation additionally → PM-7's rank-two stake correction and fourth-order regret.
- The PM-3 exact counterexamples prevent transferring affine-menu cash normalization or fixed-price support unchanged; none of PM-1–PM-7 proves the self-influenced multi-winner model.
- GM-1/GM-2 + exact top-k payoff coarsening → TK-1/TK-2; supplied product-weight probabilities additionally → TK-3/TK-4; no independent-finish assumption is inferred.
- WP1 positional wealth + supplied distinct-triple low-rank probabilities → WP-2; error-enclosed complete scores → OC-1; approximate models additionally require WP-3.
- Positive four-cell two-ticket support → TK-5; a funded nested WPS chain + UN-3/ST-5 → WP-1; the rectangle identity → TK-6.
- S10's raw-greedy rule + rational restricted-optimum enclosures → TK-7; it does not settle stricter overround/dynamical variants or supply a no-pruning solver.

### 20.3 Receiving-AI prompt

> Read this master as an audited research checkpoint, not as a statement of publication novelty. Start with the model and correction ledger. Preserve the distinction between dollars and payoff increments, original and coarsened prices, probability and subprobability shadows, positive support and merely tight constraints, independent singles and complete parlays, exact proofs and floating-point tests. The five original notes are archived by source ID; two originally shared a filename but contain different content. Do not rediscover the support theorem or Cover's algorithm. Prefer a precise deliverable: formalize the two-event contraction with inexact error certificates, formalize the laminar heap invariant and tie convention, or audit the all-Inada level-set criterion against prior literature. Any proposed extension must state exact hypotheses and be tested against the counterexamples here. Single-event O(n) support identification is now proved; do not confuse it with solving coupled stakes. SE-5 does not cover the displayed coupled example; the broader v1.3 quadratic replacement is valid on a fixed-mass polymatroid base, not its entire downward polar. Preserve the linear work guard, strict tie policy, exact-versus-floating distinction, and explicit archive-availability boundary. Update claim IDs and the correction ledger rather than silently replacing earlier mathematics.
>
> For v1.3 additions, preserve the nonnegative-set restriction, base-versus-downward-set distinction, and all-beliefs/all-quotes quantifiers. A utility-common benefit shadow is not a unique resource multiplier. Use the exact cumulative test, including zero-price rows. Beta is a feasibility factor and the allocation varies with utility. MTP2 does not prove Q9; CARA completion requires the stated cash/model conditions. The first-order quantile theorem preserves the upper-tail convention and is not a chamber algorithm. Check the bid–ask scalar plateau and local sensitivity face assumptions. Evaluate transparent proofs and structural connections on their usefulness separately from priority, and do not claim all old archives or tests have been rerun.

> For v1.4 additions, preserve the single-winner gross-pool convention and positive public shares/take. The old capped shadow supplies a price-taking bound, not the endogenous likelihood-ratio optimizer. Positive cash need not normalize that ratio; finite-pool supports can change. Keep the three chi-square uses distinct, differentiate the unreduced perturbation, and retain strict support conditions for the fourth-order correction. Rational per-candidate gaps are stronger than floating residuals but apply only to the exact inputs certified. Earlier unarchived test reports and blocked historical sources are not completed verification. Multi-winner/self-influenced WPS remains separate.

> For v1.5 additions, keep fixed dividends distinct from endogenous pool payout rules, and top-k dependence distinct from independent-event singles. Exact sparse oracles require actual marginal data/preprocessing; rank-one and tensor forms are additional model assumptions. Include cash's constrained derivative, the cash score and cost normalization. Q>k is not a positive-cash theorem. Use occupied cells at zero cash, and keep integration/model errors separate. TK-7 is an exactly certified underround counterexample for raw-degree greedy only; undefined viability, relative-score variants and naive dynamics remain separate. The nonnegative DP alternatives avoid specified subtraction patterns, not all numerical error. No full fast optimizer, benchmark, universal tolerance rate or priority claim has been established here.

### 20.4 Version 1.0 change summary

This consolidation preserves all five source notes; reconciles older upper-bound-only descriptions with the finite-market dual proof; incorporates the later regret, vig, heap, and utility-universality results; elevates the fast note's two-event theorem to the main algorithmic agenda; supplies explicit exact-update convergence arguments; records the conditional quartic proof and an exact binary benchmark; distinguishes the all-CRRA and all-Inada conclusions; corrects the vig table and several overbroad interpretations; and separates original reported experiments from the newly reproducible tests.

### 20.5 Version 1.1 change summary

**Inputs:** the subsequent Claude review and its two supplied scripts. Source-suggested changes were not adopted automatically: the complement quote and first-order cash correction are accepted; the all-menu convexity theorem is proved with nonsmooth and price-path qualifications; the subalgebra model-regret identity is accepted with a corrected full-shadow remainder; and the fractional-Kelly claim is restricted and supplied with an exact counterexample to its unqualified form.

**Additional derivations in this revision:** the second relative cash coefficient; the explicit singles price-response inverse-matrix formula; the off-fractional-ray three-state counterexample; joint convexity in ordinary quotes; and the stake-weighted ticket-degree rule for underlying-leg vig.

**Status changes:** the supplied 2000-tree run and coordinate prototype move from [R] to reproduced independent floating [N]; unavailable historical runs stay [R]; the cross-event sign remains [O]. All source scripts remain byte-identical. A corrected certificate wrapper is separate from the originals. The v1.0 master, source notes, original harness/results, diff, changelog, and checksums are preserved in the revised bundle.

**Scope:** this is an incremental audit of the new review, not a new exhaustive proof audit of every inherited section. Prior mathematical and priority caveats remain operative. No external Library, repository, or manuscript has been modified.

### 20.6 Version 1.2 change summary

**Inputs and scope:** the unchanged uploaded v1.1 master, the current conversation, the supplied single-event algorithm zip/README, direct access to the user's earlier Cover–Thomas PDF, and targeted primary-source checks. This is an incremental audit of those additions, not a fresh proof review of every inherited section or a recreation of missing older archives.

**Accepted and made explicit:** the manual's actual entropy-method statement and existing classical algorithm; active-set selection by equality in the shadow/Gibbs bounds; piecewise-rational solution terminology; the weighted-quadratic/chi-square shadow equivalence; deterministic balanced-pivot selection; the guarded immediate-admission method; its exact threshold-excess identity; and the rational quadratic-worst-case family for unguarded rescans.

**Additional audit safeguards supplied here:** the exact four-state failure of the quadratic equivalence for coupled marginals; exhaustive-support comparisons, tie permutations, extreme rational gaps and per-admission invariant checks; the surviving-interval qualification for reduced breakpoint equations; weak-side counting for tied pivots; and an explicit distinction between algorithm counters and total primitive work. No new general all-market quadratic theorem is claimed.

**Verification:** the original 3,012-call exact suite and its adversaries were rerun; a new 3,024-call exhaustive-oracle comparison plus 120 tie permutations and 1,260 quadratic-gap checks passed; the one-million-entry C++ benchmark was rerun, with unchanged non-timing columns and separately recorded new timings. The old 200,000-entry timings remain archived-only. Existing v1.0/v1.1 tests were not newly rerun. All figures retain exact/numerical/report-only distinctions.

**Bibliography and priority:** added precise CQK/selection precedents and checked the current v2 of Liu–Xie–Yang rather than silently treating its v1 as current. The elementary formulation and connections may be useful without novel ingredients. Neither fastest-known performance, first generic linear-time projection, nor resolution of a named conjecture is asserted.

**Traceability:** the parent master and S8 are byte-identical; `CHANGELOG_v1_2.md` records changes and their dependent claims, `changes_v1_1_to_v1_2.diff` contains the exact text diff, and `revision_manifest_v1_2.json` records file identities/hashes and missing inherited artifacts. The new master is the sole current entry point. No external Library, repository, or publication manuscript was modified.

### 20.7 Version 1.3 change summary

**Inputs and preservation.** The uploaded v1.2 master and available v1.1 master are frozen unchanged; S9's original note/zip/source/output are preserved. This is an integration audit of discoveries in the present conversation, not a re-audit or recreation of every inherited manuscript/code archive.

**Accepted after derivation review.** General resource/Fenchel and WPF gap identities; the weighted packing mixture/certificate; convex digital equivalence; cumulative-load necessity/sufficiency and beta transfer; nonnegative unshifted majorization; the all-beliefs positive-polar and fixed/all-quote indicator classifications; the stated DARA/CARA dependence/completion results; bounded-simplex common projections and Arrow implementations; robust no-trade detection; conditional marginal-price expansion; and first-order finite-IID quantile/finite-tree shadow results. These have explicit proofs and assumptions in §§16.4–16.5 and 21–24.

**Corrections and narrowed claims.** Bid–ask scalar uniqueness is rejected; benefit shadows are separated from resource multipliers; identical funded rows are only a necessary consequence and a slack-row counterexample is supplied; quadratic minimization is restricted to a fixed-mass base; signed-set and restricted-belief extensions are not claimed; strict marginal dependence receives a proof; CARA and local-price expansions retain their boundary/face assumptions; dynamic or incentive-constrained conjectures remain separate. See C55–C75 and `AUDIT_v1_3.md`.

**Status updates.** Q3 is resolved for the precisely stated finite indicator/all-positive-belief/quote models. Q7 is partially clarified, not fully resolved. Q8/QK-2 splits into the proved first-order QK-2a and still-open finite-horizon/higher-order QK-2b. The published unshifted question is answered only in the specified nonnegative compact-convex setting; no named broad conjecture or publication-priority claim is asserted.

**Verification and literature.** S9's exact output was reproduced byte-for-byte; new rational/symbolic regressions and their counts are recorded in §17.9. Inherited v1.0–v1.2 tests and benchmarks were not newly rerun. Selected primary literature was rechecked with access/coverage limitations stated in §§19.7–19.8. This audit is not independent human peer review.

**Research criterion and editorial effect.** Explicitly value simplification, explanation, unification, extension and discovery independently of novelty of the ingredients. Keep broader economics/classification material in focused notes and this master; preserve repairs-first treatment of the original wagering papers. No external Library, repository, email, or publication manuscript was modified.

### 20.8 Version 1.4 change summary

**Inputs and preservation.** The uploaded v1.3 master and available v1.1 master are unchanged archived parents. No v1.2/v1.0 master, S1–S9 source package or old verification code was available. The new claim inventory is a reconstruction from this conversation, explicitly not a verbatim original source. This is an incremental parimutuel audit, not a fresh review of every inherited proof.

**Accepted after derivation.** The endogenous mixture/two-KL identity; exact common-shadow shortfall and price-taking loss; convex final-pool formulation and uniqueness/cash argument; fixed-exposure quadratic root and scalar envelope; explicit tangent oracle; first-order chi-square coefficient; and the correctly signed rank-two correction with conditional fourth-order regret. These are recorded as PM-1–PM-7 with full assumptions and proofs in §25.

**Strengthenings and corrections.** Added finite multiplier brackets, an exact-rational gap checker, an O(H^(-2)) remainder for the first-order optimal value and an O(H^(-2)) unadjusted-regret bound without strict complementarity. Supplied exact counterexamples to fixed-to-finite support transfer and to positive-cash likelihood-ratio normalization. Corrected the Sun–Boyd divergence orientation and example attribution, preserved the named mixture-divergence precedent, and narrowed complexity, approximation, multi-winner and prior-verification wording. See C76–C88.

**Verification and sources.** Exact rational/symbolic assertions and new numerical/high-precision computations were executed (§17.10). Three comparison-optimizer line-search failures remain explicitly recorded; rational candidate certificates are evaluated independently. Earlier computations are not retrospectively labeled reproduced. Primary text was checked for the divergence family, orientation, infra-marginal model and generic tangent gap. The closest historical chapters remained blocked; no exhaustive priority conclusion follows (§19.9).

**Traceability.** The new master is the sole current entry point; the exact text diff, audit report, changelog, code, outputs, structural validation and manifest accompany it. The archived parents are byte-identical. No external Library, repository, email or publication manuscript was modified. The repairs-first manuscript policy is unchanged.

### 20.9 Version 1.5 change summary

**Incremental basis.** The supplied v1.4 is the unchanged parent; the available v1.1 is preserved only as an older checkpoint. S10's earlier WPS LaTeX was recovered unchanged. This revision integrates the present context's missing place/show/WPS claims, not earlier material already in v1.4 and not a reconstruction of absent S1–S9 packages.

**Accepted after audit.** Exact active-pattern coarsening, coarsened information bounds, inclusion-marginal pricing, product-weight linear inactive scans, Laplace/elementary-symmetric derivative kernels, low-rank distinct-triple WPS transforms, correlated two-horse cubic, nested-chain formulas/utility transfer and the four-point CRRA obstruction. Generic duality/certificates/price sensitivity remain attributed inherited results. Oracle complexity and complete optimization complexity are explicitly different.

**Corrections and new safeguards.** Added a strict-overround zero-cash counterexample; replaced the reported greedy intermediate proof with a rational scalar/contraction certificate; retained the raw-greedy/underround scope; corrected missing cash and budget derivatives, preprocessing costs, scalar-root costs, undefined zero-cash finite differences, and model-approximation bookkeeping. Added nonnegative reverse and eight-mask recurrences and minimum-wealth tail bounds as local audit improvements. See C89–C105 and `AUDIT_v1_5.md`.

**Actual verification.** New exact rational/symbolic kernels and counterexample certificates plus limited 65-digit integration/regret diagnostics were executed (§17.11). No inherited experiment, full solver, production quadrature or performance benchmark is represented as newly completed. Targeted primary HTML/metadata checks are recorded in §19.10; priority remains separate.

**Traceability and editorial policy.** `CHANGELOG_v1_5.md`, the exact text diff, new code/results, structural validation and manifest accompany the sole current master. Parent and source copies are byte-identical. No external Library, repository or publication manuscript was modified. The new fixed-dividend algorithm branch remains focused and does not alter the repairs-first policy for the original five papers.

<a id="sec-economics"></a>
## 21. General utility, proportional fairness, and exact economic certificates

**Provenance and scope (v1.3).** These additions are drawn from the current conversation and re-derived here. Their utility/convex-duality foundations are established literature [L-KMT98, L-UK09, L-CMP22, L-JNW08, L-BV04]. The contribution being evaluated is transparency, exact remainders, transfer of results between models, and the structural consequences in §22. A known theorem with a shorter explanatory proof remains useful. This section is not a claim that proportional fairness itself was unresolved.

### 21.1 EC-1 — multiple resources and a three-part Fenchel gap [A; framework L]

Let nonnegative activities x deliver benefits w=Ax, where A>=0, and consume resources Bx<=b. Take b>0, B>=0, and require each activity to consume at least one resource. Then the feasible activity set is bounded. Assume a feasible strictly positive benefit vector exists. Let p_i>0, sum p_i=1, and let U_i be C1, increasing, strictly concave utilities with Inada marginal utility at zero. Use the upper-semicontinuous extension at zero. An optimum exists and has positive benefits: mixing a boundary maximizer toward a positive feasible vector has infinite positive marginal gain in a zero coordinate and only finite losses in its positive coordinates. Strict concavity gives unique benefits, not necessarily unique activities.

For y>0 define the concave-utility conjugate

\[
V_i(y)=\sup_{t>0}\{U_i(t)-yt\}.
\]

For dual variables eta>=0 and lambda>=0 satisfying A^T eta<=B^T lambda, weak duality gives

\[
\sum_i p_iU_i((Ax)_i)
\le b^T\lambda+\sum_i p_iV_i(\eta_i/p_i).
\]

Interpret terms with infinite conjugate values as extended values; the finite-gap identity below uses finite values and positive w. At the positive optimum set eta_i=p_i U_i'(w_i^*). The resulting support inequality on the activity polytope is a linear program. Its resource-price dual supplies lambda>=0 with A^T eta<=B^T lambda, equality on positive activities, and lambda^T(b-Bx^*)=0. Tangency supplies equality in every conjugate bound. Thus this is an attained strong dual at the optimum, not an invocation of an unspecified constraint qualification.

For **any** primal/dual feasible candidates with finite conjugates,

\[
\boxed{
\begin{aligned}
&b^T\lambda+\sum_i p_iV_i(\eta_i/p_i)-\sum_i p_iU_i(w_i)\\
&=\lambda^T(b-Bx)
+x^T(B^T\lambda-A^T\eta)\\
&\quad+\sum_i p_i\big[V_i(y_i)+y_iw_i-U_i(w_i)\big],
\qquad y_i=\eta_i/p_i.
\end{aligned}}
\]

All three terms are nonnegative: unused-resource value, activity-price slack, and utility mismatch. If y_i=U_i'(hat w_i), the final bracket is B_{-U_i}(w_i,hat w_i), with this argument order. At an optimal dual this is an exact welfare-loss decomposition. It is a Fenchel/complementary-slackness identity, not a new general duality theorem.

The indices can represent recipients or services rather than random states. That economic reinterpretation does not require probabilistic welfare weights. Conversely, aggregate Nash welfare is not automatically a competitive equilibrium without the additional market assumptions of an appropriate equilibrium model.

### 21.2 PF-1 — weighted proportional fairness and its exact losses [A; basic equivalence L]

Let W be a compact convex subset of R_+^n containing a positive vector. Downward comprehensiveness is unnecessary for this subsection. For p>0, sum p_i=1, define

\[
V(p)=\max_{w\in\mathcal W}\sum_i p_i\log w_i,
\qquad s_i^p=p_i/w_i^p.
\]

The unique optimizer is positive, and the first-order support condition is

\[
\langle s^p,w\rangle\le1\quad(w\in\mathcal W).
\]

This is exactly weighted proportional fairness, since subtracting sum p_i=1 gives sum_i p_i(w_i-w_i^p)/w_i^p<=0. Conversely the support inequality and Jensen imply

\[
\sum_i p_i\log(w_i/w_i^p)
\le\log\langle s^p,w\rangle\le0.
\]

**Logical direction:** the support condition comes from first-order optimality (or a separately constructed price certificate); Jensen certifies global optimality once that condition is known. Jensen's conclusion alone does not imply the support condition, and defining s=p/w without verifying feasibility would be circular.

For positive feasible w put z_i=w_i/w_i^p, m=sum p_i z_i<=1, and R_i=p_i z_i/m. Then

\[
\boxed{V(p)-\sum_i p_i\log w_i
=D(p\Vert R)-\log m
=(1-m)+\sum_i p_i[z_i-1-\log z_i].}
\]

This is GM-1's gap and its separable form in welfare terminology. It distinguishes mismatch in normalized shadow-valued benefit shares from total shadow-valued shortfall. An epsilon log-welfare gap implies m>=exp(-epsilon), ||p-R||_1<=sqrt(2epsilon), and each p_i[z_i-1-log z_i]<=epsilon. The first two follow from nonnegativity and Pinsker; the last gives coordinatewise multiplicative enclosures by scalar inversion. These are not bounds on unweighted utilitarian welfare.

The same opportunity set with weights p and hat p gives the exact ST-1 identity

\[
0\le\sum_i p_i\log(w_i^p/w_i^{\hat p})
=D(p\Vert\hat p)-[\mathfrak D(p\Vert s^{\hat p})-\mathfrak D(p\Vert s^p)]
\le D(p\Vert\hat p).
\]

For one resource sum_i c_i w_i<=b, w_i^p=bp_i/c_i, so equality with D(p||hat p) holds. Price/technology changes are not covered by this same-opportunity-set comparison. The market score and generalized value-of-information constructions in §6 apply to welfare weights as algebra; arbitrary nonlogarithmic economic decision problems have their own convex value/Jensen gap, not a universal Shannon-information upper bound.

### 21.3 PF-2 — packing as a mixture of resource profiles [A; dual/update antecedents L]

Let C>=0, assume every column has a positive entry, and put W={w>=0:Cw<=1}. These assumptions make W compact and give positive feasible points. For y in the resource simplex Delta_m define s=C^T y. For s>0,

\[
\boxed{V(p)=\min_{y\in\Delta_m}\mathfrak D(p\Vert C^Ty).}
\]

Every such s prices all feasible w at at most one. At the primal optimum, resource multipliers satisfy s=p/w^p=C^Ty and sum y_k=s\cdot w^p=1 by complementarity. This proves equality. The normalized mixture form is directly present for uniform weights in [L-CMP22]; the weighted form follows by the same argument. Do not claim a new packing dual.

A candidate y gives

\[
h_k=\sum_i p_i C_{ki}/s_i,\qquad
L=\max_k h_k\ge1,\qquad
\widetilde w_i=p_i/(Ls_i).
\]

Then C tilde w<=1 and

\[
\boxed{\mathfrak D(p\Vert s)-\log L\le V(p)\le\mathfrak D(p\Vert s).}
\]

The raw vector p/s need not be feasible; **divide by L**, not merely report a dual gradient residual. Exact or error-enclosed inputs are required for numerical certification.

The multiplicative step y_k^+=y_k h_k remains in the simplex and, for F(y)=sum p_i log(C^Ty)_i, satisfies

\[
F(y^+)-F(y)\ge D(y^+\Vert y)\ge0.
\]

A proof uses mixture responsibilities y_k C_ki/s_i, followed by Jensen and summation over i. This is Cover's update on resource profiles, not a new generic algorithm. Each step uses O(nnz(C)+n+m) sparse arithmetic. Zero weights cannot become positive; zero rows may be removed. No accelerated or width-independent iteration bound is proved for this particular iteration here. [L-CMP22]'s accelerated algorithms, not a generic dense optimizer, are relevant benchmarks.

**Normalization audit:** s is unique; y can be nonunique. In general s is not a probability, and its total mass is not constrained by one unless the benefit set contains the unit constant vector. Universal benefit shadows do not imply unique resource multipliers or identical unnormalized multipliers across utilities.

### 21.4 PF-3 — cumulative-load universality and rigidity [A]

Given exact/certified w^p,s=p/w^p and any y in Delta_m with C^Ty=s, let H range over the distinct upper level sets of w^p, including all users. Define

\[
\ell_k(H)=\sum_{i\in H}C_{ki}.
\]

The convex digital theorem UN-5 in §22.3 gives

\[
\begin{aligned}
\text{common normalized benefit shadow for every common Inada utility}
&\iff C\frac{\mathbf1_H}{s(H)}\le\mathbf1\quad\text{for every }H\\
&\iff\boxed{\max_k\ell_k(H)=s(H)=\sum_k y_k\ell_k(H)\quad\text{for every }H.}
\end{aligned}
\]

The last equality is forced because the middle expression is a convex average of the row loads. Equivalently, **every resource with y_k>0 attains the maximum cumulative load on every upper level set**. This holds for any normalized price representation of the same s; it does not select a unique y.

Subtracting consecutive tight-level sums shows that for positive-price rows k,k',

\[
\sum_{i:w_i^p=t}C_{ki}=\sum_{i:w_i^p=t}C_{k'i}
\quad\text{at every attained level }t.
\]

If all levels are distinct, the positive-price rows must be identical. This is a **necessary** rigidity consequence, not a sufficient substitute for the full test: zero-price rows must also respect all cumulative bounds. Equal positive-price rows can coexist with a slack row that obstructs a transformed optimum. A new exact regression in §17.9 records this distinction.

A symmetric example C=((1,1,0),(0,1,1)), with equal weights on users 1 and 3, has equal outer allocations. Its two positive-price rows have equal loads on each level group, and the full condition holds. Replacing the second row by (0,2,1) generally destroys it. Rather than treating rounded equality as exact, use the rational asymmetric fixture w=(2/3,1/3,1/3), y=(1/3,2/3), s=(1/3,5/3,2/3), p=(2/9,5/9,2/9); its top singleton violates the digital test.

### 21.5 PF-4 — sharp feasible dilation and utility transfer [A]

Set

\[
\boxed{\beta=\max_{H,k}\frac{\ell_k(H)}{s(H)}\ge1,}
\]

over the same upper level sets. Every positive increasing transform z=f(w^p) normalized by s\cdot z=1 is a convex combination of d_H=1_H/s(H). Consequently

\[
\boxed{z/\beta\in\mathcal W.}
\]

Moreover beta is the smallest common dilation factor for all such transforms, allowing limits of strictly increasing transforms, because those limits contain every d_H. This sharpness is about **feasibility**, not an assertion that the welfare approximation bound below is attained.

For gamma>0 let

\[
z_i=\frac{(w_i^p)^{1/\gamma}}{\sum_j s_j(w_j^p)^{1/\gamma}},\qquad
\operatorname{CE}_\gamma(w)=
\begin{cases}
(\sum_i p_iw_i^{1-\gamma})^{1/(1-\gamma)},&\gamma\ne1,\\
\exp(\sum_i p_i\log w_i),&\gamma=1.
\end{cases}
\]

The relaxed shadow budget s\cdot w<=1 contains W, and z is its CRRA optimizer. Homogeneity and the preceding feasibility proof give

\[
\boxed{\operatorname{CE}_\gamma(z/\beta)
\ge\beta^{-1}\max_{w\in\mathcal W}\operatorname{CE}_\gamma(w).}
\]

A particular transform can instead use L_U=max_k(Cz)_k, where 1<=L_U<=beta. At gamma=1, z=w^p and L_U=1. In the rational asymmetric fixture of §21.4, beta=3, with level factors 3 and 9/8; it need not be close to one.

Given exact/certified levels and s, sort users once and process whole equal-level groups. Nonnegative row loads only increase, so the running maximum can be maintained as each nonzero coefficient is inserted. This computes beta in O(nnz(C)+n log n+m) arithmetic operations. Obtaining/certifying the log optimum and its ties is a separate cost. This is a utility-dependent family of approximate allocations, **not** one allocation approximately optimizing every objective, and not a solution to general approximate-majorization questions.

### 21.6 Economic interpretation and the correct scope of reuse

Universal baseline benefits plus group-targeted activities reproduce the single-event/laminar models without randomness. The positive targeted support can then be independent of the common inequality-aversion utility even though benefit levels and expenditure amounts change. In ordinary packing, resource consumption and benefit production are different matrices/models; the laminar **activity** heap is not automatically a routing-network algorithm.

For arbitrary decisions a with rewards r(a,i), V(p)=sup_a sum p_i r(a,i) is convex and the value of a signal is E V(p_Z)-V(p), a decision-specific information measure. Bayes-act regret is its subgradient Bregman gap. This framework is classical [L-GD04, L-GR07, L-JNW08]. Our coarsened KL equality is an explicit log-market specialization inside a common support cell, not a general solution to information acquisition or rational inattention.

The price-response results in §6.6 also give the cyclic inequality

\[
\sum_{k=1}^r x(u^{(k)})\cdot[u^{(k+1)}-u^{(k)}]\ge0,
\qquad u^{(r+1)}=u^{(1)},
\]

by summing the subgradient inequalities. This is a necessary revealed-preference restriction for the stated fixed-payoff log-dollar-budget model, not a sufficient rationalizability theorem for unrestricted economic demand.

<a id="sec-majorization"></a>
## 22. Universal projections, majorization, and classification

**Provenance (v1.3).** S9 is the separately generated `pf_unshifted_majorization_research_2026-10-16.md` and its three-file verification package. The mathematical arguments below have been re-derived for this integration; the original note/package is archived unchanged. The asymmetric-scale uniform-limit argument, greedy-feasibility converse, loop removal, finite digital approximation, positive-polar normalization, and price quantifiers were individually checked. These are [A] derivations, not independent human peer review. The source's classical sufficiency and structural refinements are distinguished in §19.7.

**Published-question scope.** [L-SU25], §7, future direction 1 explicitly asks about scaling without shifts. MJ-1/MJ-2 answer the nonnegative compact-convex version formulated here. The checked paper does not restrict the entire question to that orthant. This is not a claim to resolve the signed problem or to establish first publication priority. The primary-text question was checked again in this revision.

### 22.1 Notation and nonnegative scope

Let \(N=\{1,\ldots,n\}\), and write \(x(A)=\sum_{i\in A}x_i\).

A normalized, nondecreasing, submodular function \(r:2^N\to\mathbb R_+\) satisfies

\[
r(\varnothing)=0,\quad A\subseteq B\Rightarrow r(A)\le r(B),
\]

\[
r(A)+r(B)\ge r(A\cup B)+r(A\cap B).
\]

Its nonnegative polymatroid and base are

\[
P_+(r)=\{x\ge0:x(A)\le r(A)\text{ for every }A\subseteq N\},
\]

\[
B(r)=\{x\in P_+(r):x(N)=r(N)\}.
\]

For a nonempty compact set \(K\subseteq\mathbb R_+^n\), define its effective subset bound by

\[
r_K(A)=\max_{x\in K}x(A).
\]

This bound is always normalized and nondecreasing. It need not be submodular, and an arbitrary convex set need not equal the polytope given by all its subset bounds.

For \(a>0\) and a scalar function \(\phi\), write

\[
F_{a,\phi}(x)=\sum_i a_i\phi(x_i/a_i).
\]

A common minimizer means the **same vector** minimizes this expression for every function in the specified class, with \(a\) held fixed.

---

### 22.2 MJ-1/MJ-2 — nonnegative unshifted characterization [A; exact priority O]

#### Theorem MJ-1 — decreasing-convex version

Let \(K\subseteq\mathbb R_+^n\) be nonempty, compact, and convex. The following are equivalent:

**(i)** For every \(a>0\), there exists \(x^a\in K\) simultaneously minimizing \(F_{a,\phi}\) for every continuous convex nonincreasing \(\phi:[0,\infty)\to\mathbb R\).

**(ii)** The function \(r=r_K\) is submodular and

\[
\boxed{B(r)\subseteq K\subseteq P_+(r).}
\]

The optimizer may depend on \(a\). Only its independence of \(\phi\) is asserted.

#### Proof of necessity

Fix a permutation \(\pi\), and put \(A_k=\{\pi(1),\ldots,\pi(k)\}\). For \(0<\varepsilon<1\), choose scales

\[
a^\varepsilon_{\pi(i)}=\varepsilon^{i-1}.
\]

By (i), one vector \(x^\varepsilon\in K\) minimizes every allowed objective at these scales. For each prefix length \(k\), take

\[
t_{k,\varepsilon}=\varepsilon^{-k+1/2},\qquad
\phi_{k,\varepsilon}(u)=-\min(u,t_{k,\varepsilon}).
\]

These functions are continuous, convex, and nonincreasing. Thus the same \(x^\varepsilon\) maximizes, for every \(k\),

\[
H_{k,\varepsilon}(x)=\sum_i\min(x_i,a_i^\varepsilon t_{k,\varepsilon}).
\]

For \(i\le k\), the cap \(a^\varepsilon_{\pi(i)}t_{k,\varepsilon}\) tends to infinity. For \(i>k\), it tends to zero. Compactness bounds all coordinates of \(K\), and nonnegativity bounds the latter terms between zero and their caps. Consequently

\[
H_{k,\varepsilon}(x)\longrightarrow x(A_k)
\]

uniformly on \(K\), simultaneously for the finite list of prefixes. Any cluster point \(x^\pi\) of \(x^\varepsilon\) therefore satisfies

\[
\boxed{x^\pi(A_k)=r(A_k)\quad(k=1,\ldots,n).}
\]

In particular,

\[
x^\pi_{\pi(k)}=r(A_k)-r(A_{k-1}).
\]

To establish submodularity, fix \(A\subseteq N\) and distinct \(i,j\notin A\). Choose a permutation listing \(A\), then \(i\), then \(j\). Its common prefix maximizer satisfies

\[
x^\pi(A\cup\{j\})
=r(A)+r(A\cup\{i,j\})-r(A\cup\{i\})
\le r(A\cup\{j\}).
\]

Thus

\[
r(A\cup\{i\})+r(A\cup\{j\})
\ge r(A)+r(A\cup\{i,j\}),
\]

which yields submodularity by telescoping the marginal inequalities.

The inclusion \(K\subseteq P_+(r)\) follows from the definition of \(r\). Every constructed greedy point \(x^\pi\) belongs to \(K\) and to \(B(r)\). These points generate \(B(r)\): for any real vector \(v\), order it decreasingly by \(\pi\). Every \(z\in B(r)\) satisfies

\[
v\cdot z=v_{\pi(n)}r(N)
+\sum_{k<n}(v_{\pi(k)}-v_{\pi(k+1)})z(A_k)
\le v\cdot x^\pi.
\]

Separation therefore gives \(B(r)=\operatorname{conv}\{x^\pi\}\). Since \(K\) is convex, \(B(r)\subseteq K\).

#### Proof of sufficiency

Coordinates with \(r(\{i\})=0\) are identically zero and can be removed. Their contributions to every objective are constant. If no coordinates remain, the result is trivial.

On the remaining coordinates there is a strictly positive point of \(B(r)\), obtained by averaging greedy bases which assign each coordinate its positive singleton bound. For fixed \(a>0\), maximize

\[
\sum_i a_i\log x_i
\]

over \(P_+(r)\), and let \(x^*>0\) be the unique optimum. Define \(v_i=a_i/x_i^*>0\). First-order optimality makes \(x^*\) a maximizer of \(v\cdot x\).

For completeness, the greedy increments of a nondecreasing submodular rank form a feasible base: on any subset, their sum is at most the sum of the increments obtained by inserting only that subset, by diminishing marginal returns. The latter sum is its rank. The total greedy sum is the whole-set rank. Thus the greedy upper bound is attained.

The greedy upper bound for this positive linear objective shows that every upper level set \(H\) of \(v\), including \(N\), is tight:

\[
x^*(H)=r(H).
\]

Indeed the objective can be written as a positive linear combination of these subset sums, and a greedy base attains their simultaneous upper bounds. In particular \(x^*\in B(r)\subseteq K\).

For a continuous convex nonincreasing \(\phi\), choose subgradients \(g_i\in\partial\phi(x_i^*/a_i)\), consistently on equal ratios. Then \(-g_i\ge0\) is increasing as a function of \(v_i=a_i/x_i^*\). Hence \(-g\) is a nonnegative linear combination of the indicators of the tight upper level sets. It follows that

\[
-g\cdot(z-x^*)\le0\quad(z\in P_+(r)).
\]

The subgradient inequality gives

\[
F_{a,\phi}(z)-F_{a,\phi}(x^*)\ge g\cdot(z-x^*)\ge0.
\]

Thus \(x^*\) is a common minimizer over \(P_+(r)\), and hence over \(K\). This proves MJ-1.

#### Corollary MJ-2 — all convex functions

A nonempty compact convex \(K\subseteq\mathbb R_+^n\) has a common minimizer for every positive \(a\) and every continuous convex \(\phi\), without a monotonicity restriction, **if and only if**

\[
\boxed{K=B(r)}
\]

for a normalized nondecreasing submodular \(r\).

**Proof.** The functions \(\phi(u)=u\) and \(\phi(u)=-u\) force \(x(N)\) to be constant on \(K\). MJ-1 then makes the sandwich collapse to \(B(r)\). Conversely, on the base, the preceding subgradient proof applies to any convex \(\phi\): add a sufficiently large constant to \(-g\) to make it nonnegative; this does not alter its linear comparison because all base points have the same total mass.

#### Downward-comprehensive corollary

If \(K\) is also downward-comprehensive, the decreasing-convex property is equivalent to

\[
\boxed{K=P_+(r).}
\]

Every point of \(P_+(r)\) is dominated by a base point. One proof is to maximize total mass among points dominating the given point. If a maximal point had total mass below \(r(N)\), each blocked coordinate would belong to a tight set; tight sets are closed under union by submodularity, giving a tight whole ground set, a contradiction. Thus downward closure of the base is the entire polymatroid.

#### Scope relative to the published open question

MJ-2 gives a complete characterization for the `b=0`, all-positive-scales question **within nonnegative compact convex sets**. MJ-1 and the downward-closure corollary supply the versions needed for shadow-price sets.

This is not a characterization for arbitrary signed compact convex sets. The following counterexample explains why that extension cannot simply retain the same answer.

#### Counterexample outside the nonnegative orthant

For \(n\ge3\), let

\[
K=\left\{x:\sum_i x_i=1,\ \left\|x-\frac1n\mathbf1\right\|_2
\le\sqrt{\frac{n-1}{n}}\right\}.
\]

This compact convex nonpolyhedral set contains the probability simplex and also signed vectors. For every \(a>0\), put \(A=\sum_i a_i\) and \(x^a=a/A\). Weighted Jensen gives, for every convex \(\phi:\mathbb R\to\mathbb R\),

\[
\sum_i a_i\phi(x_i/a_i)\ge A\phi(1/A),
\]

with equality at \(x^a\in K\). Thus a common minimizer exists for every scale vector, although \(K\) is not a base polytope. Nonnegativity in MJ-1 is substantive, not a technical omission.

---

### 22.3 UN-5/MJ-3 — convex digital equivalence and all-beliefs shadows [A]

Let \(\mathcal W\subseteq\mathbb R_+^n\) be compact, convex, downward-comprehensive, and contain a strictly positive point. Its positive polar, also called its anti-blocker, is

\[
\mathcal S=\{s\ge0:\langle s,w\rangle\le1\text{ for every }w\in\mathcal W\}.
\]

Both sets contain strictly positive points; \(\mathcal S\) is compact. The positive bipolar identity recovers \(\mathcal W\) from \(\mathcal S\).

For normalized \(p>0\), let \(w^p\) maximize \(\sum p_i\log w_i\), and put \(s^p=p/w^p\). Then \(s^p\in\mathcal S\), \(s^p\cdot w^p=1\), and \(s^p\) minimizes \(\sum p_i\log(p_i/s_i)\) over \(\mathcal S\).

For a common strictly increasing, strictly concave \(C^1\) utility with continuous strictly decreasing marginal utility and endpoints

\[
U'(0+)=\infty,\qquad U'(\infty)=0,
\]

define its normalized shadow by

\[
s_i^U=\frac{p_iU'(w_i^U)}{\sum_jp_jw_j^U U'(w_j^U)}.
\]

#### Lemma — pointwise digital/projection equivalence

For fixed \(p\), let \(H_1,\ldots,H_d\) be the upper level sets of \(w^p\). The following are equivalent:

1. \(s^U=s^p\) for every utility in the displayed class.
2. Every normalized digital \(\mathbf1_{H_j}/s^p(H_j)\) belongs to \(\mathcal W\).
3. \(s^p\) simultaneously minimizes \(\sum_i p_i\phi(s_i/p_i)\) for every continuous convex nonincreasing \(\phi\).

**Proof.** A common shadow forces

\[
w_i^U=(U')^{-1}(\lambda s_i^p/p_i)
=(U')^{-1}(\lambda/w_i^p),\qquad s^p\cdot w^U=1.
\]

This is a positive increasing transform of \(w^p\). Every normalized such transform is a convex combination of the normalized upper digitals. Thus 2 implies 1. Conversely, prescribe decreasing marginal-utility values on any strictly increasing finite list of desired benefit levels, then extend continuously to the Inada endpoints. Normalized transforms can thereby approach each digital. Closedness proves 1 implies 2.

By positive polarity, digital feasibility is equivalent to \(s(H_j)\le s^p(H_j)\) for every \(s\in\mathcal S\). These inequalities imply 3 using the subgradient/upper-level decomposition in MJ-1. Conversely, for each level choose a threshold strictly between adjacent values of \(s_i^p/p_i=1/w_i^p\), and use \(\phi(u)=-\min(u,t)\). Its first-order condition at the positive point \(s^p\) gives the required subset inequality. A linear decreasing function treats the whole set. This proves the equivalence.

This lemma is the general convex-set counterpart of §12's finite tight-cone theorem. It is related to, but not identical in hypotheses or stochastic-order convention to, the weak-completeness results of [L-SST09].

#### Theorem MJ-3 — all-beliefs classification

Under the assumptions above,

\[
\boxed{
\begin{gathered}
\text{For every positive }p,\text{ all admissible common utilities}\\
\text{have the same normalized optimal shadow}\\
\Longleftrightarrow\\
\mathcal S=P_+(r)\text{ for a normalized nondecreasing submodular }r.
\end{gathered}}
\]

**Proof.** Apply the lemma for every normalized \(p\), then MJ-1 and the downward-closure corollary to the downward-comprehensive set \(\mathcal S\). Arbitrary positive scales and normalized weights are equivalent here by absorbing their common scale into the scalar function \(\phi\).

The assertion is independence of utility at each fixed \(p\). The shadow normally changes when \(p\) changes. It does not concern arbitrary coordinate-specific utilities \(U_i\).

#### Computation and classical weighted minimum-norm bases

On the base \(B(r)\), all convex generators share the optimizer. Thus the common shadow may also be obtained by

\[
\min_{s\in B(r)}\sum_i\frac{s_i^2}{p_i}.
\]

This identifies it as a weighted least-majorized/minimum-norm base, linking it to established polymatroid methods, not inventing those methods.

For a threshold \(t\), let \(A_t=\{i:s_i^p/p_i<t\}\). Such strict lower ratio sets are tight and minimize

\[
r(A)-t\,p(A).
\]

Indeed \(r(A)\ge s^p(A)\) for every \(A\), and the sum of \(s_i^p-tp_i\) is minimized by selecting its negative terms; tightness gives equality for \(A_t\). This supplies a parametric submodular-minimization description of the level sets.

A classification is not an oracle-complexity bound. Finding the effective rank, evaluating it, or minimizing a supplied submodular function can still be expensive. The laminar algorithm in the master retains its separate, explicit near-linear arithmetic guarantee.

---

### 22.4 UN-6/UN-7 — effective prices and the all-quote classification [A]

For a finite indicator menu with cash, the shadow set is

\[
\mathcal S_q=\{s\ge0:s(N)\le1,\ s(E)\le q_E\ (E\in\mathcal E)\}.
\]

Set

\[
r_q(A)=\max_{s\in\mathcal S_q}s(A).
\]

Here \(\mathcal S_q=P_+(r_q)\) automatically: each original cap is among the subset bounds, and \(r_q(E)\le q_E\). Consequently MJ-3 becomes

\[
\boxed{\text{Fixed-quote, all-beliefs utility universality}\iff r_q\text{ is submodular}.}
\]

The effective rank, not the unprocessed quoted numbers, is the object to test.

There is also a cost interpretation. Treat cash as event \(N\) with quote one. Finite-dimensional linear programming gives

\[
r_q(A)=\min\left\{\sum_E q_Eg_E:
 g_E\ge0,\quad\sum_Eg_E\mathbf1_E\ge\mathbf1_A\right\}.
\]

Thus \(r_q(A)\) is the cheapest cost of covering the digital payoff on \(A\), with free disposal. Fixed-quote universality is exactly submodularity of this effective covering-cost function.

#### A nonlaminar universal fixed-price example

Take three states, cash, every singleton at price \(2/5\), and every pair at price \(7/10\). Then

\[
r(A)=\begin{cases}
0,&|A|=0,\\
2/5,&|A|=1,\\
7/10,&|A|=2,\\
1,&|A|=3.
\end{cases}
\]

The successive increments \(2/5,3/10,3/10\) are nonincreasing, so this cardinality function is submodular. The menu has crossing events but is universal for every positive belief and every admissible common utility at these fixed quotes.

For \(p=(3/5,1/4,3/20)\), the log shadow and wealth are

\[
s=(2/5,3/10,3/10),\qquad w=(3/2,5/6,1/2).
\]

One exact implementation uses baseline \(1/2\), a \(2/3\) payoff increment on state 1, and a \(1/3\) increment on \(\{1,2\}\). Its cost is one. The archived S9 script checks all subset ranks and this certificate exactly.

#### Theorem UN-7 — universality for every quote vector

For a finite family of nonempty event indicators, with cash available and duplicate events ignored, the following are equivalent:

- The normalized shadow is utility-independent for every positive belief vector, every admissible common utility, and every positive event-quote vector.
- The event family is laminar.

**Proof.** Laminar sufficiency is §12.3. For necessity, suppose \(E,F\) cross: \(E\setminus F\), \(F\setminus E\), and \(E\cap F\) are nonempty. Choose a strictly positive probability vector \(s\). Quote \(E,F\) at \(s(E),s(F)\); set every other noncash quote strictly above its corresponding \(s\)-mass. Choose \(t>0\) small and set

\[
c=1-t[s(E)+s(F)]>0,\quad
w=c\mathbf1+t\mathbf1_E+t\mathbf1_F,\quad p_i=s_iw_i.
\]

These weights are positive and sum to one. The displayed wealth is feasible and its shadow \(p/w=s\) certifies log optimality. Its only tight activity types are cash, \(E\), and \(F\). The highest wealth-level set is \(E\cap F\), whose indicator cannot be generated nonnegatively by \(\mathbf1,\mathbf1_E,\mathbf1_F\): zeros on the two set differences force every coefficient to vanish. The pointwise digital criterion therefore fails.

This closes the all-positive-quote version of §18.3 Q3 for finite indicator menus. It does not say a crossing menu fails at every quote vector, as the preceding example demonstrates.

#### Exact nonuniversal crossing example

With three states, only cash and events \(\{1,2\},\{2,3\}\) at prices \(3/4\),

\[
r(\{1,2\})+r(\{2,3\})=3/2
<7/4=r(N)+r(\{2\}).
\]

For \(p=(1/5,3/5,1/5)\), the log optimizer has cash \(2/5\), dollar stakes \(3/10\) on each event, wealth \((4/5,6/5,4/5)\), and shadow \((1/4,1/2,1/4)\).

At CRRA parameter \(\gamma=1/2\), the proposed common-shadow transformed wealth would be \((8/13,18/13,8/13)\). Its unique cash coefficient is \(-2/13\), so it is infeasible. This is an exact failure, not a numerical suspicion.

---

### 22.5 Audit qualifications, economic explanation, and research use

The universal quantifier on beliefs in MJ-3 is over **every positive vector**, not merely independent product laws, a parametric forecasting family, or one common-support cell. UN-7 similarly permits every positive quote vector for a finite nonempty indicator family, with duplicate/whole-space activities handled as in §11.1. A crossing family can pass UN-6 at particular coherent prices and fail after repricing. Nonlaminarity alone does not invalidate fixed-price universality.

The geometric set to classify is the **positive polar of attainable benefits**. Confusing it with the benefit set reverses the theorem. In a finite menu, passing to the free-disposal hull does not change any increasing-utility optimum or the relevant exact digital test: a dominating attainable vector with the same positive shadow cost one must equal the digital. The positive bipolar identity in §22.3 is justified by separating a point from a closed convex downward set; the separating normal can be taken nonnegative by downward comprehensiveness.

The common shadow is a weighted minimum-norm base **only with the base constraint s(N)=r(N)**. On the full downward polymatroid, the positive quadratic has its minimum at zero. Decreasing-convex generators, including the reverse-log limit, select the maximal base; unrestricted convex generators share their minimizer only on that fixed-mass base. Thus these results extend SE-5 structurally without contradicting its coupled-marginal counterexample.

The finite first-order inequalities also cover smooth strictly decreasing/convex generators by approximation. Conversely the negative-hinge generators used above make the upper-level subset inequalities explicit; no assumption that every nonnegative increasing transform is itself an admissible utility is needed. Positive strictly increasing approximations are first realized by prescribed marginal utility values, then the closed feasible set supplies the digital limit.

**What becomes transparent.** With all positive welfare weights available, strong scale separation selects every coordinate ordering. Universal upper-level optimality across those orderings forces greedy prefix maximizers, and those force diminishing marginal subset bounds. That is the mechanism producing submodularity; it is not a resemblance inferred from examples.

**Algorithm boundary.** Effective-rank evaluation is an LP for an explicit finite menu, but there are exponentially many subsets and submodularity tests. This is a structural characterization, not a polynomial-time recognition algorithm from an arbitrary compact-set oracle or a near-linear general optimizer. Existing weighted-majorization and minimum-norm-base methods are relevant algorithms to reuse, not new inventions. Laminar trees retain LA-2's explicit arithmetic bound. Approximate beta-transfer in PF-4 does not solve the distinct problem of one approximate simultaneous minimizer.

<a id="sec-shadow-dependence"></a>
## 23. Shadow dependence, risk aversion, and parlay completion

**Provenance (v1.3):** derived in the current conversation, with the finite lattice proof, strict pair-marginal argument, normalization and cash assumptions audited here. The marginal-utility/DARA/total-positivity connection has classical antecedents; [L-Jewitt91] is a particularly close lead. The exact wagering corollaries have not received an exhaustive priority audit.

### 23.1 DP-1 — log-supermodularity of marginal-utility tilts [A]

Let P be a strictly positive product law on finite ordered outcome sets, and let

\[
W(x)=c+\sum_\ell g_\ell(x_\ell)>0,
\]

with each g_ell nondecreasing in the chosen order. If U'>0 and h=log U' is convex on the attained wealth interval, then the positive law proportional to P(x)U'(W(x)) is MTP2:

\[
S(x\vee y)S(x\wedge y)\ge S(x)S(y).
\]

This tilt property does **not** require optimality. For an actual optimum, it equals the normalized marginal-utility shadow when cash is tight; otherwise normalize the tilt by its own total to discuss dependence, keeping that probability distinct from the possibly subprobabilistic pricing shadow.

**Proof.** Product probabilities cancel. Write the four wealths as b, b+a, b+d, b+a+d with b>0 and a,d>=0. Convexity gives

\[
h(b)+h(b+a+d)\ge h(b+a)+h(b+d).
\]

Exponentiating proves the inequality. For log utility h(w)=-log w the stronger explicit identity is

\[
(b+a)(b+d)-b(b+a+d)=ad.
\]

For U in C3, absolute risk aversion A_U=-U''/U' satisfies h''=-A_U'. Hence DARA gives the MTP2 direction, CARA gives equality/product structure, and IARA gives the reversed lattice inequality for the full tilt. The reversed lattice inequality is **not** a general theorem of negative association or a guarantee about its marginals. Outcome order means the order of payoff increments, not arbitrary labels, probabilities, or observed returns of unrelated traded assets.

### 23.2 DP-2 — an identifiable double strictly improves DARA singles [AC]

Assume the strict-overround independent-singles model of SP-1, an attained positive-wealth optimum, and strictly convex h=log U' throughout the attained interval. Then cash is positive, so the utility shadow S is a probability. If two events have nonconstant funded payoff increments, a double selecting a largest-increment outcome of each strictly improves expected utility when quoted at the product of the two singleton quotes.

**Strictness proof without assuming strictness survives arbitrary marginalization.** After summing over all other events, the two-event marginal is proportional to

\[
p_i p'_j\,K(g_i+g'_j),\qquad
K(t)=E_{-\ell,-k}U'(c+t+Y).
\]

The function K is strictly log-convex: apply strict convexity of h termwise and then Holder's inequality to the finite positive sum. Therefore every two-by-two minor associated with strictly increasing increments in both coordinates is strictly positive. If i,j are maximal-increment outcomes, then

\[
S_{ij}-S_{i+}S_{+j}
=\sum_{u\ne i,\,v\ne j}(S_{ij}S_{uv}-S_{iv}S_{uj})>0.
\]

All terms are nonnegative and at least one is positive, since each selected event has a strictly lower increment with positive probability. Ties at the maximum do not destroy this argument. Funded tightness gives S_{i+}=q_{ell i}, S_{+j}=q_{kj}, so

\[
\boxed{S_{ij}>q_{\ell i}q_{kj}.}
\]

The new double's unit-cost marginal-utility score exceeds the funded cash score. An arbitrarily small transfer from positive cash is feasible and strictly improves utility. Weak DARA gives only the weak inequality; strict improvement requires strict curvature/nonconstant increments as stated.

For log utility, two binary events with favorable probabilities 3/5 and favorable quotes 1/2, with overpriced complements, have c=8/13 and each favorable dollar stake 5/26. Their joint shadow is (13/50,6/25,6/25,13/50), with favorable double price 13/50>1/4 and marginal score 26/25. These equalities are rechecked exactly in §17.9.

### 23.3 DP-2 continued — CARA gives no benefit from product-priced completion [AC]

For U(w)=-exp(-aw), a>0, suppose the independent singles optimum has positive cash. Then

\[
S(x)=\prod_\ell
\frac{p_{\ell,x_\ell}e^{-ag_{\ell,x_\ell}}}
{\sum_i p_{\ell i}e^{-ag_{\ell i}}}.
\]

Every marginal prices its offered singleton at at most the quote. Hence any partial product-priced ticket has normalized score equal to a product of factors at most one. Funded old activities stay tight. Concavity certifies that the same singles wealth remains optimal after **all partial multiplicatively priced tickets** are added.

This is exact, not a small-edge approximation. It does not assert uniqueness of its enlarged-market ticket representation. CARA lacks the Inada-at-zero property: in the strict-overround canonical model, the positive-cash regime is a>H from §7.3. Without positive cash, the displayed probability normalization and omitted-leg product factors need a separate argument; no boundary extension is claimed. Correlation, nonproduct quotes, missing old activities or extra constraints also change the model.

### 23.4 DP-3 — a precise exponential rigidity statement [A]

Let U'>0 be continuous and strictly decreasing on (0,infinity). If its tilt factorizes for **every** positive product binary law and every c>0, a,d>=0, then

\[
U'(c)U'(c+a+d)=U'(c+a)U'(c+d).
\]

Thus h(c+a)-h(c) is independent of c (compare any two bases using d). Continuous additive increments imply h(c)=A-Bc. Strict decrease gives B>0, so U is an affine rescaling of CARA utility. The converse is immediate.

This is a necessity theorem for **all prescribed additive wealth tilts**. It is not yet a necessity theorem assuming factorization only on those wealth vectors that arise as optima in a restricted collection of markets. It partially clarifies Q7 without changing that remaining quantifier problem or the separate multiplicative-CRRA rigidity question into a theorem.

### 23.5 Interpretation and algorithm boundary

Physically independent risks can become positively dependent in an investor-specific pricing tilt because wealth is constrained to be additive. It is not market-wide risk-neutral dependence unless the trading/pricing assumptions identify that measure. CARA's product tilt and strict DARA's valuable double expose the role of marginal-utility curvature directly.

The fixed-marginal singles problem in §8.1 is min_S D(P||S), not min_S D(S||P). Ordinary multiplicative Sinkhorn scaling solves the opposite orientation; with product reference P, the latter has product target marginals. The reciprocal/additive potentials of SI-3/SI-4 remain the relevant algorithms here. DP-2 supplies a cheap improving-column witness, not a global complexity theorem, a three-event contraction, or a proof of cross-event price-response signs Q9.

<a id="sec-finance-extensions"></a>
## 24. Two-sided prices, robustness, and financial applications

**Scope (v1.3).** These are explicit one-period finite-state results and conditional local expansions, not a solution of general dynamic transaction-cost or equilibrium problems. Utilities share the same Bernoulli function across coordinates; beliefs and the market are held fixed unless a parameter change is explicitly stated. Foundational utility pricing, robust Kelly and convex-duality sources are [L-SST09, L-KS06, L-SB18, L-RIPr].

### 24.1 BX-1 — simultaneous convex projections on a bounded simplex [A]

Let p_i>0, sum p_i=1, and let bids b_i and asks a_i satisfy

\[
0\le b_i\le a_i,\qquad a_i>0,\qquad
\sum_i b_i<1<\sum_i a_i.
\]

Here b is a **bid vector**, not the resource budget of §21. On

\[
K_{b,a}=\{s\ge0:\sum_i s_i=1,\ b_i\le s_i\le a_i\},
\]

define

\[
\boxed{s_i^*=\min(a_i,\max(b_i,\tau p_i)),}
\qquad \sum_i\min(a_i,\max(b_i,\tau p_i))=1.
\]

A finite positive tau exists by continuity. The resulting s*>0 is unique, **but tau need not be unique**: the normalization function can have a plateau at one. All roots give the same coordinate vector because every coordinate is nondecreasing in tau.

For every convex differentiable generator f on (0,infinity), with its lower-semicontinuous boundary extension,

\[
\boxed{s^*\in\arg\min_{s\in K_{b,a}}\sum_i p_i f(s_i/p_i).}
\]

The minimizer is unique for strictly convex f. This includes both KL orientations, fixed-denominator Pearson chi-square and squared Hellinger objectives; it equates minimizing distributions, not their divergence values.

**Elementary proof.** Put r_i=s_i^*/p_i and d_i=s_i-s_i^*. Since sum d_i=0,

\[
\sum_i f'(r_i)d_i
=\sum_i[f'(r_i)-f'(\tau)]d_i\ge0.
\]

At an upper bound r_i<=tau and d_i<=0; at a lower bound r_i>=tau and d_i>=0; in the interior r_i=tau. Coordinates with coincident bounds have d_i=0. Convex tangency proves the result, including boundary competitors by the extended inequality. Nondifferentiable convex generators follow by choosing consistent ordered subgradients.

**Plateau regression.** For p=(1/2,1/2), b=(1/5,3/5), a=(2/5,4/5), every tau in [4/5,6/5] gives the same s*=(2/5,3/5). Claims of a unique scalar normalization under just the displayed bid/ask assumptions are false. With b=0, the strict-overround single-event theorem SE-1 has a unique crossing, so this correction does not change SE-1/SE-6.

Sorting the 2n ratios b_i/p_i,a_i/p_i gives an O(n log n) piecewise-linear scalar method. The specific O(n) proof in SE-6 is not silently transferred to a new two-sided implementation; known continuous quadratic-knapsack methods are relevant prior algorithms. This bounded simplex is a structured fixed-mass set, not evidence of universal projections for arbitrary coupled price constraints.

### 24.2 BX-2 — complete Arrow bid–ask markets have a common utility shadow [AC]

Offer every Arrow payoff with the bids/asks of BX-1, cash at return one, nonnegative cash c, unrestricted signed Arrow positions h, and no other trading limits. Require positive terminal wealth and initial cost at most one. A representation w=c1+h has cost

\[
C(c,h)=c+\sum_i[a_i(h_i)_+-b_i(-h_i)_+].
\]

For any s in K_{b,a}, s\cdot w<=C(c,h). In particular s*>0 bounds every feasible nonnegative terminal coordinate, so the positive-wealth optimization has a compact closure and the Inada condition excludes zero optimal coordinates. Cash gives a positive feasible reference.

For a common utility in UN-1's class choose lambda>0 such that

\[
w_i^U=(U')^{-1}(\lambda s_i^*/p_i),\qquad s^*\cdot w^U=1.
\]

The scalar lambda is unique by the endpoint limits. Choose **any** normalizing tau from BX-1 and set c=(U')^{-1}(lambda tau)>0, h_i=w_i^U-c. If h_i>0, then s_i^*=a_i; if h_i<0, then s_i^*=b_i. Hence the cost equals s*\cdot w^U=1. Concavity and p_i U'(w_i^U)=lambda s_i^* certify global optimality against every positive feasible wealth.

Thus the normalized marginal-utility shadow equals s* for every such U. Different utilities give different wealths. A plateau in tau can also give different cash/Arrow implementations of the **same** wealth; do not assert unique holdings. This is a complete one-period Arrow market with a two-sided proportional spread, not an arbitrary incomplete asset market and not a dynamic frictionless shadow-price existence theorem.

### 24.3 RB-1 — robust no-trade detection without a positivity assumption on all plausible laws [A]

For a finite unit-cost nonnegative menu containing cash, let

\[
\mathcal N=\{r\in\Delta_n:E_r a_j\le1\text{ for every }j\}.
\]

Let Pcal be a nonempty compact convex ambiguity set in Delta_n; its laws may have zero coordinates. Then

\[
\boxed{\sup_x\inf_{r\in\mathcal P}E_r\log W_x>0
\iff \mathcal P\cap\mathcal N=\varnothing.}
\]

If r lies in the intersection, Jensen bounds every log payoff by log E_r W<=0, while cash attains zero. If the sets are disjoint, the continuous function max_j E_r(a_j-1) is strictly positive on compact Pcal. Finite-dimensional linear minimax yields a mixture a of activities with inf_r E_r(a-1)=delta>0. The bounded finite-state Taylor expansion of log[1+epsilon(a-1)] is epsilon E_r(a-1)+O(epsilon^2), uniformly in r. A sufficiently small **positive-cash** stake has strictly positive worst-case growth. This proves the converse without invoking a boundary-sensitive log minimax equality.

For the single-event overround menu, N=S_q={r in Delta:r_i<=q_i}. Therefore BX-1 with b=0 gives exact detection radii for convex divergence balls

\[
\mathcal P_\rho=\{r\in\Delta_n:D_f(r\Vert p_0)\le\rho\},
\quad D_f(r\Vert p_0)=\sum_i p_{0i}f(r_i/p_{0i}),
\]

where rho>=0, p_0>0, f is finite and convex on (0,infinity), f(1)=0, and its boundary value is the lower-semicontinuous extension. Assume the ball is compact (automatic for a closed sublevel on the finite simplex). For the clipped s* based on p_0,

\[
\boxed{\rho_f^*=D_f(s^*\Vert p_0),\qquad
\text{strictly positive robust growth}\iff\rho<\rho_f^*.}
\]

At/above the threshold, cash is robustly optimal, not necessarily the unique robust optimum. This is a no-trade boundary, not a closed formula for the entire robust portfolio path or its growth value. The earlier exact robust-value formula in §6.4 retains its stated minimax/positivity hypotheses; this subsection only removes positivity for **detection** by a separate proof.

For total variation, defined as half the L1 distance,

\[
\rho_{TV}^*=\sum_i(p_{0i}-q_i)_+.
\]

Every feasible null law must remove at least these excess masses, and the available cap slack can absorb them. The clipped law is a minimizer although TV minimizers need not be unique. For p_0=(7/10,3/10), q=(11/20,3/5), s*=(11/20,9/20): TV=3/20, Pearson chi-square(s*||p_0)=3/28, and D(s*||p_0) is approximately 0.0498202 nats. Opposite KL orientation has a different value and must be labeled separately.

### 24.4 FV-1 — marginal new-claim prices and a conditional second-order gain [A/AC]

Let W*>0 be optimal in the original finite menu, and let s*=p/W*. A nonzero nonnegative new payoff H offered for price pi has marginal reservation price

\[
\boxed{\pi^*=s^*\cdot H>0.}
\]

If pi>=pi*, the old shadow remains feasible for the enlarged menu, hence the old wealth remains optimal. If pi<pi*, the feasible mixture (1-t)W*+tH/pi has positive log derivative pi*/pi-1 at zero, so the enlarged value strictly increases. This works even without positive cash. It is the finite long-only marginal-utility pricing certificate, with classical financial antecedents [L-SST09, L-KS06].

For the following local expansion add these hypotheses: there is an optimal implementation with **positive cash and positive weights on the chosen old active face**; all other old activity types are strictly shadow-slack; old feasible perturbations within that face form a linear payoff space T; and the residual curvature below is positive. Duplicates/redundancies are handled at the payoff-space level. These assumptions exclude extra tight one-sided directions that would require a cone projection instead.

Set pi(epsilon)=pi* exp(-epsilon), d=H/pi*-1, and

\[
\langle u,v\rangle_*=E_p[uv/(W^*)^2],\qquad
K=\|d-\operatorname{Proj}_T d\|_*^2>0.
\]

Here T is generated by zero-budget changes among the old funded activities and cash. Then, as epsilon decreases to zero through positive values,

\[
\boxed{x_H(\epsilon)=\epsilon/K+o(\epsilon),\qquad
G_{\rm new}-G_{\rm old}=\epsilon^2/(2K)+o(\epsilon^2).}
\]

**Proof.** Write local wealth as W*+u+t[d+epsilon H/pi*+O(epsilon^2)], u in T. Since s*\cdot u=s*\cdot d=0 and s*\cdot H/pi*=1, the first nonzero expansion is

\[
t\epsilon-\tfrac12\|u+td\|_*^2+o(\epsilon^2+\|u\|^2+t^2).
\]

Optimizing over u gives -t Proj_T d; the remaining strictly concave quadratic is t epsilon-Kt^2/2. Positive residual curvature and the local positive-face assumptions justify the smooth implicit-function expansion; strict slack keeps other old activities inactive. This gives the displayed coefficients. If K=0, cash is unavailable, or another old tight activity can enter only in one direction, the displayed theorem is not available without reformulation.

This is a finite-state sensitivity/hedging calculation, not a claim to supersede the general semimartingale theory. It suggests screening and approximate ranking of many candidate claims, but no end-to-end computational improvement is established merely by writing the formula. The new exact symbolic regression verifies both the unhedged and a nontrivially hedgeable example in §17.9.

### 24.5 Deferred financial directions

The prior conversation's suggestions concerning rational inattention, general equilibrium, transaction taxes outside the fixed-budget model, bounded-treewidth crossing menus, and realistic dynamic bid–ask portfolios remain proposed applications. The precise finite-model statements above should not be promoted into solutions of their general versions. The conditional sequential construction in §16.5 is a valid separate specialization; transaction-cost carryover and endogenous market opportunities do not automatically satisfy it.

<a id="sec-parimutuel"></a>
## 25. Parimutuel self-impact, divergence losses, and fast algorithms

**Provenance and scope (v1.4).** This section integrates the present conversation's parimutuel, chi-square and algorithm claims. The formulas below were re-derived, with exact and numerical checks newly executed in §17.10. The earlier conversation's unarchived computation reports are not treated as reproduced experiments. Foundational divergence, scalar-resource-allocation, concavity and conditional-gradient ideas have prior art; §19.9 records exactly what was checked. The existing fixed-price results in §§4–6 are prerequisites, not rediscoveries. These additions belong in a focused parimutuel note rather than automatically enlarging the existing five manuscripts.

### 25.1 Model, conventions, and the price-taking specialization

Assume a **single pool with one winning category**, positive probabilities and public pool shares

\[
p_i,a_i>0,\qquad \sum_i p_i=\sum_i a_i=1,
\qquad H=B/M>0,\qquad 0<D<1,\quad \tau=1-D.
\]

Here B is existing public money, M is the bettor's initial bankroll, D is the fraction of the **gross final pool** distributed to winning tickets, and H is the pool-to-bankroll ratio. Dollar stakes are measured as fractions of M:

\[
x_i\ge0,\quad T=\sum_i x_i\le1,\quad c=1-T.
\]

The public amounts are deterministic, do not respond to our allocation, and receive no further late additions. Exclude breakage, minimum dividends, rebates, refunds, dead heats, taxes beyond proportional take, minimum ticket sizes and position limits. The strict assumptions are used throughout this section; D=1, H=0 or zero public shares require separate boundary models. The letters a, H and tau have these **local meanings**, distinct from general payoff columns, the CARA expenditure constant and reciprocal cash elsewhere in the master.

For negligible self-impact the gross dividend is D/a_i, so q_i=a_i/D and Q=1/D>1. SE-1/SE-2 apply exactly to this **price-taking model**:

\[
x_i^0=(p_i-c^0a_i/D)_+,\quad
s_i^0=\min(a_i/D,p_i/c^0),\quad
G_\infty^*=D_{\rm KL}(P\Vert s^0).
\]

The same coarsened growth, fixed-support model-regret and signal-value results apply with these quotes. SE-6/SE-7 provide O(n) arithmetic support preprocessing if their implementation/assumptions are available. The new reference code in this bundle instead uses a clearly labeled O(n log n) sorted price-taking reference; it does not recreate the missing S8 implementation.

An ordered exacta/trifecta-type **category index** causes no mathematical change when exactly one category receives the stipulated pool payout. Its number of categories and the cost of obtaining their probabilities/public amounts remain input costs. Multi-winner place/show distributions are different payoff models (§25.10).

### 25.2 PM-1 — endogenous dividends and an exact two-KL identity [A]

After our stakes, final pool shares and wealth are

\[
r_i=\frac{Ha_i+x_i}{H+T},\qquad
\boxed{W_i(x)=1-T+D(H+T)\frac{x_i}{Ha_i+x_i}.}
\tag{PM1}
\]

For T>0 write f_i=x_i/T and alpha=T/(H+T). Then

\[
r=(1-\alpha)a+\alpha f,\qquad
W_i=c+DT\frac{f_i}{r_i}.
\]

Define

\[
z_i=\frac{cr_i+DTf_i}{c+DT},\qquad c+DT=1-\tau T>0.
\]

Both r and z have total mass one. For positive wealth,

\[
\boxed{G_H(x)=\log(1-\tau T)+D_{\rm KL}(P\Vert r)
-D_{\rm KL}(P\Vert z).}
\tag{PM2}
\]

**Proof.** The componentwise identity W_i=(1-tau T)z_i/r_i gives the result by taking P-weighted logarithms. Zero f_i is permitted when cash is positive. At T=1 and a zero stake, wealth vanishes in a positive-probability state and growth is minus infinity; the finite-gap formulas below require positive wealth. T=0 is treated directly as cash, not by dividing by T.

Both probability vectors in PM2 depend on the portfolio. Setting z=P is therefore not an unconstrained solution, nor is it legitimate to freeze the final quotes while optimizing the original self-impact problem. The first logarithm is an algebraic aggregate factor, not a statement that it alone is the economic value lost to take after portfolio reoptimization.

### 25.3 PM-2 — exact shadow shortfall and price-taking loss [A]

Keep the **price-taking** capped probabilities

\[
\mathcal S_0=\{s>0:\sum_i s_i=1,\ s_i\le a_i/D\}.
\]

For any s in this set and a positive-wealth endogenous portfolio, put

\[
m_s=\sum_i s_iW_i,\qquad R_{s,i}=s_iW_i/m_s.
\]

For T>0 the following identity is exact:

\[
\boxed{1-m_s=
T\alpha(1-\alpha)\sum_i\frac{(f_i-a_i)^2}{r_i}
+T\sum_i\frac{(a_i-Ds_i)f_i}{r_i}.}
\tag{PM3}
\]

**Proof.** Put d_i=f_i-a_i, so a_i=r_i-alpha d_i and f_i=r_i+(1-alpha)d_i. Multiplication and summation give

\[
\sum_i\frac{a_if_i}{r_i}
=1-\alpha(1-\alpha)\sum_i\frac{d_i^2}{r_i}.
\]

Also 1-m_s=T[1-D sum_i s_i f_i/r_i]. Substituting the first identity proves PM3. Both terms on its right are nonnegative. Thus 0<m_s<=1 for **every** endogenous feasible portfolio with positive wealth, despite the nonlinear dividend map. Cash gives m_s=1 directly.

For any such s, logarithmic algebra gives

\[
D_{\rm KL}(P\Vert s)-G_H(x)
=D_{\rm KL}(P\Vert R_s)-\log m_s.
\]

In particular, for the price-taking optimum s^0,

\[
\boxed{G_\infty^*-G_H(x)
=D_{\rm KL}(P\Vert R_{s^0})-\log m_{s^0}\ge0.}
\tag{PM4}
\]

Consequently G_H^*<=G_infinity^*. This is an upper-bound/exact-loss comparison with a **different reference problem**, not a claim that minimizing KL over S_0 produces the endogenous optimum. The price-taking shadow is a common superpricing measure for the endogenous wealths, but its constraint set is generally too restrictive to give exact endogenous duality.

If the price-taking edge is nonzero, the inequality between optimal values is strict at every finite H. Any endogenous portfolio with positive growth has T>0 and f unequal to a: f=a yields the constant wealth 1-tau T<1. For f unequal to a, the first term of PM3 is strictly positive, so PM4 is strictly positive at the endogenous optimizer. If no edge exists, both optimal values are zero (§25.4).

#### Three different appearances of chi-square must remain separate

Use the convention

\[
\chi^2(u\Vert v)=\sum_i\frac{(u_i-v_i)^2}{v_i}.
\]

The mixture discrepancy in PM3 satisfies

\[
\begin{aligned}
\mathcal I_\alpha(f,a)
&:=\alpha(1-\alpha)\sum_i\frac{(f_i-a_i)^2}{(1-\alpha)a_i+\alpha f_i}\\
&=(1-\alpha)\chi^2(a\Vert r)+\alpha\chi^2(f\Vert r).
\end{aligned}
\tag{PM5}
\]

With Delta(f,a)=sum_i(f_i-a_i)^2/(f_i+a_i), I_(1/2)=Delta/2. The unscaled sum in PM5 is the Györfi–Vajda family D_phi_(1-alpha)(f||a), where phi_s(t)=(t-1)^2/[s+(1-s)t], in [L-NS20, Definition 6 and equations (17)–(20)]. Thus the divergence family itself is known, not a newly defined information measure. Its identification as the exact shadow shortfall in PM3 is the market-specific derivation recorded here.

SE-5 uses **chi-square(s||P)** to find the fixed-price shadow. PM3 uses a **mixture-weighted discrepancy between stake and public distributions**. PM14 below uses **chi-square(f^0||a)** for the leading liquidity loss. These are different variables, denominators and claims. None equates a quadratic objective value with Kelly growth.

### 25.4 PM-3 — concavity, uniqueness, cash, and support boundaries [A]

The change of variables (x) <-> (r,T) is bijective on the feasible set:

\[
x_i=(H+T)r_i-Ha_i,
\]

\[
\mathcal F_H=\left\{(r,T):\sum_i r_i=1,\quad
r_i\ge\frac{Ha_i}{H+T},\quad0\le T\le1\right\}.
\]

Its image is compact and convex, since each lower-bound function Ha_i/(H+T) is convex. All r_i are bounded below by Ha_i/(H+1)>0. Substituting into PM1 gives

\[
\boxed{W_i(r,T)=1+DH-\tau T-\frac{DHa_i}{r_i}.}
\tag{PM6}
\]

Each wealth is concave and nonnegative on F_H. Therefore

\[
\Psi(r,T)=\sum_i p_i\log W_i(r,T)
\]

is concave on its positive-wealth domain. In fact it is strictly concave there. For any nonzero direction (u,v), with k_i=DHa_i,

\[
-\mathrm d^2\Psi[(u,v)]
=\sum_i p_i\left[
\frac{(k_i u_i/r_i^2-\tau v)^2}{W_i^2}
+\frac{2k_i u_i^2}{r_i^3W_i}\right]>0.
\tag{PM7}
\]

If any u_i is nonzero the second term is positive; otherwise tau>0 and v unequal to zero make the first term positive. Compactness and the upper-semicontinuous log extension yield attainment. Cash is feasible and gives zero, so positive p excludes zero wealth at a maximizer. Hence the endogenous allocation is unique. Concavity here is in **final pool-share coordinates**; it is not asserted for the original objective globally in x.

**No-bet criterion.** Cash is optimal exactly when Dp_i<=a_i for every i. If this holds, s=P is in S_0, and PM4's underlying bound gives G_H(x)<=0. If one inequality fails, an infinitesimal wager on that category has log derivative Dp_i/a_i-1>0. Strict concavity gives unique cash in the no-bet case, including threshold equalities.

**At least one inactive category, and positive optimal cash.** If every x_i>0, choose a sufficiently small epsilon>0 and replace

\[
x_i'=x_i-\epsilon r_i,\quad T'=T-\epsilon.
\]

The final distribution r is unchanged, and PM6 gives W_i'=W_i+tau epsilon in every state. Such an allocation is strictly dominated. Thus an optimum has a zero stake. Positive terminal wealth in that state's positive-probability outcome then forces c*>0. These conclusions use positive take and do not extend without qualification to D=1.

**Prefix ordering, not pool-size support invariance.** PM9 below identifies a strict ratio cutoff in p_i/a_i. Tied ratios are either all funded or all zero at a fixed positive T. But the cutoff depends on endogenous exposure and liquidity; it need not coincide with the fixed-price cutoff.

An **exact support-change counterexample** is

\[
P=(1345/1984,\ 13/50,\ 3079/49600),\quad
a=(2/5,3/10,3/10),\quad D=4/5,\quad H=1.
\]

Its endogenous optimum is (x_1,x_2,x_3)=(1/10,0,0). Its price-taking optimum is

\[
c^0=3079/6200,\quad
x^0=(21309/49600,3659/49600,0).
\]

For the endogenous candidate, the tangent scores from §25.6 are

\[
g=(121/124,3146/3375,372559/1674000),\quad
\eta=49/248,\quad C=5929/24800=\eta(11/10)^2.
\]

The maximizing category is 1, the maximizing tangent exposure is 1/10, and Gamma=0 exactly. This globally certifies the candidate and the support change. The regression is exact rational arithmetic, not a support conclusion inferred from a rounded numerical optimum.

**Positive cash does not normalize the endogenous likelihood ratio.** In the two-category version

\[
P=(1345/1984,639/1984),\quad a=(2/5,3/5),
\quad D=4/5,\ H=1,
\]

the same exact optimum x=(1/10,0) has

\[
W=(269/250,9/10),\qquad P/W=(625/992,355/992),
\qquad\sum_i p_i/W_i=245/248<1.
\]

Moreover p_1/W_1=625/992>a_1/D=1/2. The identical tangent-certificate calculation proves optimality. Thus neither probability normalization nor the fixed-price caps can simply be imposed on P/W_H^*. The affine-menu positive-cash stationarity argument in §2.5 does not apply to nonlinear self-influenced dividends. This does not invalidate PM3/PM4, which deliberately use s from S_0 rather than pretending that P/W_H^* lies there.

### 25.5 PM-4 — explicit fixed-exposure allocation and a two-scalar solver [A]

Fix 0<T<=1, and put b_i=Ha_i, c=1-T and K=D(H+T). The constrained objective

\[
\max_{x_i\ge0,\ \sum_i x_i=T}
\sum_i p_i\log\left(c+K\frac{x_i}{b_i+x_i}\right)
\]

is separable and strictly concave in the stakes. Its funded marginal equation is

\[
\frac{p_iKb_i}{(b_i+x_i)[cb_i+(c+K)x_i]}=\mu.
\tag{PM8}
\]

The multiplier is positive. Solving the quadratic and imposing the one-sided condition gives the rationalized expression

\[
\boxed{x_i(T,\mu)=
\left[\frac{2(Kp_i/\mu-b_ic)}
{\sqrt{K^2+4(c+K)Kp_i/(\mu b_i)}+K+2c}\right]_+.}
\tag{PM9}
\]

This is algebraically the earlier quadratic root, with its large-root subtraction removed. It is not an unconditional floating-point stability theorem: overflow, underflow, normalization and near-zero numerator signs still need handling. A hypot-style evaluation avoids explicitly squaring a very large K.

The equation sum_i x_i(T,mu)=T has a unique root: the left side is continuous, decreases strictly where positive, tends to infinity as mu decreases to zero and tends to zero as mu increases to infinity. At T=1 every optimal stake is positive, because cash is zero and p is positive. For T<1 the support is exactly

\[
\{i:p_i/a_i>\mu Hc/K\}.
\]

No sorting is required for a full normalization evaluation; all n roots can be evaluated independently. Sorting once is useful only for optional prefix data structures.

**Explicit finite multiplier bracket.** Define the decreasing fixed-T marginal

\[
m_i(u)=\frac{p_iKb_i}{(b_i+u)[cb_i+(c+K)u]}.
\]

Then

\[
\boxed{\max_i m_i(T)\le\mu(T)\le1/T.}
\tag{PM10}
\]

At the lower endpoint, a maximizing coordinate's root is T, so the sum is at least T. For any funded coordinate, x_i m_i(x_i)<p_i. At the solution, summing gives mu T<1, establishing the upper bound; the same inequality ensures that the normalization sum at mu=1/T is below T. These statements include c=0. They avoid using an infinite upper bracket when T=1.

Let V_H(T) be the optimized fixed-exposure value. The jointly convex feasible image F_H and concavity of Psi show V_H is concave; strict concavity gives strict concavity in T. For 0<T<1, the unique fixed-T optimum and multiplier give

\[
\boxed{V_H'(T)=\mu(T)+\sum_i\frac{p_i}{W_i}
\left[-1+D\frac{x_i}{b_i+x_i}\right].}
\tag{PM11}
\]

One derivation differentiates the fixed-T objective with constraint sum x_i=T: the direct derivative holds x fixed, and the constraint contributes +mu. Active-set changes do not authorize dropping that multiplier. Uniqueness and the separable KKT system give the continuous envelope on the interior. At zero use V_H'(0+)=max_i Dp_i/a_i-1. At T=1 the optimum funds every category, and a small constant-r exposure reduction increases all wealths; the left endpoint slope there is strictly negative. Hence every nontrivial optimum is found by a bracketed outer derivative solve on (0,1), with the inner monotone multiplier solve.

This is a globally justified **two-scalar characterization/algorithm**, not a finite closed form for the entire optimizer or a new general scalar-resource-allocation theorem. With exact inner evaluations, bracketing converges to the unique optimum. For inexact evaluations, derivative signs require enclosures or a separate final certificate; fixed tolerances alone do not make the nested routine certified.

### 25.6 PM-5 — an O(n) global gap and a rational certificate [A; generic mechanism L]

At any feasible positive-wealth candidate define

\[
g_i=\frac{p_iDHa_i}{r_i^2W_i},\qquad
\eta=\tau\sum_i\frac{p_i}{W_i}>0,\qquad
k\in\arg\max_i g_i,
\]

\[
g_{\max}=g_k,\qquad C=\sum_i Ha_i(g_{\max}-g_i)\ge0.
\]

These are the r gradient and the negative T derivative of Psi. Concavity gives the global tangent-plane bound. For a proposed exposure t, maximizing that plane in r assigns all surplus over the floors to a maximizing category:

\[
\widehat r_i(t)=\frac{Ha_i+t\mathbf1_{\{i=k\}}}{H+t}.
\]

The remaining scalar objective is

\[
\phi(t)=g_{\max}-\frac{C}{H+t}-\eta t.
\]

Since phi is concave, its maximizer is

\[
\widehat T=\operatorname{clip}_{[0,1]}(\sqrt{C/\eta}-H).
\]

Thus

\[
\boxed{0\le G_H^*-G_H(x)\le
\Gamma:=\phi(\widehat T)-\sum_i g_ir_i+\eta T.}
\tag{PM12}
\]

Equivalently Gamma=g dot (rhat-r)-eta(That-T), often a more stable floating form. The gradient, maximum, C and gap take O(n) arithmetic operations plus a scalar square root. If several categories maximize g, any split among them gives the same value. C=0 correctly gives That=0. A tangent maximizer can have zero terminal wealth; it is an admissible **linear-oracle** point but must not automatically replace the current positive-wealth portfolio in a log-utility iteration.

This is the ordinary Frank–Wolfe/concavity gap specialized to a pool whose linear oracle is explicit [L-Jaggi13, §2, equation (2)]. The generic certificate is not new. The contribution to compare with parimutuel literature is the closed-form oracle and its market interpretation.

#### Exact rational upper bound without evaluating logarithms

For rational p,a,D,H and a rational feasible candidate x, all of r,W,g,eta,C are rational. The maximum scalar value has the piecewise expression

\[
\max_{0\le t\le1}\phi(t)=
\begin{cases}
g_{\max}-C/H,&C\le\eta H^2,\\
g_{\max}-C/(H+1)-\eta,&C\ge\eta(H+1)^2,\\
g_{\max}+\eta H-2\sqrt{C\eta},&\text{otherwise}.
\end{cases}
\tag{PM13}
\]

In the interior case, a **lower** rational enclosure L<=sqrt(C eta) gives an upper bound by replacing the last term by -2L. If C eta=N/Q and b=10^d, take

\[
L=\frac{\operatorname{isqrt}(\lfloor Nb^2/Q\rfloor)}{b}.
\]

Then L^2<=C eta<(L+1/b)^2, so the added gap uncertainty is less than 2/b. This yields a rigorous rational upper bound on the true growth suboptimality, in nats, **without a log enclosure or a known optimum**. The new `exact_gap` function implements it. Floating stakes can be interpreted as their exact dyadic rationals, while preserving the original rational model inputs. Actual market data uncertainty is not resolved by this interpretation.

Arithmetic counts and bit costs remain separate. The rational implementation is a reference certifier, not a claim of uniformly fast arbitrary-precision arithmetic. A negative raw floating Gamma must not be replaced by zero and called a proof: this revision actually observes such small negative diagnostics while the exact certificate remains nonnegative.

### 25.7 PM-6 — optimized first-order chi-square loss [A; fixed parameters]

Let x^0 be the unique price-taking optimum, T_0=sum_i x_i^0, and G_infinity^* its value. If T_0>0, set f^0=x^0/T_0. For fixed finite positive p,a and fixed 0<D<1,

\[
\boxed{G_\infty^*-G_H^*
=\frac{C_0}{H}+O_{p,a,D}(H^{-2}),\qquad
C_0=\sum_i\frac{(x_i^0)^2}{a_i}-T_0^2
=T_0^2\chi^2(f^0\Vert a).}
\tag{PM14}
\]

This sharpens the conversation's o(H^(-1)) remainder. **Strict complementarity is not needed for this value expansion.** If T_0=0, both models choose cash for every H; define C_0=0 without introducing f^0. If T_0>0, C_0>0 because x^0 has an inactive category while a is positive.

**Proof.** Put epsilon=1/H. On a neighborhood of x^0, cash is bounded below and

\[
W_i(\epsilon,x)=1-T+\frac{Dx_i(1+\epsilon T)}{a_i+\epsilon x_i}
=W_i^0(x)+\epsilon\ell_i(x)+O(\epsilon^2),
\]

\[
W_i^0(x)=1-T+Dx_i/a_i,\qquad
\ell_i(x)=\frac{Dx_i}{a_i}\left(T-\frac{x_i}{a_i}\right).
\]

Therefore G_epsilon(x)=G_0(x)+epsilon L(x)+O(epsilon^2), including the corresponding local gradient expansion, where

\[
L(x)=\sum_i\frac{p_i\ell_i(x)}{W_i^0(x)}.
\tag{PM15}
\]

At the price-taking optimum, p_i/W_i^0=a_i/D on each positive stake. Consequently

\[
L(x^0)=\sum_i x_i^0(T_0-x_i^0/a_i)=-C_0.
\]

To justify optimizing the expansion, the endogenous maximizers converge to x^0. Wealths converge uniformly on the stake simplex as epsilon decreases to zero. They have a common finite upper bound; since optimized log growth is at least cash's zero and every p_i>0, all maximizing state wealths are uniformly bounded away from zero. Compactness and uniqueness of the limiting optimum then imply convergence of the portfolios.

The fixed-price wealth Jacobian is diag(D/a)-11^T, which is invertible because sum_i a_i/D=1/D is not one. Hence G_0 has a negative-definite Hessian near x^0. On a sufficiently small common neighborhood it is strongly concave with modulus m>0. Write delta=x_epsilon-x^0. Feasible first-order optimality at x^0 and the local gradient bound on G_epsilon-G_0 give

\[
0\le G_\epsilon(x_\epsilon)-G_\epsilon(x^0)
\le-\tfrac m2\|\delta\|^2+C\epsilon\|\delta\|.
\]

It follows both that delta=O(epsilon) and that the gain from reoptimization is O(epsilon^2). Combining this with PM15 proves PM14 and the additional useful statement

\[
\boxed{0\le G_H^*-G_H(x^0)=O_{p,a,D}(H^{-2}).}
\tag{PM16}
\]

Thus the **loss caused by finite liquidity** is first order, but the **loss from not adjusting the fixed-price allocation** is only second order. Neither statement is uniform when public shares or probabilities vanish, take tends to zero, the state dimension grows, or the relevant Hessian loses conditioning.

The expansion parameter is the bettor's relative size, not closeness of f^0 to a. This is not merely the familiar local identity KL approximately equals one-half chi-square. PM3 gives another view: at x^0 the cap-slack term vanishes, m_(s^0)=1-C_0/H+O(H^(-2)), and R_(s^0)=P+O(H^(-1)), so its KL mismatch is only second order.

### 25.8 PM-7 — linear-work stake correction and fourth-order growth regret [AC]

Assume in addition that the price-taking optimum has a nonempty active set A and **strict inactive slack**

\[
p_i<c^0q_i\quad(i\notin A),\qquad q_i=a_i/D.
\]

Positive active stakes and positive cash already hold. Strict slack keeps the same face optimal for all sufficiently large H. On that face define

\[
r_j^0=q_j/p_j\quad(j\in A),\qquad
M_2=\sum_i\frac{p_i}{(W_i^0)^2},
\]

\[
\mathsf K_{jk}=\frac{\mathbf1_{\{j=k\}}}{p_j}
+M_2-r_j^0-r_k^0.
\tag{PM17}
\]

This is the positive-definite **negative** fixed-price Hessian in active dollar coordinates. Put

\[
K_0=\sum_{i\in A}\frac{q_i x_i^0}{p_i}
\left(T_0-\frac{x_i^0}{a_i}\right),
\]

\[
d_j=K_0+\left(T_0-\frac{x_j^0}{a_j}\right)
\left(2-\frac{x_j^0}{p_j}\right),\qquad j\in A.
\tag{PM18}
\]

Then

\[
\boxed{v_A=\mathsf K^{-1}d,\quad v_{A^c}=0,\qquad
x^*(H)=x^0+\frac vH+O(H^{-2}).}
\tag{PM19}
\]

**Proof and sign audit.** Differentiating PM15 in the active coordinates gives d=grad L(x^0), including the cash derivative through T. The Hessian of G_0 is -K. The implicit function theorem applied to grad_A G_epsilon=0 gives -K v+d=0. Smoothness gives the stated second-order stake remainder, and strict inactive slack verifies the omitted inequalities. Direct symbolic checks in §17.10 independently differentiate the unreduced L and log objective on two rational fixtures and reproduce both displayed formulas.

It would be incorrect to differentiate -[sum_i x_i^2/a_i-T^2] as though it were L(x) for arbitrary portfolios. That simplification uses the funded equalities **only at x^0**. The correct perturbation derivative is PM18, not simply 2(T_0-x_j^0/a_j).

#### Diagonal plus rank two

Let B=diag(1/p_j) on A, U=[1,r^0], and

\[
C=\begin{pmatrix}M_2&-1\\-1&0\end{pmatrix},
\qquad C^{-1}=\begin{pmatrix}0&-1\\-1&-M_2\end{pmatrix}.
\]

Then K=B+UCU^T. Woodbury gives

\[
v=B^{-1}d-B^{-1}U
(C^{-1}+U^TB^{-1}U)^{-1}U^TB^{-1}d.
\tag{PM20}
\]

Only a 2-by-2 system is inverted after O(|A|) sums; computing M_2 and recovering a dense output takes O(n) work. Positive definiteness of K and invertibility of B,C ensure the reduced inverse exists, even when the two columns of U happen to be dependent. This is a structured application of the standard matrix identity, not a new general linear-system solver. Conditioning still matters.

For sufficiently large H the unmodified corrected allocation is feasible and has the same active face. Stationarity and a bounded Hessian therefore imply

\[
\boxed{G_H^*-G_H(x^0+v/H)=O(H^{-4}).}
\tag{PM21}
\]

Indeed its distance from the optimizer is O(H^(-2)), and the first-order objective term vanishes along their common face. More precisely, the unadjusted regret has coefficient

\[
G_H^*-G_H(x^0)
=\frac{d^T\mathsf K^{-1}d}{2H^2}+O(H^{-3}).
\tag{PM22}
\]

These are local fixed-data statements, not guarantees at a specified finite H. If the correction makes a stake or cash negative, or a near-tie makes support uncertain, reject the approximation and use the full solver. Arbitrary clipping/rescaling does not retain the stated expansion without analysis. No same-face fourth-order theorem is asserted at a tied inactive constraint. PM14/PM16 remain valid there.

**Recomputed example.** With P=(.45,.38,.17), a=(.28,.27,.45), D=.9,

\[
x^0=(157/500,871/3500,0),
\]

\[
v=(-2917540979/6615000000,
-14232100237/46305000000,0).
\]

At H=100, the high-precision optimum is approximately

\[
x^*=(0.30963495653708666024,\ 0.24579680620052612475,\ 0).
\]

The newly computed unadjusted and corrected growth regrets are, respectively,

\[
2.9852816378590914\times10^{-5},\qquad
2.3522475199358343\times10^{-9}.
\]

These agree with the earlier rounded illustration but are fresh 90-digit computations, not a reproduction of unavailable earlier code. The root computation is not itself an interval enclosure; the mathematical asymptotic orders come from the proof, and candidate certification is separately supplied by PM13. The tangent gap can be conservative and is not asserted to decay at the same fourth-order rate as actual regret.

### 25.9 Algorithm architecture, convergence, and what is actually fast

The proposed implementation path is:

```text
validate the positive single-winner model and gross-pool payout convention
compute the price-taking allocation and its shadow
if the no-bet inequalities hold, return cash
if strict support separation and large H make perturbation appropriate:
    compute v by the rank-two formula
    retain x0+v/H only if it is feasible
    evaluate an error-enclosed global gap; accept only if tolerance is met
otherwise, or if the certificate is insufficient:
    bracket total exposure T
    for each T, solve the decreasing multiplier normalization using PM10
    recover all stakes with PM9 and evaluate PM11
    refine T, with safeguarded steps and derivative-error handling
    certify the final feasible portfolio with PM12/PM13
```

A scalar normalization or derivative evaluation costs O(n); the explicit gap costs O(n); the perturbation correction costs O(n) after obtaining the price-taking optimum. A literal nested implementation costs O(n N_T N_mu) arithmetic operations for N_T outer evaluations and N_mu inner root evaluations, plus preprocessing and certification. The earlier O(n log^2(1/epsilon)) description is a **conditional heuristic for quantitatively regular bracketed solves**, not a uniform end-to-end theorem in growth tolerance. Cash, input precision, support separation, derivative conditioning and required error enclosures affect the constants and work. No fastest-known claim or benchmark against optimized historical solvers has been established.

The new floating reference has input validation, explicit scalar brackets and failure limits. It uses a sorted fixed-price reference and does not implement the earlier linear-time breakpoint prototype. Its final rational checker can certify an accepted result without trusting approximate inner derivative signs. It is a research implementation, not production betting software or a treatment of uncertain future dividends.

**Conditional-gradient alternative.** PM12's tangent maximizer is an explicit linear oracle. A convex combination in (r,T) remains feasible, and a step strictly below one preserves positive wealth by concavity. An objective-monotone line search or Armijo backtracking, capped away from a zero-wealth endpoint, gives a standard conditional-gradient approach. The compact superlevel set has a uniform positive wealth lower bound; on trial steps at most one-half the Hessian is uniformly bounded. This supplies the usual sufficient-improvement argument: a gap bounded away from zero would force an objective increase bounded away from zero, contradicting bounded objective values. Thus with exact arithmetic and such a safeguarded line search, the gap tends to zero and unique optimality gives convergence. This is an application of the standard first-order method, not a claim of an improved generic rate. The full-domain log Hessian is unbounded at zero wealth, so an unqualified global curvature bound must not be imported. This alternative is not implemented or benchmarked in the new package.

### 25.10 Extensions, limits, and next questions

For **fixed dividends**, GM-1 handles any finite collection of overlapping win/place/show payoff vectors, with finishing-order probabilities supplied. State enumeration or a structured expectation oracle can dominate the calculation. This is the existing finite-menu theorem, not a new consequence of the single-winner pool formulas. The v1.5 additions in §26 give explicit sparse-support, product-weight and supplied-low-rank expectation/pricing kernels in that **fixed-dividend** scope. They do not fill the nonlinear multi-winner gap in the next paragraph.

For **self-influenced place/show or simultaneous WPS pools**, first write the actual subdivision, payout and bankroll equations. PM1 does not model several winning categories sharing subdivisions. The convex pool-share image, scalar multiplier allocation, exact shadow shortfall and chi-square coefficient have not been proved for those different rules. Cash-plus-pool blocks, shared finishing-order expectations and a multiple-pool perturbation remain research directions; no support-independence or block-contraction theorem is transferred from independent singles by analogy.

The compact contributions worth retaining are the exact mixture/shadow decomposition, the global pool-coordinate certificate, the first-order liquidity coefficient and the rank-two correction. The core optimization and divergence ingredients are classical; their usefulness does not depend on claiming those ingredients as new. Priority for the particular combined parimutuel statements is unresolved. Focused next tasks are a theorem-level comparison with Kallberg–Ziemba and Levin, robust arithmetic/benchmarking for the scalar solver, and carefully specified multi-winner or stochastic-late-pool extensions. The historical access limitations in §19.9 remain material.


<a id="sec-wps-algorithms"></a>
## 26. Fixed-dividend place, show and WPS: coarsening, fast oracles, and support obstructions

**Provenance and scope (v1.5).** This section integrates the three substantive answers in the present place/show/WPS conversation: structural extensions; the proposed resolutions of old conjectures; and fast algorithms. It contains only material absent from the supplied v1.4 checkpoint, plus explicitly labeled audit repairs and local safeguards. S10 is the recovered, unchanged `place_show_wps_kelly_progress_updated.tex`; C-WPS is the new conversation-claim inventory. Earlier response statements that computations had already been checked had no accompanying scripts or raw results. Fresh executions are separately recorded in §17.11. All inherited v1.0–v1.4 proofs and experiments retain their earlier provenance.

The priority is a fast, reliably checked **expectation/derivative/pricing oracle**, followed by an optimization method that can use it. An inexpensive oracle is not by itself a fast optimizer. The elementary identities below establish arithmetic costs in explicitly stated input models; they do not establish fastest-known performance, uniform iteration counts or near-linear bit complexity. General finite-menu duality, Cover's update/certificate, information-regret bounds, and laminar utility transfer already appear in this master and in S10. They are prerequisites, not newly discovered general theorems.

### 26.1 Models and a cash-boundary safeguard

For top-k, let 1<=k<n, let Omega_k be all k-element subsets S of [n], and assume p_S>0 and sum_S p_S=1. Payoff-unit prices q_i are positive. Use **dollar stakes** x_i=q_i g_i and **payoff increments** g_i>=0:

\[
 W_S=c+\sum_{i\in S}g_i,\qquad c+\sum_iq_i g_i=1,\qquad c\ge0.
\tag{TK1}
\]

Place-only means k=2; show-only means k=3. S10 sometimes uses y for increments and elsewhere for dollars; TK1 removes that ambiguity. The dual is the already-established cap set

\[
 \mathcal H_k=\{h>0:\ \sum_S h_S\le1,\quad
 d_i(h):=\sum_{S\ni i}h_S\le q_i\},\qquad h_S^*=p_S/W_S^*.
\tag{TK2}
\]

Use the raw functional \(\mathfrak D(P\Vert h)\) of §2.5 when h is a subprobability. A positive funded increment gives d_i(h*)=q_i; positive cash gives sum h*=1. The **cash inequality is still required when cash is zero**.

For WPS, states are ordered triples (i,j,l) of distinct horses, with a supplied positive normalized law. Let

\[
 a_i=g_i^W+g_i^P+g_i^S,\quad b_i=g_i^P+g_i^S,\quad z_i=g_i^S.
\]

Then

\[
 W_{ijl}=c+a_i+b_j+z_l,\qquad
 c+\sum_i(q_i^Wg_i^W+q_i^Pg_i^P+q_i^Sg_i^S)=1.
\tag{WP1}
\]

The rank-one and low-rank probability models introduced below are **additional hypotheses**, not consequences of these payoffs. No finish independence is assumed in TK1/WP1. All of this section concerns **fixed dividends**. The nonlinear single-winner pool of §25 and literal self-influenced multi-winner pools are different models.

**Audit safeguard: top-k overround is not a positive-cash theorem.** The complete uniform book provides one unit of constant payoff at cost Q/k, where Q=sum_i q_i. Thus Q<k rules out positive cash at a full-menu increasing-utility optimum, because the complete book dominates cash. But Q>k does not imply positive optimal cash: having one unbet horse is not the same as having an all-unbet k-element outcome. Positive cash is forced if at least k horses are unbet under full outcome support; that hypothesis must be checked.

An exact strict-overround counterexample has n=4, k=2,

\[
 q_1=q_2=q_3=11/20,\quad q_4=1/2,\quad Q=43/20>2,
\]

\[
 p_{12}=p_{13}=p_{23}=10/33,\qquad
 p_{14}=p_{24}=p_{34}=1/33.
\]

The optimum is c=0, g_1=g_2=g_3=20/33, g_4=0, or dollar stakes 1/3 on the first three horses. Its shadow has mass 1/4 on each pair among the first three and 1/20 on each pair containing horse 4. Hence sum h=9/10<1, its first three degrees are 11/20, and its fourth degree is 3/20<1/2. Budget and every shadow condition hold exactly. This is a **new audit counterexample**, not a claimed reconstruction of a previous computation.

### 26.2 TK-1 — exact active-pattern coarsening and information bounds [A]

Fix a candidate horse set A, m=|A|, and set g_i=0 off A. The sufficient payoff statistic for this restricted market is

\[
 T_A(S)=S\cap A,\qquad
 \bar p_T=\Pr(S\cap A=T).
\]

Its feasible patterns satisfy

\[
 T\subseteq A,\quad \max(0,k-(n-m))\le |T|\le\min(k,m).
\]

Every restricted portfolio therefore has the exact value

\[
 G(c,g)=\sum_{T:\bar p_T>0}\bar p_T
       \log\left(c+\sum_{i\in T}g_i\right).
\tag{TK3}
\]

This holds at c=0 whenever all **occupied** cells have positive wealth. Never evaluate log(0) for an impossible zero-mass cell. There are at most

\[
 L_k(m):=\sum_{r=0}^{\min(k,m)}\binom mr
\]

cells: at most 1+m+binom(m,2) for place and one additional binom(m,3) term for show. For example, m=3 in a 20-horse place model gives seven cells instead of 190 states.

If d_T=(1,(1_{i in T})_{i in A}) denotes the ambient cash/increment row and w_T=c+sum_{i in T}g_i, then

\[
 \nabla G=\sum_T\frac{\bar p_Td_T}{w_T},\qquad
 \nabla^2G\,v=-\sum_T\frac{\bar p_Td_T(d_T\cdot v)}{w_T^2}.
\tag{TK4}
\]

Each row has at most k+1 nonzeros. Given the cell masses, an objective, gradient and Hessian-vector evaluation costs O(k L_k(m)+m), counting scalar log evaluation separately as a constant-cost numerical operation when appropriate. A dense Hessian need not be formed. Coarsening alone does not compute omitted-horse scores: additional inclusion information is needed.

**Regret and signal transfer.** Suppose the full-menu optima under P and Phat both admit implementations using only A, not necessarily identical positive sub-supports. Apply §6.1 to their common restricted/coarsened market:

\[
 0\le\mathcal R(P,\widehat P)
 \le D(P_{T_A}\Vert\widehat P_{T_A}).
\tag{TK5}
\]

Agreement on the active-pattern law then gives identical optimal wealth. Equality in TK5 is not automatic, because additive overlapping claims usually do not span every cell payoff. For a fixed-price signal Z, if the prior and every positive posterior have full-menu optimal implementations inside A, the same reduction gives

\[
 0\le\Delta\le I(T_A(S);Z).
\tag{TK6}
\]

These are specializations of existing model-regret/information bounds, not new abstract information inequalities. Changes in within-cell probabilities can invalidate the support hypothesis through an excluded horse's price constraint.

### 26.3 TK-2 — sparse-support oracles from inclusion marginals [A]

Let M_U=Pr(U subseteq S), including M_empty=1 and M_U=0 for |U|>k. For c>0 and a scalar f define

\[
 \delta_T f=\sum_{U\subseteq T}(-1)^{|T|-|U|}
                  f\left(c+\sum_{i\in U}g_i\right).
\]

Boolean inversion gives, on every realized S,

\[
 f\left(c+\sum_{i\in S\cap A}g_i\right)
   =\sum_{T\subseteq S\cap A}\delta_T f.
\]

Taking expectations and then multiplying by the indicator of an inactive v yields

\[
 G=\sum_{T\subseteq A,\ |T|\le k}M_T\,\delta_T\log,
\tag{TK7}
\]

\[
 d_v:=E_P\frac{1_{v\in S}}{W_S}
   =\sum_{T\subseteq A,\ |T|\le k-1}
       M_{T\cup\{v\}}\,\delta_T(1/t),\qquad v\notin A.
\tag{TK8}
\]

All dependence is retained in M. This is not an independence approximation.

For place,

\[
 d_v=\frac{M_v}{c}
   +\sum_{i\in A}p_{vi}\left(\frac1{c+g_i}-\frac1c\right).
\tag{TK9}
\]

For show,

\[
 \begin{aligned}
 d_v={}&\frac{M_v}{c}
 +\sum_{i\in A}M_{vi}\left(\frac1{c+g_i}-\frac1c\right)\\
 &+\sum_{\{i,j\}\subseteq A}p_{vij}
 \left(\frac1{c+g_i+g_j}-\frac1{c+g_i}-\frac1{c+g_j}+\frac1c\right).
 \end{aligned}
\tag{TK10}
\]

Here M_vi=sum_{l notin {v,i}}p_vil in show, whereas M_vi=p_vi in place. Do not confuse pair inclusion probabilities with ordered second-place probabilities.

**Building the restricted cells without a new full-state scan.** Inclusion marginals also give

\[
 \bar p_T=\sum_{V:\ T\subseteq V\subseteq A,\ |V|\le k}
             (-1)^{|V|-|T|}M_V.
\tag{TK11}
\]

Iterate over V and its subsets T to compute all cells in O(2^k L_k(m)) arithmetic. For omitted v, replace M_V by M_{V union {v}} and truncate |V|<=k-1; this gives the nonnegative joint cell masses Pr(v in S, S cap A=T). Summing their mass divided by w_T is an alternative to TK8. It remains valid at c=0 if impossible cells are omitted and every occupied denominator is positive.

**Exact input and numerical qualifications.** With an arbitrary explicitly listed dense law, constructing M through order k by visiting every subset of every state costs O(2^k binom(n,k)) arithmetic and requires dense marginal storage of order sum_{r<=k}binom(n,r). Merely reading the dense law costs Omega(binom(n,k)). The speedup concerns repeated evaluations after preprocessing or a supplied marginal oracle. It is not sublinear processing of an unread dense input. Moving A changes cell masses; TK11 or another update must account for this.

For fixed k, with O(1) marginal lookup, the resulting per-evaluation bounds are:

| Fixed-dividend model | Restricted value/gradient/Hessian-vector, after cell construction | Entire omitted-horse scan |
|---|---:|---:|
| Place, arbitrary law | O((m+1)^2) | O(n(m+1)) |
| Show, arbitrary law | O((m+1)^3) | O(n(m+1)^2) |
| General fixed k | O((m+1)^k) | O(n(m+1)^(k-1)) |

The hidden constants depend on k, including the finite-difference/subset factors. These are not bounds uniform in growing k. Signed inclusion-exclusion can be badly conditioned for tiny cash or nearly cancelling probabilities. **Prefer occupied-cell positive sums** for the repeated log/derivative evaluation; build the probabilities with adequate precision or exact arithmetic and validate nonnegativity. Do not replace c=0 by an arbitrary small number and claim to have solved the original problem. The reference code tests formal logarithm coefficients exactly rather than treating cancellation of rounded log values as a proof.

### 26.4 TK-3 — product-weight top-k laws and linear inactive pricing [A; polynomial machinery L]

Add the structural assumption

\[
 p_S=\frac{\pi_S}{Z},\qquad
 \pi_S=\prod_{i\in S}\pi_i,\quad \pi_i>0,\quad
 Z=e_k(\pi_1,\ldots,\pi_n).
\tag{TK12}
\]

For k=2 this is S10's rank-one pair model. For higher k it is a product-weight fixed-cardinality subset law, also obtainable by independent Bernoulli odds pi_i conditioned on exactly k successes. This is an established rejective/conditional-Poisson sampling model, not a new probability family [L-Yu12]. It is **not** the general successive-without-replacement finish model; both models can be dependent and their subset probabilities differ.

Let B=[n] minus A. Conditioning on the active membership pattern gives

\[
 \boxed{\bar p_T=\frac{\pi_T e_{k-|T|}(\pi_B)}{Z}.}
\tag{TK13}
\]

Use e_0=1 and e_j=0 for j<0 or j>|B|. All these masses are obtained after O(nk) elementary-symmetric preprocessing and O(k L_k(m)) subset work. No list of all original outcomes is needed **when TK12 is the supplied input representation**.

For c>0 define, for 0<=r<k,

\[
 F_r=\sum_{T\subseteq A,\ |T|=r}
          \frac{\pi_T}{c+\sum_{i\in T}g_i}.
\]

For every v in B,

\[
 \boxed{d_v=\frac{\pi_v}{Z}
         \sum_{r=0}^{k-1}F_r e_{k-1-r}(\pi_{B\setminus\{v\}}).}
\tag{TK14}
\]

**Proof.** On v in S, choose its r active companions T and its k-1-r other inactive companions. The wealth denominator depends only on T. Summing their product weights gives exactly TK14.

Write E_d=e_d(pi_B). For fixed v, all needed leave-one-out coefficients satisfy

\[
 E_0^{(-v)}=1,\qquad E_d^{(-v)}=E_d-\pi_v E_{d-1}^{(-v)}.
\tag{TK15}
\]

This follows by partitioning subsets according to whether they contain v. It computes each horse's coefficients in O(k), so the complete inactive scan costs O(nk) **after F_r and E_d are available**. Computing F_r has its own O(k L_{k-1}(m)) cost. A restricted value/derivative plus full pricing pass costs O(k L_k(m)+nk), or O((m+1)^k+n) for fixed k. Physical normalization Z and e(pi_B) are updated when needed; they are not recomputed by dense-state enumeration.

**Subtraction-free alternative, derived during this audit.** TK15 can lose precision when two large terms nearly cancel. Regard F as fixed and set

\[
 H(\pi_B)=\sum_{r=0}^{k-1}F_r e_{k-r}(\pi_B).
\]

Then d_v=pi_v (partial H/partial pi_v)/Z. Forward/reverse differentiation of the elementary-symmetric recurrence computes all these derivatives in O(nk) operations. Its forward values, terminal adjoints and reverse additions are nonnegative when pi,F>=0. This removes TK15's subtractive step without changing the arithmetic order; it is not a guarantee against overflow, underflow or input error. `rank_one_inactive_reverse` implements this alternative and is checked exactly against TK14 and direct enumeration.

At c=0, use the occupied-pattern version of TK14 and omit impossible terms **before** attempting division. In particular F_0=1/c is undefined; a zero symmetric coefficient does not justify multiplying it by zero. The full transform below is also available when actual minimum wealth is positive.

### 26.5 TK-4 — Laplace/elementary-symmetric oracle [A; numerical integration qualified]

Under TK12, with W_S>0 in every state,

\[
 \boxed{\mathcal L(t):=E_Pe^{-tW}
 =e^{-ct}\frac{e_k(\pi_i e^{-tg_i}:i\in[n])}{Z}.}
\tag{TK16}
\]

This is just the generating polynomial summed over k-subsets. It does not require independent finishing indicators. Finite-state integration gives

\[
 G=\int_0^\infty\frac{e^{-t}-\mathcal L(t)}t\,dt,\qquad
 d_0:=E(1/W)=\int_0^\infty\mathcal L(t)\,dt,
\tag{TK17}
\]

\[
 d_i=\int_0^\infty\frac{e^{-ct}}Z
        a_i(t)e_{k-1}(a_{-i}(t))\,dt,\qquad a_i(t)=\pi_i e^{-tg_i}.
\tag{TK18}
\]

With initial E_0=1 and E_j=0 for j>0, process each a_i using

\[
 E_j\leftarrow E_j+a_iE_{j-1},\qquad j=k,k-1,\ldots,1.
\]

Descending order prevents using one horse more than once. This takes O(nk) arithmetic operations. Reverse differentiation gives all partial derivatives of e_k in O(nk), and forward-over-reverse differentiation gives a Hessian-vector product in the same order. The reference implementation stores O(nk) intermediate values; a value-only pass uses O(k) memory. Ordinary elementary-symmetric recurrences and differentiated dynamic programming are established methods; the Kelly transform is the specialization.

**Budget derivative correction.** In TK18, d_i is the derivative holding cash fixed. Once c=1-sum_i q_i g_i is substituted, the gradient is

\[
 \boxed{\frac{\partial G}{\partial g_i}\bigg|_{\rm budget}=d_i-q_i d_0.}
\tag{TK19}
\]

For a feasible increment direction u, put u_c=-sum_i q_i u_i and dW=u_c+sum_{i in S}u_i. Then

\[
 -D^2G[u,u]=E[(dW)^2/W^2]
     =\int_0^\infty t E[(dW)^2e^{-tW}]\,dt.
\tag{TK20}
\]

Differentiating TK16 computes these directions without forming a dense Hessian. A shared K-node numerical quadrature therefore gives an O(Knk) **approximate** value/gradient/Hessian-vector oracle, counting exponentials as scalar numerical operations. The choice and certification of K, optimization iterations, precision and memory remain separate.

**Tail control added in this audit.** Cash itself need not be positive. Let

\[
 \delta=\min_S W_S=c+\text{sum of the k smallest }g_i>0.
\]

For any truncation T>0,

\[
 \int_T^\infty E[e^{-tW}]\,dt\le e^{-\delta T}/\delta,
\tag{TK21}
\]

which also bounds the tail of each raw indicator score. Unit-cost scores add their 1/q_i factor. The absolute log-objective tail is at most

\[
 \frac{e^{-T}}T+\frac{e^{-\delta T}}{\delta T}.
\tag{TK22}
\]

If |dW|<=B_u, the quadratic Hessian-direction tail is at most

\[
 B_u^2 e^{-\delta T}\left(\frac T\delta+\frac1{\delta^2}\right).
\tag{TK23}
\]

These follow by elementary exponential integration. They supply a tail enclosure, **not** a complete certified quadrature scheme: the finite interval, near-zero Frullani cancellation and floating recurrences still need error control. At t=0 the objective integrand has removable limit E(W)-1. Very small delta, not cash alone, controls the worst tail scale. The three 65-digit integration checks in §17.11 include a zero-cash positive-wealth example and remain numerical diagnostics.

**Cauchy acceleration is a separate lead.** For rank-one place probabilities, sums over j of pi_j/(c+g_i+g_j) are Cauchy-type products after diagonal exclusion. Polynomial/rational multipoint and approximate hierarchical methods are relevant [L-Pan15]. No such accelerator is implemented here, and the cited broad class does not by itself certify near-linear stable work for every Kelly parameter regime. For small m, direct coarsened sums can be preferable; comparative timing remains open.

### 26.6 WP-2 — low-rank WPS transforms, with a nonnegative recurrence [A under given structure]

Assume the supplied positive normalized probability array on **distinct** triples has an exact representation

\[
 p_{ijl}=\sum_{r=1}^R u_{ri}v_{rj}w_{rl},\qquad i,j,l\text{ distinct}.
\tag{WP2}
\]

For the preferred numerical formulation take nonnegative factors. Their total on distinct triples must equal one; normalizing on the full Cartesian cube is not sufficient. Alternatively divide an unnormalized positive tensor by its distinct-triple total Z, computed by the same kernel at t=0. An arbitrary dense array is not asserted to admit a small-R representation, and constructing or fitting the factors is not included in the oracle cost. An exact signed decomposition preserves the algebra but loses the nonnegative implementation benefits and can be badly conditioned.

For one component and fixed t, put U_i=u_i exp(-t a_i), V_i=v_i exp(-t b_i), T_i=w_i exp(-t z_i), and S_U=sum_i U_i, S_UV=sum_i U_iV_i, etc. Inclusion-exclusion of the three equality events gives

\[
 \begin{aligned}
 K(U,V,T)&=\sum_{i,j,l\ {
m distinct}}U_iV_jT_l\\
 &=S_US_VS_T-S_{UV}S_T-S_{UT}S_V-S_{VT}S_U+2S_{UVT}.
 \end{aligned}
\tag{WP3}
\]

The factor 2 is essential: all three pairwise intersections and their triple intersection are the same all-equal event. Thus

\[
 E e^{-tW}=e^{-ct}\sum_r K(U_r,V_r,T_r)
\tag{WP4}
\]

with division by Z when using unnormalized factors. Every component kernel costs O(n), so K quadrature nodes cost O(KRn).

**Nonnegative eight-mask implementation, added during the audit.** WP3 may subtract nearly equal large terms. An alternative computes the same kernel by assigning each horse to at most one of the three ranks. Let D_i(M) be the total weight of injective assignments of the rank subset M subseteq {1,2,3} using only the first i horses. Set D_0(empty)=1 and every other D_0(M)=0. For row weights t_i=(U_i,V_i,T_i), use

\[
 \boxed{D_i(M)=D_{i-1}(M)
      +\sum_{a\in M}t_{ia}D_{i-1}(M\setminus\{a\}).}
\tag{WP5}
\]

Every term uses the **old** row. The first term leaves horse i unused; the others use it at exactly one rank. Therefore D_n({1,2,3}) equals WP3. There are eight masks and at most three transitions per mask: O(n) operations per component, with nonnegative additions/multiplications. Reverse and differentiated reverse passes compute all factor gradients and Hessian-vector products in O(n) per component as well, using O(n) stored intermediate states. This is a small injective-assignment dynamic program, not a claim that a general permanent can be evaluated in linear time. For a growing number h of rank positions the analogous bound is O(n h 2^h), not near-linear uniformly in h.

**Ticket-level gradient mapping.** Let R_i^a,R_i^b,R_i^z be the integrated raw rank-1, rank-2, rank-3 scores E(1_{rank=i}/W). Then

\[
 d_i^W=R_i^a,\qquad d_i^P=R_i^a+R_i^b,\qquad
 d_i^S=R_i^a+R_i^b+R_i^z.
\tag{WP6}
\]

After eliminating cash, subtract q_i^T d_0 for the derivative in g_i^T. A derivative in the positional variables a,b,z is not automatically a derivative in the original nonnegative W/P/S increments. Those variables also satisfy a_i>=b_i>=z_i>=0.

The minimum occupied wealth, needed for tail bounds, is c+min_{distinct i,j,l}(a_i+b_j+z_l). It can be found by the same eight-mask recurrence with minimum and addition replacing sum and multiplication. With full positive state support this is the actual minimum; with a sparse probability support the unrestricted minimum is a conservative lower bound. TK21–TK23 then apply with the relevant direction bound. This does not bound finite-interval quadrature error or prove an optimizer convergence rate.

### 26.7 OC-1/WP-3 — certificates, exact support discovery and approximation bookkeeping [A/AC]

For any budget-feasible positive wealth in these affine menus,

\[
 L=\max\{d_0,\ \max_i d_i/q_i\}\quad\text{(top-k)},
\tag{OC1}
\]

and for WPS the maximum includes every W, P and S ticket and cash. GM-2 gives 0<=G*-G<=log L. An unnormalized candidate of cost C>0 is interpreted as (c,g)/C, so use

\[
 \boxed{L_{\rm unit}=C\max\{d_0,\ \text{all raw unit-ticket scores}\}.}
\tag{OC2}
\]

For exact rational probabilities, prices and a rational positive-wealth candidate, the score formulas can produce an exact rational L_unit. Since log L_unit<=L_unit-1, the rational number L_unit-1 is a rigorous, conservative growth-gap bound with no logarithm calculation. This is a specialization of the inherited certificate, not a new generic stopping theorem. With approximate integration use proven **upper enclosures** of every score. A maximum below one signals an inconsistency/error, not a negative true optimality gap. No tolerance-based clipping turns such an estimate into a proof.

**Repair of S10's support theorem.** At a restricted optimum W_A, an omitted unit-cost ticket a with E(a/W_A)>1 gives the feasible direction

\[
 W(\epsilon)=(1-\epsilon)W_A+\epsilon a.
\]

Its derivative is E(a/W_A)-1>0, whether or not cash is funded. The earlier argument transferring mass from cash was not valid at zero cash, and E(1/W_A)=1 cannot be assumed there. If every omitted score is at most one, the restricted shadow is globally feasible and certifies optimality. Exact restricted reoptimization plus entry of a violated ticket strictly increases the value. Pruning only coordinates that are zero at that optimum leaves its value unchanged. Since there are finitely many allowed support sets, no such set can recur after a strict increase, and the algorithm terminates finitely. Only the restricted **value and wealth** must be unique, not every allocation.

This is finite termination in the number of support changes with **exact inner solves**, not a polynomial support-count bound or finite-precision complexity result. Arbitrarily deleting tiny positive stakes or treating an approximately solved face as exact needs a new error argument. In practice keep pruning/re-entry available, use error-enclosed global pricing, and distinguish raw entry d_i-q_i from the relative score d_i/q_i-1: their positivity tests agree, but their rankings need not.

**Distribution approximation is a separate error source.** If exact P is replaced by a low-rank Phat, a certificate under Phat is not automatically a certificate under P. If the Phat optimizer is exact and both laws are positive in the same fixed market, ST-1 gives true regret <=D(P||Phat). If a computed candidate W is epsilon-optimal under Phat and both W and the true optimum W_P have all coordinates in [delta,M], then

\[
 \boxed{G_P^*-G_P(W)\le\epsilon
       +2\operatorname{TV}(P,\widehat P)\log(M/\delta),}
\tag{WP7}
\]

where TV is half the L1 distance. Indeed write the difference as the Phat comparison plus (P-Phat) dot (log W_P-log W), and bound its range by 2 log(M/delta). The common positive wealth range is substantive; a small tensor norm alone does not control log loss near zero wealth. Obtaining a certified TV/KL approximation error can require dense access and is not included in O(KRn). Do not add epsilon to the exact-optimizer KL bound without a justification for the change of measure.

**Solver architecture.** Use occupied-cell Newton/active-set solves for small supports, or shared-transform Newton–CG when a given structured probability model makes it cheaper. Supply line search, state-wealth positivity, the actual budget derivative, and pruning/re-entry. S10's exact nonnegative multiplier-coordinate ascent remains a valid globally convergent fallback in its stated finite model, with convergent wealth and possible allocation degeneracy. The convergence of that method or of correctly safeguarded constrained optimization is not a proof for the separately conjectured naive potential-balancing sweep.

```text
validate fixed-dividend model, positive probabilities/quotes, and probability representation
precompute inclusion marginals, or product-weight / low-rank normalizers as appropriate
initialize a positive-wealth budget-feasible portfolio, normally cash
repeat:
    solve/improve the restricted portfolio using occupied cells or a structured transform
    keep all moves feasible; allow a true zero-cash face when covered by risky payoffs
    price all omitted claims and cash, with error enclosures when needed
    if the complete certified growth gap is small enough: return
    enter a certified violated claim; reoptimize and prune only with justified error control
```

Implemented in this bundle are exact expectation/derivative kernels and audit checkers, not this complete production optimizer. No runtime benchmark establishes which route is faster for a racing-size field. Complete solver rates, robust quadrature, low-rank fit costs and precision near support ties remain research tasks.

### 26.8 TK-5 — correlated two-horse cubic [A]

Suppose two active indicators i,j have all four joint pattern probabilities p_00,p_10,p_01,p_11>0. In particular this holds for full-support top-k with n>=k+2. Suppose the proposed restricted optimum funds both tickets and cash. Then 0<q_i,q_j<1, and the coarsened shadow is

\[
 (h_{00},h_{10},h_{01},h_{11})
 =(1-q_i-q_j+\sigma,\ q_i-\sigma,\ q_j-\sigma,\ \sigma).
\]

Minimize D(p||h(sigma)) on max(0,q_i+q_j-1)<sigma<min(q_i,q_j). Strict convexity, and divergence at both ends, give a unique feasible minimizer. Its equation is

\[
 \boxed{\frac{p_{11}}\sigma+\frac{p_{00}}{1-q_i-q_j+\sigma}
       =\frac{p_{10}}{q_i-\sigma}+\frac{p_{01}}{q_j-\sigma}.}
\tag{TK24}
\]

Clearing denominators gives a cubic (its leading coefficient in the displayed left-minus-right numerator is sum p=1). The equation is also the additive wealth identity W_11+W_00=W_10+W_01 for W_ab=p_ab/h_ab. Recover

\[
 c=\frac{p_{00}}{1-q_i-q_j+\sigma},\quad
 g_i=\frac{p_{10}}{q_i-\sigma}-c,\quad
 g_j=\frac{p_{01}}{q_j-\sigma}-c.
\tag{TK25}
\]

If the increments are positive, shadow tightness and sum h W=1 give the budget. Check every omitted horse to certify full-market optimality. If an increment is nonpositive, the equal-marginal relaxation is not the asserted two-funded-ticket solution: solve the lower-support problem instead. Independence of the two indicators is unnecessary. This extends the existing independent-binary reduction; it does not provide a general rational formula or an all-support closed form.

**Exact regression.** In pair order (12,13,14,23,24,34), use

\[
 p=(150,33,33,50,50,84)/400,\qquad q=(2/5,1/2,3/5,3/5).
\]

Then sigma=1/4 gives c=3/5, g=(1/2,2/5,0,0). The shadow degrees are (2/5,1/2,11/20,11/20), and cash is tight. All assertions are checked rationally. The earlier rounded growth value is merely illustrative; it is not part of the certificate.

### 26.9 WP-1 — one-horse nested WPS cells [A]

Fix one horse and partition outcomes into win, exactly second, exactly third, and outside the top three, with positive probabilities (p_1,p_2,p_3,p_0). Suppose cash and all three of this horse's W/P/S tickets are positively funded, and no other tickets are funded. The nested shadow equalities give cell prices

\[
 \pi=(q^W,\ q^P-q^W,\ q^S-q^P,\ 1-q^S).
\tag{WP8}
\]

They are strictly positive, so 0<q^W<q^P<q^S<1. More generally, two nested simultaneously funded events with a positive-probability difference must have strictly increasing quotes. This is a necessary support condition, not a complete WPS support classification.

The candidate cell wealth is w_j=p_j/pi_j. It is implementable in this fully active chain precisely when

\[
 w_1>w_2>w_3>w_0>0,
\]

with

\[
 c=w_0,\qquad g^S=w_3-w_0,\qquad
 g^P=w_2-w_3,\qquad g^W=w_1-w_2.
\tag{WP9}
\]

The budget telescopes to sum pi_j w_j=1, and the value is D(p_rank||pi). To certify the original complete WPS menu, lift the cell shadow by h(omega)=pi_j P(omega|cell j) and check every omitted ticket. Cell probabilities alone cannot test claims that distinguish states inside a cell. If fewer chain tickets are funded, pool adjacent cells according to that funded chain and use the existing laminar algorithm; arbitrary pooling without implementability and omitted-price checks is not a theorem.

The active chain is laminar, even when other offered tickets cross. Therefore UN-3 yields, for every gamma>0,

\[
 W^{(\gamma)}=\frac{(W^*)^{1/\gamma}}
 {\sum_\omega h_\omega^*(W_\omega^*)^{1/\gamma}}.
\tag{WP10}
\]

The shadow is unchanged and the chain's level differences recover nonnegative stakes. The analogous inverse-marginal construction works for every utility in UN-1. This does not assert unique implementations in a redundant larger menu. Two laws remaining in the same fully active chain regime have regret exactly D(p_rank||phat_rank), and a prior/posterior family remaining there has signal value exactly I(rank cell;Z). These are the subalgebra-cell and active-laminar results already proved in §§6.7 and 12, specialized to WPS.

### 26.10 TK-6 — a four-point obstruction to common CRRA shadows [A]

Assume 1<k<n, n>=k+2, full positive top-k probabilities, and a log-optimal representation with two positive increments g_i,g_j and two zero increments g_a,g_b. Choose a disjoint (k-2)-set T. On states T union {a,b}, T union {i,b}, T union {a,j}, T union {i,j}, log-optimal wealth is

\[
 u,\quad u+g_i,\quad u+g_j,\quad u+g_i+g_j,
\]

where u>0 because the first state has positive probability. **Every** attainable top-k wealth satisfies the rectangle identity W_11+W_00=W_10+W_01 on these states, regardless of its own active support.

A common normalized CRRA/log shadow would force W_gamma=C(W*)^r, r=1/gamma. But the rectangle difference is

\[
 (u+g_i+g_j)^r+u^r-(u+g_i)^r-(u+g_j)^r
 =\int_0^{g_i}\int_0^{g_j}r(r-1)(u+s+t)^{r-2}\,dt\,ds,
\tag{TK26}
\]

which is nonzero for r>0, r!=1. Thus for every nonlogarithmic CRRA parameter the normalized shadow must differ. This is an attainable-payoff obstruction, not merely failure of one selected allocation to represent the transform. It does **not** imply that the set of funded horses necessarily changes with gamma; shadow invariance and support invariance are different assertions. Cash may be zero if positive state wealth remains possible.

### 26.11 TK-7 — the rank-one greedy no-pruning counterexample, now certified [A]

S10 conjectures that adding the largest positive **raw degree violation** d_i-q_i in place-only never requires pruning, including under rank-one pair probabilities. No strict-overround restriction appears in those displayed statements. The following fixture, proposed in the conversation, refutes those versions.

In pair order (12,13,14,23,24,34), let

\[
 p=(25,500,50,20,2,40)/637,
 \qquad \pi=(25,1,20,2),\quad p_{ij}=\pi_i\pi_j/637,
\]

\[
 q=(1100/4641,\ 814/10829,\ 53/100,\ 1594/10829).
\tag{TK27}
\]

All probabilities and prices are positive rationals, all prices are less than one, and Q=35321/35700<2. The market is underround in the top-two complete-book convention, not a realistic strict-take claim about all place markets.

| Restricted funded horses before entry | Greedy entrant | Its raw violation (rounded display) | Competing relevant violation |
|---|---:|---:|---:|
| none | 1 | 0.6656508757 | horse 3: 0.3491208791 |
| {1} | 3 | 0.4144722975 | horse 4: 0.3902717630 |
| {1,3} | 4 | 0.5291299827 | horse 2: 0.4814862638 |
| {1,3,4} | 2 | 0.1480903880 | no other omitted horse |

After the final entry, the exact global optimum is

\[
 \boxed{c^*=0,\qquad g^*=(15/4,\ 1/2,\ 0,\ 1/2).}
\tag{TK28}
\]

Its budget is one. For h_ij=p_ij/(g_i+g_j), the funded degrees equal q_1,q_2,q_4 exactly, while

\[
 d_3=760/1911<53/100,\qquad
 q_3-d_3=25283/191100,\qquad
 \sum_{i<j}h_{ij}=13922/32487<1.
\tag{TK29}
\]

Strict slack makes horse 3 unbet in every optimal implementation. It had positive stake after its greedy entry and before the final entry; therefore pruning is unavoidable in this exact support sequence. Its original marginal P(3 in S)=560/637 exceeds q_3. Thus a version protecting horses solely by positive initial expected value also fails. The term **marginal viability** in S10 is not defined precisely enough to identify every intended stronger variant; only the explicitly stated interpretation is refuted.

**New exact certification of the intermediate stages.** The older conversation supplied only reported residual/curvature claims. This revision replaces their evidentiary role with an executable rational proof:

* On {1}, the one-ticket formulas give c=3162/24787 and g_1=573495/155804, and every entry comparison is rational.
* On {1,3}, TK24 has p_00=2/637, p_10=75/637, p_01=60/637, p_11=500/637. Its decreasing left-minus-right expression has opposite exact signs at 0.204000146273 and 0.204000146274. Seventy further rational bisections give a positive-cash/positive-increment enclosure and strictly certify horse 4's larger violation. The strict convexity proof gives the unique root; no rounded root is treated as exact.
* On {1,3,4}, use the rational center z=(3.643522488868,0.153858440786,0.372799096160), zero cash, and radius 10^(-8). Let F be the three degree-minus-quote equations and C=F'(z)^(-1), computed exactly. Interval rational arithmetic on this cube gives ||I-CF'(y)||_infinity<2.9471221e-7 and ||CF(z)||_infinity<2.9e-13. Hence y -> y-CF(y) maps the cube strictly into itself and is a contraction. Banach gives an exact positive root. Euler's identity gives its exact budget; its cash score lies in (0.56873705,0.56873710), below one, and horse 2's violation lies in (0.14809037,0.14809041), above zero.

The script stores the actual rational bounds, not just these rounded displays. These certificates plus TK29 establish the counterexample without relying on an approximate optimizer or an unsupported residual-to-solution conversion. They are exact finite verification within this audit, not independent human peer review.

**Scope of the negative conclusion.** The fixture settles the two unqualified raw-greedy no-pruning conjectures as false. It does not settle a version requiring Q>2, positive cash throughout, a different definition of marginal viability, or greedy **relative** scores d_i/q_i-1. Raw and relative rules can select different horses. It also does not prove nonconvergence of a particular cyclic balancing map: a zero final stake need not mean a finite-time boundary hit for every update rule. Keep those dynamical questions distinct.

### 26.12 Existing-draft repairs and open algorithmic questions

**Local repairs to S10, not silent edits to its archived bytes.**

| S10 wording or proof step | Correct replacement |
|---|---|
| Cash is offered, therefore every feasible portfolio has positive wealth | Cash supplies a positive reference. Log-optimal wealth is positive; some feasible portfolios have zero coordinates. |
| The restricted allocation is unique by strict concavity | Unique wealth and shadow follow. Allocation uniqueness requires injectivity or a separate argument. |
| Transfer mass from cash when an omitted score is above one | Use (1-epsilon)W_A+epsilon a; it is feasible at zero cash and has derivative E(a/W_A)-1. |
| Place degree conditions alone are sufficient at every feasible candidate | Include the cash inequality and its funded equality; preserve the actual budget. |
| Increment variables lie in the same unweighted simplex as dollar stakes | Use TK1 or explicitly change variables x=q*g. |
| Removing a coordinate leaves a finite weighted-Burg reference automatically | Require corrected background wealth positive in every state. Otherwise retain the scalar coordinate optimization or justify an extended boundary limit; p/background can be undefined. |
| A scalar root solve costs O(n) for place | One derivative evaluation is O(n); the root evaluation count, tolerance and precision are additional. |
| Corrected multiplier point p/W is automatically fully dual-feasible | It is the associated shadow candidate. Global feasibility requires all ticket and cash scores <=1. |

The archived draft already proves the general dual and exact multiplier-coordinate ascent. Do not advertise these as v1.5 discoveries. Its ill-posed single-halfspace raw-KL observation and finite-reference Bregman obstruction are compatible with the master; the new kernels do not overturn those distinctions.

**Outstanding questions after the audit.** The immediately actionable targets are a safeguarded small-support solver using TK3/TK8/TK14, a shared-transform Newton–CG implementation using TK16/WP5, and a complete error-accounting layer using OC2. Compare full input/output costs against direct state enumeration, existing coordinate ascent and ordinary constrained optimization on identical fixtures. Runtime performance has not yet been measured here.

Strict-overround or positive-cash-only greedy support monotonicity remains open, as do the exactly specified naive cyclic-balancing dynamics, an informative general WPS support classification, and uniform global iteration/precision bounds. The two-horse cubic and nested-chain solution settle only restricted-solve subclasses. The full positive-cash independent-event support theorem does not apply to dependent top-k finishing indicators. Existing polymatroid/majorization classifications do not turn these crossing degree-cap problems into single-event water filling or justify a universal quadratic replacement.

For approximate rank/tensor models, quantify the statistical approximation and the cost of obtaining its certificate; do not report only arithmetic saved after the factors are magically available. For literal self-influenced place/show/WPS pools, Q13 and §25.10 still require a separate payout model. The new branch belongs in a focused fixed-dividend structured-algorithm note; the repairs-first policy for the five older papers is unchanged.


**End of master research record.**
