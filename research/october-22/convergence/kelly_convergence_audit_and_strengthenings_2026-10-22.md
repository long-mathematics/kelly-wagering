# Kelly information-projection algorithms: audit and stronger convergence theorems

**Christopher D. Long — research working note, 22 October 2026**

This note audits the three October 22 notes on information-projection oracles, support-sensitive convergence, and globally linear fully corrective optimization. It preserves those source files unchanged. It supplies new derivations, not an independently refereed manuscript or a claim of historical priority. The accompanying checks distinguish exact rational identities, high-precision scalar diagnostics, and ordinary floating-point optimization.

## 0. Audit verdict and scope

The principal proofs in the three notes are valid under their explicit hypotheses. In particular, the finite-market shadow dual, score certificate, cash-floor fallback (including its inexact oracle version), midpoint integration error bound, support leakage and screening, conditional Newton theorem, and conditional fully corrective convergence arguments survive the audit.

The important qualifications and improvements are as follows.

1. The exponentially small floor `B^(-1/p_min)` is valid but unnecessary at an exact restricted optimum when cash remains in the restricted menu. There, `E(1/W)<=1` and `W_i>=p_i` hold even if the cash allocation is zero.
2. A finite tight set and a uniquely funded support are not the same. Screening identifies the shadow-tight set; identifying a particular funded representation requires the extra assumptions in the support/Newton note. Duplicates illustrate the distinction.
3. Exact finite outer termination on a finite menu already follows from adding a new column each time and never deleting selected columns. It does not mean that exact nonlinear inner solves have finite rational-arithmetic implementations.
4. The existing fully corrective theorem is conditional and useful, but global linear convergence does not actually require strict complementarity or a unique allocation. A Hoffman error bound in wealth space gives a stronger theorem below.
5. The new rate uses a finite geometric condition number. Its existence does not mean it is uniformly bounded, easily computed, or independent of the market. Small support alone does not guarantee good conditioning.
6. Standard self-concordance cannot be invoked for `-sum p_i log W_i` without checking its normalization. Scaling by `1/p_min` suffices in the finite-state model; unscaled probability weights below one generally fail the standard definition.
7. The inexact theorem in the old note is mathematically conditional on its inner solver, score enclosures and monotone acceptance. Its reference to adaptive tolerances was not a complete implementation/complexity analysis. Section 7 gives an observable residual policy, still separating inner work from outer iterations.
8. The original cash-floor Python file's three fixtures pass. They test two exact certificates and immediate termination at a cash optimum; they are not a performance benchmark of its slow nontrivial rational iteration.
9. The phrase “cash-preserving mixture” in the global-linear note should be “budget-feasible, positive-wealth-preserving mixture.” The cash weight need not be preserved.
10. The tractable-market table is a list of sufficient representations and costs, not an exhaustive classification. In particular, bounded-treewidth probability evaluation does not by itself solve pricing over an arbitrary implicit menu.

The generic linear-convergence conclusion has substantial precedent in Lacoste-Julien–Jaggi, Beck–Shtern, and Zhao. The contributions evaluated here are the transparent Kelly-specific inequalities, improvements in constants, support-dependent specialization, and integration with certified market oracles.

## 1. Setting and conventions

There are finitely many states, probabilities `p_i>0` summing to one, and finitely many unit-cost payoff columns `a_j`. Write the payoff matrix as `A`, with columns `a_j`. Assume

\[
0\le a_j(i)\le B,\qquad B\ge1,\qquad a_0(i)=1.
\]

A portfolio `x` lies in the simplex. Its wealth and growth are

\[
W_x=Ax,\qquad G(x)=\sum_i p_i\log W_x(i).
\]

Only positive-wealth candidates are scored. Let `W*` be the unique optimal wealth and

\[
X^*=\{y\in\Delta_M:Ay=W^*\},\qquad h(x)=G^*-G(x).
\]

No uniqueness of the allocation is assumed. Define

\[
v_j(x)=E_P[a_j/W_x],\quad L(x)=\max_jv_j(x),\quad g(x)=L(x)-1.
\]

