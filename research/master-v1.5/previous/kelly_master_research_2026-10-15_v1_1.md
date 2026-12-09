# Kelly wagering: master research record
## Implicit cash, shadow information geometry, support invariance, exact tree algorithms, and independent-singles computation

**Author/research program:** Christopher D. Long  
**Checkpoint:** 15 October 2026  
**Version:** 1.1 — audited update after the supplied Claude review; not a publication-ready manuscript  
**Basis:** five supplied Markdown notes; the research conversation and subsequent Claude review; targeted primary-source checks; the original audit harness; and two newly supplied independent floating-point implementations, now rerun. Version 1.0 is preserved unchanged in `previous/`.

**Version 1.1 highlights:** corrected parlay-complement quotes; general log-price convexity and expenditure comparative statics; subalgebra-cell model regret with the full/coarsened shadow distinction; first- and second-order identical-binary cash expansions; a qualified two-level fractional-Kelly theorem and an exact counterexample to its unqualified extension; reproduced scripts and corrected certificate reporting. See `CHANGELOG_v1_1.md` and §20.5.

> **Use this file as the current entry point. Do not treat the older handoffs as five independent confirmations.** They overlap, contain different stages of the same derivations, and sometimes retain claims that later work corrects. This master records the mathematical reason for each status decision. Publication novelty is a separate question from correctness. An AI-generated proof checked by another AI is not independent human peer review.

---

## 0. Executive decision and current priorities

Create and maintain **one canonical master record**, backed by immutable copies of the original notes and reproducible verification artifacts. Do not concatenate the notes and call the result an audit. Use stable claim identifiers, explicit assumptions, a correction ledger, and a clear distinction between mathematical proof, numerical evidence, and literature priority.

The research has four main branches:

1. **Single-event information theory and manuscript repairs.** The capped shadow law, fair coarsening with its implementability inequalities, and exact allocation/model regret identities are ready to be organized into a coherent mathematical exposition. The optimal wagering formula and general Kelly–entropy duality are classical; priority must be assessed for the particular presentation and refinements.
2. **Laminar and more general utility-universal markets.** The capped-shadow recursion has a precise meldable-heap implementation and an arithmetic-operation bound. The level-set replication theorem characterizes utility-independent shadows in arbitrary finite menus. Laminar active families are sufficient, not necessary.
3. **Independent singles-only algorithms.** The new fast-algorithm handoff materially advances the earlier state of the project: it supplies a two-event contraction theorem, a symmetric M-matrix Jacobian, and exact cash-plus-event block updates. These deserve priority over another general search for a cash-only closed form.
4. **Cross-paper extensions.** CRRA parlay factorization, risk constraints, a conditional quartic interaction formula, information value, robust Kelly, and cash-aware quantile Kelly should remain distinct, with their own hypotheses and proof obligations.

**Recommended next mathematical task:** turn the two-event inverse-Stieltjes theorem and the laminar heap invariant into concise formal propositions with reference implementations and explicit error handling. In parallel, revise the elementary single-event proof. Do not spend the next round rediscovering the support theorem, Laplace separation, Cover's multiplicative update, or the general entropy duality.

**What this compilation does not claim:** exhaustive review of every cited publication; interval certification of floating-point tests; a globally fast complexity bound for heterogeneous singles with three or more events; a completed cash-aware quantile boundary algorithm; or novelty for the slope-trick/heap technique.

### Navigation

