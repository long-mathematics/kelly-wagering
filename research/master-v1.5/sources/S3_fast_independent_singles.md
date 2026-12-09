# Fast Algorithms for Simultaneous Independent Multinomial Kelly Wagering

**Research and AI-to-AI handoff note — 15 October 2026**  
**Scope:** simultaneous *singles-only*, independent, finitely supported multinomial events; full Kelly logarithmic utility; nonnegative cash and wagers; bookmaker overround.  
**Status:** working research note, not a peer-reviewed paper. Proof sketches and candidate algorithms are given below; the outstanding audit and benchmark tasks are explicit.  
**Core principle:** the active sets and Laplace-transform separation were established **before** the newer KL interpretation. The newer contributions to investigate are reciprocal-Stieltjes inversion, two-event contraction, and budget-multiplier-free multi-event updates.

## Executive handoff (read this first)

Let independent events be indexed by `l=1,...,m`, with subjective outcome probabilities `p[l,i]`, bookmaker state prices `q[l,i]=1/decimal_odds[l,i]`, cash `c`, and payout increments `g[l,i]=actual_stake[l,i]/q[l,i]`. Optimize

\[
G=\mathbb E_P\log W,\qquad
W=c+\sum_{\ell=1}^m g_{\ell,X_\ell},\qquad
c+\sum_{\ell,i}q_{\ell i}g_{\ell i}=1.
\]

Under the positive-cash assumptions, the **optimal support in each event equals its isolated single-event support**, determined by the elementary sorted edge-ratio rule. Inactive outcomes can be coarsened into one zero-payout state for each event. This is the published starting point, not a proposed discovery.

**Most promising solvers:**

1. **Two events, arbitrary outcome counts:** use the globally contractive **inverse-Stieltjes map** (Sections 5–6). Every update requires only scalar inversions; uniform contraction factor at most `1 − P_B(inactive)`; a posteriori stake and total-wager bounds follow. A Newton accelerator has an M-matrix Jacobian.
2. **Arbitrary number of events:** maximize an **unnormalized concave log-wealth functional**, optimize each event *exactly* using independent scalar Stieltjes inversions, and normalize the budget afterward (Section 7). There is no block budget-multiplier search. The normalized objective improves monotonically. Uniform dimension-free contraction for `m >= 3` remains open.
3. **Fast numerical oracle:** independence gives **one-dimensional Laplace integrals** for the objective, gradient, resolvents, and Hessian-vector products, avoiding exponential joint-state enumeration (Section 3). Use this with Newton–CG or L-BFGS for high-precision acceleration.
4. **Global certification:** a cheap maximum-first-order-score bound gives a guaranteed log-growth gap, provided integration error is itself bounded (Section 4).
5. **Cash-first exact formulas:** for two binary wagers, a cubic in cash, followed by rational stake formulas; for two events where one has one active wager, a scalar cash equation with radical stake recovery; for identical binary wagers, an arbitrary-number scalar polynomial (Section 8).

**Most important open problem:** exploit the positive all-inactive probability to prove a weighted-norm contraction theorem for `m >= 3`, preferably with iteration bounds depending on inactive probabilities rather than outcome-space dimension. Benchmark against transform-gradient Newton methods; do not assume scalar iteration is fastest near high-precision optimum.

---

## 1. Model, notation, and assumptions

For each independent event `l`, the original outcome probabilities and bookmaker prices satisfy

\[
p_{\ell i}>0,\quad q_{\ell i}>0,\quad
\sum_i p_{\ell i}=1,\quad \sum_i q_{\ell i}>1.
\]

Define edge ratios `r[l,i] = p[l,i]/q[l,i]`. Under the *single-event* greedy rule, identify active support `A_l` and set

\[
P_{\ell A}=\sum_{i\in A_\ell}p_{\ell i},\qquad
Q_{\ell A}=\sum_{i\in A_\ell}q_{\ell i},\qquad
\theta_\ell=\frac{1-P_{\ell A}}{1-Q_{\ell A}}.
\]

Coarsen all inactive states into index `0` for each event:

\[
p_{\ell0}=1-P_{\ell A}>0,\qquad
\bar q_{\ell0}=1-Q_{\ell A}>0,\qquad
r_{\ell0}=\frac{p_{\ell0}}{\bar q_{\ell0}}=\theta_\ell,
\]

and write `g[l,0]=0`. On active states, `\bar q[l,i]=q[l,i]`. Thus the **coarsened** vectors `p_l, \bar q_l` each sum to 1 even though the **original** bookmaker prices sum to more than 1. An event with no active wagers can be dropped; threshold ties should be handled by a canonical zero-stake convention.

The normalized budget and terminal wealth are

\[
c>0,\quad g_{\ell i}\ge 0,\quad
c+\sum_{\ell=1}^m\sum_{i\in A_\ell}q_{\ell i}g_{\ell i}=1,
\qquad
W(X)=c+\sum_\ell g_{\ell,X_\ell}.
\]

**Essential regime:** independent events, positive coarsened inactive probabilities in every nontrivial event, positive optimal cash. Do **not** silently extend the results to correlated events, parlays, arbitrary utilities, zero-cash optima, or unsupported market structures. Support invariance holds more generally in the cited source, but the transform/KL algorithms here are for log utility.

