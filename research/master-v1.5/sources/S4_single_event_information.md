# Implicit-Cash Full Kelly Wagering: Information-Theoretic Extension, Repairs, and Research Handoff

**Research checkpoint:** 15 October 2026  
**Primary research source:** Christopher D. Long, *Single-Event Multinomial Full Kelly via Implicit State Positions*, arXiv:2603.13581v1 (13 March 2026), https://arxiv.org/abs/2603.13581 and https://arxiv.org/html/2603.13581  
**Historical source:** Thomas M. Cover and Joy A. Thomas, *Elements of Information Theory*, 2nd ed., **Solutions to Problems** (dated 17 October 2006), Chapter 6, Problem 2, “Horse race with subfair odds,” printed pp. 140–145 (PDF pages approximately 141–146). A copy was supplied in the originating conversation as `Elements of information theory-solutions.pdf`.  
**Purpose:** A self-contained technical checkpoint for revising the paper and for transfer to another AI/research conversation. **This is not an assertion that all statements or extensions are novel.**

## Executive research summary

The original article gives a short implicit-cash derivation of the *classical* full-Kelly solution for a **single event with mutually exclusive outcomes**, cash, nonnegative outcome stakes, and arbitrary quoted odds. Cash contributes the same terminal wealth in every state and therefore corresponds, in outcome-`i` payoff units, to an implicit stake `c q_i`. The optimal explicit wager is

\[
\boxed{x_i^*=(p_i-c^*q_i)_+,\qquad A=\{i:p_i/q_i>c^*\}.}
\]

The new information-theoretic result replaces unnormalized bookmaker state prices by an **optimal fair shadow probability measure** that is componentwise dominated by them. Assuming strictly positive subjective probabilities and strict overround,

\[
\boxed{
\max_{c+\sum_i x_i=1,\ c,x_i\ge 0}
\sum_i p_i\log\left(c+\frac{x_i}{q_i}\right)
=\min_{\substack{s_i\ge0,\ \sum_i s_i=1\\s_i\le q_i}}
D_{\rm KL}(P\Vert S).
}
\tag{T1}
\]

An explicit minimizer and portfolio attain equality:

\[
\boxed{\quad s_i^*=\min\left\{q_i,\frac{p_i}{c^*}\right\},\quad
\sum_i s_i^*=1,\quad x_i^*=(p_i-c^*q_i)_+,\quad
P=c^*S^*+X^*.\quad}
\tag{T2}
\]

The proof needs only the **log-sum inequality / Jensen / Gibbs inequality**, one scalar monotone normalization, and elementary arithmetic: no KKT conditions or Lagrange multipliers. It also gives a dual-optimality certificate, lossless coarsening of inactive states, exact KL regret, a three-term global regret decomposition, and quantitative stability.

**Historical significance, carefully stated:** Cover–Thomas, Chapter 6, Problem 2, actually starts from a normalized implicit-position KL identity, explicitly finds that its KL and normalization terms compete when the odds are subfair, and instead invokes calculus and Kuhn–Tucker conditions. Our construction resolves the *specific obstruction in that elementary argument* by choosing a **fair, dominated shadow measure**. The general utility/entropy duality is already known; the targeted contribution is this concrete, elementary presentation and resulting structural identities. A prior-art search did not establish universal novelty.

**Important corrections:** (i) an arbitrary support produces an embedding into a *constrained subset* of a fair-market probability simplex, not an unrestricted equivalence of portfolio spaces; (ii) in the original arXiv proof, dropping the implicit-stake lower bounds for fixed cash produces a **relaxation**, although feasibility at the proposed solution can make the relaxation sharp; (iii) under **strict overround**, the optimal **entire portfolio** `(c,x)` is unique, including threshold ties, despite the more cautious uniqueness wording in arXiv v1.

---

## 1. Mathematical model, terminology, assumptions

Fix a single event with outcomes `i=1,...,n`:

\[
p_i>0,\qquad \sum_{i=1}^n p_i=1,\qquad
q_i>0,\qquad Q:=\sum_{i=1}^n q_i>1.
\tag{1.1}
\]

Here `p_i` are *subjective* (physical) probabilities, `q_i=1/O_i` are unnormalized bookmaker state prices associated with decimal odds `O_i` (the original paper assumes `O_i>1`), and `Q>1` denotes **strict bookmaker overround**. All logarithms and KL divergences in this note are in natural units (nats). Initial wealth is normalized to one.

Choose retained cash `c>=0` and nonnegative explicit stakes `x_i>=0` satisfying

\[
c+\sum_i x_i=1.
\tag{1.2}
\]

If outcome `i` occurs, terminal wealth and expected log growth are

\[
W_i(c,x)=c+\frac{x_i}{q_i},\qquad
G(c,x)=\sum_i p_i\log W_i(c,x).
\tag{1.3}
\]

Portfolios with `W_i=0` for a state with positive `p_i` have `G=-infinity` and cannot optimize because the all-cash portfolio gives `G=0`. We use `X=(x_1,...,x_n)` for the vector of explicit stakes, **not** a random outcome.

Definitions:

- *Active support* `A={i:x_i^*>0}={i:p_i>c^*q_i}`; *inactive* `B=A^c` includes **ties** `p_i=c^*q_i`.
- *Quoted edge ratio* `r_i=p_i/q_i` (do not confuse this with the induced probability distribution `R` used later).
- *Actual-market implicit position* `y_i=x_i+cq_i=q_iW_i`.
- *Shadow-market implicit position* `\widetilde y_i=x_i+cs_i^*`, **which equals `p_i` only at the optimum**.
- *Shadow capped simplex* `\mathcal S(q)={S\in\Delta_n:s_i\le q_i\ \forall i}`. This is nonempty under `Q>1`; for example `s_i=q_i/Q` belongs to it.

The actual and shadow state-price vectors differ on inactive states. Their interpretation must not be conflated, even though the **optimal portfolio has the same payoffs under both**.

## 2. Exact original implicit-cash formulas

The original paper derives, for a support `A` with `Q_A=\sum_{i\in A}q_i<1`,

