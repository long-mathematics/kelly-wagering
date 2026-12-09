"""Assemble an incremental v1.5 master from the frozen v1.4 parent.

All changes are explicit, checked single-occurrence insertions/replacements.
This assembly script is audit tooling, not a mathematical verification routine.
"""
from pathlib import Path
import difflib,json
ROOT=Path(__file__).resolve().parent
PARENT=ROOT/'previous/kelly_master_research_2026-10-16_v1_4.md'
base=PARENT.read_text(); s=base

def replace(old,new):
    global s
    if s.count(old)!=1:raise ValueError(f'expected one replacement: {old[:100]!r}; found {s.count(old)}')
    s=s.replace(old,new,1)

def before(marker,text):replace(marker,text+'\n\n'+marker)

replace('## Implicit cash, shadow information geometry, structured algorithms, universal utility, proportional fairness, and parimutuel impact',
        '## Implicit cash, shadow information geometry, structured algorithms, universal utility, proportional fairness, parimutuel impact, and fixed-dividend WPS')
replace('**Version:** 1.4 — audited parimutuel self-impact, divergence losses, scalar algorithms and rational certificates; not a publication-ready manuscript',
        '**Version:** 1.5 — audited fixed-dividend place/show/WPS coarsening, structured oracles and support counterexamples; not a publication-ready manuscript')
replace('**Basis:** the supplied v1.3 master and available v1.1 master, preserved unchanged; the present parimutuel/chi-square/algorithm conversation; targeted primary-source checks with blocked-access limitations; newly derived proofs and exact counterexamples; and newly executed rational, symbolic, floating and high-precision checks. Inherited v1.0–v1.3 results retain their original provenance and are not represented as newly rerun.',
        '**Basis:** the supplied v1.4 master, preserved unchanged as the authoritative parent; the available v1.1 master; the recovered unchanged earlier place/show/WPS LaTeX draft; the present context\'s three substantive place/show/WPS answers; targeted primary HTML/metadata checks; and newly executed exact-rational, symbolic and high-precision verification. Only additions missing from v1.4 and their necessary local repairs are integrated. Inherited v1.0–v1.4 results retain their earlier provenance and are not represented as newly rerun.')
before('**Version 1.4 highlights:**', '''**Version 1.5 highlights:** added exact active-pattern and inclusion-marginal oracles; O(nk) product-weight inactive pricing after explicit preprocessing; Laplace/elementary-symmetric and low-rank distinct-triple WPS kernels; correlated two-horse cubic and nested-chain formulas; a four-point CRRA obstruction; and a fresh exact certificate for the raw-greedy rank-one pruning counterexample. Corrected cash/budget derivative, input-cost, stability, approximation and convergence overclaims. Added an exact strict-overround zero-cash example and nonnegative reverse/mask recurrences. See §§17.11, 19.10, 20.9 and 26, `CHANGELOG_v1_5.md` and `AUDIT_v1_5.md`.

**Archive scope (v1.5):** this incremental bundle preserves the supplied v1.4 and available v1.1 masters plus the recovered S10 LaTeX file unchanged. It contains a new C-WPS claim inventory, new reference kernels/checkers/results, the text diff and manifest. The v1.0/v1.2/v1.3 masters and prior S1–S9 implementation packages are not present or rerun. Historical archive statements below refer to their original bundles. No complete fast optimizer, runtime benchmark or certified full quadrature implementation is supplied.''')
replace('**Archive scope (v1.4):**','**Historical archive scope (v1.4):**')
replace('The research has six main branches:','The research has seven main branches:')
before('**Recommended next mathematical tasks:**', '''7. **Fixed-dividend place/show/WPS algorithms.** Exact active-pattern coarsening and inclusion-marginal pricing reduce repeated dense-law work when the funded horse set is small. Product-weight subset laws and supplied low-rank ordered laws permit faster structured expectation/derivative kernels. Keep input construction, quadrature, support evolution, optimizer iterations and numerical certification separate. The unqualified raw-greedy rank-one no-pruning conjecture is now refuted by an exactly certified underround fixture; stricter variants remain open (§26).

**Latest-context priority:** implement and benchmark a safeguarded sparse-support solver using the audited kernels and complete all-ticket/cash certificates. Use occupied-cell sums for numerical robustness, with structured transforms as a separately checked alternative. The present revision establishes oracle identities and their arithmetic costs, not a fastest-known or uniformly near-linear complete Kelly solver.''')
replace('**What this compilation does not claim:** exhaustive review of every cited publication; interval certification of floating-point tests; a globally fast complexity bound for heterogeneous singles with three or more events; a completed cash-aware quantile boundary algorithm; or novelty for the slope-trick/heap technique.',
        '**What this compilation does not claim:** exhaustive review of every cited publication; blanket interval certification of floating-point tests; a globally fast complexity bound for heterogeneous singles with three or more events; a completed cash-aware quantile boundary algorithm; novelty for the slope-trick/heap technique; or a completed/benchmarked fast place/show/WPS optimizer. The new rational counterexample enclosures are explicit per-fixture certificates, not a certification of all numerical kernels.')