- [1. Provenance and status system](#sec-provenance)
- [2. Models and notation](#sec-models)
- [3. Corrections and superseded claims](#sec-corrections)
- [4. Single-event theorem and elementary information theory](#sec-single)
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

**C — conversation additions:** the material after the first two notes includes the wrong-belief identities, vig path, active-laminar universality, level-set criterion, fractional exact covers, crossing examples, heap implementation, and several rejected conjectures. This file preserves their mathematical content and status; it is not a verbatim transcript.

### 1.2 Status labels

- **[A] Audited derivation:** a proof or complete derivation is included here and has been checked in this compilation. Not a claim of peer review or novelty.
- **[AC] Audited conditional theorem:** the proof is valid under the displayed additional conditions. Those conditions must not be dropped in a manuscript.
- **[N] Numerical evidence:** reproduced by the bundled harness, with the numerical/exact distinction stated.
- **[R] Reported only:** an earlier note or message reports a computation; its original script and raw run are not available here.
- **[O] Open:** a specified theorem, implementation guarantee, or priority question remains unresolved in this record.
- **[X] Rejected/superseded:** do not reuse the earlier statement without the recorded correction.
- **[L] Literature:** a result or framework attributed to a primary source. Metadata verification and theorem-level comparison are distinguished in §19.

Different labels can coexist: a derivation may be [A] and have [N] checks while its novelty remains [O]. “Established in the original paper” is a historical attribution, not a substitute for auditing its proof.

### 1.3 Main claim index

| Claim | Current status | Location |
|---|---|---|
| SE-1: three pricing regimes and uniqueness | A, classical formula | §4.1 |
| SE-2: capped-shadow elementary duality | A; novelty of exact exposition open | §4.2 |
| SE-3: constrained fair coarsening and exact regret | A | §§4.3–4.5 |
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
| QK-2: cash-aware quantile boundary/asymptotic theory | O | §16.1 |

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

### 4.6 Historical comparison and elementary repair strategy

S4 records that the Cover–Thomas solutions manual, Chapter 6 Problem 2, starts from normalized implicit positions and obtains competing normalization and relative-entropy terms in the subfair case. The exact manual passage was **not re-read in this compilation**: the public mirror attempted here did not load. Retain S4's detailed page/equation pointers as a verification task, not as newly confirmed bibliography.

A valid repair of the original single-event proof needs no historical claim: state the missing floors, use the shadow/Jensen upper bound globally, and check its algebraic equality case. This independently establishes the theorem.

### 4.7 Cash interest [A]

For deterministic cash gross return \(R_0>0\),

\[
W_i=R_0c+x_i/q_i
=R_0\left(c+x_i/(R_0q_i)\right).
\]

Replace quoted prices by \(R_0q_i\) and add \(\log R_0\) to log growth. Classify the pricing regime using \(R_0Q\), not \(Q\).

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

It equals isolated-event log-optimal cash, **not simultaneous portfolio cash**.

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

Use the contractive two-event solver for two events, and exact block ascent as a global warm start for many events. Compare both with shared-transform Newton–CG and Cover's update. Reuse the same support preprocessing, quadrature, derivative, and certificate code.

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

**Source:** conversation, extending S2's CRRA observations. UN-1 and UN-2 concern a fixed market and fixed positive physical law. The UN-3 menu-wide corollary then explicitly quantifies over all positive laws and positive quotes for a laminar menu; nonlaminar all-law/all-price classification remains distinct.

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

The result is a characterization **at the given optimum**. Menu-wide classification requires it at all induced optimal wealths and tight faces. The laminar-menu case is already settled by the following corollary; the remaining classification concerns nonlaminar menus.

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

### 16.1 Cash-aware quantile Kelly [A for subproblem; O for full extension]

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

The desired fixed-horizon-to-long-horizon extension is convergence of scaled optimal log quantiles to the cash-aware Kelly value and convergence of optimal wealth to \(\max(c^*,p_i/q_i)\), under appropriate positivity and uniform boundary control. It remains an explicitly separate proof obligation in this record.

### 16.2 Continuous outcomes and sequential models [O/AC]

For densities \(p,q>0\), \(\int p=1\), \(\int q>1\), the natural candidate is

\[
\int\min(q,p/c^*)=1,\qquad x^*=(p-c^*q)_+.
\]

The Gibbs argument suggests the result under suitable integrability and attainable-payoff assumptions. A full statement must specify the measure space, integrability of logarithms, finite/infinite values, and existence. In the fair infinite-state case, \(\operatorname*{ess\,inf}p/q\) can be zero, unlike the finite full-support cash interval.

Sequential conditional shadows suggest temporal KL decompositions and relative-wealth supermartingales. These require conditional feasibility, predictability, and integrability, and connect to established numeraire/e-variable theory. Do not multiply arbitrary unconditional one-step solutions and assume validity.

### 16.3 Other retained research directions

Approximate payoff coarsening; robust support cells under probability uncertainty; bounded-treewidth crossing menus; transaction limits; nonmultiplicative parlay prices; uniform lower-tail control for many events; and rigidity of universal CARA additive decoupling or CRRA multiplicative factorization remain candidates. Fixed transaction fees destroy convexity and require a different treatment. A general hypergraph of event caps should not be called a polymatroid without proof.

<a id="sec-tests"></a>
## 17. Reproducible audit evidence

### 17.1 Files and exact versus numerical meaning

The bundle contains:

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

<a id="sec-plan"></a>
## 18. Manuscript plan and research queue

### 18.1 Recommended paper architecture

**A — implicit cash and information geometry.** Lead with the corrected elementary single-event theorem, the capped shadow construction, exact constrained coarsening, allocation/model regret, and vig sensitivity. Include signal value and robust geometry only if they do not overwhelm the exposition. General duality, decision-theoretic scores, and Cover's iteration are attributed background, not headline novelty.

**B — structured markets and utility-independent shadows.** Lead with the exact level-set criterion and the laminar constructive solution. Present the heap as an efficient application of established breakpoint/message-passing ideas. Include rational formulas, zero cash, arbitrary positive quotes, the crossing fractional-cover example, and allocation-degeneracy qualifications. Distinguish the fixed-P criterion from a universal classification over all beliefs.

**C — independent singles computation.** Lead with the two-event contraction, a posteriori bound, and M-matrix; then exact cash-plus-event blocks, shared transform evaluation, and certified error accounting. Benchmark against Newton and Cover updates. A proof of a uniform many-event contraction is an attractive extension, not a prerequisite to accurately publishing the two-event theorem.

**Existing-paper revisions.** Repair 2603.13581 and 2603.24064 first. Add normalized-shadow parlay factorization and the carefully scoped quartic formula to the parlay work. Extend the risk paper with exact feasibility regimes and qualified multi-event support. Treat cash-aware quantile Kelly as a separate model extension, not an unnoticed replacement of its original domain.

### 18.2 Priority queue with explicit completion tests

| Priority | Task | Completion criterion |
|---|---|---|
| P0 | Freeze this record and source archive | Distinct source identities, hashes, claim labels, and no silent overwrites |
| P1 | Repair the two elementary manuscript proofs | A short global certificate replaces invalid feasibility/reduced-cost steps; all fair/tie boundaries explicit |
| P2 | Formal two-event theorem | Complete positive-domain proof, inexact residual enclosure, and reproducible implementation |
| P3 | Formal laminar theorem | Heap invariant, plateau/tie policy, complexity model, and literature comparison stated exactly |
| P4 | Utility universality note | Complete interpolation/closed-cone proof; LP certificates; allocation versus shadow distinction |
| P5 | Certified transform oracle | Explicit absolute/relative error over a wealth interval, including tails and small cash |
| P6 | Many-event rates | A proved contraction/linear-rate theorem with hypotheses, or a counterexample to the intended bound |
| P7 | Quartic theorem integration | Check the manuscript's local coordinates and all uniformity assumptions against §15.2 |
| P8 | Prior-art equivalence audit | Compare exact statements/proofs, not only abstracts or publication dates |
| P9 | Cash-aware quantile extension | Chamber closure and boundary optimization proved for the actual cash polytope |

### 18.3 Retained conjectures and questions

**Q1.** Does the normalized multi-event block map admit a globally contractive weighted norm under quantitative lower bounds on inactive masses and appropriate balance? The naive unweighted cross-event row bound can exceed one.

**Q2.** Which nonlaminar event families admit both fast log optimization and efficient tight fractional replication of all relevant upper wealth sets?

**Q3.** Which **nonlaminar** menus are utility-universal for every positive physical law, and which remain so for every positive quote vector? Distinguish fixed-price from all-price quantifiers. The laminar-menu case is already proved by the UN-3 corollary; the fair digital criterion supplies the remaining pointwise test.

**Q4.** What is the generic algebraic degree for crossing indicator menus when both probabilities and quotes vary? Exceptional even-money rational slices must be excluded from any generic claim.

**Q5.** Under balanced many-event scaling, can common-resolvent or cumulant approximations give a quantified error, including the exponentially small all-inactive tail?

**Q6.** How sharply can relative dual-error bounds certify supports near price/probability ties without requiring a lower bound on every elementary product-state probability?

**Q7.** What rigidity hypotheses force universal additive CARA separation or multiplicative CRRA factorization? Functional-equation intuition is not yet a necessity proof.

**Q8.** Can the quantile model be enlarged to cash with a complete chamber-boundary algorithm and uniform asymptotics?

**Q9.** On a fixed strict-overround independent-singles support, are all cross-event dollar responses \(\partial x_{\ell i}/\partial\log q_{kj}\) nonnegative for \(\ell\ne k\)? Equivalently, does ST-4 always give \((M^{-1})_{jk}+g_jg_k\le0\) across events? Numerical checks are favorable, but negative semidefiniteness alone does not imply this sign.

No claim in this section should acquire theorem status merely because it survives another round of numerical examples.

<a id="sec-literature"></a>
## 19. Primary-source and novelty ledger

The following references were checked to the extent stated on 15 October 2026. The local source notes remain the provenance for their detailed mathematical content. Source URLs are given for later verification; the bundle does not redistribute third-party papers.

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

**Cover–Thomas solutions manual.** S4 gives detailed Chapter 6 Problem 2 equation/page pointers. The mirror `https://frc.gatech.edu/wp-content/uploads/sites/565/2017/01/solutions2.pdf` failed to load during this compilation. The earlier supplied manual is not among the five current Markdown sources. Reopen the exact edition before typesetting the historical contrast or quoting its prose.

**Tree isotonic/resource allocation literature.** Preserve the source-note leads to Pardalos–Xue, generalized isotonic regression, Vidal–Gribel–Jaillet, Vidal–Jaillet–Maculan, and Wu–Nip–He. Exact applicability, positivity assumptions, and complexity comparisons were not all checked here. Do not collapse distinct weighted-L2, general convex, nested-resource, and piecewise-message results into one theorem.

**Recent information-projection papers.** Metadata was checked for Jan Vecer's *Numeraire Invariance of Entropy-Projected Martingale Measures*, arXiv:2609.08605, and Bo-Yu Yang/Michael Gastpar's *Single-Period Portfolio Selection via Information Projection*, arXiv:2605.03184. Full proof comparison remains pending. S4/S5 also cite Vecer's earlier multiple-outcome Kelly work, including a preprint predating the 2026 journal publication. Do not infer priority from journal year alone.

`https://arxiv.org/abs/2609.08605`  
`https://arxiv.org/abs/2605.03184`

**Other historical leads from the sources.** Kelly; Rosner; Smoczynski–Tomkins; Smoczynski–Miles; Whelan; Whitrow; Thorp; Busseti–Ryu–Boyd; Goll–Rüschendorf; He–Pearson; Goll–Kallsen; Schweizer; Harremoës; Bleuler–Lapidoth–Pfister. Retain them as a bibliography worklist with exact titles/pages verified before final citation. Smoczynski–Tomkins and Smoczynski–Miles are not interchangeable author lists.

### 19.4 Permissible novelty language

Safe current framing: **an explicit finite-market formulation; an elementary proof; a structured application; a market-specific identity; or a candidate theorem whose precise precedence remains to be checked.**

Unsafe current framing: **new general Kelly–KL duality; invention of the multiplicative update or log L bound; invention of the slope trick; first occurrence of utility/entropy duality; or guaranteed novelty inferred from an unsuccessful search.**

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


<a id="sec-maintenance"></a>
## 20. Maintenance protocol and receiving-AI prompt

### 20.1 How to update this record

Keep `previous/kelly_master_research_2026-10-15.md` as the frozen v1.0 checkpoint. The current entry point is `kelly_master_research_2026-10-15_v1_1.md`. For the next checkpoint, copy the current master under a new dated/versioned filename and increment the version. Retain stable claim IDs even when sections move. Do not overwrite original handoffs.

Each substantive update should record: claim ID; exact old and new statements; assumptions added/removed; proof or counterexample; source and date; test script/seed/output when relevant; and effect on dependent claims. A correction is not removed from the ledger merely because the main text is fixed.

Maintain three separate status axes: **proof status**, **computational verification**, and **literature priority**. A peer reviewer may later upgrade one without upgrading the others.

Use one master entry point plus focused implementation/manuscript files. Avoid creating multiple competing “latest” master notes. A Git repository is a suitable later storage mechanism, but no repository has been created or modified by this compilation.

### 20.2 Important dependency chains

- SE-1 → SE-2 → SE-3 → coarsened model regret and proportional-vig formulas.
- GM-1 → general model regret, Cover-style candidate duals, and all finite-menu certificates.
- SP-1 → justified eventwise coarsening → SI-1/SI-2 → SI-3/SI-4.
- GM-1 + laminar cap recursion → LA-1 → LA-2.
- Normalized utility shadow + tight cone → UN-1 → UN-2 → active-laminar and fractional-cover corollaries.
- Isolated power-utility certificates + product menu → PA-1; **not** a general all-utility theorem.
- Product shadow + regular small-edge assumptions + feasible truncation → PA-2.
- Original quantile domain ≠ cash domain; do not connect its published chamber theorem to QK-2 without a new proof.

### 20.3 Receiving-AI prompt

> Read this master as an audited research checkpoint, not as a statement of publication novelty. Start with the model and correction ledger. Preserve the distinction between dollars and payoff increments, original and coarsened prices, probability and subprobability shadows, positive support and merely tight constraints, independent singles and complete parlays, exact proofs and floating-point tests. The five original notes are archived by source ID; two originally shared a filename but contain different content. Do not rediscover the support theorem or Cover's algorithm. Prefer a precise deliverable: formalize the two-event contraction with inexact error certificates, formalize the laminar heap invariant and tie convention, or audit the all-Inada level-set criterion against prior literature. Any proposed extension must state exact hypotheses and be tested against the counterexamples here. Update claim IDs and the correction ledger rather than silently replacing earlier mathematics.

### 20.4 Version 1.0 change summary

This consolidation preserves all five source notes; reconciles older upper-bound-only descriptions with the finite-market dual proof; incorporates the later regret, vig, heap, and utility-universality results; elevates the fast note's two-event theorem to the main algorithmic agenda; supplies explicit exact-update convergence arguments; records the conditional quartic proof and an exact binary benchmark; distinguishes the all-CRRA and all-Inada conclusions; corrects the vig table and several overbroad interpretations; and separates original reported experiments from the newly reproducible tests.

### 20.5 Version 1.1 change summary

**Inputs:** the subsequent Claude review and its two supplied scripts. Source-suggested changes were not adopted automatically: the complement quote and first-order cash correction are accepted; the all-menu convexity theorem is proved with nonsmooth and price-path qualifications; the subalgebra model-regret identity is accepted with a corrected full-shadow remainder; and the fractional-Kelly claim is restricted and supplied with an exact counterexample to its unqualified form.

**Additional derivations in this revision:** the second relative cash coefficient; the explicit singles price-response inverse-matrix formula; the off-fractional-ray three-state counterexample; joint convexity in ordinary quotes; and the stake-weighted ticket-degree rule for underlying-leg vig.

**Status changes:** the supplied 2000-tree run and coordinate prototype move from [R] to reproduced independent floating [N]; unavailable historical runs stay [R]; the cross-event sign remains [O]. All source scripts remain byte-identical. A corrected certificate wrapper is separate from the originals. The v1.0 master, source notes, original harness/results, diff, changelog, and checksums are preserved in the revised bundle.

**Scope:** this is an incremental audit of the new review, not a new exhaustive proof audit of every inherited section. Prior mathematical and priority caveats remain operative. No external Library, repository, or manuscript has been modified.

**End of master research record.**