\[
c_A=\frac{1-P_A}{1-Q_A}=\frac{P_{A^c}}{1-Q_A},\qquad
x_i=p_i-c_Aq_i\quad(i\in A),\qquad x_j=0\quad(j\notin A),
\tag{2.1}
\]

provided the advertised active stakes are positive. It then sorts `r_i=p_i/q_i` decreasingly and grows a prefix while the next ratio exceeds the current cutoff. This is a sorting plus linear-scan algorithm of `O(n log n)` comparison complexity, with an `O(n)` scan after sorting. The optimal payoff has the clipped form

\[
\boxed{W_i^*=\max\{c^*,p_i/q_i\}.}
\tag{2.2}
\]

The original paper explicitly calls the allocation formula classical and describes its main contribution as a shorter, transparent derivation. The new entropy discussion should preserve that framing, rather than asserting that the Kelly water-filling answer was unknown.

**A cleaner characterization of the cash threshold:** Define

\[
F(c)=\sum_{i=1}^n\min\left(q_i,\frac{p_i}{c}\right),\qquad c>0.
\tag{2.3}
\]

Then `F(0+)=Q>1` and `F(1)<=1`. Continuity and strict decrease *after at least one coordinate leaves its capped plateau* give a **unique** `c^*\in(0,1]` with

\[
\boxed{F(c^*)=1.}
\tag{2.4}
\]

The identity `min(p_i,cq_i)=c min(p_i/c,q_i)` proves

\[
\sum_i(p_i-c^*q_i)_+
=1-\sum_i\min(p_i,c^*q_i)
=1-c^*.
\tag{2.5}
\]

Thus `(c^*,x^*)` is automatically budget-feasible. There is no all-states-active optimum under *strict* overround and `p_i>0`, because at least one cap must be inactive to reduce `\sum_i q_i>1` to a probability distribution.

A useful all-cash criterion follows immediately:

\[
\boxed{c^*=1\ \Longleftrightarrow\ p_i\le q_i\text{ for every }i.}
\tag{2.6}
\]

Under the opposite condition, at least one wager is positive and `0<c^*<1`.

## 3. Principal new elementary theorem: capped-simplex KL duality

### Theorem 3.1 (overround log-growth / fair-shadow KL duality)

Under (1.1),

\[
\boxed{G^*:=\max_{c,x}G(c,x)=\min_{S\in\mathcal S(q)}D_{\rm KL}(P\Vert S).}
\tag{3.1}
\]

The unique minimizer is

\[
\boxed{s_i^*=\min\left\{q_i,\frac{p_i}{c^*}\right\},}
\tag{3.2}
\]

where `c^*` is the unique root of (2.4). The unique optimal portfolio and its terminal payoff are

\[
\boxed{x_i^*=(p_i-c^*q_i)_+,\qquad
W_i^*=\max\left(c^*,\frac{p_i}{q_i}\right)=\frac{p_i}{s_i^*}.}
\tag{3.3}
\]

### Proof without differentiation or multipliers

Take any feasible `(c,x)` and any `S\in\mathcal S(q)` with positive coordinates. As `s_i/q_i<=1`,

\[
\sum_i s_iW_i
=c+\sum_i x_i\frac{s_i}{q_i}
\le c+\sum_i x_i=1.
\tag{3.4}
\]

The log-sum inequality (or Jensen) gives

\[
\begin{aligned}
G(c,x)
&=D_{\rm KL}(P\Vert S)+\sum_i p_i\log\frac{s_iW_i}{p_i}\\
&\le D_{\rm KL}(P\Vert S)+\log\left(\sum_i s_iW_i\right)\\
&\le D_{\rm KL}(P\Vert S).
\end{aligned}
\tag{3.5}
\]

Hence `sup G <= inf D`. Choose `c^*` by (2.4), define `S^*` by (3.2) and `X^*` by (3.3). Feasibility was checked in (2.5), and the pointwise identity

\[
\boxed{p_i=c^*s_i^*+x_i^*}
\tag{3.6}
\]

implies

\[
W_i^*=c^*+\frac{x_i^*}{q_i}=\frac{p_i}{s_i^*}.
\tag{3.7}
\]

Indeed, for active outcomes `s_i^*=q_i`, and for inactive outcomes `x_i^*=0` and `p_i=c^*s_i^*`. Consequently

\[
\sum_i s_i^* W_i^*=\sum_i p_i=1,
\quad \frac{s_i^*W_i^*}{p_i}=1,
\quad G(c^*,x^*)=D_{\rm KL}(P\Vert S^*).
\tag{3.8}
\]

Both inequalities in (3.5) attain equality. This proves the primal optimum and simultaneously certifies `S^*` as a dual minimizer. Strictness of Jensen for distinct wealth vectors and the strict overround injectivity argument in §9 give uniqueness of the portfolio. `S^*` is also the unique KL minimizer because `P>0` makes `D(P||S)` strictly convex in `S` on the positive orthant. QED.

### Core interpretation

Under the *shadow* **fair** market, the cash holding contributes implicit positions `c^*s_i^*`, which together with the explicit wagers sum exactly to subjective probabilities:

\[
\boxed{P=c^*S^*+X^*.}
\tag{3.9}
\]

Under the *actual* bookmaker market, the implicit positions instead equal `c^*q_i`, so the full vector `c^*q_i+x_i^*` is generally **not normalized** (its sum is `1+c^*(Q-1)>1`). The shadow prices equal the quoted prices on active outcomes; the overround is absorbed by price reductions on inactive outcomes. The optimal terminal payoff is the likelihood ratio `dP/dS^*`.

### A more general pointwise certificate (useful for algorithms)

For **every** positive `S\in\mathcal S(q)` and positive-payoff portfolio `W`, define

\[
m_S(W):=\sum_i s_iW_i\in(0,1],\qquad
R_i^S(W):=\frac{s_iW_i}{m_S(W)}.
\]

Then the identity

\[
\boxed{
D_{\rm KL}(P\Vert S)-G(W)
=D_{\rm KL}(P\Vert R^S(W))-\log m_S(W)
}
\tag{3.10}
\]