Then `sum_j x_j v_j=1` and `h<=log L<=g`. An exact restricted optimum always retains cash as an **available column**, not necessarily a funded one. Full correction means optimization over the selected columns, not just a line search.

We use `||z||_P=(sum_i p_i z_i^2)^(1/2)` and the ordinary allocation `l1` norm. The case in which every feasible wealth is optimal is trivial and can be removed below.

## 2. Exact regret identity and sharper leakage bound

Let

\[
s_i^*=p_i/W_i^*,\qquad \beta_j=\langle s^*,a_j\rangle\le1,
\qquad \phi(u)=u-1-\log u.
\]

For every positive-wealth feasible `x`,

\[
\boxed{h(x)=\sum_jx_j(1-\beta_j)+E_P\phi(W_x/W^*).}\tag{2.1}
\]

Indeed, the first term is `1-E(W_x/W*)`, and the second is `E(W_x/W*)-1-E log(W_x/W*)`.

This unnormalized identity is a particularly short version of the earlier reverse-KL decomposition. If

\[
Z=E_P(W_x/W^*),\qquad Q_i=p_i(W_x(i)/W_i^*)/Z,
\]

then also

\[
h(x)=D_{\rm KL}(P\Vert Q)-\log Z.
\]

If `T*={j:beta_j=1}` and `beta_j<=1-Delta` off `T*`, set `b=sum_{j notin T*}x_j`. The sharper leakage bound is

\[
\boxed{b\le\frac{1-e^{-h(x)}}{\Delta}\le\frac{h(x)}\Delta.}\tag{2.2}
\]

It follows from `h>=-log Z` and `Z<=1-Delta b`. Thus a certificate `h<=d` permits replacing the previous `d/Delta` by `(1-e^{-d})/Delta`.

The earlier combined Euclidean bound remains valid:

\[
\boxed{h(x)\ge\sum_jx_j(1-\beta_j)+\frac{\|W_x-W^*\|_P^2}{2B^2}.}\tag{2.3}
\]

It follows from the lower Hessian bound for negative log growth on feasible positive wealth. These identities do not require positive optimal cash.

## 3. Restricted optimality gives a much better wealth bound

Let `x` be optimal on a selected menu containing cash. The cash directional derivative gives

\[
\boxed{E_P(1/W_x)\le1.}\tag{3.1}
\]

Every summand is nonnegative, so

\[
\boxed{W_x(i)\ge p_i,\qquad v_j(x)\le B\quad\hbox{for every offered }j.}\tag{3.2}
\]

The second bound follows from `a_j<=B`. It applies also to omitted columns. For a restricted KKT tolerance `max_{j in T}v_j<=1+tau`, the corresponding statements are

\[
E_P(1/W_x)\le1+\tau,\quad W_x(i)\ge p_i/(1+\tau),\quad v_j(x)\le B(1+\tau).
\tag{3.3}
\]

The old level-set bound is not wrong. It merely discards information already provided by restricted stationarity.

## 4. A scale-free one-column improvement lemma

Fix any positive-wealth feasible portfolio and any column `a` with positive directional gain. Define

\[
r=a/W,\qquad q=E_P r-1>0,\qquad V=E_P(r-1)^2.
\]

For `0<=t<1`, the budget-feasible mixture has `W_t=W(1+t(r-1))`, which remains positive.

**Lemma 4.1.**

\[
\boxed{G(W_t)-G(W)\ge tq-\frac{t^2V}{2(1-t)}.}\tag{4.1}
\]

**Proof.** For `u>=-t`,

\[
\log(1+u)\ge u-\frac{u^2}{2(1-t)}.
\]

For nonnegative `u`, integrate `u-log(1+u)=int_0^u z/(1+z) dz<=u^2/2`. For negative `u`, integrate over `[u,0]` and use `1+z>=1-t`. Substitute `u=t(r-1)` and average. QED.

The rational step

\[
\boxed{t=\frac q{V+q}}
\]

therefore guarantees