replace('- [25. Parimutuel self-impact, divergence losses, and fast algorithms](#sec-parimutuel)',
        '- [25. Parimutuel self-impact, divergence losses, and fast algorithms](#sec-parimutuel)\n- [26. Fixed-dividend place/show/WPS: coarsening, fast oracles and support obstructions](#sec-wps-algorithms)')
before('**C — conversation additions:**', '''**S10 — earlier fixed-dividend WPS source recovered for v1.5:** `sources/place_show_wps_kelly_progress_updated.tex`, 45,316 bytes, was located in Library and materialized unchanged. It is the earlier progress draft discussed in this context, not a new manuscript written by this revision. Its relevant definitions, support proof, coordinate claims and conjectures were checked. Its full source is archived; no original LaTeX or external Library file was edited.

**C-WPS — this context's incremental claims (v1.5):** `sources/wps_conversation_claims.md` is a new provenance/disposition inventory, not a verbatim transcript. The preceding answers supplied formulas and a counterexample but no original scripts or raw computation files. All v1.5 code and test results are newly prepared audit artifacts. The current v1.4 parent already includes the independent-singles, general information, utility and nonlinear single-winner material; that content is not reintegrated from the older v1.1 checkpoint.''')
needle='| PM-7: rank-two stake correction and fourth-order growth regret | AC; strict support separation and sufficiently large H | §25.8 |'
newclaims='''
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
| OC-1: overlapping-menu certificate and repaired exact support argument | A; inherited certificate mechanism L; no uniform rate | §26.7 |'''
replace(needle,needle+newclaims)
before('<a id="sec-corrections"></a>', '''### 2.7 Fixed-dividend top-k and WPS models (v1.5)

Section 26 is an affine overlapping-claim specialization of §2.1, with unordered k-element finish sets for place/show and ordered distinct triples for WPS. Prices are fixed payoff-unit quotes; dollar stakes and payoff increments remain different coordinates. Dependence within one race prevents invoking SP-1's independent-event support theorem. The product-weight subset and low-rank ordered probability assumptions are explicitly additional. A top-k complete book costs Q/k per unit constant payoff; Q>k alone does not imply positive optimal cash. The section supplies an exact counterexample and keeps actual positive wealth separate from cash positivity. None of its fixed-dividend oracles settles endogenous multi-winner pool mechanics.''')
needle='| C88 | Single-winner impact formulas automatically extend to self-influenced place/show/WPS pools | Their actual multiple-winner/subdivision rules require a new model and proof. Fixed-dividend finite-menu duality remains valid in its original setting. |'
corrections='''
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
| C105 | Nonlog-CRRA shadow obstruction proves funded-horse support changes, or one-horse WPS cells fully classify general supports | TK-6 concerns shadows; WP-1 is a nested-chain subclass requiring omitted-ticket checks. Neither conclusion has the stronger scope. |'''
replace(needle,needle+corrections)
# Small cross-references only; inherited theorem bodies remain unchanged.
needle=r'A partition on which only the **optimal** wealth is constant gives an a posteriori sufficient statistic for \((P,s^*)\). Those are different reduction mechanisms. For \(k\) laminar events there are at most \(k+1\) nonempty membership-profile atoms; arbitrary crossing indicators can create up to \(2^k\).'
replace(needle,needle+'\n\n**v1.5 specialization:** §26.2 uses the exact restricted payoff statistic S cap A for fixed-dividend top-k wagers. Sections 26.3–26.4 give the additional marginal/product structure needed to construct its cells and price omitted horses efficiently; generic coarsening alone supplies neither oracle.')
# Reproducibility chapter insertion.
evidence='''### 17.11 Version 1.5 fixed-dividend WPS audit and fresh verification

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

`AUDIT_v1_5.md` records claim dispositions and limitations. `changes_v1_4_to_v1_5.diff` and `revision_manifest_v1_5.json` preserve exact text/file changes. Structural validation checks anchors, delimiters, IDs and unchanged parent/source hashes; those checks are not mathematical proofs.'''
before('<a id="sec-plan"></a>',evidence)
before('**Existing-paper revisions.**', '''**F — fixed-dividend place/show/WPS computation.** Organize the active-pattern/marginal oracles, product-weight symmetric-polynomial transform and supplied-low-rank WPS kernel as one focused algorithm note. Lead with exact input models and work per evaluation, then add a safeguarded optimizer and measured complete costs. Use the two-horse/nested-chain subclasses and exact greedy-pruning counterexample as structural tests. Keep the S10 repairs explicit and its archived source unchanged; do not conflate this affine branch with the nonlinear single-winner or unresolved self-influenced multi-winner models.''')
needle='| P11 | Parimutuel solver and impact note | Compare PM-2–PM-7 with the closest primary chapters; retain rational candidate certificates; benchmark complete input/output costs; derive actual multi-winner payout models before generalizing |'
replace(needle,needle+'\n| P12 | Fixed-dividend place/show/WPS fast implementation | Integrate the audited kernels with a safeguarded restricted solver and complete pricing; benchmark against direct enumeration/coordinate ascent; certify input, quadrature and optimization errors separately |')
before('No claim in this section should acquire theorem status merely because it survives another round of numerical examples.', '''**Q14 — place-only no-pruning: split status.** TK-7 refutes S10's unqualified raw-degree greedy and rank-one no-pruning conjectures by an exactly certified underround fixture. Strict-overround-only, positive-cash-throughout, alternative viability and relative-score variants remain distinct open questions. This is not a theorem about nonconvergence or finite-time boundary hits of every balancing sweep.

**Q15 — fixed-dividend oracle-to-solver gap.** Can the O((m+1)^k+n) product-weight pass or O(KRn) supplied-low-rank WPS oracle be incorporated into a robust solver with favorable measured and proved total work? Complete quadrature, support changes/re-entry, conditioning, probability-fit error and comparisons with existing methods remain part of the task. The exact kernel identities are already proved in §26.

**Q16 — overlapping restricted solves and WPS support structure.** TK-5/WP-1 settle correlated two-horse and nested one-horse subclasses. A general useful WPS support classification and the exactly specified naive cyclic-balancing convergence conjecture remain open. TK-6's CRRA shadow obstruction is not a classification of every funded support.''')
literature='''### 19.10 Targeted primary/source checks for the v1.5 WPS additions

**Audit date: 16 October 2026.** This is a narrow source check supporting the incremental audit, not a new exhaustive survey. Existing references retain their original coverage. The prior responses' citation tokens and unarchived test claims are not treated as current evidence. No third-party paper is redistributed.

**[S10] Earlier progress draft, *Kelly Betting on Place, Show, and Win–Place–Show Markets: Duality, Exact Support Algorithms, Notes, and Open Problems*.** The named `place_show_wps_kelly_progress_updated.tex` was located in the user's Library and recovered unchanged (45,316 bytes). Its general model/support proof, place and WPS formulas, coordinate formulation, cash/Burg qualifications and final conjecture list were inspected in source form. It already contains the general KL duality and multiplier-coordinate algorithm; the v1.5 contribution is the structured specialization, audit repairs and the now-certified raw-greedy counterexample. 'Marginal viability' is not precisely defined in the displayed conjecture. The archived original is not a silently corrected manuscript.

**[L-Yu12] Yaming Yu, “On the inclusion probabilities in some unequal probability sampling plans without replacement,” Bernoulli 18(1), 279–289 (2012), DOI `10.3150/10-BEJ337`; arXiv:1005.4107v2.** Primary HTML, introductory model distinction and equation (13) were checked. They identify rejective/conditional-Poisson sampling and the elementary-symmetric inclusion formula pi_i e_(k-1)(pi_-i)/e_k(pi). The proof's product-weight subset density also distinguishes this model from successive sampling. This is prior probability/polynomial machinery, not a source for the new Kelly regret/kernel formulas or a claim that the paper supplies this full solver.

`https://arxiv.org/html/1005.4107v2`

**[L-Pan15] Victor Y. Pan, “Fast Approximate Computations with Cauchy Matrices and Polynomials,” arXiv:1506.02285.** The primary record and abstract were checked for approximate near-linear structured computations and the stated large class of Cauchy/Cauchy-like matrices. A full theorem-level applicability/stability comparison and implementation benchmark for the current positive-denominator Kelly kernels were **not** performed. This remains a qualified algorithmic lead, not a universal runtime or stability guarantee.

`https://arxiv.org/abs/1506.02285`

Boolean inversion, elementary-symmetric recurrences, reverse differentiation, fixed-size injective-assignment dynamic programming and the inherited Cover certificate are established tools. No first-invention claim is made for them. The precise market-specific formulations, combined oracle architecture and counterexample have not received an exhaustive priority audit. Proof validity, transparent derivation, computational usefulness and publication originality remain separate axes.'''
before('<a id="sec-maintenance"></a>',literature)
old='The current entry point is `kelly_master_research_2026-10-16_v1_4.md`. This incremental bundle freezes the supplied v1.3 master and available v1.1 master byte-for-byte under `previous/`. The v1.2/v1.0 masters, S1–S9 packages and old verification archives were not supplied here and are not reconstructed. New conversation provenance and verification artifacts are explicitly labeled. For another revision, copy the current master under a new versioned filename, retain stable claim IDs, and record exact changes. Do not overwrite original handoffs or imply that missing inherited files were supplied.'
new='The current entry point is `kelly_master_research_2026-10-16_v1_5.md`. This incremental bundle freezes the supplied v1.4 parent and available v1.1 master byte-for-byte under `previous/`, and the recovered S10 LaTeX under `sources/`. The v1.0/v1.2/v1.3 masters, S1–S9 implementation packages and their old verification archives are not present or reconstructed. C-WPS and every v1.5 kernel/check/result are explicitly new artifacts. For another revision, preserve this master under a new versioned filename, retain stable claim IDs and record exact changes. Historical archive claims below remain historical; do not imply missing artifacts were supplied or rerun.'
replace(old,new)
needle='- The PM-3 exact counterexamples prevent transferring affine-menu cash normalization or fixed-price support unchanged; none of PM-1–PM-7 proves the self-influenced multi-winner model.'
replace(needle,needle+'\n- GM-1/GM-2 + exact top-k payoff coarsening → TK-1/TK-2; supplied product-weight probabilities additionally → TK-3/TK-4; no independent-finish assumption is inferred.\n- WP1 positional wealth + supplied distinct-triple low-rank probabilities → WP-2; error-enclosed complete scores → OC-1; approximate models additionally require WP-3.\n- Positive four-cell two-ticket support → TK-5; a funded nested WPS chain + UN-3/ST-5 → WP-1; the rectangle identity → TK-6.\n- S10\'s raw-greedy rule + rational restricted-optimum enclosures → TK-7; it does not settle stricter overround/dynamical variants or supply a no-pruning solver.')
before('### 20.4 Version 1.0 change summary', '''> For v1.5 additions, keep fixed dividends distinct from endogenous pool payout rules, and top-k dependence distinct from independent-event singles. Exact sparse oracles require actual marginal data/preprocessing; rank-one and tensor forms are additional model assumptions. Include cash's constrained derivative, the cash score and cost normalization. Q>k is not a positive-cash theorem. Use occupied cells at zero cash, and keep integration/model errors separate. TK-7 is an exactly certified underround counterexample for raw-degree greedy only; undefined viability, relative-score variants and naive dynamics remain separate. The nonnegative DP alternatives avoid specified subtraction patterns, not all numerical error. No full fast optimizer, benchmark, universal tolerance rate or priority claim has been established here.''')
summary='''### 20.9 Version 1.5 change summary

**Incremental basis.** The supplied v1.4 is the unchanged parent; the available v1.1 is preserved only as an older checkpoint. S10's earlier WPS LaTeX was recovered unchanged. This revision integrates the present context's missing place/show/WPS claims, not earlier material already in v1.4 and not a reconstruction of absent S1–S9 packages.

**Accepted after audit.** Exact active-pattern coarsening, coarsened information bounds, inclusion-marginal pricing, product-weight linear inactive scans, Laplace/elementary-symmetric derivative kernels, low-rank distinct-triple WPS transforms, correlated two-horse cubic, nested-chain formulas/utility transfer and the four-point CRRA obstruction. Generic duality/certificates/price sensitivity remain attributed inherited results. Oracle complexity and complete optimization complexity are explicitly different.

**Corrections and new safeguards.** Added a strict-overround zero-cash counterexample; replaced the reported greedy intermediate proof with a rational scalar/contraction certificate; retained the raw-greedy/underround scope; corrected missing cash and budget derivatives, preprocessing costs, scalar-root costs, undefined zero-cash finite differences, and model-approximation bookkeeping. Added nonnegative reverse and eight-mask recurrences and minimum-wealth tail bounds as local audit improvements. See C89–C105 and `AUDIT_v1_5.md`.

**Actual verification.** New exact rational/symbolic kernels and counterexample certificates plus limited 65-digit integration/regret diagnostics were executed (§17.11). No inherited experiment, full solver, production quadrature or performance benchmark is represented as newly completed. Targeted primary HTML/metadata checks are recorded in §19.10; priority remains separate.

**Traceability and editorial policy.** `CHANGELOG_v1_5.md`, the exact text diff, new code/results, structural validation and manifest accompany the sole current master. Parent and source copies are byte-identical. No external Library, repository or publication manuscript was modified. The new fixed-dividend algorithm branch remains focused and does not alter the repairs-first policy for the original five papers.'''
before('<a id="sec-economics"></a>',summary)
needle='For **fixed dividends**, GM-1 handles any finite collection of overlapping win/place/show payoff vectors, with finishing-order probabilities supplied. State enumeration or a structured expectation oracle can dominate the calculation. This is the existing finite-menu theorem, not a new consequence of the single-winner pool formulas.'
replace(needle,needle+' The v1.5 additions in §26 give explicit sparse-support, product-weight and supplied-low-rank expectation/pricing kernels in that **fixed-dividend** scope. They do not fill the nonlinear multi-winner gap in the next paragraph.')
replace('**End of master research record.**',(ROOT/'section26.md').read_text().rstrip()+'\n\n\n**End of master research record.**')
path=ROOT/'kelly_master_research_2026-10-16_v1_5.md'
path.write_text(s)
diff=''.join(difflib.unified_diff(base.splitlines(keepends=True),s.splitlines(keepends=True),
            fromfile='kelly_master_research_2026-10-16_v1_4.md',tofile=path.name))
(ROOT/'changes_v1_4_to_v1_5.diff').write_text(diff)
print(json.dumps({'parent_lines':len(base.splitlines()),'new_lines':len(s.splitlines()),
                  'new_bytes':path.stat().st_size,'diff_lines':len(diff.splitlines())},indent=2))