is exact. Each term on the right is nonnegative. This is a **primal–dual gap certificate**, not just an inequality, and specializes to regret at `S=S^*`. For candidate `S` it provides a computable *upper bound* on optimal growth; any valid portfolio gives a lower bound.

## 4. Exact coarsening to a fair market

### 4.1 Arbitrary eligible traded subset: exact embedding, but NOT full-simplex equivalence

Let `T` be any proper subset (possibly empty) such that `Q_T=\sum_{i\in T}q_i<1`. Restrict bets to `T`. Set

\[
P_{T^c}=1-P_T,
\quad P^T=(p_i)_{i\in T}\oplus P_{T^c},
\quad Q^T=(q_i)_{i\in T}\oplus(1-Q_T).
\tag{4.1}
\]

For a feasible portfolio supported on `T`, define

\[
z_i=x_i+cq_i\ (i\in T),\qquad z_\bot=c(1-Q_T).
\tag{4.2}
\]

This **is** a probability distribution: `\sum_{i\in T}z_i+z_\bot=1`. Its payoff in the fair reduced market is `z_i/q_i` on an active individual state and `z_\bot/(1-Q_T)=c` on the aggregate complement. Therefore the equality

\[
\boxed{
G(c,x)=D_{\rm KL}(P^T\Vert Q^T)-D_{\rm KL}(P^T\Vert Z)
}
\tag{4.3}
\]

holds **for every feasible portfolio supported on any such `T`**, without optimality assumptions. Zero terminal wealth produces extended-real divergence and growth; stick to positive payoffs when manipulating finite differences.

**Essential repair:** Not every `Z` in the fair simplex is representable by nonnegative `(c,x)`. Inverting the map gives

\[
c=\frac{z_\bot}{1-Q_T},\quad
x_i=z_i-\frac{q_i}{1-Q_T}z_\bot.
\tag{4.4}
\]

Therefore the *exact feasible image* is the constrained convex polytope

\[
\boxed{Z\in\Delta_{|T|+1},\qquad
z_i\ge\frac{q_i}{1-Q_T}z_\bot\quad (i\in T).}
\tag{4.5}
\]

Do **not** call the map an unrestricted equivalence of portfolio spaces. It is an embedding in a fair market **with additional linear constraints**; dropping these constraints is a relaxation.

The unrestricted fair optimum `Z=P^T` is attainable iff

\[
\boxed{p_i\ge c_Tq_i\quad(i\in T),\qquad
c_T:=\frac{P_{T^c}}{1-Q_T}.}
\tag{4.6}
\]

When attainable, it gives the **exact** optimizer within portfolios supported on `T`:

\[
\boxed{c=c_T,\quad x_i=p_i-c_Tq_i\ (i\in T),\quad x_j=0\ (j\notin T).}
\tag{4.7}
\]

This does **not** assert global optimality over portfolios that may bet outside `T`. To establish that one needs a global certificate, such as Theorem 3.1.

### 4.2 Optimal subset: fair relaxation is exact at the optimum

Let `A={i:p_i>c^*q_i}` and `B=A^c`. Define

\[
P_B=\sum_{i\in B}p_i,\qquad Q_A=\sum_{i\in A}q_i.
\]

Because `S^*` is positive and equals `q` on `A`, necessarily `Q_A<1` and

\[
\boxed{c^*=\frac{P_B}{1-Q_A}.}
\tag{4.8}
\]

At `T=A`, condition (4.6) is satisfied strictly for all `i\in A`, so the *unrestricted* fair-market optimum `Z=P^A` is feasible. The fair-market upper bound therefore attains equality on this support, and Theorem 3.1 certifies global optimality. Thus

\[
\boxed{G^*=D_{\rm KL}(P^A\Vert Q^A)}
\tag{4.9}
\]

where

\[
P^A=(p_i)_{i\in A}\oplus P_B,\qquad
Q^A=(q_i)_{i\in A}\oplus(1-Q_A).
\]

The aggregate inactive price is `1-Q_A`, **not** `\sum_{i\in B}q_i`. Their difference is exactly the entire bookmaker overround:

\[
\sum_{i\in B}q_i-(1-Q_A)=Q-1.
\tag{4.10}
\]

This captures how the shadow measure eliminates the overround on the cash-financed inactive aggregate.

### 4.3 Sufficiency and lossless aggregation

For inactive `i\in B`,

\[
s_i^*=p_i/c^*,\qquad \frac{p_i}{s_i^*}=c^*.
\tag{4.11}
\]

Therefore

\[
\boxed{P(\cdot\mid B)=S^*(\cdot\mid B).}
\tag{4.12}
\]

Under the coarsening `i\mapsto i` on `A` and `i\mapsto\bot` on `B`, the KL chain rule gives

\[
D_{\rm KL}(P\Vert S^*)
=D_{\rm KL}(P^A\Vert Q^A)
+P_BD_{\rm KL}(P(\cdot\mid B)\Vert S^*(\cdot\mid B)).
\tag{4.13}
\]

The conditional divergence is exactly zero. The coarsening is a **sufficient statistic for the binary experiment `\{P,S^*\}`**, in the precise sense that the likelihood ratio is constant on the merged cell. Be careful: it is not a statement of sufficiency for *arbitrary* market/reference distributions.

## 5. Quantitative KL projection theorem

For any positive `S\in\mathcal S(q)`, start from `P=c^*S^*+X^*`. The following is an **identity**, not merely an inequality:

\[
\boxed{
\begin{aligned}
D_{\rm KL}(P\Vert S)-D_{\rm KL}(P\Vert S^*)
&=c^*D_{\rm KL}(S^*\Vert S)
 +\sum_{i\in A}x_i^*\log\frac{q_i}{s_i}.
\end{aligned}}
\tag{5.1}
\]

Here `s_i^*=q_i` on `A`. Since `s_i<=q_i`, every term in the residual sum is nonnegative, yielding

\[
\boxed{D_{\rm KL}(P\Vert S)-G^*\ge c^*D_{\rm KL}(S^*\Vert S).}
\tag{5.2}
\]