\[
\boxed{G(W_t)-G(W)\ge\frac{q^2}{2(V+q)}.}\tag{4.2}
\]

Here `V>0` since `q>0`, so `0<t<1`. There is no minimum-wealth parameter in the step or its guarantee. The best step for the minorant in (4.1) is `1-1/sqrt(1+2q/V)`; the rational choice is simpler and sufficient.

At an exact restricted optimum containing cash, put

\[
K_0=\max_{i,j}\frac{a_j(i)^2}{p_i}\le\frac{B^2}{p_{\min}}.
\]

Writing `s_i=p_i/W_i`, (3.1) gives

\[
V+q=E_P r^2-E_P r
=\sum_i\frac{a(i)^2s_i^2}{p_i}-v_a
\le K_0(\sum_i s_i)^2\le K_0.
\tag{4.3}
\]

With restricted tolerance `tau`, the bound becomes `(1+tau)^2 K_0`. The sharper quantity `V+q` itself is computable and should normally replace the uniform bound.

### Certified approximate moments

If `0<q_lo<=q` and `V_hi>=V`, use `t=q_lo/(V_hi+q_lo)`. The same proof guarantees gain at least `q_lo^2/[2(V_hi+q_lo)]`. Thus rigorous progress can be certified using score and second-moment enclosures, without evaluating a logarithm or assuming a positive cash stake.

## 5. Global linear convergence without support nondegeneracy

### 5.1 A finite geometric constant

A Hoffman error bound gives a finite `H` such that

\[
\boxed{\operatorname{dist}_1(x,X^*)\le H\|Ax-W^*\|_P\quad(x\in\Delta_M).}\tag{5.1}
\]

To apply the classical result, use the simplex as the reference polyhedron and `diag(sqrt(p)) A x=diag(sqrt(p)) W*` as the additional linear equality. Equivalence of finite-dimensional norms gives the displayed allocation `l1` version. This also proves finiteness when the payoff map is rank deficient or optimal allocations are nonunique.

`H` is an error-bound condition number, not a universal numerical constant. It can depend badly on market geometry. No computation of `H` is required by the algorithm or the stopping rule; it appears in the convergence analysis.

### 5.2 Squared-gap inequality at a restricted optimum

**Lemma 5.2.** At an exact restricted optimum,

\[
\boxed{g(x)^2\ge\frac{8h(x)}{H^2B^2}.}\tag{5.2}
\]

**Proof.** Choose `y in X*` with `||y-x||_1<=H d`, where `d=||W_x-W*||_P`. Every funded coordinate of `x` has score exactly one. Therefore

\[
\begin{aligned}
\langle\nabla G(x),y-x\rangle
&=\sum_jy_j(v_j-1)\\
&\le g\sum_{j\notin\operatorname{supp}x}y_j\\
&\le\frac g2\|y-x\|_1\le\frac{Hg}2d.
\end{aligned}
\]

Strong concavity in wealth, applied at `W_x`, gives

\[
h\le\frac{Hg}2d-\frac{d^2}{2B^2}\le\frac{H^2B^2g^2}{8}.
\]

QED.

This replaces the old argument `g>=h>=theta` by a stronger relation `g^2>=constant*h`. No support omission threshold is necessary.

### 5.3 Exact fully corrective theorem

Initialize with cash. At every round solve exactly over the selected menu, retain cash as available, price the complete menu, add a maximum-score security, and fully correct again. A full correction improves at least as much as (4.2).

**Theorem 5.3.** Put

\[
\rho=\min\left\{\frac12,\frac4{H^2B^2K_0}\right\}.
\]

Every nonterminal outer round satisfies

\[
\boxed{h_{t+1}\le(1-\rho)h_t.}\tag{5.3}
\]

In particular, the conservative choice `K_0=B^2/p_min` gives

\[
\rho=\min\left\{\frac12,\frac{4p_{\min}}{H^2B^4}\right\}.
\]

**Proof.** Let the selected maximum-score column have gain `q=g` and relative second moment `V`. Then

