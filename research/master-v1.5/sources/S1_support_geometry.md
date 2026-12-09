# Kelly wagering research handoff: support geometry, implicit cash, shadow-KL duality, and fast algorithms

**Research checkpoint:** 2026-10-15  
**Researcher/author:** Christopher D. Long  
**Purpose:** A self-contained technical record for continuing the research or transferring it to another AI context.  
**Scope:** Repairs and generalizations of arXiv:2603.24064; links to the implicit-full-Kelly, parlay, risk-constrained, and quantile papers; the new information-theoretic formulation; and the outstanding fast-algorithm problem for multiple independent multinomial singles-only wagers.

> **Status discipline.** “Established in a cited paper” means documented in that paper. “Derived in this research discussion” means a proof or derivation is given here, **not** independently peer-reviewed or established as novel. “Conditional” flags hypotheses requiring care. “Research direction” is not a theorem. Check all results independently before incorporation into a publication. The novelty of the shadow-KL geometry, in particular, must be checked against classical Kelly/information-theory and convex duality literature.

## 0. Read this first: the short handoff

1. **Core repair to [2603.24064](https://arxiv.org/abs/2603.24064):** A restricted-support optimizer does *not* obey nonpositive reduced costs for wagers excluded by the restriction. Its Proposition 2 conflates restricted optimality with unrestricted KKT conditions. The quotient threshold also needs a nonzero denominator; the blanket strict-concavity assertion in portfolio coordinates is too strong. Existence should not be silently assumed for all increasing, strictly concave utilities.
2. **Stronger support theorem (derived):** For independent events and strict overround on every event, any admissible optimal portfolio has positive cash and a zero wager in each event, and the optimum is unique. Each event's support is the set of ratios `p_i / π_i` above its **isolated-event scalar threshold**. A direct normalization equation is `sum_i min(π_i, p_i/θ) = 1`, so no utility optimization is needed to find supports.
3. **Further extension (derived):** Let `ρ = min(1, Σ_i π_{1i}, ..., Σ_i π_{mi})`, the lowest cost of one unit of constant terminal wealth. Replacing ordinary cash by this *cheapest all-state payoff* extends canonical support invariance and uniqueness of canonical terminal-wealth representation to fair and underround event books. For events with `Π_l > ρ`, solve `Σ_i min(π_li, p_li/θ_l) = ρ`; for `Π_l = ρ`, use `θ_l = min_i(p_li/π_li)`.
4. **Single-event information theory (derived from the implicit-state framework):** In strict overround, the optimal shadow fair law is `s_i^* = min(q_i,p_i/c^*)`, where `Σ s_i^*=1`, and `x_i^*=(p_i-c^*q_i)_+`. The optimal log growth is the **reverse-KL projection** `G^*=min_{s≤q, Σs=1} D(P||S)=D(P||S^*)`. Coarsening all inactive outcomes into one cash-financed state loses no KL information. There are exact regret identities, a quantitative projection inequality, and a Pinsker bound.
5. **Multiple independent singles-only Kelly (derived):** The joint shadow dual is `min D(P_product||S)` over joint probability (or subprobability) arrays with capped event marginals `S_l(i)≤π_li`. **The optimal shadow law does not usually tensorize**: additive terminal wealth creates a non-product reverse-KL projection. Support selection decouples, but wager sizes generally remain coupled.
6. **Fast algorithm research:** Existing Laplace-transform separation evaluates objective, gradient, and Hessian-vector products without enumerating product states; a one-dimensional *outer cash* search with a constrained inner problem is exact but not, by itself, a closed-form or universally faster solution. Special cases reduce to a cubic (two one-active binary events), a scalar relation (some two-event models), or a degree-at-most-`m` polynomial (identical binary events). A certified, broadly scalable solver with proved complexity is still open.
7. **Cross-paper extensions (derived):** Effective-utility Lagrangians extend support invariance to simultaneous independent singles subject to convex decreasing wealth-risk constraints (under KKT regularity). For the **complete parlay menu**, the exact outer-product optimum extends from log utility to all positive CRRA parameters, conditional on positive-cash isolated-event optima.

---

## 1. Primary papers and terminology

All these papers are by **Christopher D. Long**:

- [arXiv:2603.13581 — *Single-Event Multinomial Full Kelly via Implicit State Positions*](https://arxiv.org/abs/2603.13581): original implicit-cash / implicit-state-positions derivation and greedy support selection.
- [arXiv:2603.24064 — *Utility-Invariant Support Selection and Eventwise Decoupling for Simultaneous Independent Multi-Outcome Bets*](https://arxiv.org/abs/2603.24064): the primary paper under repair and extension.
- [arXiv:2603.26620 — *Optimal Parlay Wagering and Whitrow Asymptotics: A State-Price and Implicit-Cash Treatment*](https://arxiv.org/abs/2603.26620): outer-product parlay Kelly formula and singles-only low-edge asymptotics (`O(ε^4)` growth loss, cubic stake correction).
- [arXiv:2604.11577 — *Risk-Constrained Kelly for Mutually Exclusive Outcomes: CRRA Support Invariance and Logarithmic One-Dimensional Calibration*](https://arxiv.org/abs/2604.11577): one-event drawdown-surrogate constraint and support invariance.
- [arXiv:2604.17577 — *Exact Finite-Horizon Quantile Kelly for Repeated Multi-Outcome Events*](https://arxiv.org/abs/2604.17577): finite-horizon quantiles, count-based shadow laws, chamber decompositions; a related future direction, not audited here.

Other relevant prior art to cite/check: Kelly (1956), Rosner (1975), Whitrow (2007), Smoczynski–Miles (monotone utility support), Whelan (multi-outcome Kelly), Busseti–Ryu–Boyd (risk-constrained Kelly), Cover–Thomas (*Elements of Information Theory*, including treatment of subfair horse-race odds). **Do not claim the basic KL variational bound or full-Kelly threshold was newly discovered**; the contribution to develop is the concise elementary shadow/coarsening account and its genuinely new extensions/certificates, if literature search confirms them.

### Model A: single mutually exclusive event

Outcomes `i=1,...,n`, true/subjective law `p_i>0`, `Σp_i=1`, quoted state prices `q_i>0`; paying `x_i` on outcome `i` returns `x_i/q_i` if outcome `i` occurs. Cash `c≥0`:

\[
 c+\sum_i x_i=1,\qquad W_i=c+\frac{x_i}{q_i}>0.
\]

A standard **strict-overround** condition is `Q:=Σq_i>1`; fair price means `Q=1`; underround (cheap full set) means `Q<1`. Log utility maximizes `G(c,x)=Σ_i p_i log W_i`. Keep distinct the **dollar stake** `x_i` and the **terminal-payoff amount** `g_i=x_i/q_i`.

### Model B: independent events, singles only

Events `l=1,...,m` are independent, with outcomes `i∈{1,...,n_l}`, law `p_li>0` and prices `π_li>0`. Use payoff units `g_li≥0`:

\[
 c+\sum_{l,i}\pi_{li}g_{li}=1,\qquad
 W(X)=c+\sum_l g_{l,X_l}>0,\qquad
 P(X)=\prod_l p_{l,X_l}.
\]

Define `r_li=p_li/π_li`, `Π_l=Σ_i π_li`. A support is `A_l={i:g_li>0}`. **Eventwise support invariance does not say the optimal dollar or payoff stakes are equal to those obtained by optimizing each event alone.** Nor does it assert independence of the joint optimal shadow law.

### Model C: full parlay menu

All partial tickets, including singles and parlays, are tradable, with **multiplicative ticket prices**. A ticket picks zero or one outcome from each event (zero means that event is omitted). Dollar allocations across tickets sum to one, including the all-cash ticket. This is a different feasible set from singles only; do not transfer conclusions between them without proof.

---

## 2. Audit and mandatory repairs for arXiv:2603.24064

### R1. Restricted-support first-order conditions are not unrestricted KKT inequalities

In Proposition 2, a portfolio is assumed optimal **subject to an imposed support restriction**. On active variables one has, for `c>0`,

\[
 \lambda=\mathbb E[U'(W)],\qquad
 p_{li}\mathbb E_{-l}[U'(R_l+g_{li})]=\lambda\pi_{li}
 \quad (i\in A_l),
\]

with `R_l=c+Σ_{k≠l}g_{k,X_k}`. But the inactive inequality

\[
 p_{lj}K_l\le\lambda\pi_{lj},\qquad
 K_l=\mathbb E_{-l}[U'(R_l)],\quad j\notin A_l,
\]

**does not follow** unless the solution is globally optimal (or locally optimal against introducing that previously forbidden wager). A valid budget-feasible variation adds an inactive payoff wager and compensates by reducing cash by `π_lj ε`; increasing `g_lj` without adjusting budget is not a feasible direction.

Explicit counterexample: one event, `p=(.5,.3,.2)`, `π=(.1,.2,1)`, `U=log`; restrict wagers to outcome 2. Then `c=.875`, `g_2=.625`, `λ=1`, but outcome 1 has marginal benefit `.5/.875≈.5714 > .1=λπ_1`. Restricted optimum ≠ global optimum.

**Fix:** separate **restricted-support stationarity** from **unrestricted reduced-cost inequalities**; use the latter only in the global support theorem.

### R2. Keep the undivided threshold identity in degenerate cases

Let `P_l,A=Σ_{i∈A_l}p_li`, `Q_l,A=Σ_{i∈A_l}π_li`. Summing active stationarity equations and subtracting cash stationarity gives

\[
 \boxed{\lambda(1-Q_{l,A})=(1-P_{l,A})K_l.}\tag{2.1}
\]

The quotient `λ/K_l=(1-P_l,A)/(1-Q_l,A)` is meaningful only if `Q_l,A<1`. A fully supported **fair-price** event can have `P_l,A=Q_l,A=1`, giving `0/0`. State the identity first and specify hypotheses for division.

### R3. Repair the concavity argument

`U` strictly concave and `W` affine implies the objective is concave in portfolios, but it need not be **strictly concave in portfolio coordinates**: different cash/wager vectors can replicate identical state wealth (especially fair-price complete sets). Prove uniqueness of **terminal wealth** by strict concavity, then prove **portfolio uniqueness** separately under suitable pricing or canonicalization conditions.

### R4. Distinguish existence from conditional optimality

The manuscript's general `U∈C^1`, `U'>0`, strictly concave class on `(0,∞)` does not itself ensure maximizer attainment because `W>0` is an open boundary condition. For example a utility with bounded derivative at zero can favor a boundary portfolio that leaves one state with `W=0`; the admissible supremum then need not be attained.

A convenient sufficient hypothesis is **Inada at zero**, `U'(0+)=∞`: extend utility upper-semicontinuously to the compact closed budget simplex, and rule out a zero-wealth maximizer by perturbing toward all cash. Alternatively keep all structural theorems explicitly **conditional on an admissible maximizer**. For inverse-power wealth-risk constraints, positivity is often automatic (see §5).

### R5. State cash and threshold ties correctly

At an optimum under strict overround `Π_l>1` for each event, **not every outcome of any event can be wagered on**: subtracting `ε` from every outcome payoff in event `l` and adding `εΠ_l` to cash improves wealth by the strictly positive constant `ε(Π_l−1)`. Since each event has some inactive outcome, positivity in all product states forces `c>0`. No generic “no threshold ties” assumption is required for uniqueness: a ratio equal to threshold is simply inactive.

In a fair-price event, shifting a common payoff between its full set of outcomes and cash preserves both cost and wealth. Thus portfolio support can vary even at fixed utility. Example `p=(.8,.2)`, `π=(.5,.5)`, log-optimal wealth `(1.6,.4)` is realized by both `(c,g_1,g_2)=(.4,1.2,0)` and `(.2,1.4,.2)`.

### R6. Bibliographic and editorial recommendations

- Complete Smoczynski–Miles bibliographic information and cite the published Whelan article rather than an earlier working version where appropriate.
- Move the fundamental undivided identity before the quotient/prefix algorithm.
- Make the strict-overround theorem self-contained by proving cash positivity and uniqueness.
- Use **different symbols** for dollar stakes, payoff units, probability masses, state prices, and the budget multiplier. Denote the risk-constraint exponent by `κ` and CRRA parameter by `γ`, reserving `λ` for KKT multipliers.

---

## 3. Strengthened eventwise support geometry

### 3.1 Strict-overround theorem (derived)

Suppose all event books satisfy `Π_l>1` and an admissible optimizer exists for a differentiable, strictly increasing, strictly concave utility. Then:

1. Each event has at least one zero wager at every optimum (all-outcome position is strictly dominated by cash).
2. The optimal cash `c>0`, because otherwise a product-state with one zero wager in each event would have zero wealth.
3. Strict concavity gives unique optimal terminal wealth. If two portfolios produce that same wealth, their wager differences are eventwise constants, from comparing product-states differing in one coordinate. Each optimum has a zero wager in every event, so all those constants vanish. **The entire optimal portfolio is unique.**
4. The global inactive KKT conditions and (2.1) give a utility-independent eventwise support threshold.

With `A_l={i:g_li>0}`,

\[
 \theta_l:=\frac{\lambda}{K_l}
 =\frac{1-P_{l,A}}{1-Q_{l,A}},\qquad
 \boxed{A_l=\{i:r_{li}>\theta_l\}.}\tag{3.1}
\]

In particular `P_l,A<1`, `Q_l,A<1`. Equality at `r_li=θ_l` means **zero wager**. For a fixed sorted ratio list, support is a prefix with no ambiguity at ties.

### 3.2 Scalar normalization: support without utility optimization

For each event solve

\[
 \boxed{F_l(\theta_l):=
 \sum_i\min\!\left(\pi_{li},\frac{p_{li}}{\theta_l}\right)=1.}\tag{3.2}
\]

Under `Π_l>1`, this has a **unique** root `θ_l∈(0,1]` because `F_l(0+)=Π_l>1`, `F_l(1)≤1`, and the function is strictly decreasing once below its initial plateau. The active set is `r_li>θ_l`. Derivation: `(1-P_A)=θ(1-Q_A)` is equivalent to `Σ_i min(p_i, θπ_i)=θ`.

**Key identification:** `θ_l` is the **isolated-event log-optimal cash fraction**, but it is **not generally the actual cash `c` of the simultaneous portfolio**. The isolated optimization supplies the *support*, not the simultaneous *stake amounts*.

For efficient implementation, sort the ratios once (`O(n_l log n_l)`), then scan candidate prefixes, or solve (3.2) by a monotone scalar root finder; the threshold is exactly computable as `(1-P_k)/(1-Q_k)` on a consistent prefix.

### 3.3 Canonical extension to underround and fair-price markets (derived)

Define the cheapest constant-payoff price

\[
 \boxed{\rho=\min\{1,\Pi_1,\ldots,\Pi_m\}.}\tag{3.3}
\]

Any feasible portfolio has a unique **canonical statewise representation**

\[
 W(X)=b+\sum_l h_{l,X_l},\qquad b=\min_X W(X)>0,
 \quad h_{li}\ge0,\quad \min_i h_{li}=0.
\]

Given original `c,g`, let `a_l=min_i g_li`, `h_li=g_li−a_l`, `b=c+Σ_l a_l`. Its cost satisfies

\[
 \rho b+\sum_{li}\pi_{li}h_{li}
 \le c+\sum_l \Pi_l a_l+\sum_{li}\pi_{li}h_{li}=1.
\]

If strict inequality held for an optimal portfolio, savings could purchase more constant payoff, improving every state. Hence every optimum has the **canonical budget equality**

\[
 \boxed{\rho b+\sum_{li}\pi_{li}h_{li}=1.}\tag{3.4}
\]

The equivalent canonical optimization treats `b` as a priced all-state payoff at price `ρ`. Cash stationarity becomes `λρ=E U'(W)`; subtracting active equations gives

\[
 \boxed{\lambda(\rho-Q_{l,A})=(1-P_{l,A})K_l.}\tag{3.5}
\]

Each canonical event support satisfies `h_li>0 iff r_li>θ_l`, with

\[
 \boxed{
 \theta_l=
 \begin{cases}
 \text{unique positive root of }\displaystyle\sum_i\min(\pi_{li},p_{li}/\theta_l)=\rho,&\Pi_l>\rho,\\
 \displaystyle\min_i r_{li},&\Pi_l=\rho.
 \end{cases}}\tag{3.6}
\]

For `Π_l=ρ`, the normalization equation has a plateau of roots, so **the smallest ratio**, not an arbitrary normalization root, selects the canonical support. Proof: the threshold is a price-weighted average of all inactive ratios, which themselves are ≤ threshold, forcing equality.

Unique optimal **canonical representation** follows from strict concavity of terminal wealth and the zero-minimum normalization in each event. The original optimal **wager vector** need not be unique: the baseline `b` may be distributed among any cheapest sources (ordinary cash if `ρ=1`, and events with `Π_l=ρ`). Those distributions form a simplex. Original allocation is unique exactly when there is only **one** cheapest baseline source. With a unique cheapest underround event, every outcome of that event is staked, ordinary cash is zero, and the other event supports remain utility-invariant.

**Example:** `p_1=(.75,.25)`, `π_1=(.35,.45)` (`Π_1=.8`); `p_2=(.65,.35)`, `π_2=(.50,.70)` (`Π_2=1.2`). Then `ρ=.8`, `θ_1=min(.75/.35,.25/.45)=5/9`, and `θ_2=7/6` from `.50+.35/θ_2=.8`. Canonical top-ups occupy outcome 1 of each event. The unique original allocation uses the first underround event to finance the baseline: `c=0`, both original wagers on event 1 are positive, and only outcome 1 is wagered on in event 2 (whenever an admissible optimum exists).

### 3.4 Other consequences (derived)

**Stake ranking:** Let `F_l(t)=E_{-l}[U'(R_l+t)]`, strictly decreasing. Active first-order conditions imply `F_l(g_li)=λ/r_li`. Therefore `r_li>r_lj` implies `g_li≥g_lj`, strictly when the smaller-ratio wager is positive. The same conclusion holds for canonical top-ups in the `ρ` formulation.

**Absolute-risk-aversion brackets:** If `0<α≤−U''/U'≤β` throughout the attained wealth range, then for any positive canonical top-up,

\[
 \boxed{\frac1\beta\log(r_{li}/\theta_l)
 \le h_{li}^*\le
 \frac1\alpha\log(r_{li}/\theta_l).}\tag{3.7}
\]

**Polyhedral support stability:** For a fixed price vector and support `A`, `(ρ-Q_A)p_i−π_i(1-P_A)` is linear in `p`. Strictly positive inequalities characterize active outcomes; nonpositive inequalities characterize inactive outcomes. The probability simplex decomposes into polyhedral support cells, giving an elementary sensitivity/robustness framework.

**Weaker than full independence:** The continuation argument only needs the **conditional law of background wealth** `R_l` to be the same across outcomes of event `l`; arbitrary correlation need not satisfy this, and the condition may depend on the optimizer. An independent additive endowment can be absorbed into `R_l` without altering the thresholds. A broad correlated-event invariance theorem remains **open**.

---

## 4. Existence and utility-family consequences

### 4.1 An Inada existence condition (derived)

For strictly increasing, strictly concave `U∈C^1(0,∞)` with `U'(0+)=∞`, the finite closed budget simplex is compact and every zero-wealth candidate can be improved by mixing in a positive amount of the all-cash portfolio. Thus an admissible optimum exists. Under strict overround its portfolio and support are unique. Under arbitrary prices a canonical optimizer exists and is unique (though representations via cheapest baseline sources can vary).

### 4.2 Exact CARA formula (derived)

For `U(w)=−exp(−a w)` (`a>0`), the canonical stationarity equations invert explicitly:

\[
 \boxed{h_{li}^*=\frac1a\big[\log(r_{li}/\theta_l)\big]_+,}\tag{4.1}
\]

with `θ_l` from (3.6). Put

\[
 H=\sum_{li}\pi_{li}\big[\log(r_{li}/\theta_l)\big]_+.
\]

Then the canonical baseline is

\[
 \boxed{b^*=\frac{1-H/a}{\rho}.}\tag{4.2}
\]

An admissible CARA optimum exists **iff `a>H`**: if `a>H`, (4.1)–(4.2) satisfy KKT and are feasible; if `a≤H`, any admissible optimum would have to satisfy these equations but yield `b≤0`. Thus CARA has **full eventwise decoupling of canonical stake amounts**, not merely supports, wherever an admissible optimum exists. Beware: if the strict-positivity condition `W>0` is replaced by a closed boundary and utility is extended there, a boundary optimum can exist even when `a≤H`.

### 4.3 Simultaneous risk constraints (conditional derived theorem)

Maximize `E U(W)` subject to the singles-only budget and constraints

\[
 \mathbb E[\psi_j(W)]\le B_j,
 \quad j=1,\dots,s,
\]

where each `ψ_j` is differentiable, convex, and nonincreasing. At a saddle/KKT optimum with multipliers `η_j≥0`, the effective utility

\[
 V_\eta(w)=U(w)-\sum_j\eta_j\psi_j(w)
\]

is still strictly increasing and strictly concave. Therefore the *same canonical eventwise support* follows from §3, **provided a maximizer and valid KKT multipliers exist**. This extends the single-event risk-constrained support result of [2604.11577](https://arxiv.org/abs/2604.11577) to independent simultaneous singles, multiple penalties, and broader utility families. **Do not omit constraint qualification;** the existence of multipliers can fail in degenerate feasible sets.

For the drawdown-surrogate `ψ(w)=w^{−κ}` (`κ>0`), `E W^{−κ}≤B` with all product-state probabilities `P(ω)>0` yields statewise lower bounds

\[
 \boxed{W(\omega)\ge[P(\omega)/B]^{1/\kappa}.}\tag{4.3}
\]

Thus the risk constraint itself excludes the zero-wealth boundary and yields existence whenever the constrained feasible set is nonempty and the objective is continuous on its compact closure. For `B=1`, all cash is feasible; however **all-cash feasibility is not automatically strict Slater feasibility**, so dual regularity must still be checked.

### 4.4 Full-parlay CRRA outer-product theorem (derived extension)

For multiplicatively priced complete parlay menus and independent events, take positive CRRA parameter `γ` with `U'_γ(w)=w^{−γ}`. Suppose every isolated one-event CRRA optimum exists and has **positive cash** `c_l^*>0`. Let `s_{li}^*` be its dollar stakes (`c_l^*+Σ_i s_{li}^*=1`) and `F_l(i)=c_l^*+s_{li}^*/π_{li}`.

For a ticket `t` specifying some legs and omitting others, allocate

\[
 \boxed{x_t^*=\prod_{l:t_l=0}c_l^*\prod_{l:t_l\ne0}s_{l,t_l}^*.}\tag{4.4}
\]

Then `Σ_t x_t^*=1`, and wealth factorizes as `W^*(X)=∏_l F_l(X_l)`. For any ticket, independence and `U'_γ(∏F_l)=∏F_l^{−γ}` give a **product** of the isolated-event marginal-utility/KKT factors. Each factor is ≤ its isolated cash multiplier, with equality on positive stakes. Therefore the global parlay KKT system is satisfied and, by concavity, the outer product is optimal. This generalizes the **log-only** exact parlay theorem in [2603.26620](https://arxiv.org/abs/2603.26620) to every `γ>0` under the stated conditions. Optimal **terminal wealth** is unique; the ticket representation need not be.

The factorized ticket's support consists exactly of parlays whose specified legs are all in the corresponding isolated active sets. Since these sets are utility-invariant in strict overround, so is the active ticket support **of this factorized optimum**. Forbid parlays, and the factorization generally fails.

**Rigidity question:** If a utility always permits multiplicative outer-product optimality for arbitrary independent events and multiplicative ticket prices, must its marginal utility be a power law (CRRA)? The multiplicative functional equation suggests so, but the *necessity from universal optimality* is not proved here.

---

## 5. Information-theoretic reformulation of implicit full Kelly

This is the most promising conceptual simplification of [2603.13581](https://arxiv.org/abs/2603.13581). All formulas in §§5–6 concern **log utility** unless explicitly stated otherwise.

### 5.1 Shadow fair law in the single-event strict-overround market

Assume `p_i,q_i>0`, `Σp_i=1`, `Σq_i>1`. There is a unique `c^*∈(0,1]` solving

\[
 \boxed{\sum_i\min\left(q_i,\frac{p_i}{c^*}\right)=1.}\tag{5.1}
\]

Define

\[
 \boxed{s_i^*=\min(q_i,p_i/c^*),\quad
 x_i^*=(p_i-c^*q_i)_+,\quad
 W_i^*=\frac{p_i}{s_i^*}=\max(c^*,p_i/q_i).}\tag{5.2}
\]

The identity

\[
 \boxed{P=c^* S^*+X^*}\tag{5.3}
\]

holds componentwise, where `X^*=(x_i^*)` is a **subprobability vector of explicit dollar wagers**, total mass `1−c^*`. The shadow `S^*` is a **probability vector** (`Σs_i^*=1`), satisfying `s_i^*≤q_i`. On funded outcomes `A={i:p_i>c^*q_i}`, `s_i^*=q_i`; on inactive `B=A^c`, `s_i^*=p_i/c^*`.

Interpretation: **cash** has implicit positions `c q_i` in the original market; the decomposition (5.3) expresses an equivalent payoff in a **shadow fair market**. Do **not** confuse these two vectors of implicit positions: actual-market implicit cash positions are `c q_i`, while the shadow-law baseline is `c s_i^*`.

### 5.2 KL duality without differentiation

For any fair shadow probability vector `S` satisfying `0<s_i≤q_i` and `Σs_i=1`, any feasible `(c,x)` has

\[
 \sum_i s_i W_i=c+\sum_i x_i\frac{s_i}{q_i}\le1.
\]

Jensen/Gibbs therefore gives

\[
 \begin{aligned}
 G(c,x)&=\sum_i p_i\log W_i\\
 &=D(P\|S)+\sum_i p_i\log\frac{s_iW_i}{p_i}\\
 &\le D(P\|S)+\log\sum_i s_iW_i\\
 &\le D(P\|S).
 \end{aligned}
\]

Equality holds at `(c^*,x^*,S^*)` since `s_i^* W_i^*=p_i` and all funded outcomes saturate `s_i^*=q_i`. Thus

\[
 \boxed{\max_{c,x} \mathbb E_P\log W
 =\min_{S:\,\sum S=1,\,0<S\le q}D_{\rm KL}(P\|S)
 =D_{\rm KL}(P\|S^*).}\tag{5.4}
\]

This is a **reverse KL projection** (minimize divergence with `P` in the first argument over the feasible shadow-price law in the second). The optimal primal and shadow are uniquely determined in strict overround. The elementary presentation needs only weighted Jensen/Gibbs, not KKT or differentiation.

**Novelty caution:** Kelly's connection to information theory, general fair-market KL optimality and entropy variational methods predate this research. The point to evaluate for novelty is the *elementary capped-shadow construction plus coarsening, sufficiency, and quantitative identities in overround form*.

### 5.3 Coarsened KL identity and sufficiency

Let `A={i:x_i^*>0}`, `B=A^c`, `P_B=Σ_{B}p_i`, `Q_A=Σ_Aq_i`. Strict overround ensures `B` is nonempty and `Q_A<1`, and

\[
 c^*=\frac{P_B}{1-Q_A},\qquad
 S^*=(q_i)_{i\in A}\oplus\left(\frac{p_j}{c^*}\right)_{j\in B}.
\]

For inactive outcomes, `P(.|B)=S^*(.|B)` **exactly**. By the KL chain rule/data-processing equality, the inactive states can be replaced by a single symbol `⊥` with no KL loss:

\[
 \boxed{G^*=D_{\rm KL}(P^A\|Q^A),}\tag{5.5}
\]

where

\[
 P^A=(p_i)_{i\in A}\oplus P_B,
 \qquad Q^A=(q_i)_{i\in A}\oplus (1-Q_A).
\]

**Important:** the last component of `Q^A` is **`1−Q_A`**, not the bookmaker's sum `Σ_{B}q_i`, which in an overround market would typically make the total price exceed one. The coarsening is into a *shadow fair market*, not a literal merger of quoted bookmaker states.

For **any proposed support `T`** with `Q_T<1`, a portfolio funded only on `T` has `c+Σ_{i∈T}x_i=1` and a probability vector

\[
 Z=(z_i)_{i\in T}\oplus z_\perp,\quad
 z_i=x_i+cq_i,\quad z_\perp=c(1-Q_T).
\]

Define `P^T=(p_i)_{T}⊕P_{T^c}` and `Q^T=(q_i)_{T}⊕(1−Q_T)`. The **exact fixed-support identity** is

\[
 \boxed{G(c,x)=D(P^T\|Q^T)-D(P^T\|Z).}\tag{5.6}
\]

The first term is a **fixed fair-market benchmark**, the second is its KL regret. But **not every probability vector `Z` is achievable**. Cash/nonnegative wagers require

\[
 \boxed{z_i\ge \frac{q_i z_\perp}{1-Q_T}\quad (i\in T).}\tag{5.7}
\]

The unconstrained fair optimum `Z=P^T` is attainable iff `p_i≥q_i P_{T^c}/(1−Q_T)` for every `i∈T`, in which case `c_T=P_{T^c}/(1−Q_T)` and `x_i=p_i−c_Tq_i`. Do not represent the coarsened problem as completely unconstrained fair betting without (5.7).

### 5.4 Quantitative projection and Pinsker stability

For any feasible shadow probability vector `S≤q`, use `P=c^*S^*+X^*` to obtain an **exact identity**

\[
 \boxed{
 D(P\|S)-D(P\|S^*)
 =c^*D(S^*\|S)
 +\sum_{i\in A}x_i^*\log\frac{q_i}{s_i}.
 }\tag{5.8}
\]

Every term on the right is nonnegative because `s_i≤q_i` and `x_i^*>0` only where `s_i^*=q_i`. Therefore

\[
 \boxed{D(P\|S)-G^*\ge c^*D(S^*\|S)
 \ge\frac{c^*}{2}\|S-S^*\|_1^2.}\tag{5.9}
\]

(The second inequality is natural-log Pinsker.) This certifies **stability of the shadow measure** under small dual suboptimality. If cash `c^*` becomes small, the constant degenerates, as expected near full-investment boundaries.

### 5.5 Exact optimality gap: allocation, coarsening and pricing loss

Let `W` be any feasible wealth vector, and let `S^*` be the optimal shadow. Define

\[
 m(W)=\sum_i s_i^*W_i\le1,\qquad
 R_i(W)=\frac{s_i^*W_i}{m(W)}.
\]

Then `R(W)` is a probability vector and an exact identity gives

\[
 \boxed{G^*-G(W)=D(P\|R(W))-\log m(W).}\tag{5.10}
\]

There are **two nonnegative losses**: distributional mismatch and unused shadow purchasing capacity (pricing loss). Coarsen at the optimal active/inactive partition `A|B`; writing `\bar R` for the corresponding coarsening of `R`, the KL chain rule yields the finer **three-term decomposition**

\[
 \boxed{
 G^*-G(W)
 =D(P^A\|\bar R)
 +P_B D\big(P(\cdot|B)\|R(\cdot|B)\big)
 -\log m(W).
 }\tag{5.11}
\]

When a candidate portfolio wagers **only on optimal active outcomes** `A`, then `m(W)=1` (all funded ticket shadow prices are tight) and wealth is constant on `B`, so the latter two terms vanish. Hence **fixed-correct-support regret is a pure coarsened KL divergence**:

\[
 G^*-G(W)=D(P^A\|Z(W)),
\]

with the feasible coarsened wealth-mass vector `Z` in §5.3. In particular, KL provides an exact scalar performance metric for approximate stake allocation.

### 5.6 General payoff-set entropy dual: master theorem

On a finite state space `Ω`, with `P(ω)>0`, suppose a menu of nonnegative payoff vectors `a_j(ω)` is available at **unit dollar cost**, including cash `a_0(ω)=1`. Dollar portfolio weights `x_j≥0`, `Σ_j x_j=1` generate `W_x(ω)=Σ_j x_j a_j(ω)>0`.

Define the **shadow-price cone slice**

\[
 \mathcal S=\left\{s_\omega>0:
 \sum_\omega s_\omega\le1,\quad
 \sum_\omega s_\omega a_j(\omega)\le1\ \text{for every ticket }j
 \right\}.
\]

The cash option is the constraint `Σs≤1`, not necessarily equality. For every `S∈\mathcal S` and portfolio `x`, the same Jensen argument gives `G(x)≤D(P||S)`, where `D(P||S)=ΣP\log(P/s)` is well-defined for a **positive subprobability** `S`. Because all cash is available, the log optimum exists and has finite positive state wealth. KKT/homogeneity gives the candidate

\[
 \boxed{s^*_\omega=\frac{P(\omega)}{W^*(\omega)},}\tag{5.12}
\]

which obeys every shadow constraint (`E_P[a_j/W^*]≤1`), with equality for every funded ticket. Consequently

\[
 \boxed{
 \max_x \mathbb E_P\log W_x
 =\min_{s\in\mathcal S} D(P\|s).
 }\tag{5.13}
\]

A positive cash position implies `Σs^*=1`; without positive cash (e.g. an underround market), `Σs^*` may be **strictly less than one**. Thus **do not impose shadow normalization `Σs=1` in the arbitrary-price master theorem**. The single-event strict-overround theorem is the special normalized case.

One may view the dual as a **reverse-KL projection onto payoff-price inequalities**. Coarsening according to level sets where `W^*` is constant is sufficient: on any such block, `P(ω)/s^*_ω=W^*(ω)` is constant, and the KL chain rule has zero conditional term (when appropriately normalized, or using the analogous finite-measure identity).

---

## 6. Multiple independent multinomial singles-only: information geometry and computation

### 6.1 Exact joint shadow KL dual (derived)

For the independent product law `P(ω)=∏_l p_{l,ω_l}`, cash and **singles-only** payoff menu,

\[
 a_0(\omega)=1,
 \qquad a_{li}(\omega)=\frac{{\bf1}_{\{\omega_l=i\}}}{\pi_{li}}.
\]

The dual feasible set consists of positive joint subprobabilities `S` satisfying

\[
 \sum_\omega S(\omega)\le1,
 \qquad S_l(i):=\sum_{\omega:\,\omega_l=i}S(\omega)\le\pi_{li}.
\]

Therefore

\[
 \boxed{G^*_{\rm singles}
 =\min_{S:\,S_l(i)\le\pi_{li},\,\sum S\le1}
 D(P_{\rm product}\|S).}\tag{6.1}
\]

At the log optimum, `S^*(ω)=P(ω)/W^*(ω)`, where `W^*(ω)=c^*+Σ_l g^*_{l,ω_l}`. In **strict overround**, `c^*>0` and `ΣS^*=1`. Active singles satisfy the **tight marginal constraint** `S_l^*(i)=π_li`.

**Critical conceptual point:** `P` is a product law, but the optimal singles-only `S^*=P/W^*` is **generally not a product law**. The additive denominator couples events. The capped-marginal reverse-KL projection does not ordinarily decompose into independent marginal projections. The eventwise support theorem and the global KL dual are compatible: **support constraints decouple, shadow correlations and stake sizes do not**.

### 6.2 Why the complete parlay market is different

For every parlay ticket `t` with specified legs, the dual includes

\[
 S\{\omega:\omega_l=t_l\text{ for each specified leg}\}
 \le\prod_{l:t_l\ne0}\pi_{l,t_l}.
\]

Under positive-cash isolated-event Kelly, each event has a shadow fair law `S_l^*`. The product `S_{\rm par}^*=\bigotimes_l S_l^*` obeys all parlay price inequalities and gives

\[
 D(P_{\rm product}\|S_{\rm par}^*)=
 \sum_l D(P_l\|S_l^*).
\]

The feasible outer-product **primal** portfolio attains the same value, so the full-parlay optimum tensorizes:

\[
 \boxed{G^*_{\rm par}=\sum_l G_l^*.}\tag{6.2}
\]

Forbidding parlays imposes a much smaller primal payoff span and generally causes strictly smaller growth. The singles-only/full-parlay gap is a **difference of two KL projection values**, not a claim that singles-only shadows tensorize.

A promising interpretation is an information-geometric **interaction cost**: the additive payoff family cannot realize all product-state cross terms in the multiplicatively factorized optimal wealth. In the low-edge regime [2603.26620] proves growth loss of order `O(ε^4)` and a cubic stake correction. A candidate leading quartic interaction expression involving pairwise second moments was discussed, but its exact coefficient and hypotheses need a fresh derivation and numerical test; **do not cite an unverified constant**.

### 6.3 Laplace-transform separation (established computation idea; complexity claims pending)

Write `F_l(t)=Σ_i p_li exp(−t g_li)`. For `c>0`, the Frullani/Laplace representation gives

\[
 \boxed{
 \mathbb E\log W
 =\int_0^\infty
 \frac{e^{-t}-e^{-ct}\prod_l F_l(t)}{t}\,dt.
 }\tag{6.3}
\]

The common reciprocal moment and every coordinate derivative separate:

\[
 \mathbb E\frac1W=
 \int_0^\infty e^{-ct}\prod_l F_l(t)\,dt,
\]

\[
 \frac{\partial G}{\partial g_{li}}\bigg|_c
 =p_{li}\int_0^\infty
 e^{-t(c+g_{li})}\prod_{k\ne l}F_k(t)\,dt.
 \tag{6.4}
\]

The budget constraint changes `c` when a wager increases, so the **feasible** gradient is

\[
 \boxed{
 \frac{dG}{dg_{li}}
 =p_{li}\mathbb E_{-l}[1/(R_l+g_{li})]
 -\pi_{li}\mathbb E[1/W].
 }\tag{6.5}
\]

For Hessian-vector products, use the identity `1/W²=∫_0^∞ t e^{−tW}dt` and tilted one-event moments. Along a budget-feasible perturbation `δg` with `δc=−Σπ_li δg_li`, define

\[
 M_l(t)=\sum_i p_{li}e^{-tg_{li}},\quad
 B_l(t)=\sum_i p_{li}e^{-tg_{li}}\delta g_{li},\quad
 C_l(t)=\sum_i p_{li}e^{-tg_{li}}(\delta g_{li})^2.
\]

Then the negative second directional derivative is

\[
 \boxed{
 -\delta^2G
 =\int_0^\infty t e^{-ct}\prod_lM_l(t)
 \left[\left(\delta c+\sum_l\frac{B_l}{M_l}\right)^2
 +\sum_l\left(\frac{C_l}{M_l}-\frac{B_l^2}{M_l^2}\right)\right]dt.
 }\tag{6.6}
\]

For `N=Σ_l n_l` total outcomes and `L` quadrature nodes, computing all `M_l,B_l,C_l` is approximately `O(LN)`, compared with `∏_l n_l` product states. Reuse prefix/suffix products or divide by positive `F_l(t)` for all gradients. **This is an evaluation-cost improvement, not a proved overall solver-complexity theorem**: quadrature error, tails, ill-conditioning, active-set changes, and iteration counts still require analysis.

### 6.4 Total cash / total wager: an exact outer scalar, but not yet a magic closed form

Fix cash `c∈(0,1)`; maximize log growth over `g≥0` with `Σπ_li g_li=1−c`. Let `μ(c)` be the associated **dollar-budget multiplier**, so active ticket marginal derivatives equal `μ(c)`. The envelope derivative is

\[
 \frac{dV}{dc}=\mathbb E[1/W]-\mu(c).
\]

Homogeneity gives `c E[1/W]+(1−c) μ(c)=1`. For `c>0`, interior optimality is therefore equivalent to

\[
 \boxed{\mu(c^*)=1\quad\text{and}\quad\mathbb E[1/W^*]=1.}\tag{6.7}
\]

Thus one **can** formulate an outer one-dimensional search over cash (or total dollar wager `1−c`), but **each evaluation requires solving the coupled fixed-cash inner optimization**. Knowing the total wager does not automatically give all individual wagers in the general multinomial singles-only model. The desired improvement is a cheap eventwise **response oracle** conditioned on one or a few scalar dual parameters.

### 6.5 Special algebraic scalar reductions (derived in prior discussion; verify branches)

**Two binary events, one active outcome each.** Write the active-state probabilities `p_1,p_2`, corresponding state prices `q_1,q_2`, and terminal-payoff wagers `g_1,g_2`. Let `θ_l=(1−p_l)/(1−q_l)` (assuming the complementary outcome is inactive). At a positive-cash log optimum, `λ=1`, and the eventwise continuation equations give

\[
 g_1(c)=\frac{p_1\theta_2 c}{c-(1-p_1)\theta_2}-c,
 \qquad
 g_2(c)=\frac{p_2\theta_1 c}{c-(1-p_2)\theta_1}-c.
 \tag{6.8}
\]

Substitution into `c+q_1g_1+q_2g_2=1` yields, after clearing denominators, a **polynomial of degree at most three** in `c`. Keep only roots satisfying `c>0`, `g_i>0`, denominator positivity, the assumed inactive inequalities and the global budget. Polynomial roots alone are not sufficient. (Here `q_l` is the price of the **single active outcome**, not the event's total price.)

**Identical `m` binary events with only one common active leg.** Symmetry and uniqueness give a common payoff wager `g=(1−c)/(mq)`. The continuation equation becomes

\[
 \boxed{
 \sum_{k=0}^{m-1}{m-1\choose k}
 \frac{p^k(1-p)^{m-1-k}}
 {c+k(1-c)/(mq)}
 =\frac{1-q}{1-p}.
 }\tag{6.9}
\]

Clearing denominators produces a polynomial of degree **at most `m`**, with the same feasibility/active-set checks. Thus a high-dimensional symmetric portfolio is exactly reducible to one scalar polynomial solve.

**Two multinomial events with one event containing a single active outcome:** a scalar cash reduction with explicit recovery was outlined in earlier work. **Re-derive and independently test its exact formulas before citing as a theorem**; the general multinomial case is still a coupled system of inverse-Stieltjes transforms, not a general cash-only formula.

### 6.6 General optimization certificates and monotone updates

For an arbitrary finite payoff menu `a_j(ω)`, candidate weights `x_j` and positive wealth `W_x`, define marginal performance ratios

\[
 v_j(x)=\mathbb E_P\frac{a_j}{W_x},\qquad
 L(x)=\max_j v_j(x).
\]

Since `Σ_j x_jv_j=1`, `L≥1`. Concavity of log/Jensen gives a **certified additive growth gap**

\[
 \boxed{0\le G^*-G(x)\le\log L(x).}\tag{6.10}
\]

At optimality `L=1`; conversely `L=1` is a global optimality certificate. This remains useful when the exact optimum or Hessian cannot be computed.

The multiplicative update

\[
 \boxed{x_j^+=x_j v_j(x)}\tag{6.11}
\]

is budget preserving (`Σ x^+=1`) and obeys the information-monotonicity bound

\[
 \boxed{G(x^+)-G(x)\ge D_{\rm KL}(x^+\|x).}\tag{6.12}
\]

But zero weights remain zero: **initialize every potentially active ticket positively or combine with active-set expansion**. Also monotonicity **does not imply a uniform fast rate**; close edge ratios and small cash can cause slow convergence.

### 6.7 Experimental algorithm to benchmark next

A practical hybrid that avoids product-state enumeration:

1. Compute exact independent-event supports from (3.2). Drop the excluded bets; retain cash and all selected wagers.
2. Parameterize **dollar** stakes `x_li=π_li g_li`, `x≥0`, `Σ x≤1`, `c=1−Σx` with strict positive cash. Use the known active-set interior for Newton/line search, but permit boundary repair for numerical errors.
3. Evaluate `G`, gradient, and Hessian-vector products via (6.3)–(6.6), with adaptive, rigorously bounded quadrature (tail and near-zero controls).
4. Warm start from a scaled union of the isolated single-event Kelly stakes; use the outer cash scalar condition (6.7), if it measurably reduces solver effort.
5. Certify the result by the exact KKT score `L(x)` and the inequality (6.10). Compare against a direct finite-product-state convex solve on small benchmarks.
6. Benchmark runtime, quadrature nodes, iterations, final optimality gap, scaling with `m`, number of outcomes, smallest cash, and threshold near-ties. The target is a **complexity proof** as well as practical speed.

**Potential alternative:** solve the marginal-cap reverse-KL dual (6.1) without storing its exponentially large shadow array, using a factorized implicit representation and separation oracles. We have no proven globally superior algorithm yet.

---

## 7. Generalizations and unanswered conjectures

### 7.1 Information-theoretic geometry and other utilities

- **General utility shadow density:** In strict overround with positive cash, KKT defines `S^U(ω)=P(ω)U'(W^*(ω))/λ`, where `λ=E U'(W^*)`. It is a probability law with `S^U_l(i)≤π_li`, equality for active wagers. This is a useful common geometry, but `S^U` is **not generally a KL minimizer**. In the cheapest-baseline canonical formulation, `E U'/λ=ρ`, so `S^U` is instead a **subprobability of total mass `ρ`**; do not inadvertently normalize away the pricing information.
- **CRRA/Rényi extension:** Explore dual objectives based on power divergences or conjugate-utility functionals. Determine exact normalization, restrictions, and equality cases before claiming a Rényi analogue of the log-KL identity.
- **Sufficiency/data processing:** Any partition on which the likelihood ratio `P/S^*` is constant permits exact KL coarsening. Classify partitions induced by payoff algebra, inactive states, or equality of optimal wealth and quantify approximate sufficiency when wealth is nearly constant.
- **Quantitative dual stability:** Seek sharp constants beyond (5.9), stability of primal stakes and support under price/probability perturbations, and estimates near cash `c^*→0`.
- **Sequential / correlated / continuous states:** Replace independence with identifiable conditional sufficiency; extend to compact outcome spaces using Radon–Nikodym densities and convex-measure duality. Make integrability and positivity assumptions explicit.
- **Laminar/overlapping ticket families:** There may be efficient hierarchical threshold recursions when wagers form a laminar set system. A tree-like proposed recursion was discussed, but its exact proof, normalization and complexity should be independently completed. General overlapping event sets appear to require more complex marginal-cap projections.

### 7.2 Research questions especially worth pursuing

**Q1. Fast general independent singles:** Is there a transform-level inversion yielding each event's stakes from a **single global cash parameter** and inexpensive per-event scalar equations? Current answer: no general proof. Detect a new structural identity beyond routine KKT algebra and Laplace quadrature.

**Q2. Characterize full allocation decoupling:** CARA yields additive (canonical) stake decoupling; CRRA yields multiplicative full-parlay decoupling. Can one prove rigidity/universality classifications under mild regularity?

**Q3. Reverse-KL projection structure:** For product `P` and upper marginal constraints, characterize explicitly how optimal joint shadow dependence is generated by the additive payoff space. Derive non-asymptotic bounds on the singles-to-parlay KL/projection gap, and recover [2603.26620] low-edge order `O(ε^4)` with a rigorous leading coefficient.

**Q4. Strong certified solver:** Can we prove a near-linear (in total outcomes) algorithm up to `polylog(1/ε)` factors, with stability under near-ties and small cash, using Laplace transforms, primal-dual geometry, EM/mirror descent, semismooth Newton, or a hybrid?

**Q5. Robust and constrained support:** Under interval/polyhedral uncertainty in `p`, identify support cells that are stable across all probabilities; extend the effective-utility support theorem to stochastic dynamic risk constraints where they do not simply reduce to convex nonincreasing `ψ(W)`.

**Q6. Broader paper unification:** Which of the quantile shadow laws in [2604.17577](https://arxiv.org/abs/2604.17577) admit a shadow-price **dual** as well as a chamberwise shadow-probability **primal**, and can the exact coarsening principle simplify its chamber/boundary enumeration?

---

## 8. Minimum adversarial audit checklist before publication

- [ ] Explicitly distinguish **portfolio global optimality** from **restricted-support optimality**, and feasible variations from unconstrained coordinate changes.
- [ ] Check all `0/0` cases (`P_A=Q_A=1`), empty active sets, identical ratios, fair-price complete sets, and `ρ=Π_l` root plateaux.
- [ ] Distinguish existence under strict `W>0` from optimization over its closure; do not apply KKT at an unattained supremum.
- [ ] For every theorem state: positivity of `p`, `π`; finite outcome/product space; independence; exact payoff convention; strict vs weak overround; the existence/Slater hypothesis where applicable.
- [ ] Verify canonical/ordinary portfolio uniqueness separately and describe all cheapest-source degeneracies.
- [ ] In the shadow dual, use **subprobabilities** when cash can be zero; in the strict-overround single-event projection, the shadow **is normalized**.
- [ ] Do not confuse bookmaker's inactive price mass `Σ_{B}q_i` with coarsened shadow fair price `1−Q_A`.
- [ ] When coarsening a fixed-support fair market, retain the attainable-`Z` inequalities (5.7).
- [ ] Do not assume the joint singles-only shadow factorizes simply because event probabilities factorize.
- [ ] Distinguish **support invariance** from **stake amount decoupling**, and **singles-only** from **full-parlay** feasible menus.
- [ ] Recheck CARA boundary case `a=H`; verify all polynomial roots against cash, support and KKT inequalities.
- [ ] Verify Laplace quadrature tails/near-zero behavior and show certified objective/gradient error (not just empirical convergence).
- [ ] Benchmark and independently reproduce the claimed low-edge quartic loss coefficient before turning it into a theorem.
- [ ] Audit novelty against Cover–Thomas, early horse-race Kelly literature, generalized KL/Pythagorean projections, portfolio duality, and classical exponential-family/CARA–CRRA separability results.

---

## 9. Suggested division of manuscript updates

**Revise 2603.24064:** Correct R1–R4; prove strict-overround cash positivity and uniqueness; give scalar normalization (3.2); establish fair/underround canonical theorem (3.3)–(3.6); add stake ranking and bounded-absolute-risk-aversion estimates. The dual KL interpretation can be referenced, not necessarily reproduced in full.

**Information-theory companion to 2603.13581:** Present the concise Jensen/Gibbs shadow-KL theorem, exact shadow mixture, coarsening/sufficiency, attainable coarsened fair-market embedding, projection/Pinsker stability, and regret identities. Include the master payoff-set subprobability dual and caution on novelty.

**Update 2603.26620:** Extend outer-product parlay optimality from log to positive CRRA, with clear hypotheses and proof; consider a new theorem expressing the singles/parlay gap as a shadow projection defect and validating its leading low-edge term.

**Update 2604.11577:** State an extension of support invariance to simultaneous independent singles and multiple convex decreasing risk penalties, with careful KKT/Slater assumptions; derive or benchmark numerical scalar calibrations if useful.

**Possible standalone computational paper:** The product-law capped-marginal reverse-KL dual, transform-accelerated primal computation, exact special scalar reductions, fully certified regret upper bounds, and complexity/results benchmarked against Whitrow-style methods.

---

## 10. Instructions to a receiving research AI

1. **Re-derive before extending.** Treat this as a checkpoint, not as an authoritative published proof. The four main research-draft targets are the generalized cheapest-baseline theorem (§3.3), simultaneous risk constraints (§4.3), CRRA parlay factorization (§4.4), and joint shadow dual (§6.1).
2. **Keep the market models separate.** Use a single consistent symbol convention within each proof. Watch especially payoff units `g` versus dollar stakes `x` and the normalized shadow probability versus subprobability.
3. **Identify counterexamples first.** For any proposed strengthening, test binary/two-event markets with fair and underround prices, duplicated ratios, constrained cash, and utility functions finite at zero. Numerically compare independent-event direct product-state solvers against the formula.
4. **Preserve support-independent computation.** Support is already known eventwise: spend new effort on the genuinely coupled **stake amounts**, sharp total-cash reductions, objective/gradient evaluation, and provably fast algorithms.
5. **Test information-theoretic novelty precisely.** General Kelly/KL duality is classical; distinguish exact established background from the novel content of an elementary coarsened and quantitative overround statement.
6. **Produce a formal proof ledger.** For each result track exact hypotheses, statement, derivation, computational tests, known citations, possible counterexamples, and any remaining proof gap.

**One-sentence goal:** Turn the implicit-cash viewpoint, eventwise support invariance, and shadow-KL geometry into a precise unified theory **and** a genuinely fast, certified solution method for simultaneous independent multinomial singles-only Kelly wagers—without confusing explicit support formulas with still-coupled optimal stake amounts.

---

### Source links and version note

The arXiv pages and PDFs were consulted on 2026-10-15. Source papers: [2603.13581](https://arxiv.org/pdf/2603.13581), [2603.24064](https://arxiv.org/pdf/2603.24064), [2603.26620](https://arxiv.org/pdf/2603.26620), [2604.11577](https://arxiv.org/pdf/2604.11577), and contextual [2604.17577](https://arxiv.org/abs/2604.17577). Mathematical extensions labeled “derived” are research notes from the current and earlier conversations; they are not represented as claims already present in the cited source papers.