The inequality is exact if the competing `S` agrees with `S^*` on all active outcomes (`s_i=q_i` for `i\in A`). This may or may not allow distinct admissible `S`, depending on the number of inactive states and their caps. By Pinsker (natural logarithms),

\[
\boxed{D_{\rm KL}(P\Vert S)-G^*\ge\frac{c^*}{2}\|S-S^*\|_1^2.}
\tag{5.3}
\]

Equivalently, if a candidate shadow probability distribution is within `\varepsilon` of optimal KL value, then

\[
\|S-S^*\|_1\le\sqrt{2\varepsilon/c^*}.
\tag{5.4}
\]

This is a useful dual-solution stability guarantee. In a paper, make this a corollary after the main construction and coarsening.

## 6. Exact regret: two-term, three-term, and pure coarsened KL

### 6.1 General two-term decomposition

For an arbitrary admissible **positive-payoff** portfolio `W`, set

\[
m(W):=\sum_i s_i^*W_i
=c+\sum_i x_i\frac{s_i^*}{q_i}\le1,
\quad R_i(W):=\frac{s_i^*W_i}{m(W)}.
\tag{6.1}
\]

Equation (3.10) at `S=S^*` implies

\[
\boxed{G^*-G(W)=D_{\rm KL}(P\Vert R(W))-\log m(W).}
\tag{6.2}
\]

Interpret the first term as **information mismatch** and the second as **shadow-pricing leakage** due to stakes placed where `s_i^*<q_i`. Precisely,

\[
\boxed{m(W)=1-\sum_{i\in B}x_i\left(1-\frac{p_i}{c^*q_i}\right).}
\tag{6.3}
\]

Pricing leakage is zero for portfolios supported on `A`, but also permits stakes on *tied* inactive states where `p_i=c^*q_i`. Do not claim it vanishes *only* for portfolios strictly supported on `A`.

### 6.2 New three-term global decomposition

Put `R_B=\sum_{i\in B}R_i` and coarsen

\[
\overline R=(R_i)_{i\in A}\oplus R_B.
\]

Applying the KL chain rule inside `B` gives

\[
\boxed{
\begin{aligned}
G^*-G(W)
={}&D_{\rm KL}(P^A\Vert\overline R)\\
&+P_BD_{\rm KL}\big(P(\cdot\mid B)\Vert R(\cdot\mid B)\big)\\
&-\log m(W).
\end{aligned}}
\tag{6.4}
\]

All three terms are nonnegative. They measure distinct sources of loss:

1. **Aggregate allocation error:** wrong allocation among the individually active states and the inactive aggregate.
2. **Within-inactive-state differentiation:** unnecessary payoff variation inside states for which the optimal likelihood ratio is constant.
3. **Pricing leakage:** paying more than the fair shadow price for wagers on inactive outcomes.

A weaker but directly usable stability bound is

\[
G^*-G(W)
\ge \frac12\|P^A-\overline R\|_1^2+(1-m(W)),
\tag{6.5}
\]

by Pinsker and `-log m>=1-m`, with a further nonnegative within-`B` KL term omitted.

### 6.3 Exactly supported on `A`: pure KL regret

If `x_i=0` for every `i\in B`, then `m(W)=1`, and `R(\cdot\mid B)=P(\cdot\mid B)` because `W_i=c` throughout `B`. The coarsened `\overline R` equals the vector `Z` defined in (4.2). Hence

\[
\boxed{
G^*-G(c,x)=D_{\rm KL}(P^A\Vert Z).
}
\tag{6.6}
\]

This is the **same exact KL regret identity as in a complete fair market**, but on the smaller outcome space formed by retaining individually active outcomes and merging all inactive outcomes. It holds for **every** admissible portfolio supported on `A`, not just infinitesimal perturbations or portfolios near optimality. Pinsker implies

\[
G^*-G(c,x)\ge\frac12\|P^A-Z\|_1^2.
\tag{6.7}
\]

These are arguably the most compelling structural consequences for the revised article.

## 7. Cover–Thomas (2006) historical comparison: exact mathematical bridge

Cover–Thomas, *Solutions to Problems*, Chapter 6, Problem 2, explicitly asks about horse-race gambling with cash and **subfair** odds (`\sum_i 1/o_i>1`). In their *Approach 1: Relative Entropy*, equations (6.18)–(6.20), they introduce

\[
K=1+c(Q-1),\qquad
v_i=\frac{x_i+cq_i}{K}
\tag{7.1}
\]

and obtain, in our notation,

\[
\boxed{G(c,x)=\sum_i p_i\log\frac{p_i}{q_i}+\log K-D_{\rm KL}(P\Vert V).}
\tag{7.2}
\]

For `Q<=1`, they can achieve the appropriate normalization and zero divergence together by fully investing in proportional stakes. But for `Q>1`, greater cash increases `K`, while minimizing KL pulls in a different direction. They explicitly explain that the relative-entropy route does not settle this case and turn to calculus/Kuhn–Tucker conditions; their later equations (6.40)–(6.45) deliver the water-filling portfolio (the same familiar answer as in arXiv:2603.13581).

They separately give a deterministic improvement argument (equations (6.21)–(6.26)): starting from full wagering, subtract a common terminal-payoff floor from all wagers and convert it to cash, thereby improving every terminal payoff under overround. This closely anticipates the **implicit-cash** economic intuition, but they do not combine that argument with a fair shadow measure to complete the entropy proof.

Our *explicit answer* to their obstruction is **not** to optimize the two competing terms in (7.2). Instead, for `S\le q`, define

\[
m_S=\sum_i s_iW_i\le1,\qquad R_i^S=s_iW_i/m_S,
\]

and rewrite exactly

\[
\boxed{G(W)=D_{\rm KL}(P\Vert S)+\log m_S-D_{\rm KL}(P\Vert R^S).}
\tag{7.3}
\]

Both correction terms now have the desired **nonpositive** sign. Choose `S=S^*` and the implicit-cash portfolio: both vanish simultaneously. This provides a simple, self-contained Jensen/Gibbs proof where the manual substituted KKT machinery.