### Previously established support theorem

The active states are exactly those chosen by solving each event alone. They satisfy

\[
r_{\ell i}>\theta_\ell\;(i\in A_\ell),\qquad
r_{\ell j}\le\theta_\ell\;(j\notin A_\ell).
\]

For an isolated event, its optimal payout increment and expenditure are

\[
g_{\ell i}^{\mathrm{iso}}=r_{\ell i}-\theta_\ell,
\qquad
x_{\ell i}^{\mathrm{iso}}
=q_{\ell i}g_{\ell i}^{\mathrm{iso}}
=p_{\ell i}-\theta_\ell q_{\ell i}.
\]

The single-event greedy method sorts ratios `r` in descending order and uses candidate cash `(1−P_A)/(1−Q_A)` until the next ratio fails the threshold test. Complexity is dominated by sorting. **Do not rerun support search inside the global optimizer.**

Primary sources:

- Christopher D. Long, [*Single-Event Multinomial Full Kelly via Implicit State Positions*](https://arxiv.org/abs/2603.13581).
- Christopher D. Long, [*Utility-Invariant Support Selection and Eventwise Decoupling for Simultaneous Independent Multi-Outcome Bets*](https://arxiv.org/abs/2603.24064).
- Christopher D. Long, [*Optimal Parlay Wagering and Whitrow Asymptotics*](https://arxiv.org/abs/2603.26620).

## 2. The exact stationarity and reciprocal-Stieltjes structure

Define the random payout from other events and its resolvent:

\[
Y_{-\ell}=\sum_{r\ne\ell}g_{r,X_r},\qquad
H_\ell(s)=\mathbb E_{-\ell}\frac1{s+Y_{-\ell}}.
\]

At the normalized optimum, positive cash makes the log-utility multiplier equal to 1. The active stake equations and the aggregate inactive equation become

\[
\boxed{
H_\ell(c^*)=\frac1{\theta_\ell},\qquad
H_\ell(c^*+g_{\ell i}^*)=\frac1{r_{\ell i}}
\quad (i\in A_\ell).}
\tag{S}
\]

The second equation is not a separate multidimensional equation *once `H_l` is known*. Since `H_l` is continuous, strictly decreasing, and (with a positive all-other-inactive probability) goes from infinity to zero on `(0,∞)`,

\[
\boxed{
g_{\ell i}^*=H_\ell^{-1}(1/r_{\ell i})
-H_\ell^{-1}(1/\theta_\ell).}
\tag{INV}
\]

**Correct interpretation:** all payouts in one event are independent scalar inversions *conditional on the other events*. Knowing cash alone does **not** generally specify all `H_l`; do not claim a universal cash-only formula.

### Reciprocal-transform geometry and bounds

Let `h_l(s)=1/H_l(s)` and `Z_s=(s+Y_{-l})^{-1}`. Then

\[
h_\ell'(s)=\frac{\mathbb E Z_s^2}{(\mathbb E Z_s)^2}
=1+\frac{\operatorname{Var}(Z_s)}{(\mathbb E Z_s)^2}\ge1.
\]

Also `h_l` is increasing and concave (`h_l''<=0`, by Cauchy–Schwarz / moment log-convexity); hence its inverse is increasing and convex, with slope at most 1. Integrating the preceding derivative yields

\[
\boxed{0<g_{\ell i}^*\le r_{\ell i}-\theta_\ell.}
\tag{BOUND-1}
\]

More precisely,

\[
(r_{\ell i}-\theta_\ell)-g_{\ell i}^*
=\int_{c^*}^{c^*+g_{\ell i}^*}
\frac{\operatorname{Var}[(s+Y_{-\ell})^{-1}]}
{(\mathbb E(s+Y_{-\ell})^{-1})^2}\,ds.
\]

If another event makes `Y_{-l}` nonconstant, the inequality is strict. For active ratios `r_i > r_j`,

\[
0<g_{\ell i}^*-g_{\ell j}^*\le r_{\ell i}-r_{\ell j},
\]

and the attenuation ratio `g_li/(r_li−theta_l)` is nondecreasing in `r_li`. This is **not** a universal common proportional shrinkage.

Immediate useful cash bounds are

\[
\boxed{
\max\!\left\{0,1-\sum_{\ell,i\in A_\ell}(p_{\ell i}-\theta_\ell q_{\ell i})\right\}
\le c^*\le\min_\ell\theta_\ell.}
\tag{BOUND-2}
\]

Because `H_l(c) >= (\prod_{r\ne l}p_{r0})/c`, an additional bound is

\[
\boxed{c^*\ge
\max_\ell\left(\theta_\ell\prod_{r\ne\ell}p_{r0}\right).}
\tag{BOUND-3}
\]

These can initialize and certify cash/total-wager searches.

## 3. Previously known separation by Laplace transform

**Historical note:** support invariance and transform separation were identified in the earlier research. They should not be presented as new consequences of the later KL insight.

Define

\[
F_\ell(t)=p_{\ell0}+
\sum_{i\in A_\ell}p_{\ell i}e^{-t g_{\ell i}}.
\]

By independence,

\[
\mathbb E[e^{-tW}]=e^{-ct}\prod_{\ell=1}^mF_\ell(t).
\]

The log objective admits the exact Frullani/Laplace integral

\[
\boxed{
G(c,g)=\int_0^\infty
\frac{e^{-t}-e^{-ct}\prod_{\ell=1}^mF_\ell(t)}{t}\,dt.}
\tag{L1}
\]

The complementary resolvents separate as

\[
\boxed{
H_\ell(s)=\int_0^\infty
 e^{-st}\prod_{r\ne\ell}F_r(t)\,dt.}
\tag{L2}
\]

For active outcome `i`, the conditional inverse-wealth expectation is `H_l(c+g_li)`. With cash eliminated from the budget, define

\[
a_{\ell i}(X)={\bf1}_{X_\ell=i}-q_{\ell i},
\quad
W=1+\sum_{\ell,i\in A_\ell}g_{\ell i}a_{\ell i}(X).
\]

Then

\[
\frac{\partial G}{\partial g_{\ell i}}
=\mathbb E_P\frac{a_{\ell i}(X)}W,
\qquad
\nabla^2G=-\mathbb E_P\frac{aa^\top}{W^2}.
\tag{L3}
\]

Use

\[
1/w=\int_0^\infty e^{-tw}\,dt,
\qquad
1/w^2=\int_0^\infty t e^{-tw}\,dt.
\]

Both the entire gradient and Hessian-vector products can be evaluated via shared one-dimensional quadrature, exploiting that `a·v` is a sum of eventwise functions. For `N=Σ_l |A_l|` and `L` quadrature nodes, the main factorized evaluation costs `O(L(N+m))`, plus the expense of root iterations / Newton–CG iterations. **This is a cost per evaluation, not a worst-case bound for total optimization.**

Numerical implementation notes:

- Share nodes, exponentials, products, and prefix/suffix products for `∏_{r≠l}F_r`.
- Reuse eventwise transforms for **all** active outcome scalar inversions.
- Use bracketed scalar root solves; exploit monotonicity and sorted target values `1/r_li`.
- Bound quadrature errors, especially for tiny cash, broad payoff ranges, and cancellation in the log integral.
- Possible quadrature: positive exponential sums obtained from `t=e^u` and the trapezoidal/sinc rule; separately establish a certified approximation on the terminal-wealth interval.

## 4. Newer KL geometry, mixture formulation, and stopping certificate

Let the **coarsened fair** product measures be

\[
P=\bigotimes_\ell p_\ell,
\qquad Q=\bigotimes_\ell\bar q_\ell.
\]

For a feasible singles portfolio, `E_Q W=1`, so `R(X)=Q(X)W(X)` is a probability distribution. Then

\[
\boxed{G(W)=D_{\rm KL}(P\|Q)-D_{\rm KL}(P\|R).}
\tag{KL1}
\]

Here `D(P||Q)=Σ_l D(p_l||qbar_l)` equals the optimal log-growth with the complete menu of properly priced parlays (under the relevant model). Therefore

\[
G^*_{\rm parlay}-G^*_{\rm singles}
=\min_{\text{feasible singles }W}D_{\rm KL}(P\|QW).
\tag{KL2}
\]

This is a **reverse-KL projection onto an additive-payoff family**, not a claim that any arbitrary fair-market distribution is implementable. In a single-event restricted support `A`, the coarsened fair coordinates `z_i=x_i+cq_i`, `z_0=c(1-Q_A)` must satisfy `z_i >= q_i z_0/(1-Q_A)`.

If `x_li=q_li g_li` are the wager expenditures and `Q_li` denotes the conditional product distribution `Q(·|X_l=i)`, then

\[
\boxed{R=cQ+\sum_{\ell,i\in A_\ell}x_{\ell i}Q_{\ell i}.}
\tag{KL3}
\]

Thus direct mixture-weight EM is a simple globally monotone baseline. With

\[
d_0=\mathbb E_P[1/W],\quad
 d_{\ell i}=\frac{p_{\ell i}}{q_{\ell i}}\,
\mathbb E_P[1/W\mid X_\ell=i],
\]

its multiplicative update is

\[
c^+=c\,d_0,\qquad x_{\ell i}^+=x_{\ell i}\,d_{\ell i}.
\tag{EM}
\]

It preserves `c+Σx=1` and nonnegativity exactly in exact arithmetic, and the mixture likelihood increases monotonically. **EM may converge slowly** and is not the preferred high-precision solver.

### Fixed-marginal dual characterization

At the optimal singles wealth `W*`, define `S*(X)=P(X)/W*(X)`. Optimality and positive cash imply `S*` is a probability law with **coarsened eventwise marginals**

\[
S^*_{\ell}=\bar q_\ell\quad\text{for every }\ell.
\]

Consequently,

\[
\boxed{G_{\rm singles}^*
=\min_{S:\ S_\ell=\bar q_\ell\;\forall\ell}
D_{\rm KL}(P\|S).}
\tag{DUAL}
\]

This is reverse-KL multi-marginal projection; its minimizing coupling is generally **not independent**. It has reciprocal-additive density `S*=P/(c*+Σg*)`.

### A global log-growth gap certificate

For *any* feasible positive-wealth singles portfolio, calculate

\[
M=\max\left\{\mathbb E_P\frac1W,
\quad
\max_{\ell,i\text{ offered}}
\frac{p_{\ell i}}{q_{\ell i}}
\mathbb E_P\left[\frac1W\middle|X_\ell=i\right]
\right\}.
\]

Then Jensen's inequality and the budget simplex give

\[
\boxed{0\le G^*-G(W)\le\log M.}
\tag{CERT}
\]

All inactive outcomes within one event share the same conditional continuation factor; only the **largest inactive ratio** must be checked. Using transform quadrature, the certificate shares most of the optimizer's computation. For a rigorous numerical guarantee, propagate rigorous bounds on the integrals into an **upper** bound on `M` before computing `log M`.

## 5. Two arbitrary multinomial events: exact elimination

Write the two coarsened distributions as

\[
(p_0,p_1,\dots,p_a),\; (q_0,q_1,\dots,q_a)
\]

for event A and

\[
(\pi_0,\pi_1,\dots,\pi_b),\; (\rho_0,\rho_1,\dots,\rho_b)
\]

for event B. Indices `0` are aggregate inactive states; `q` and `rho` here mean **coarsened fair prices**. Define `r_i=p_i/q_i`, `s_j=pi_j/rho_j`.

Set `u_0=v_0=0`, `W_ij=c+u_i+v_j`, and `a_i=c+u_i` (`a_0=c`).

Given **any candidate** `v=(v_1,...,v_b)>=0`, form

\[
H_v(z)=\sum_{j=0}^b\frac{\pi_j}{z+v_j}.
\]

Solve, independently for every `i=0,...,a`,

\[
\boxed{a_i(v)=H_v^{-1}(1/r_i),\quad
c(v)=a_0(v),\quad u_i(v)=a_i(v)-a_0(v).}
\tag{T1}
\]

All `a_i` and `u_i` have the required signs because `r_i>r_0` for active `i`.

Define `K_v(z)=Σ_i p_i/(a_i(v)+z)`. The remaining B equations are simply

\[
\pi_j K_v(v_j)=\rho_j\quad (j=1,...,b).
\tag{T2}
\]

Thus an `(a+b+1)`-unknown system is reduced to `b` unknowns (or `min(a,b)` by choosing the smaller event as B). There is **no separate budget equation**: at the solution, `E_P(1/W)=1` and the active B equations imply `1=c+Σ_iq_i u_i+Σ_jrho_j v_j` by `E_P(W/W)=1`.

Each `a_i` is algebraic of degree at most `b+1`: let `v_0=0`, then `a_i` is a positive root of

\[
\prod_{j=0}^b(z+v_j)
-r_i\sum_{j=0}^b\pi_j\prod_{k\ne j}(z+v_k)=0.
\tag{POLY}
\]

Degree 2, 3, 4 recovery is possible in radicals for `b=1,2,3`, but monotone numerical inversion is generally more stable.

## 6. Two events: globally contractive inverse-Stieltjes iteration

This is a particularly strong **working theorem with an elementary proof**. Given a vector `v>=0`, compute `a_i(v)` using (T1), then set

\[
\boxed{
T_j(v)=
\begin{cases}
0,&K_v(0)\le 1/s_j,\\
K_v^{-1}(1/s_j),&K_v(0)>1/s_j.
\end{cases}}
\quad (j=1,\dots,b).
\tag{FP}
\]

Iterate `v^{n+1}=T(v^n)`. The unique fixed point is the global singles optimum (positive on the known active support).

### Uniform contraction proof

Implicit differentiation of `H_v(a_i)=1/r_i` yields

\[
\frac{\partial a_i}{\partial v_k}=-\omega_{ik},
\quad
\omega_{ik}=
\frac{\pi_k/(a_i+v_k)^2}
{\sum_{j=0}^b\pi_j/(a_i+v_j)^2}.
\]

Since `v_j>=0`, the denominator is at most `1/a_i^2`; thus `omega_i0>=pi_0` and

\[
\sum_{k=1}^b\omega_{ik}\le1-\pi_0.
\]

Where `T_j(v)>0`, differentiate `K_v(T_j)=1/s_j` to get

\[
\frac{\partial T_j}{\partial v_k}
=\frac{\sum_i\frac{p_i}{(a_i+T_j)^2}\omega_{ik}}
{\sum_i\frac{p_i}{(a_i+T_j)^2}}\ge0.
\]

Every Jacobian row has sum at most `1−pi_0`; the `max(0,·)` truncation preserves this global Lipschitz estimate. Therefore

\[
\boxed{\|T(v)-T(w)\|_\infty
\le(1-\pi_0)\|v-w\|_\infty.}
\tag{CONTRACTION}
\]

Banach's theorem gives **existence, uniqueness, and geometric convergence from any nonnegative start**. In particular,

\[
\boxed{\|v-v^*\|_\infty
\le\frac{\|T(v)-v\|_\infty}{\pi_0}.}
\tag{POSTERIOR}
\]

The Lipschitz factor does **not** depend on number of outcomes, edges, or odds, but can approach 1 when `pi_0` is small. Inexact root inversions add numerical errors and must be included in practical certification.

### Cash and total-wager brackets

The contraction of isolated stakes gives `0 <= v_j* <= s_j−s_0`. Start

\[
v_-^{(0)}=0,
\quad v_+^{(0)}=(s_1-s_0,\ldots,s_b-s_0),
\quad v_\pm^{(n+1)}=T(v_\pm^{(n)}).
\]

`T` is order-preserving, and `c(v)=a_0(v)` is coordinatewise **decreasing**, so

\[
\boxed{c(v_+^{(n)})\le c^*\le c(v_-^{(n)}).}
\]

Therefore total stake `B*=1−c*` satisfies

\[
\boxed{1-c(v_-^{(n)})\le B^*\le1-c(v_+^{(n)}).}
\]

The bracket width shrinks geometrically. Individual lower/upper sequences need not each be monotone without additional proof; their **ordering and contraction** suffice.

### Newton accelerator and M-matrix

Define the root residual `F_j(v)=pi_j K_v(v_j)−rho_j` and

\[
w_{ij}=\frac{\pi_j}{(a_i+v_j)^2},\quad
D_i=\sum_{j=0}^b w_{ij}.
\]

Its Jacobian is

\[
\boxed{
J_{jk}=-\delta_{jk}\sum_i p_iw_{ij}
+\sum_i p_i\frac{w_{ij}w_{ik}}{D_i}.}
\tag{M1}
\]

It is symmetric, with strictly negative diagonal and positive off-diagonal entries, and

\[
-J_{jj}-\sum_{k\ne j}J_{jk}
=\sum_i p_i\frac{w_{ij}w_{i0}}{D_i}>0.
\]

Thus `−J` is a symmetric positive-definite, strictly diagonally dominant **M-matrix**. A safeguarded Newton solve can accelerate the contractive iteration substantially. If `T_j=0` away from the optimum, use the active smooth branch only after its positivity is established.

**Practical orientation choice:** using event B with larger inactive probability gives a better worst-case contraction bound; choosing B with fewer active outcomes reduces the dimension. Benchmark both possibilities.

## 7. Arbitrarily many events: unnormalized objective and exact scalar block ascent

Retaining a block budget multiplier is unnecessary. On the nonnegative cone `c>0,g>=0`, temporarily discard budget normalization and define

\[
\boxed{\mathcal L(c,g)=\mathbb E_P\log\left(c+\sum_\ell g_{\ell,X_\ell}\right)
-c-\sum_{\ell,i\in A_\ell}q_{\ell i}g_{\ell i}+1.}
\tag{U1}
\]

This is strictly concave on the coarsened nondegenerate model. Its first-order equations are exactly normalized Kelly stationarity: `E(1/W)=1` and `p_li H_l(c+g_li)=q_li`. Multiplying by `W` and averaging forces `c+Σqg=1` at the maximizer. So the unnormalized problem has the same unique solution as the original feasible problem.

**Exact block update:** fix all other events' payouts. Form the complementary transform `H_l(s)` in (L2). Replace **cash and the entire event-l payout vector** by

\[
\boxed{
c_{\rm temp}=H_\ell^{-1}(1/\theta_\ell),\qquad
g_{\ell i,\rm temp}=H_\ell^{-1}(1/r_{\ell i})-c_{\rm temp}.}
\tag{U2}
\]

Other events' increments stay unchanged at this stage. The update maximizes `L` exactly over that block, using **independent scalar inversions** and *no block budget multiplier*. It automatically has positive cash and stakes.

If a budget-feasible portfolio is needed at **every** iteration, compute its temporary total cost

\[
B=c_{\rm temp}+\sum_{r,i\in A_r}q_{ri}g_{ri,\rm temp}
\]

and rescale **all** `c,g` by `1/B`. Since

\[
\mathcal L((c,g)/B)-\mathcal L(c,g)=B-1-\log B\ge0,
\]

both the exact block update and normalization increase the auxiliary objective. On normalized portfolios `L=G`, so **actual expected log-growth is nondecreasing after each completed normalized block**.

### Pseudocode: general normalized block solver

```text
input: independent events p[l,i], q[l,i]; tolerance eps
A[l], theta[l], r[l,i] = eventwise_greedy_support(...)
coarsen inactive outcomes to p[l,0]>0, qbar[l,0]>0
initialize c>0 and g[l,i]>=0 with c + sum(q[l,i]*g[l,i]) = 1
repeat sweeps:
    for l in chosen cyclic / greedy order:
        construct H_l(s) = E_other[1/(s + sum_other g[r,X_r])]
            using factorized Laplace quadrature
        z0 = inverse_monotone(H_l, 1/theta[l])
        zi = inverse_monotone(H_l, 1/r[l,i]) for all i in A[l]
        c = z0
        g[l,i] = zi - z0
        B = c + sum_r sum_i q[r,i]*g[r,i]
        (c,g) = (c,g)/B
    bound global score M, including largest inactive edge per event
until rigorous log(M_upper) <= eps
return c, x[l,i]=q[l,i]*g[l,i], growth, gap bound
```

**Convergence interpretation:** the unnormalized cyclic block method is an exact concave coordinate maximization scheme with overlapping cash coordinate. With optional normalization, every feasible objective value increases; on positive-log-growth level sets, the all-inactive state keeps cash away from zero, and feasibility makes the level set compact. By continuity and strict improvement of any nonstationary exact block (plus normalization), cluster points must be stationary and hence equal the unique optimum. Formal publication should spell out this limit-point argument and assumptions, including accurate/inexact root solves.

**Still open:** unlike the two-event case, a global dimension-free contraction constant for arbitrary `m` is not yet established. The elementary cross-event row-sum estimate can exceed one for `m>=3`.

## 8. Cash-first and algebraic closed-form cases

### (a) Two independent binary events, one active wager each

Let favorable probabilities be `p_1,p_2`, prices `q_1,q_2`, and `theta_l=(1-p_l)/(1-q_l)`. Put `T=1−c`. Then exact reciprocal identities imply

\[
\boxed{
g_1(c)=\frac{p_1\theta_2c}{c-(1-p_1)\theta_2}-c,
\quad
g_2(c)=\frac{p_2\theta_1c}{c-(1-p_2)\theta_1}-c.}
\]

The budget `c+q_1g_1(c)+q_2g_2(c)=1` clears to a polynomial of degree at most **three**. Choose only the physically admissible root `c>0,g_i>0` with nonzero denominators. Example:

\[
(p_1,q_1,p_2,q_2)=(0.6,0.5,0.7,0.6)
\]

leads to `100c^3+385c^2−378c+72=0`, admissible root

\[
c^*=0.569076376625846\ldots,
\quad(x_1^*,x_2^*)=(0.19131995407,0.23960366930).
\]

For **both wagers at even-money price `q_1=q_2=1/2`**, write `D=p_1+p_2−2p_1p_2`. Then

\[
c^*=\frac{2(1-p_1)(1-p_2)}{1-D},
\quad
x_1^*=\frac{p_2(2p_1-1)(1-p_2)}{D(1-D)},
\quad
x_2^*=\frac{p_1(2p_2-1)(1-p_1)}{D(1-D)}.
\]

These are rational formulas; investigate classical antecedents before claiming novelty.

### (b) Two events, one has one active outcome; the other is arbitrary multinomial

Suppose B has a single active state, winning probability `b` and price `v`, with payout increment `h`, while A has any number of active outcomes with ratios `r_i` and aggregate threshold `theta_A`.

\[
\boxed{h(c)=\frac{b\theta_A c}{c-(1-b)\theta_A}-c.}
\]

For each A outcome define `y_i=c+g_i`. Its equation is quadratic:

\[
y_i^2+(h(c)-r_i)y_i-r_i(1-b)h(c)=0.
\]

The positive root gives

\[
\boxed{g_i(c)=\frac{r_i-h(c)+\sqrt{(h(c)-r_i)^2+4r_i(1-b)h(c)}}2-c.}
\]

Only `c+v h(c)+Σ_i q_i g_i(c)=1` remains. Thus a **single scalar cash root** recovers every stake explicitly. Enforce physical domain and the active-set hypotheses.

### (c) Two arbitrary multinomial events; the smaller has `b` active outcomes

Given a trial B payout vector, all A payouts come from roots of degree `b+1` in (POLY). If cash is already specified, B's inactive threshold is one equation and can eliminate one of its `b` payouts, leaving `b−1` unknown allocations before the outer cash equation. For `b=2` this is a nested scalar scheme, not yet a general closed-form cash-only formula. Careful branch/uniqueness analysis is required for *intermediate* trial cash values.

### (d) `m` identical favorable binary wagers

Each event has success probability `p>q`, price `q`, and by symmetry all actual stakes equal `(1−c)/m`. Set `g=(1−c)/(mq)`, `theta=(1−p)/(1−q)`. If `K~Binomial(m−1,p)`, the inactive threshold gives

\[
\boxed{\sum_{k=0}^{m-1}\binom{m-1}{k}
\frac{p^k(1-p)^{m-1-k}}{c+k(1-c)/(mq)}
=\frac{1-q}{1-p}.}
\]

Clearing denominators gives a polynomial of degree at most `m`, with a unique physically admissible root. More strongly, for fixed `0<q<p<1`,

\[
\boxed{c_m^*\sim\frac{p}{p-q}(1-p)^m,\qquad m\to\infty.}
\]

The proof separates the `K=0` term; the remaining expectation converges to `q/p`. This predicts an exponentially small optimal cash reserve despite a positive cash fraction for every finite `m`. Example `p=0.6,q=0.5`: `c_2=0.6153846154`, `c_5≈0.1730977056`, `c_10≈0.001148927919`, `c_20≈8.1475431×10^−8`.

### (e) Formal total-wager-first outer optimization in general

For fixed cash `c`, maximize `G` under `Σqg=1−c`, and let `lambda(c)` denote the Lagrange multiplier on this inner expenditure budget. Define `V(c)` as the resulting value. The envelope theorem and the identity `E(W/W)=1` yield

\[
\boxed{V'(c)=\frac{1-\lambda(c)}c.}
\]

Hence the interior optimal cash is the root `lambda(c*)=1`. This is an **exact scalar outer characterization** but not yet a faster algorithm: evaluation of `lambda(c)` ordinarily still requires a multidimensional inner optimization.

## 9. Numerically reproduced small benchmark cases

All values in this section were independently re-evaluated during compilation of this note with SciPy's scalar root finding and direct constrained optimization; treat the displayed digits as floating-point checks, **not proof of interval-certified accuracy**.

### Two ternary events (both with two active wagers)

Original multinomial probabilities and bookmaker state prices:

| Event | `p` | original `q` | Active states |
|---|---|---|---|
| A | `(0.50,0.32,0.18)` | `(0.46,0.31,0.35)` | 1,2 |
| B | `(0.55,0.30,0.15)` | `(0.48,0.29,0.34)` | 1,2 |

Coarsened inactive **fair** price is `q_A0=1−0.46−0.31=0.23` and `q_B0=1−0.48−0.29=0.23`, not the bookmaker's original third-state prices.

The two-event contractive solver yields

\[
c^*\approx 0.45516523784086,\quad
(u_1,u_2)\approx(0.28688003,0.23440194),\quad
(v_1,v_2)\approx(0.48324698,0.37326481).
\]

Hence total wager `1−c*≈0.54483476215914`, and actual stakes are approximately

\[
(x_{A1},x_{A2},x_{B1},x_{B2})
\approx(0.131965,0.072665,0.231959,0.108247).
\]

`G*≈0.02822395786`. Direct constrained optimization agrees; the reconstructed budget residual was near floating-point roundoff. Starting the fixed-point iteration at `v=0`, cash estimates after 10 and 20 maps are approximately `0.4629771701` and `0.4552905176`, tending to `0.4551652378`.

### Three ternary events (two active wagers each)

Use the two events just above plus

\[
p_C=(0.42,0.38,0.20),\qquad
q_C=(0.35,0.40,0.44),\qquad A_C=\{1,2\}.
\]

A cyclic normalized block-Stieltjes solver, initialized at cash 1 and zero wagers, produced after a few sweeps

\[
\begin{aligned}
c^*&\approx 0.28939750543,\\
g_A^*&\approx(0.27662763,0.22536918),\\
g_B^*&\approx(0.46764658,0.35974547),\\
g_C^*&\approx(0.37244222,0.13584506),\\
G^*&\approx0.03982386511090.
\end{aligned}
\]

Direct SLSQP optimization agreed to displayed precision. Growth after complete sweeps 1–5 was approximately `0.03971856584`, `0.03982366545`, `0.03982386368`, `0.039823865109`, `0.039823865111`: consistent with monotone improvement.

## 10. Solver architecture and practical benchmark plan

Maintain **four complementary solver families**, all sharing the same eventwise support preprocessing and transform oracle:

| Family | Update | Global feature | Likely bottleneck |
|---|---|---|---|
| A. Contractive two-event fixed point | Scalar Stieltjes inversions | Proven uniform factor `<=1−pi0` | Slow if inactive probability small |
| B. Normalized multi-event block ascent | Exact inverse-Stieltjes event blocks + renormalization | Monotone growth; convergence under regularity | Many sweeps / many scalar inversions |
| C. Transform Newton–CG / L-BFGS | Shared Laplace gradient, matrix-free Hessian-vector products | Fast local convergence / inexpensive derivatives | Conditioning and line search |
| D. KL-mixture EM | Multiplicative cash/actual-stake update | Simple positive, budget-preserving baseline | Slow near optimum |

**Hybrid recommended:** use A for two-event problems, or B for general `m`, until a moderate gap bound is reached, then switch to C; use D as a simple reference implementation. Since B's per-block normalization is exact, its outputs are feasible candidate warm starts for C.

Benchmark against an explicit joint-state enumeration **only for small instances** to validate derivatives and solutions. For large instances, never enumerate `∏_l(|A_l|+1)` states. Test `m=2,3,5,10,20,50`, active outcomes 1–100 per event, edges ranging from tiny to large, varying inactive masses, nearly tied ratios, and cash values approaching machine epsilon. Metrics: runtime, total Laplace node evaluations, scalar inverse evaluations, sweeps, Newton/CG steps, objective, budget error, minimum stake, and **certified** global gap.

Additional implementation precautions:

- Check positivity of cash and valid root brackets at **each** inversion; when inactive probabilities vanish, the standing theorem needs revision.
- Prefer computing `x=q*g` only at the end; mixing payout increments and actual stakes is a common source of errors.
- Sorting is performed within **each event**; there is no exponential support search.
- For an inactive state under the *original* bookmaker, use its original `q` only for inactivity certificates; `qbar_0=1−Q_A` is the fictitious fair price for the **aggregate inactive state**.
- Distinguish the full parlays optimum from singles-only: multiplicative versus additive wealth.
- Check numerical quadrature truncation and rounding errors when cash is extremely small, particularly for the all-inactive state.
- KKT inequalities at threshold ties should be checked explicitly; some canonical portfolio representations cease to be unique.
- For the two-event contraction solver, a rigorous bound on **inexact fixed-point residuals** must include root-evaluation errors; the idealized `(POSTERIOR)` bound presumes exact `T`.

## 11. Research status and open mathematical targets

### Established here at the level of derivations / proof sketches

1. Published active-set invariance under independent simultaneous wagering and the isolated-event greedy support rule.
2. Previously derived transform separation of objective and all required derivatives.
3. Exact KL mixture identity, full-parlay information-projection gap, and fixed-marginal dual.
4. Reciprocal-Stieltjes stake contraction and explicit cash bounds.
5. Two-event elimination into `min(a,b)` unknowns; exact scalar recovery of other-event wagers.
6. **Two-event global contraction** with factor `1−pi0`, plus an a posteriori fixed-point certificate and cash brackets.
7. Symmetric diagonally dominant M-matrix Jacobian for two-event reduced first-order equations.
8. Unnormalized concave objective and block exact inversions; renormalization improves the auxiliary objective and hence normalized log-growth after a block.
9. Special one-scalar polynomial/radical cases and asymptotic identical-binary cash reserve.

These derivations should be audited independently before publication, particularly any use of global convergence in the presence of numerical errors or threshold degeneracies. Do not present the newer theorems as already published or independently peer-reviewed.

### Priority research questions

**P1 — Global contraction for `m >= 3`.** Analyze block cross-sensitivities and see whether the all-inactive mass or a weighted Perron–Frobenius norm implies a strict bound `rho(C)<1`. A naive unweighted row-sum bound may exceed 1. Find a counterexample if no uniform bound holds.

**P2 — Complexity of scalar inversion.** Can one derive a **single-variable** total-wager reduction for heterogeneous multiple events, or a compression of all complementary Stieltjes transforms to a few moments / common scalars? Do not confuse a scalar *outer value function* with an implementable scalar closed form.

**P3 — Fastest actual numerical method.** Does certified block inversion beat transform Newton–CG on large heterogeneous markets? Can both share one quadrature oracle with polynomial/exponential-sum preconditioning?

**P4 — Global linear rate for normalized multi-event block ascent.** Its monotone ascent and stationary-limit behavior are clear from the concave formulation, but obtain explicit global rates and error bounds beyond the general optimality gap certificate.

**P5 — Certified quadrature.** Derive uniform relative/absolute error estimates for `1/W`, `1/W²`, and log wealth over a known positive interval `[c,Wmax]`; integrate them into the scalar inverses, fixed-point residual, and global gap certificate.

**P6 — Near-boundary and degenerate cases.** Analyze optimal cash tending to 0, vanishing inactive probabilities, inactive threshold ties, events with zero active states, and the possibility of redundant or nonunique portfolio representations.

**P7 — Novelty/literature.** Compare inverse-Stieltjes reciprocal-additive scaling to classical water-filling, matrix scaling, iterative proportional fitting, reciprocal Sinkhorn variants, EM for mixtures, and multi-marginal reverse-KL projection. These analogies do not establish novelty; locate exact antecedents before writing claims of originality.

**P8 — Closed-form classification.** Identify classes beyond two binary and identical binary markets where total cash alone determines all wagers rationally/algebraically; in particular audit `2×2` active-outcome cases and polynomial elimination degrees.

## 12. Instructions for the next AI or research collaborator

1. **First audit, then extend.** Re-derive equation (S), the two-event contraction (CONTRACTION), and the normalized block improvement identity independently. Explicitly state all positivity assumptions and check boundary/tie cases.
2. **Do not rediscover old components as new.** Eventwise support independence and transform separation were already known in this project. The open gains are optimization reductions and convergence/certification.
3. **Preserve distinctions:** `q` original bookmaker prices versus `qbar` aggregate fair prices; payouts `g` versus expenditures `x=qg`; singles-only additive wealth versus full-parlay multiplicative wealth; mathematical convergence versus quadrature-limited numerical convergence.
4. **Implement at least two truly different algorithms** (two-event contractive fixed point and multi-event normalized block inversion), plus a direct small-instance optimizer for verification.
5. **Test assertions, do not trust decimals alone.** Publish random-seed reproducibility, full input tables, optimality residuals, budget feasibility, and where possible error intervals.
6. **Target a significant theorem rather than only parameter tuning:** derive a general multi-event contraction or a genuine cash-only scalar parameterization, or prove an obstruction to one.

### Suggested immediate research prompt

> Continue the research on fast simultaneous independent multinomial Kelly wagering using the handoff note. Independently audit the globally contractive two-event inverse-Stieltjes map and the normalized unnormalized-functional block algorithm. Then seek a quantitative contraction/linear-convergence theorem for arbitrarily many events, preferably using joint inactive mass, weighted cross-sensitivity matrices, or reverse-KL geometry. Compare rigorously against transform-factorized Newton–CG. Distinguish existing proved support invariance and Laplace separation from the genuinely new algorithmic results, and avoid claiming that optimal cash alone determines arbitrary heterogeneous stakes unless you establish such a parameterization.

---

*Research provenance: synthesis of the project's earlier support and Laplace-separation results, the coarsened shadow-KL discussion, and subsequent derivations of scalar inversions, exact block algorithms, two-event contraction, and cash-first special cases; prepared as a standalone transfer document on 15 October 2026.*