\[
h_t-h_{t+1}\ge\frac{g_t^2}{2(V_t+g_t)}
\ge\frac{g_t^2}{2K_0}\ge\frac{4h_t}{H^2B^2K_0}.
\]

The displayed conservative cap on `rho` avoids irrelevant edge cases. QED.

One can retain the observed `V_t+g_t` in the per-round estimate. This is invariant under splitting a state into identical payoff-profile copies, unlike the crude `p_min` fallback.

### 5.4 Linear convergence of the global stopping certificate

The same feasible one-column step cannot improve more than the remaining regret. Hence

\[
\boxed{g_t^2\le 2K_0h_t.}\tag{5.4}
\]

Together with (5.3),

\[
g_t\le\sqrt{2K_0h_0}\,(1-\rho)^{t/2}.
\]

Thus `L_t-1<=epsilon`, and consequently `h_t<=epsilon`, follows after at most

\[
\left\lceil\frac{\max\{0,\log(2K_0h_0/\epsilon^2)\}}{-\log(1-\rho)}\right\rceil
\tag{5.5}
\]

outer additions when `h_0>0`, with a final certificate check; when `h_0=0`, the initial portfolio is already optimal. One may replace `h_0` by `log B` when starting at cash. This is an outer-iteration theorem, not the total cost of exact correction.

For a finite menu with monotone selected sets, exact finite termination also occurs after at most `M-1` additions: a violated maximum-score column cannot already belong to an exactly optimized menu. This elementary fact needs neither strict complementarity nor (5.3).

## 6. Support-sensitive constants and a sharper finite-identification threshold

### 6.1 A support bound for the Hoffman constant

Retain the old hypotheses: unique optimum `alpha` on `S`, `|S|=k`, strict shadow slack at least `Delta` outside `S`, and zero-sum active conditioning `sigma>0`. Define

\[
J=\|1/W^*\|_P,\qquad D=\max_{j\notin S}\|a_j-W^*\|_P\le B.
\]

For `k>=2`, a valid choice in (5.1) is

\[
\boxed{H\le\frac{\sqrt{k}}{\sigma}
+\left(\frac{\sqrt{k}D}{\sigma}+2\right)\frac{J}{\Delta}.}\tag{6.1}
\]

If there are no columns outside `S`, omit the second term. For `k=1`, `H<=2J/Delta` suffices when there are excluded columns.

**Proof.** Let `b=sum_{j notin S}x_j`, `d=||W_x-W*||_P`. Shadow slack gives

\[
\Delta b\le1-E(W_x/W^*)\le Jd.
\]

Set `u=x_S-(1-b)alpha`, which has zero sum. Then

\[
A_Su=W_x-W^*-\sum_{j\notin S}x_j(a_j-W^*),
\quad \|u\|_2\le(d+Db)/\sigma.
\]

Consequently

\[
\|x-\alpha\|_1\le\sqrt{k}(d+Db)/\sigma+2b,
\]

which proves (6.1), including `b=1` without any renormalization. QED.

The minimum positive stake `mu` has disappeared from the **linear-rate** bound. It is still relevant when the objective is to certify a particular positive support or a feasible Newton neighborhood. Cash dual feasibility gives the fallback `J<=1/sqrt(p_min)`, but the actual `J` is preferable.

### 6.2 Improved support-omission threshold

For `k>=2` let `r=min{sigma*mu/B,1}`. A portfolio omitting a member of `S` satisfies

\[
\boxed{h\ge\Theta:=
\begin{cases}
r^2/2,&r\le\Delta,\\
\Delta r-\Delta^2/2,&r>\Delta.
\end{cases}}\tag{6.2}
\]

For `k=1`, the threshold is `Theta=Delta`.

**Proof.** If `b<1`, renormalize on `S` to `z`. Omission forces `||W_z-W*||_P>=sigma*mu>=Br`; moreover `||W_z-W_x||_P<=Bb`. Thus `d/B>=(r-b)_+`. Equation (2.3) implies

\[
h\ge\Delta b+\tfrac12(r-b)_+^2.
\]