**Recommended historical claim:** “The Cover–Thomas solutions manual identifies an obstruction to a naive relative-entropy proof for subfair odds; the implicit-cash shadow-measure construction removes that obstruction.” **Do not claim:** “We discovered the general entropy duality of log-optimal investing,” or “We discovered the optimal water-filling stakes.”

**Source pointers:** uploaded Cover–Thomas manual, Chapter 6 Problem 2, *Approach 1*, printed p. 141 / PDF p. 142 (eqs. 6.18–6.20); common-payoff conversion, printed p. 142 / PDF p. 143 (eqs. 6.21–6.26); KKT and water filling, printed pp. 143–145 / PDF pp. 144–146 (eqs. 6.37–6.48). Cover–Thomas's first page of the problem is printed p. 140 / PDF p. 141. Check page labels in the actual manual before typesetting citations.

## 8. Worked numerical example (two active, two inactive states)

Choose

\[
P=(0.50,0.25,0.15,0.10),\qquad
q=(0.40,0.28,0.25,0.20),\qquad Q=1.13.
\]

The edge ratios are `(1.25, 0.892857..., 0.60, 0.50)`. The active set is `A={1,2}`; `B={3,4}`. The cutoff, stakes, and shadow prices are

\[
c^*=\frac{0.25}{1-0.68}=0.78125=\frac{25}{32},
\]

\[
X^*=(0.1875,0.03125,0,0),\quad
S^*=(0.40,0.28,0.192,0.128),
\]

and

\[
c^*S^*+X^*=(0.50,0.25,0.15,0.10)=P.
\]

The actual bookmaker implicit positions `cq` are **different** from the shadow implicit positions `cs^*` on outcomes 3 and 4. The wealth vector is

\[
W^*=\bigl(1.25,\;0.25/0.28,\;0.78125,\;0.78125\bigr).
\]

The coarsened probability distributions are

\[
P^A=(0.50,0.25,0.25),\qquad
Q^A=(0.40,0.28,0.32).
\]

All the following agree exactly:

\[
G^*=\sum_i p_i\log W_i^*
=D_{\rm KL}(P\Vert S^*)
=D_{\rm KL}(P^A\Vert Q^A).
\]

For numerical testing, also use an arbitrary feasible portfolio supported on `{1,2}` to confirm (4.3)/(6.6), then a portfolio with stakes on `{3,4}` to confirm the three nonnegative terms in (6.4).

## 9. Repairs and qualifications to the original paper and new presentation

### 9.1 Repair: uniqueness of the actual portfolio under strict overround

The arXiv v1 text (Model and Theorem 3 discussion) suggests that threshold ties can cause nonuniqueness of `(c,x)`, although terminal wealth is unique. Under **strict overround**, this is too cautious: the portfolio is **uniquely determined** by terminal wealth.

Indeed, for any feasible portfolio,

\[
\sum_i q_iW_i
=\sum_i q_i\left(c+\frac{x_i}{q_i}\right)
=cQ+\sum_i x_i
=1+c(Q-1).
\tag{9.1}
\]

If `Q\ne1`, the cash holding is reconstructed uniquely from the payoff vector:

\[
\boxed{c=\frac{\sum_iq_iW_i-1}{Q-1};\qquad x_i=q_i(W_i-c).}
\tag{9.2}
\]

All `p_i>0` make `G=\sum_i p_i\log W_i` strictly concave as a function of positive terminal wealth, and the feasible payoff set is convex. Its optimal payoff is therefore unique, so (9.2) makes the **entire optimal `(c,x)` unique whenever `Q>1`**, irrespective of ties. This is a genuine small strengthening/correction to include in a revision.

For **fair** `Q=1`, the map is not injective: suitable alterations of the cash-versus-complete-outcome-bundle allocation reproduce identical payoff vectors. In that regime nonuniqueness is real and requires distinct wording. Distinguish (a) a tied edge ratio, (b) unique optimal payoff, and (c) market redundancy arising from `Q=1`.

### 9.2 Repair: fixed-cash weighted-Jensen step is initially a relaxation

In the original paper, for fixed cash `c` and a declared bet support `A`, effective stakes `y_i=x_i+cq_i` must satisfy

\[
\boxed{y_i\ge cq_i\quad(i\in A),\qquad
\sum_{i\in A}y_i=1-c(1-Q_A).}
\tag{9.3}
\]

Optimizing `\sum_{i\in A}p_i\log y_i` over all positive `y_i` with the sum constraint, *without* the floors `y_i\ge cq_i`, is a **relaxation**, not literally an equivalent problem for arbitrary fixed `c`. The relaxed optimum is proportional to `p_i`. When the eventual candidate `c_A` satisfies `p_i\ge c_Aq_i`, it is feasible and attains the relaxed upper bound; this correctly proves the fixed-support formula. State the relaxation-and-attainment logic explicitly or replace the fixed-support proof by §4's exact constrained-simplex KL representation.

### 9.3 Repair: do not overstate coarsened fair-market equivalence

Use §4.1's constraint (4.5), and say that the *unconstrained* fair-market optimum is attainable on a support satisfying (4.6), not that every fair-market distribution corresponds to a nonnegative bookmaker portfolio.

### 9.4 Correct the interpretation of cash

- **Actual bookmaker market:** `y_i=x_i+cq_i`; sum equals `1+c(Q-1)`.
- **Optimal shadow fair market:** `\widetilde y_i=x_i+cs_i^*`; at optimum it equals exactly `p_i` and sums to one.
- On active states `s_i^*=q_i`, so the explicit wager's payoff is identical in both markets. On inactive states, `x_i^*=0` and cash gives the same constant terminal payoff.
- Do **not** write that `P=cS^*+X` is an identity for arbitrary portfolios; it is an identity for the **optimal** one.

### 9.5 Boundary cases and honest scope