Minimize the right side over `0<=b<=1`; the minimum is (6.2). If `b=1`, `h>=Delta>=Theta` directly. QED.

For an exact nonoptimal restricted optimum, `h>=Theta`; otherwise its selected set contains all of `S`, hence an optimum. Combining this with (4.2) gives the alternative rate `rho_Theta=min{1/2,Theta/(2K_0)}` and a menu-cardinality-free finite outer bound by driving regret below `Theta`. Use the better of this and (5.3).

In the earlier two-state example, `r^2=1/40`, `Delta=6/25`, so the new threshold is `1/80` rather than `1/1280`. With `B=5/3` and `p_min=1/5`, the conservative new support-threshold rate is `9/20000=0.00045`, over 2,000 times the earlier displayed rate. This compares proof constants, not measured runtime. The actual exact algorithm still needs only one noncash column.

## 7. Inexact correction without unknown support thresholds

The new proof also gives a residual-driven inexact theorem. It avoids requiring prior knowledge of `Delta`, `mu`, `sigma`, or `Theta`.

Let `T` include cash, let `x` be supported on `T`, and suppose a certified restricted residual obeys

\[
\max_{j\in T}v_j(x)\le1+\tau.
\]

Write `g=L-1`. The argument of Lemma 5.2, now separating selected from omitted coordinates, gives

\[
\boxed{h\le\frac{H^2B^2}{8}g^2+\tau.}\tag{7.1}
\]

Indeed, for an optimal `y` chosen using (5.1),

\[
\sum_jy_j(v_j-1)\le\tau+g\sum_{j\notin T}y_j
\le\tau+\tfrac12Hg\|W_x-W^*\|_P.
\]

Fix numerical policy parameters `lambda>0` and `eta in (0,1)`. A complete certified pricing call returns `U>=L` and a selected column with a certified positive gain lower bound `q_lo` satisfying

\[
q_{\rm lo}\ge\eta(U-1),\qquad q_{\rm lo}\le v_a-1.
\]

Stop first if `U-1<=epsilon`. Otherwise require inner correction accuracy

\[
\boxed{\tau\le\min\{1,\lambda q_{\rm lo}^2,q_{\rm lo}/2\}.}\tag{7.2}
\]

If the inequalities fail, refine the restricted solve and reprice. These are observable inequalities. With `q_lo<=g`, they imply `tau<=lambda g^2`, `v_0<=2`, and that the new column is outside `T`.

A rigorously enclosed moment `V_hi>=V` and the step of Section 4 give progress at least `q_lo^2/[2(V_hi+q_lo)]`. Suppose the moment enclosure is accurate enough that

\[
V_{\rm hi}+q_{\rm lo}\le\overline K.
\]

For instance, (3.3) and `tau<=1` give `V+q<=4K_0`; an absolute moment-enclosure error at most `4K_0` permits `overline K=8K_0`. A tighter observed value is preferable.

Every accepted expansion, followed by a correction that retains at least this certified improvement, satisfies

\[
\boxed{h^+\le(1-\rho_{\rm in})h,\quad
\rho_{\rm in}=\min\left\{\tfrac12,
\frac{\eta^2}{2\overline K(H^2B^2/8+\lambda)}\right\}.}\tag{7.3}
\]

This follows by combining (7.1), (7.2), and `q_lo>=eta g`.

The theorem is a complete **outer progress implication**, not a bound on the work needed to meet the inner residual or compute interval moments. If a restricted problem is already globally optimal, progressively accurate inner solves and oracle enclosures eventually satisfy any positive global stopping tolerance. If it is not, its limiting global gap is positive, so a convergent restricted solve and sufficiently precise oracle can meet (7.2).

For certificate convergence at inexact candidates with `v_0<=2`, applying the feasible moment step to the true best column gives `g^2<=8K_0 h`. Hence the global certificate also converges geometrically. This is compatible with a final `U-1<=epsilon` check and does not require identifying a particular optimal support.

An alternative sufficient inner condition is a small **away gap** `1-min_{j:x_j>0}v_j<=zeta*g`; it yields `h<=H^2B^2(1+zeta)^2 g^2/8`. The maximum-score residual policy above avoids requiring a positive-stake lower-score test and is closer to the previous certified solver design.

## 8. Structure-specific implementation: one additional marked moment

Besides pricing `v_a=E(a/W)`, the local step needs

\[
V=E(a^2/W^2)-2v_a+1.
\]

An occupied-cell solver already has this quantity as a directional Hessian calculation. It need not form a dense Hessian. For Laplace-based oracles,

\[
\boxed{E(a^2/W^2)=\int_0^\infty t\,E[a^2e^{-tW}]\,dt.}\tag{8.1}
\]

For an indicator ticket `a=1_E/q`, `a^2=a/q`; the same marked transform used in pricing can therefore be reused, with the extra factor `t/q`. Product-weight top-r, distinct-triple WPS, independent-event, and bounded-treewidth oracles retain their per-node structural recurrences. Their certified integration error and node precision still have to be accounted for; “same per-node order” is not “free complete quadrature.”

Full payoff-profile coarsening preserves growth, all scores, relative moments, and the wealth-space `L2(P)` geometry. Coarsening only by currently funded payoff patterns preserves restricted optimization but may not preserve omitted-ticket scores or second moments; additional marked inclusion information remains necessary.

At every outer round the relevant cost is

`restricted correction + complete pricing + selected-column moment + interval verification`.

The new convergence result changes the outer accuracy dependence to geometric. It does not prove small constants or near-linear total work for every structured probability representation: `H`, the effective relative moments, and inner conditioning remain substantive.

## 9. Further extensions

### 9.1 Degenerate menus and wealth-rank Newton

The global theorem already handles duplicate columns, nonunique optimal allocations, and tight but unfunded claims. Local Newton should be performed in independent **wealth directions**, not redundant stake coordinates. If the optimum is in the relative interior of the relevant attainable-wealth face, the usual positive-definite reduced Hessian and quadratic local convergence apply in that quotient. Face identification and implementability remain separate from merely identifying all shadow-tight columns.

### 9.2 Any strictly positive baseline security

Cash is not essential as a literal constant payoff. Suppose an available unit-cost baseline `b(i)>0` satisfies `a_j(i)/b(i)<=B_b`. Divide every security and wealth by `b`. Then

\[
E\log W=E\log b+E\log(W/b),
\]

and the normalized market includes cash. All theorems apply with the bounded relative payoff scale `B_b`. The score identities are unchanged by this normalization.

### 9.3 Nonnegative random endowment

For fixed known endowment `e(i)>=0`, wealth has the form `e+sum_j x_j a_j`, with `sum x=1`. This equals `sum_j x_j(e+a_j)`. If cash is available, `1+e` is a positive baseline. Normalize the augmented columns by `1+e`; since `a_j<=B` and `B>=1`, their ratios remain at most `B`. Thus the same theory applies to this additive-endowment model after a known objective shift. This does not automatically cover borrowing, signed terminal payoffs, nonlinear transaction costs, or endogenous parimutuel dividends.

### 9.4 General probability spaces

With finitely many bounded measurable securities, their span in `L2(P)` is finite dimensional. Its Gram matrix gives a finite-dimensional wealth map, so a Hoffman bound of the form (5.1) still exists. The regret, leakage, and relative-step identities extend wherever their expectations are finite.

Consequently, the same linear theorem holds if there is a uniform finite bound `Kbar` on `E[(a/W)^2]-E[a/W]` for the chosen improving columns at restricted optima. The finite-state model supplies such a bound automatically through `p_min`; arbitrary continuous models do not. `E(1/W)<=1` alone does not imply a finite second inverse-wealth moment. This is therefore a conditional continuous-state extension, not an unconditional finite-state proof transplanted to an infinite space.

## 10. Self-concordance and literature positioning

The normalized probability-weighted function

\[
f(W)=-\sum_i p_i\log W_i
\]

is not generally a standard self-concordant barrier. For a direction in coordinate `i`, the standard inequality would require `2p_i<=2p_i^(3/2)`, which fails when `0<p_i<1`.