1. **All cash:** `c^*=1`, `A=empty`, `S^*=P` if `p_i\le q_i` for every `i`; `G^*=0`. In the coarsened space only the cash aggregate remains.
2. **Strict overround:** `c^*>0` and `B` nonempty when all `p_i>0`; no all-in optimum.
3. **Threshold ties:** place `p_i=c^*q_i` in `B`, since their explicit optimal stakes are zero. Their presence does not destroy strict-overround uniqueness of `(c,x)`.
4. **Zero physical probabilities:** `p_i>0` matters. If some `p_i=0`, positive cash may fail and `s_i^*=p_i/c` may be undefined at `c=0`. Handle this as a separate boundary extension, not an unqualified theorem.
5. **Fair/underround regimes:** the `S\le q` *probability* dual theorem is formulated for `Q>1`; it cannot simply be carried over to `Q<1` because `\mathcal S(q)` is empty there. See §10 for the separate simple treatment.
6. **Suboptimal portfolios with zero wealth:** `G=-infinity`; exact KL identities can be interpreted with extended values, but avoid illegal `infinity-infinity` algebra.
7. **Cash interest, fees, transaction costs, limits, overlapping securities:** not included in Theorem 3.1 unless explicitly transformed or re-proved.

## 10. Small additional provable generalizations

### 10.1 A complete three-regime picture (fair / superfair / subfair)

For `Q<=1`, Cover–Thomas's original normalized positions produce

\[
K=1+c(Q-1)\le1,\qquad V_i=\frac{x_i+cq_i}{K},
\]

so

\[
G(c,x)=\sum_i p_i\log\frac{p_i}{q_i}+\log K-D_{\rm KL}(P\Vert V).
\tag{10.1}
\]

- **Superfair / underround `Q<1`:** `K<=1`, so `G<=\sum_i p_i\log(p_i/q_i)` with equality at `c=0`, `x_i=p_i`. Full investment is optimal. (The entire optimal portfolio is unique because `Q\ne1`.) Expressing its value using the normalized market distribution `q/Q`, it is `D(P||q/Q)-\log Q`.
- **Fair `Q=1`:** `K=1` for every `c`, and `G<=D(P||q)`. Equality holds whenever `x_i+cq_i=p_i`, i.e. for `0\le c\le\min_i p_i/q_i`, subject to nonnegative positions. Different cash/stakes pairs can replicate the same terminal wealth.
- **Subfair / overround `Q>1`:** the original `K` increases with cash and no longer gives a clean upper bound; replace it with the dominated shadow measure `S^*` of Theorem 3.1.

This provides a concise and historically illuminating way to unify all three regimes while preserving their distinct dual structures.

### 10.2 Deterministic cash gross return other than one

Suppose the risk-free cash investment has gross return `R_0>0` and the wagering contracts have the same decimal odds `1/q_i`. Then

\[
W_i=R_0c+\frac{x_i}{q_i}
=R_0\left(c+\frac{x_i}{R_0q_i}\right).
\tag{10.2}
\]

Thus replace state prices by `\widetilde q_i=R_0q_i` and add `\log R_0` to the optimum log growth. Whenever `R_0Q>1`, the overround shadow theorem applies **verbatim** to `\widetilde q`:

\[
G^*=\log R_0+
\min_{S\in\Delta_n,\ s_i\le R_0q_i}D_{\rm KL}(P\Vert S).
\tag{10.3}
\]

This is a valid extension provided payout conventions and budget units are exactly as specified. The `R_0Q<=1` cases belong to the other regimes.

### 10.3 Explicit primal and dual approximation certificates

If an implementation supplies an admissible wager `W` and any admissible shadow `S`, then

\[
\boxed{G(W)\le G^*\le D_{\rm KL}(P\Vert S).}
\tag{10.4}
\]

The difference `D(P||S)-G(W)` is exactly (3.10), and hence supplies a **rigorous, computable stopping criterion**. This may matter more computationally than the closed form in generalized settings.

## 11. Research extensions: promising, NOT yet proved here

### 11.1 Multiple independent multinomial events with simultaneous coupled wealth

This is likely the most consequential next research direction. Consider `m` independent events with independent physical distribution

\[
P(y_1,\ldots,y_m)=\prod_{j=1}^m p_{j,y_j}.
\]

If simultaneous wagers have budget `c+\sum_{j,i}x_{ji}=1` and **additive** terminal payoff

\[
W(y_1,\ldots,y_m)=c+\sum_{j=1}^m\frac{x_{j,y_j}}{q_{j,y_j}},
\tag{11.1}
\]

then a natural class of joint shadow measures consists of probabilities `S` on the Cartesian product whose **one-event marginals** satisfy

\[
S_j(i):=\sum_{y:y_j=i}S(y)\le q_{ji}\qquad(j=1,\ldots,m;\ i).
\tag{11.2}
\]

For **every** such `S` and **every** feasible wager,

\[
\mathbb E_S W
=c+\sum_{j,i}x_{ji}\frac{S_j(i)}{q_{ji}}\le1.
\]

Therefore Jensen yields the **proven universal upper bound**

\[
\boxed{\max_x\mathbb E_P\log W\ \le\
\inf_{S:\ S_j(i)\le q_{ji}}D_{\rm KL}(P\Vert S).}
\tag{11.3}
\]

**Do not silently promote (11.3) to equality.** Attainment needs an explicit joint `S^*` and an **additively representable** likelihood-ratio payoff `P/S^* = c+\sum_j x_{j,y_j}/q_{j,y_j}`, or a rigorous separate strong-duality proof. The optimal joint shadow measure need **not** factor as a product even when `P` is independent: the feasible payoffs are additively coupled across simultaneous outcomes. The number of joint outcomes is exponential, so the central algorithmic challenge is exploiting the marginal-cap structure and independence without enumerating all joint states.

In other conversations, the active support for each individual event was reported to remain invariant under the addition of other independent multinomial wagers, and separability by a transform was discussed. **That earlier proof is not reproduced or verified in this handoff.** Treat it as a research input to be brought in and audited, rather than as something proved by the present single-event KL theorem. Test whether joint entropy projection or dual marginal constraints lead to a low-dimensional parameterization (perhaps a common cash/total-stake scalar or event-wise transforms). Investigate whether a prescribed **total wager** yields automatic or nearly closed-form individual wagers.

### 11.2 General payoff matrices and overlapping bets

Let `\Omega` be a finite state space with subjective `P`, and each purchasable asset have a nonnegative gross-payoff vector `a^k(\omega)`. With cash and fully budgeted nonnegative positions,

\[
W(\omega)=c+\sum_k x_k a^k(\omega),\quad c+\sum_k x_k=1.
\]

Any probability `S` satisfying `E_S[a^k]\le1` for every tradable asset yields `E_SW\le1` and therefore the **same valid KL upper bound**:

\[
G(W)\le D(P\Vert S).
\tag{11.4}
\]

Search for conditions guaranteeing a **representable likelihood-ratio equality case** and explicit shadow construction. In general the primal/dual equality can be approached through finite-dimensional convex duality, but a *new elementary KKT-free construction* for overlapping wagers, parlays, and restrictions has **not** been established by the arguments above. This is a natural higher-value generalization.

### 11.3 Other divergences and utility families

The CRRA analogue of Kelly on a complete fair market leads to geometrically tempered allocations and Rényi-divergence constructions. Investigate whether bookmaker overround admits a comparably explicit **capped-simplex Rényi projection**, and whether the optimum retains a clipped generalized likelihood-ratio form. Do not assume the KL threshold survives unchanged; prove conditions or provide counterexamples. Compare recent work of Larsson–Ramdas–Ruf on numeraire e-variables and power utilities, and Yang–Gastpar on Rényi projections.

### 11.4 Statistical sufficiency, approximate coarsening, and robustness

The exact sufficiency of `A\cup\{B\}` for `\{P,S^*\}` invites quantitative versions: if a competing or estimated shadow distribution has *nearly* constant likelihood ratio on a set, how much growth is lost by merging that set? Candidate tools include chain-rule KL decompositions, Pinsker, strong convexity on subsets bounded away from zero, and data-processing inequalities. Distinguish error in probabilities `p`, quoted prices `q`, and chosen wagers; sensitivity near support-change thresholds needs special treatment.

### 11.5 Algorithms beyond `O(n log n)` sorting

The root equation `F(c)=1` yields a scalar monotone solve requiring `O(n)` per evaluation, which can be preferable to sorting for moderate accuracy. Consider selection/median-of-medians, partition updates, exact rational thresholds, and warm starts to obtain expected or worst-case linear-time algorithms for the original single-event problem. Such a speedup would be algorithmic rather than a new Kelly optimum. For multiple independent events, determining whether **one global scalar** or a small number of aggregate scalars suffices remains open in this checkpoint.

## 12. Recommended journal-paper organization

1. **Introduction:** classical full Kelly and the paper's existing implicit-cash motivation; precise historical gap in Cover–Thomas Problem 6.2. Do not disparage earlier proofs or claim the general duality is new.
2. **Model and original state-price interpretation:** cash `cq_i`, payoff `c+x_i/q_i`, classical `(p_i-cq_i)_+` and greedy active support, notation fixed.
3. **Main theorem (new elementary entropy proof):** capped simplex, shadow `s_i^*`, single Jensen inequality, attainment, `P=c^*S^*+X^*` and `W^*=P/S^*`.
4. **Coarsened fair-market theorem:** any eligible set `T`, **full feasible-image inequalities**, and proof that relaxation is exact on the optimum `A`.
5. **Sufficiency corollary:** inactive likelihood ratio constant, KL chain rule, lossless reduction.
6. **Exact regret theorem:** two-term full-market formula, three-term chain-rule refinement, pure KL regret restricted to `A`.
7. **Quantitative corollaries:** Bregman/Pythagorean-like projection identity, Pinsker stability, primal–dual certificates.
8. **Remarks:** uniqueness in strict overround, fair/superfair regimes, optional interest-bearing cash extension, algorithmic/open research.

**Editorial choice:** These statements may form one substantial new section with corollaries, or a companion expository note. The shadow theorem and the coarsened KL theorem deserve the most prominence; projection/Pinsker can remain short corollaries. Preserve the existing paper's simplicity where possible.

## 13. Prior-art / attribution map (verify before a novelty claim)

**Direct primary sources**

- **Long (2026), arXiv:2603.13581v1** — original cash-as-implicit-stake proof, fixed-support formula, sorted greedy support selection. https://arxiv.org/html/2603.13581
- **Cover and Thomas (2006), *Elements of Information Theory*, Solutions to Problems, Ch. 6, Problem 2** — normalized position entropy identity, explicit failure of naive KL optimization under subfair odds, common-payoff cash conversion, KKT-based water filling. Supplied as `Elements of information theory-solutions.pdf`. Public source for finding reference: https://frc.gatech.edu/wp-content/uploads/sites/565/2017/01/solutions2.pdf (verify page matches against supplied copy).
- **Kelly (1956), *A New Interpretation of Information Rate*** — classical information-theoretic Kelly framework and track-take case. DOI https://doi.org/10.1002/j.1538-7305.1956.tb03809.x
- **Smoczynski and Tomkins (2010), *An explicit solution to the problem of optimizing the allocations of a bettor's wealth when wagering on horse races*** — classical explicit overround allocations, cited in original paper.

**Closest contemporary conceptual sources**

- **Jan Vecer (2026), *Analytical solution for Kelly's criterion for multiple outcomes*, *Quantitative Finance* 26(5), 671–684**, https://doi.org/10.1080/14697688.2026.2629952 — fair complete-market likelihood-ratio / KL optimal payoff, replication, constrained market KL formulation. Must distinguish its normalized fair state prices from bookmaker overround.
- **Martin Larsson, Aaditya Ramdas, Johannes Ruf, *The numeraire e-variable and reverse information projection* (arXiv:2402.18810)**, https://arxiv.org/abs/2402.18810 — general numeraire/log-optimal bet and reverse information projection framework. May subsume abstract duality; finite betting implementation and elementary explicit construction remain the targeted presentation.
- **Jan Vecer (September 2026), *Numeraire Invariance of Entropy-Projected Martingale Measures* (arXiv:2609.08605)**, https://arxiv.org/abs/2609.08605 — **important additional prior-art check**: abstract finite-state forward KL projection and log-optimal wealth correspondence. Compare its exact finite-state feasible domain and proof before making statements about uniqueness of the new projection theorem.
- **Bo-Yu Yang and Michael Gastpar (2026), *Single-Period Portfolio Selection via Information Projection* (arXiv:2605.03184)**, https://arxiv.org/abs/2605.03184 — related CRRA/Rényi information-geometric perspective (not verified here as the same overround construction).
- Finance utility duality / minimal reverse-relative-entropy martingale-measure literature including Goll–Rüschendorf, Goll–Kallsen, Schweizer; terminology varies: always display the order `D(P||S)` rather than rely on ambiguous terms “forward” or “reverse.”