The rescaled function

\[
\widetilde f(W)=f(W)/p_{\min}
\]

is standard self-concordant and logarithmically homogeneous with parameter `1/p_min`: its coordinate log weights are all at least one, and the third-derivative inequality follows from the usual `l3`/`l2` bound. Thus Zhao's theorem does apply after checking this scaling and the linear payoff map. Its existence already establishes broad global linear away-step convergence beyond the old strict-complementarity package.

Our elementary proof above avoids importing that entire framework and exposes the market quantities needed for a certified oracle implementation. This is a useful specialization, not a claim that generic global linear convergence is new.

### Primary references checked

- S. Lacoste-Julien and M. Jaggi, *On the Global Linear Convergence of Frank-Wolfe Optimization Variants*, NeurIPS 2015. https://arxiv.org/abs/1511.05932 . The fully corrective algorithm, approximate correction conditions and global linear theorem were checked, including the rendered theorem/proof page.
- A. Beck and S. Shtern, *Linearly Convergent Away-Step Conditional Gradient for Non-strongly Convex Functions*. https://arxiv.org/abs/1504.05002 . Lemma 2.2 supplies the polyhedron-plus-equality Hoffman bound used here; their analysis is relevant precedent for the proof strategy.
- J. Peña, J. C. Vera and L. F. Zuluaga, *New characterizations of Hoffman constants for systems of linear constraints*, Mathematical Programming 187 (2021), 79–109. https://doi.org/10.1007/s10107-020-01473-6 . Reference-polyhedron error bounds and characterization of constants.
- R. Zhao, *New Analysis of an Away-Step Frank–Wolfe Method for Minimizing Log-Homogeneous Barriers*, Mathematics of Operations Research 51(1), 35–59; published online January 20, 2025. https://doi.org/10.1287/moor.2023.0281 ; preprint https://arxiv.org/abs/2305.17808 . Global objective and FW-gap linear rates and finite-face results. The journal volume is associated with 2026; “2025” is its online publication year.

No exhaustive historical-priority determination for the specific Kelly formulas or their combination has been made.

## 11. Reproducible verification actually performed

The companion `kelly_convergence_audit_checks.py` and its JSON output record:

- The earlier reference program's three exact-rational regression fixtures rerun successfully.
- Exact rational relative-step example: `g=1/3`, `V=5/9`, step `3/8`, guaranteed gain `1/16`.
- Exact shadow scores `(1,1,2/3,19/25)` in the previous two-state example.
- Exact invariance of relative moments after splitting a state into 100 identical payoff-profile copies.
- An exact nonunique-optimum fixture with duplicate risky securities.
- An exact failure of unscaled standard self-concordance for a probability weight `1/4`.
- 2,000 scalar minorant checks at 70 decimal digits.
- 60 constructed finite-market chains with known optimal shadows; 141 checked column additions, including 20 zero-optimal-cash chains and 12 duplicate-security chains. The floating-point correction residual checks passed in all 60 chains.

The SLSQP chains are **numerical diagnostics, not rigorous interval-certified optimization or runtime benchmarks**. The mathematical verification is the proof above; the tests help detect algebraic or implementation mistakes but are not substitutes for it.

## 12. Recommended mathematical statement of the project

The strongest current theorem package is:

> For a finite nonnegative fixed-dividend market with an available cash/positive-baseline security, fully corrective Kelly column generation has a global geometric outer convergence rate controlled by a wealth-to-allocation Hoffman constant and a relative-payoff second-moment bound. Neither strict complementarity nor uniqueness of optimal allocations is required. Certified score and selected-direction moment oracles support an observable inexact residual policy. Sparse nondegenerate markets admit explicit support-conditioned constants, while strict margins remain useful for exact support identification and local Newton acceleration.

The remaining substantive questions are sharp, structure-specific bounds on the Hoffman/relative-moment constants and certified costs for the inner correction and moment integration. Those are narrower and more useful than retaining the old exponentially small wealth floor as the principal convergence obstacle.