**Novelty discipline:** The existence of entropy duality, the original water-filling stakes, the full-market fair-Kelly identity, and abstract likelihood-ratio optimality are established. We have **not located**, but cannot claim to have exhaustively excluded, an earlier publication of this *specific capped-simplex, clipped shadow, implicit-cash, Gibbs-only exposition* with the coarsening/regret refinements. Any new-paper claim must be bounded accordingly.

## 14. Verification checklist for the next researcher / AI

### Established by explicit proofs in this checkpoint

- [x] Overround cash threshold `\sum_i\min(q_i,p_i/c^*)=1`, with uniqueness for `p,q>0`, `Q>1`.
- [x] Stakes `x_i^*=(p_i-c^*q_i)_+`, feasibility, and `W_i^*=p_i/s_i^*`.
- [x] Capped-simplex KL minimax identity and direct Jensen/Gibbs proof with equality.
- [x] Optimal `P=c^*S^*+X^*` decomposition with actual-versus-shadow clarification.
- [x] Arbitrary eligible-subset coarsened KL identity and **exact feasible-image inequality**.
- [x] The optimal active support permits lossless fair coarsening; sufficiency of `\{P,S^*\}`.
- [x] Exact dual projection/Bregman identity, Pinsker stability.
- [x] Global two-term and three-term regret decompositions; supported-on-`A` pure KL regret.
- [x] Strict-overround uniqueness of the **actual** optimal `(c,x)` (ties do not produce alternate portfolios).
- [x] `Q<=1` direct-KL treatment and deterministic-cash-return scaling under stated assumptions.
- [x] For simultaneous independent events, marginal-cap joint shadow measures yield a **valid upper bound**.

### Outstanding / must verify separately

- [ ] Read and compare the full proofs in arXiv:2609.08605 and earlier utility-duality literature before labeling any specific abstract theorem new.
- [ ] Check whether any published horse-race / pari-mutuel exposition already uses `S\le q` and the clipped `s_i=\min(q_i,p_i/c)` exactly.
- [ ] Complete an independent line-by-line audit of the *original* arXiv v1 beyond the two repairs noted in §9, including cases `Q<1`, `Q=1`, boundary/support ties, and the `k=n` branch.
- [ ] For multiple simultaneous independent wagers, determine **when equality holds** in the joint KL upper bound, and whether the additive likelihood ratio can be constructed without enumerating the product state space.
- [ ] Bring in and audit the separately reported **active-set invariance under independent events** theorem and transform-based separation; not reproduced in these notes.
- [ ] Explore total-wager/cash first parametrization and possible one-dimensional solve for multiple independent wagers.
- [ ] Prove or disprove efficient finite-alphabet approximate coarsening when likelihood ratios are only nearly constant.
- [ ] Prove any proposed general Rényi/CRRA overround representation rather than extrapolate directly from KL.
- [ ] Independently recheck all constants and labels when converting to the paper's actual theorem/equation numbering.

### Lightweight numerical regression tests

For random `p>0` with `sum p=1` and positive `q` with `sum q>1`:

1. Solve for `c` by sorting ratios or monotone bisection; check `sum min(q,p/c)=1`.
2. Set `x=max(p-cq,0)` and `s=min(q,p/c)`; verify `c+sum x=1`, `sum s=1`, `s<=q`, `p=c s+x`.
3. Verify `W=c+x/q=p/s`, `sum sW=1`, `G=D(P||S)`.
4. For arbitrary positive `t<=q`, `sum t=1`, verify `G<=D(P||t)` and (5.1).
5. For arbitrary feasible `x,c` with positive wealth, calculate `m=sum sW`, `R=sW/m` and check (6.2)/(6.4).
6. If the portfolio stakes are supported on `A`, check (4.3)/(6.6).
7. Test `A=empty` (all cash), `|B|=1`, several `r_i=c` ties, and `Q` close to one from above.
8. Test fair `Q=1` separately for nonunique cash/stake representations and strict `Q>1` for uniqueness.

## 15. Ready-to-use handoff instructions for another AI

**Context:** We are revising Christopher D. Long's arXiv:2603.13581, originally an elementary implicit-cash proof of classical single-event multinomial Kelly stakes. We have developed a new **Gibbs/Jensen-only shadow-measure KL characterization for bookmaker overround** (Theorem 3.1 above), lossless active/inactive coarsening, statistical sufficiency, quantitative projection inequality, and exact two-/three-term regret identities. The attached handoff is the research checkpoint; use its exact notation and the supplied sources.

**Immediate task:** (a) independently audit all proofs and boundary assumptions; (b) incorporate the two nontrivial repairs to the arXiv v1 proof—relaxed fixed-cash feasible region and strict-overround uniqueness even at ties; (c) compare the proposed manuscript novelty claim carefully with Cover–Thomas Ch. 6 Problem 2, Larsson–Ramdas–Ruf, and Vecer's September 2026 finite-state entropy-projection results; (d) draft a concise, publication-quality LaTeX section emphasizing the elementary duality, the coarsened fair-market interpretation, and pure-KL regret; (e) investigate separately the joint marginal-cap entropy formulation for **multiple independent simultaneous multinomial wagers**, with special attention to low-dimensional total-wager/cash parameterizations. Keep proved results separate from plausible extensions. Do not claim general multiple-event dual equality, separability, or closed form without proof.

**One-line guiding idea:** *Cash gives implicit positions at the bookmaker's prices; the correct fair shadow measure transforms the entire optimal portfolio into the likelihood ratio `P/S^*`, so Gibbs' inequality yields optimality and the inactive states become a lossless single aggregate state.*

---

*End of research checkpoint.*
