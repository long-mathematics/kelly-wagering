# Implicit-Cash Kelly Wagering: Repairs, Entropy Duality, Extensions, and Research Handoff

**Research working note / AI-to-AI handoff**  
**Prepared:** 15 October 2026  
**Principal underlying research:** Christopher D. Long's five Kelly-wagering papers (listed below).  
**Status:** A mixture of complete elementary derivations, corrections to existing manuscripts, proposed corollaries, and research conjectures. These categories are deliberately kept separate.

> **One-paragraph handoff.** The core observation is that retained cash `c` acts as an implicit position `cq_i` in every outcome: `y_i=x_i+cq_i`. For overround bookmaker prices `Q=Σq_i>1`, the optimal cash position canonically produces a *shadow fair probability* `s_i^*=min(q_i,p_i/c^*)`, where `Σs_i^*=1`. The optimal stakes are `x_i^*=(p_i-c^*q_i)_+`; the subjective distribution decomposes exactly as `p_i=c^*s_i^*+x_i^*`. Under any admissible stakes, `Σs_i^*W_i≤1`, so Gibbs' inequality proves globally, with no KKT conditions or Lagrange multipliers, that `G^*=D_KL(p||s^*)`. A coarsened probability space (active outcomes plus one cash state) yields an exact ordinary fair-market KL-regret formula. The main paper's fixed-support Jensen proof omits nonnegativity constraints and its greedy-support proof requires a global certificate; both are repaired here. The framework also suggests concrete strengthened results in four further papers, especially parlay tensorization, singles-only KL geometry, a proposed explicit quartic loss coefficient, marginal-utility shadow probabilities for utility-independent support, Rényi structure for risk constraints, and cash-aware finite-horizon quantile Kelly.

---

## 0. Primary documents and verified scope

1. **Long, [Single-Event Multinomial Full Kelly via Implicit State Positions](https://arxiv.org/abs/2603.13581)** (13 March 2026; 7 pages). Core implicit-wager formula, fixed-support argument, greedy support algorithm.
2. **Long, [Utility-Invariant Support Selection and Eventwise Decoupling for Simultaneous Independent Multi-Outcome Bets](https://arxiv.org/abs/2603.24064)** (25 March 2026; 7 pages). Strictly concave utilities, positive cash, eventwise support invariance for independent events.
3. **Long, [Optimal Parlay Wagering and Whitrow Asymptotics: A State-Price and Implicit-Cash Treatment](https://arxiv.org/abs/2603.26620)** (27 March 2026; 10 pages). Factorized full-parlay optimizer; singles-only cubic stake shrinkage and `O(epsilon^4)` growth loss on regular fixed supports.
4. **Long, [Risk-Constrained Kelly for Mutually Exclusive Outcomes: CRRA Support Invariance and Logarithmic One-Dimensional Calibration](https://arxiv.org/abs/2604.11577)** (13 April 2026; 16 pages). Positive-overround regime, support persistence, logarithmic one-dimensional calibration under `E_p W^{-lambda}≤1`.
5. **Long, [Exact Finite-Horizon Quantile Kelly for Repeated Multi-Outcome Events](https://arxiv.org/abs/2604.17577)** (April 2026). Count-vector chambers, quantile-to-empirical-Kelly reduction, boundary algorithm, asymptotic collapse. **Its original feasible domain is `q·W=1`, without assuming `Σq_i=1`; this is NOT the cash-optional domain when `Σq_i≠1`.**

Links above point to the publicly accessible primary papers. A successor AI should consult the actual current versions before editing manuscript text. This note does not constitute an independently refereed audit of all five papers.

### Evidence and novelty labels

- **[PROVED HERE]** Complete proof is contained in this handoff, subject to explicit assumptions.
- **[REPAIR]** A defect or gap in the existing manuscript together with a proposed remedy.
- **[EXACT COROLLARY]** Algebraically follows from the proved framework; may still need a literature priority check.
- **[CONDITIONAL/CANDIDATE]** Promising claim requiring an independent complete proof or verification of paper-specific regularity hypotheses.
- **[RESEARCH DIRECTION]** Proposed new problem, not an established theorem.
- **Novelty caution:** Log-utility/KL duality, Kelly's fair-odds identity, overround threshold formulas, shadow pricing/numeraire measures, and general utility duality are classical. The distinctive proposed presentation is the *explicit cash-generated capped shadow distribution, its elementary Gibbs proof, and its lossless cash-state aggregation*. A literature search did not locate this precise combination, but absence of a located precedent is not proof of priority.

---

## 1. Model, notation, and the correct meaning of implicit cash

Let there be `n` mutually exclusive and exhaustive outcomes. For the initial main results assume

\[
p_i>0,\qquad q_i>0,\qquad \sum_{i=1}^np_i=1,\qquad Q:=\sum_{i=1}^nq_i.
\]

`p_i` is subjective probability and `q_i` is the quoted cost of a contract paying one unit if outcome `i` occurs (inverse decimal odds). Cash `c≥0` and explicit wagers `x_i≥0` satisfy

\[
c+\sum_i x_i=1,\qquad W_i=c+\frac{x_i}{q_i},\qquad
G(c,x)=\sum_i p_i\log W_i.
\]

For a feasible portfolio with some `W_i=0`, interpret its expected log growth as `-∞` because every `p_i` is positive.

**Implicit effective positions:**

\[
\boxed{y_i=x_i+cq_i,\quad W_i=y_i/q_i,\quad
\sum_i y_i=1+c(Q-1),\quad y_i\ge cq_i.} \tag{1.1}
\]

A cash position pays one in *every state*, as does the slate of implicit state bets `(cq_i)_i`. **This is equivalence of terminal payoffs, not of purchase cost.** The slate costs `cQ` whereas actual cash costs `c`.

- `Q<1` (underround/superfair): the complete slate is cheaper than cash; cash is strictly dominated.
- `Q=1`: cash lies in the probability simplex of fair state contracts; there can be multiple portfolio representations of the same terminal wealth.
- `Q>1` (overround/subfair): cash is cheaper than replicating it with the full slate; positive cash is optimal.

A useful geometric identity is

\[
\boxed{\mathcal Y(q)=\operatorname{conv}\{q,e_1,\ldots,e_n\},}
\tag{1.2}
\]

because `y=cq+Σx_i e_i`. In wealth coordinates, the corresponding polytope is `conv{1,e_1/q_1,...,e_n/q_n}`.

At the fully invested Kelly point `y=p`, the directional derivative toward cash is

\[
\left.\frac{d}{dt}G((1-t)p+tq)\right|_{t=0}=Q-1. \tag{1.3}
\]

This is a concise *calculus-based observation*, not part of the desired differentiation-free main proof. It explains why the fully invested solution ceases to be optimal for `Q>1`, independently of detailed prices.

---

## 2. Necessary repairs to arXiv:2603.13581

### 2.1 [REPAIR] Proposition 2: the fixed-cash Jensen calculation loses feasibility

For a proposed proper active set `A` and fixed `c`, the paper maximizes `Σ_{i∈A}p_i log y_i` subject to `Σ_{i∈A}y_i=1-c(1-Q_A)` and obtains a weighted-Jensen allocation. The **missing constraints** are `y_i≥cq_i` (`x_i≥0`). Thus the Jensen expression is in general an *upper bound* on the feasible fixed-`c` maximum, not the true fixed-`c` value function.

Concrete counterexample to the intermediate assertion (not to Proposition 2's conclusion):

\[
p=(.6,.2,.2),\qquad q=(.4,.2,.5),\qquad A=\{1,2\}.
\]

Here `P_A=.8`, `Q_A=.6`, and `c_A=(1-P_A)/(1-Q_A)=.5`, with strict positivity on `A`. But fixing `c=.9`, the unconstrained Jensen allocation gives `y_2=.16<.18=cq_2`, i.e. `x_2=-.02`. It is infeasible.

**Repair:** Show the unconstrained Jensen expression is an upper bound `\Phi_A(c)`. Maximize this bound over `c` (its maximum occurs at `c_A`). At that maximizing `c_A`, the hypothesis `p_i>c_Aq_i` ensures feasibility and hence attainment of the bound. This proves the fixed-support optimizer. Also review the subsequent prose concerning `Q_A≥1`: the same quantity cannot unqualifiedly be called the constrained fixed-cash *value function*; use the upper-bound wording and/or a separate argument.

### 2.2 [REPAIR] Theorem 3: prove global support optimality, not only prefix comparisons

The paper's greedy argument analyzes smaller prefixes and extensions of the stopped prefix, but arbitrary rival supports may remove previously accepted outcomes *and* add rejected ones. Such mixed supports are not covered by those comparisons. The global certificate in §3 proves optimality over **all** portfolios at once, hence repairs this gap without additional exchange lemmas.

### 2.3 [REPAIR/STRENGTHENING] Exact treatment of uniqueness and threshold ties

Strict concavity implies uniqueness of terminal wealth, but **portfolio uniqueness is governed by `Q`, not merely by absence of cutoff ties**:

\[
\boxed{\text{For finite, strictly positive }p,q:\quad
\text{portfolio uniqueness}\iff Q\ne1.} \tag{2.1}
\]

When `Q=1`, `W^*=p/q` admits the family `0≤c≤min_i(p_i/q_i)`, `x_i=p_i-cq_i`; the greedy canonical implementation chooses maximal cash. When `Q≠1`, cash is recovered uniquely from terminal wealth:

\[
\boxed{c=\frac{\sum_iq_iW_i-1}{Q-1},\qquad x_i=q_i(W_i-c).} \tag{2.2}
\]

A state with `p_i/q_i=c^*` is inactive under the **strict positive stake** definition: `x_i^*=0`; equality is allowed in the inactive inequality. Avoid statements asserting strict inequality for every inactive outcome.

---

## 3. [PROVED HERE] One complete theorem for all three pricing regimes

### Theorem A (optimal multinomial Kelly with cash)

Assume `p_i,q_i>0`, `Σp_i=1`.

**Underround `Q<1`.** The unique optimal portfolio is

\[
\boxed{c^*=0,\quad x_i^*=p_i,\quad W_i^*=p_i/q_i,\quad
G^*=\sum_i p_i\log(p_i/q_i).} \tag{3.1}
\]

If `\bar q_i=q_i/Q`, then `G^*=D_KL(p||\bar q)-\log Q`.

**Fair `Q=1`.** The unique optimal terminal wealth is `W_i^*=p_i/q_i`, with all optimal implementations

\[
\boxed{0\le c\le \min_i p_i/q_i,\qquad x_i=p_i-cq_i.} \tag{3.2}
\]

The value is `G^*=D_KL(p||q)`.

**Overround `Q>1`.** There exists a unique `c^*∈(0,1]` such that

\[
\boxed{\sum_i\min\{q_i,p_i/c^*\}=1.} \tag{3.3}
\]

The unique optimal portfolio is

\[
\boxed{x_i^*=(p_i-c^*q_i)_+,\quad
W_i^*=\max\{c^*,p_i/q_i\},\quad
A=\{i:p_i/q_i>c^*\}.} \tag{3.4}
\]

If `A=∅`, then `c^*=1`, all cash is held, and `G^*=0`. Otherwise, with `P_A=Σ_Ap_i` and `Q_A=Σ_Aq_i`,

\[
\boxed{c^*=\frac{1-P_A}{1-Q_A},\quad Q_A<1.} \tag{3.5}
\]

The cutoff-tie case `p_i/q_i=c^*` has `x_i^*=0`. The optimal *wealth profile* is unique in every regime; portfolio uniqueness is as in (2.1).

### Root existence and uniqueness without calculus

For `Q>1`, `F(t)=Σ_i min(q_i,p_i/t)` is continuous on `t>0`, with `F(0+)=Q>1` and `F(1)≤1`. On the portion of the graph below its initial plateau, it decreases strictly; in particular the level `1` is crossed exactly once in `(0,1]`. This is elementary monotonicity, not multiplier theory.

### Pure global optimality certificate (works directly in implicit positions)

Define `y_i^*=q_iW_i^*` and `d_i=p_i/y_i^*`. The construction ensures

\[
\boxed{d_i\le1,\qquad \sum_iq_id_i\le1,} \tag{3.6}
\]

with equality in the cash inequality when `c^*>0`; `d_i=1` on strictly active outcomes. For **any** feasible competitor `y_i=x_i+cq_i`,

\[
\sum_i p_i\frac{y_i}{y_i^*}
=\sum_i d_i x_i+c\sum_iq_id_i
\le\sum_ix_i+c=1.
\]

Gibbs/Jensen (or `log u≤u-1`) then gives

\[
\boxed{G(y)-G(y^*)=\sum_i p_i\log(y_i/y_i^*)
\le \log\left(\sum_i p_i y_i/y_i^*\right)\le0.} \tag{3.7}
\]

This is a global certificate across every possible support; no KKT, Lagrange multipliers, stationarity equations, or support enumeration appear. Strict Jensen yields uniqueness of terminal wealth. For `Q<1`, `d_i=1`, `Σq_id_i=Q<1`; the same proof applies.

**Numeraire consequence:** Every admissible `W` satisfies `E_p[W/W^*]≤1`. For sequential, predictably chosen betting strategies, products of relative wealth multipliers form a nonnegative supermartingale, giving Ville-style maximal inequalities under appropriate conditional modeling assumptions.

---

## 4. [PROVED HERE] Elementary overround entropy duality

Hereafter in §§4–8 assume `Q>1`, so `c^*>0`. Let

\[
\mathcal Q(q)=\{s\in[0,\infty)^n:\ \sum_i s_i=1,\ s_i\le q_i\}.
\]

The set is nonempty because `Q>1`. Since `p_i>0`, distributions with `s_i=0` have infinite `D_KL(p||s)` and do not minimize.

### Theorem B (capped-shadow KL projection)

\[
\boxed{\max_{c,x\ge0;\ c+\sum x=1}G(c,x)
=\min_{s\in\mathcal Q(q)}D_{\rm KL}(p\Vert s).} \tag{4.1}
\]

Its unique minimizing shadow distribution is

\[
\boxed{s_i^*=\min\{q_i,p_i/c^*\};\qquad \sum_i s_i^*=1.} \tag{4.2}
\]

The maximizing wealth and bets are exactly (3.4). The identity between *probability measures* is

\[
\boxed{p_i=c^*s_i^*+x_i^*,\quad\text{or}\quad P=c^*S^*+X^*.} \tag{4.3}
\]

This must be interpreted correctly: `cq_i` is implicit cash exposure under **actual bookmaker prices**, whereas `cs_i^*` is its representation in the **shadow fair market**. Those are different vectors on inactive outcomes. The actual and shadow markets agree on the optimal terminal payoff.

### Proof using nothing but Gibbs/Jensen and algebra

For any `s∈\mathcal Q(q)` and feasible `W_i=c+x_i/q_i`,

\[
T_s(W):=\sum_i s_iW_i
=c+\sum_i x_i\frac{s_i}{q_i}\le c+\sum_i x_i=1. \tag{4.4}
\]

For positive `W`, define a probability law `R_i=s_iW_i/T_s(W)`. Elementary log algebra yields

\[
\boxed{G(W)=D_{\rm KL}(p\Vert s)
-D_{\rm KL}(p\Vert R)+\log T_s(W)
\le D_{\rm KL}(p\Vert s).} \tag{4.5}
\]

(If `s` vanishes where `p>0`, the upper bound is infinite and uninformative; restrict the proof to strictly positive `s`.) Take the infimum in `s`.

Now choose `c^*` by (3.3), `s^*` by (4.2), `x_i^*=(p_i-c^*q_i)_+`. Since

\[
\sum_i x_i^*
=\sum_i[p_i-\min(p_i,c^*q_i)]
=1-c^*\sum_i s_i^*=1-c^*,
\]

the strategy is feasible. Its wealth obeys `W_i^*=p_i/s_i^*`; therefore `T_{s^*}(W^*)=1`, `R=p`, and (4.5) is an equality. This proves (4.1) and the explicit solution, globally and without optimization machinery. Uniqueness of the shadow follows from strict convexity of `D_KL(p||s)` for `p>0`.

### An even shorter proof in one paragraph

Find the unique `c^*>0` satisfying `Σ_i min(q_i,p_i/c^*)=1`. Set `s_i^*=min(q_i,p_i/c^*)`. Every feasible `W` satisfies `Σ_i s_i^*W_i≤1`. Gibbs' inequality for the subprobability vector `u_i=s_i^*W_i` implies `Σ_i p_i log(p_i/u_i)≥0`, hence `G(W)≤D_KL(p||s^*)`. Equality holds for `W_i^*=p_i/s_i^*=max(c^*,p_i/q_i)`, realized by `x_i^*=(p_i-c^*q_i)_+` with total budget one. QED.

### Practical interpretation of overround removal

On active outcomes, `s_i^*=q_i`: the shadow market preserves the quoted price. On inactive outcomes, `s_i^*=p_i/c^*≤q_i`: it lowers the price, and

\[
\boxed{Q-1=\sum_{i\notin A}\big(q_i-p_i/c^*\big).} \tag{4.6}
\]

All excess quoted state-price mass is removed from the financially inactive outcomes (including zero-contribution cutoff ties). Proportional normalization `q/Q` generally **does not** give achievable optimal growth.

---

## 5. [PROVED HERE] Information-projection stability and exact regret

### 5.1 A quantitative KL projection inequality

For every `s∈\mathcal Q(q)` with positive coordinates, the exact probability identity (4.3) implies

\[
\begin{aligned}
D(p\Vert s)-D(p\Vert s^*)
&=\sum_i p_i\log(s_i^*/s_i)\\
&=c^*D(s^*\Vert s)
 +\sum_{i\in A}x_i^*\log(q_i/s_i).
\end{aligned} \tag{5.1}
\]

The last sum is nonnegative because `s_i≤q_i`. Hence

\[
\boxed{D(p\Vert s)-D(p\Vert s^*)
\ge c^*D(s^*\Vert s)
\ge \tfrac{c^*}{2}\|s-s^*\|_1^2.} \tag{5.2}
\]

Pinsker here uses natural logarithms. When all strictly active `s_i=q_i`, the last sum of (5.1) vanishes, giving exact equality in the first inequality. These are quantitative consequences of the explicit cash decomposition, not claims of a newly discovered general projection theory.

### 5.2 Exact regret identity for **any** admissible strategy

Fix `s^*` and take any feasible `W` with all positive coordinates. Define

\[
m(W)=\sum_i s_i^*W_i
=c+\sum_i x_i\frac{s_i^*}{q_i}\in(0,1],\qquad
R_i(W)=\frac{s_i^*W_i}{m(W)}.
\]

Then

\[
\boxed{G^*-G(W)=D(p\Vert R(W))-\log m(W).} \tag{5.3}
\]

Both terms are nonnegative. The second measures a precise shadow-pricing loss:

\[
\boxed{1-m(W)=\sum_i x_i\left(1-\frac{s_i^*}{q_i}\right)
=\sum_{i:r_i<c^*}x_i\left(1-\frac{r_i}{c^*}\right).} \tag{5.4}
\]

It vanishes for every strategy explicitly betting **only on the optimal active set** (and possible cutoff ties), not just for the optimizer. Thus, within that support class, regret is pure KL. A stability estimate is

\[
G^*-G(W)\ge\tfrac12\|p-R(W)\|_1^2+1-m(W). \tag{5.5}
\]

For `Q=1`, `s^*=q`, `m(W)=1` for all portfolios, giving the classical identity `G^*-G(W)=D(p||y)`. For `Q<1`, use `s^*=q` as a **subprobability**, and (5.3) remains valid with `m(W)=1-c(1-Q)`.

### 5.3 Ordinary normalized implicit-position identity (useful for intuition)

For any market `Q>0`, let

\[
Z=1+c(Q-1),\quad v_i=(x_i+cq_i)/Z,\quad \bar q_i=q_i/Q.
\]

Both `v` and `\bar q` are probabilities, and

\[
\boxed{G(W)=D(p\Vert\bar q)-D(p\Vert v)+\log(Z/Q).} \tag{5.6}
\]

For `Q>1` this is an information mismatch penalty combined with an overround penalty `log(Q/Z)`. It explains partial investment, but **does not alone select the optimum**, because the terms compete as cash changes. The capped shadow construction in §4 solves that obstacle.

---

## 6. [PROVED HERE] Collapse the inactive outcomes into one cash state

Let `A={i:p_i>c^*q_i}`, `B=A^c`; set `P_B=Σ_B p_i`, `Q_A=Σ_A q_i`. In overround, `P_B>0`, `Q_A<1`, and

\[
\boxed{c^*=P_B/(1-Q_A).} \tag{6.1}
\]

Define probability distributions on the smaller state space `A∪{⊥}`:

\[
P^A=((p_i)_{i\in A},P_B),\qquad
Q^A=((q_i)_{i\in A},1-Q_A). \tag{6.2}
\]

`Q^A` is **not** the original bookmaker distribution on the inactive states; their aggregate shadow state price is `1-Q_A`, replacing `Σ_Bq_i`. The removed mass is precisely the overround `Q-1`.

For any feasible portfolio betting only on `A`, define its coarsened effective holdings

\[
z_i=x_i+cq_i\ \ (i\in A),\qquad
z_\bot=c(1-Q_A).
\]

Then `Σ_{i∈A}z_i+z_⊥=1`, so `z` is a probability law. **Exact fair-market identity:**

\[
\boxed{G(c,x)=D(P^A\Vert Q^A)-D(P^A\Vert z).} \tag{6.3}
\]

Proof: expand the logarithms; for inactive original outcomes wealth equals `c` and contributes `P_B log c`. Gibbs shows that **within this support**, the unique optimum is `z=P^A`, yielding `x_i=p_i-c^*q_i`, `c^*=P_B/(1-Q_A)`. The global shadow proof §4 is still needed to prove that **other supports cannot improve** the answer.

At the global optimum,

\[
\boxed{G^*=D(P^A\Vert Q^A)
=\sum_{i\in A}p_i\log(p_i/q_i)
+P_B\log\frac{P_B}{1-Q_A}.} \tag{6.4}
\]

### Information-theoretic sufficiency

For every inactive `i∈B`, `p_i/s_i^*=c^*`, so

\[
P(\cdot\mid B)=S^*(\cdot\mid B).
\]

The KL chain rule therefore gives

\[
\boxed{D(p\Vert s^*)=D(P^A\Vert Q^A).} \tag{6.5}
\]

The map preserving individual active outcomes and merging `B` into a cash state is *lossless for distinguishing `P` and `S^*` by likelihood ratio*: the conditional relative entropy inside `B` vanishes. This sufficiency interpretation may be more illuminating than the bare formula.

For a portfolio restricted to `A`, the general regret (5.3) reduces exactly to `D(P^A||z)`. This is a whole-family identity, not merely an equation at the optimum.

**Boundary care:** If `A=∅`, the coarsened distributions are both the one-point law and `G^*=0`. If a competitor has `c=0` with `P_B>0`, `G=-∞` and `D(P^A||z)=+∞`; (6.3) is read with these extended values.

---

## 7. Numerical example and test cases

Consider

\[
p=(.50,.30,.20),\qquad q=(.40,.45,.35),\qquad Q=1.20.
\]

Then `c^*=5/6`, `A={1}`,

\[
s^*=(.40,.36,.24),\quad x^*=(1/6,0,0),\quad
W^*=(5/4,5/6,5/6).
\]

The mass removed from the inactive prices is `(.45-.36)+(.35-.24)=.20=Q-1`. The subjective distribution decomposes as `p=(5/6)s^*+x^*`.

\[
G^*=\tfrac12\log(5/4)+\tfrac12\log(5/6)
\approx0.020410997\ldots=D(p\Vert s^*).
\]

The coarsened laws are `P^A=(.5,.5)`, `Q^A=(.4,.6)`, with the same divergence. Proportional bookmaker normalization `q/Q` yields a *different* reference law and generally a larger, unattainable growth benchmark.

Recommended further tests: (i) `p_i≤q_i` for all `i` implies `c^*=1`, no bets, `G^*=0`; (ii) a threshold tie `p_i=c^*q_i` must have zero stake but equality in the shadow bound; (iii) `Q=1` produces a continuum of portfolio implementations and a unique wealth profile; (iv) `Q<1` has `c^*=0`; (v) `n=1` behaves correctly; (vi) near `Q=1` optimal portfolio coordinates may jump while optimal wealth and value remain continuous.

---
## 8. [PROVED HERE] Unified subprobability formulation for every `Q`

For arbitrary positive prices define

\[
\mathcal S(q)=\{s\in(0,\infty)^n:s_i\le q_i,\ \sum_i s_i\le1\},
\qquad
\mathfrak D(p\Vert s)=\sum_i p_i\log\frac{p_i}{s_i}.
\]

When `Σs_i<1`, the right side is **extended relative entropy against a subprobability**, equivalently ordinary KL after adjoining a cemetery state to which `p` assigns probability zero.

**Universal dual identity:**

\[
\boxed{\max_{c,x}G(c,x)=\min_{s\in\mathcal S(q)}\mathfrak D(p\Vert s).} \tag{8.1}
\]

The universal upper bound uses `Σs_iW_i=cΣs_i+Σx_i(s_i/q_i)≤1` followed by generalized Gibbs. It is attained by:

- `Q<1`: `s^*=q` (a subprobability), `c^*=0`, `x^*=p`.
- `Q=1`: `s^*=q` (a probability); optimal wealth `p/q` with multiple cash implementations.
- `Q>1`: `s^*_i=min(q_i,p_i/c^*)` and `Σs_i^*=1`; the unique overround portfolio.

The minimizing `s^*` is unique, since `p>0` makes `\mathfrak D` strictly convex in `s`.

This formulation unifies sure underpricing (`Q<1`), fair markets (`Q=1`), and overround (`Q>1`) without incorrectly pretending that the unnormalized bookmaker vector `q` is a probability measure. In particular,

\[
\boxed{G^*=0\iff p_i\le q_i\text{ for every }i,}
\]

for **all** `Q` (the condition is automatically impossible if `Q<1`).

### A useful secondary question: optimal-value sensitivity

In a region of stable strict support, the envelope formula gives

\[
\boxed{\frac{\partial G^*}{\partial q_i}=-\frac{x_i^*}{q_i}.} \tag{8.2}
\]

Derivation: differentiating `G=Σp_i log(c+x_i/q_i)` at an optimal portfolio while holding the optimizer fixed gives `-p_i x_i/(q_i^2W_i)`, equal to `-x_i/q_i` on active outcomes and zero on inactive outcomes. Use **local differentiability/unique-portfolio hypotheses**; at `Q=1`, the optimum may have multiple implementations, so smoothness requires care. This is useful but relies on envelope calculus, unlike the purely elementary proof.

### An optional speedup in computation

The paper's clear sort-and-sweep greedy algorithm takes `O(n log n)` comparisons. The cutoff `c^*` solves the monotone equation `Σ min(q_i,p_i/c)=1`, which can be evaluated in `O(n)` time and solved to numerical precision by bisection. An exact worst-case `O(n)` **real-arithmetic comparison-model** algorithm can also be built via median-of-medians selection of the breakpoints `p_i/q_i`, maintaining cumulative `p` and `q` masses on resolved sides. This is a standard threshold-selection/water-filling idea: implement and prove the pivot bookkeeping before stating a concrete implementation theorem; floating-point complexity is a different issue.

---

## 9. Implications for the other four Kelly papers

The following assessments separate theorem-level proofs from asymptotic conjectures and models that would need to change.

### 9.1 [PROVED HERE] Full parlay tensorization via shadow probabilities — arXiv:2603.26620

Let events `j=1,...,m` be independent with physical distributions `p_j` and state prices `q_j`, and assume their one-event Kelly portfolios have positive cash. Let `s_j^*` be each event's capped shadow probability and `W_j^*(i)=p_{ji}/s_{ji}^*`. Put

\[
P=\bigotimes_j p_j,\qquad
S^*=\bigotimes_j s_j^*,\qquad
W^*(\omega)=\prod_j W_j^*(\omega_j)=P(\omega)/S^*(\omega).
\]

For a unit-cost parlay contract naming outcomes `i_j` for events in subset `T`, its gross payoff is the product `a_T=Π_{j∈T}1_{\{\omega_j=i_j\}}/q_{ji_j}`. Independence gives

\[
\mathbb E_{S^*}a_T=\prod_{j\in T}\frac{s_{ji_j}^*}{q_{ji_j}}\le1.
\]

Hence every feasible nonnegative portfolio of all allowed parlays and cash satisfies `E_{S^*}W≤1`, and Gibbs yields

\[
\boxed{\mathbb E_P\log W\le D(P\Vert S^*)
=\sum_jD(p_j\Vert s_j^*).} \tag{9.1}
\]

The outer product of the one-event cash-plus-stake vectors is feasible (its ticket weights sum to `1`) and generates `W^*`, attaining equality. Thus this is a genuinely **multiplier-free alternative proof** of the published factorization theorem, with shadow probabilities rather than multipliers. It assumes the full product ticket menu and multiplicative parlay pricing, not arbitrary correlation or parlay loading.

**Related manuscript repair:** The existing parlay paper's Proposition 2.1 asserts a *strict* inequality for every inactive leg; at cutoff ties it should be `≤`. Its positive-cash range `c∈(0,1)` excludes the cash-only optimizer `c=1`, and its global uniqueness wording should be qualified by the fair-price degeneracy. These are boundary/tie clarifications, not objections to the product theorem under its regular positive-cash assumptions.

### 9.2 [EXACT COROLLARY with hypotheses] Singles-only portfolios as a convex family of shadow laws

Suppose only single-event wagers and cash are available. Fix the *eventwise active sets* `A_j` from the log-optimal shadow solution. With physical product `P` and shadow product `S^*`, every portfolio whose explicit singles are confined to these sets has

\[
\mathbb E_{S^*}W=1,
\quad R(\omega):=S^*(\omega)W(\omega)
\]

as a probability distribution. A unit wager on active state `(j,i)` induces the conditional shadow law `S^*(\cdot\mid X_j=i)` since `s^*_{ji}=q_{ji}`. Cash induces `S^*`. Consequently the attainable `R` form exactly

\[
\boxed{\mathcal R_{\rm sing}=
\operatorname{conv}\big(\{S^*\}\cup
\{S^*(\cdot\mid X_j=i):i\in A_j,\ 1\le j\le m\}\big).} \tag{9.2}
\]

For each such `R`,

\[
\boxed{G_{\rm par}^*-G(W)=D(P\Vert R).} \tag{9.3}
\]

If the global singles-only optimizer is independently known (from arXiv:2603.24064's positive-cash support theorem, with the relevant hypotheses checked) to use only these active sets, then

\[
\boxed{G_{\rm par}^*-G_{\rm sing}^*
=\min_{R\in\mathcal R_{\rm sing}}D(P\Vert R).} \tag{9.4}
\]

**Do not claim (9.4) globally without its support hypotheses.** When a competitor bets inactive tickets, `E_{S^*}W<1`, and the full regret has the extra `-log m(W)` term; when the support-invariance theorem's positive-cash assumptions fail, the convex family (9.2) might not contain the singles-only optimum.

This reveals the cost of forbidding parlays as the KL distance from the true *joint* law to the smaller family generated by conditioning the shadow product law on individual active legs.

### 9.3 [CONDITIONAL/CANDIDATE] Explicit quartic coefficient for prohibiting parlays

The parlay paper proves `O(\varepsilon^4)` loss and cubic shrinkage of singles stakes in its regular low-edge, fixed-support regime. Information geometry suggests a stronger *coefficient theorem*.

Write

\[
W_j^*=1+\delta_j,\qquad
\mathbb E_{S_j^*}\delta_j=0,\qquad
\delta_j=O(\varepsilon),
\]

and take the product shadow law `S^*`. Then

\[
W_{\rm par}^*=\prod_j(1+\delta_j),\qquad
W_{\rm trunc}=1+\sum_j\delta_j,
\]

so

\[
W_{\rm par}^*-W_{\rm trunc}
=\sum_{j<k}\delta_j\delta_k+O(\varepsilon^3).
\]

Because independent, shadow-mean-zero event factors have orthogonal pair interactions in `L^2(S^*)`, local KL expansion suggests

\[
\boxed{G_{\rm par}^*-G_{\rm sing}^*
=\frac12\sum_{j<k}
\mathbb E_{S_j^*}\delta_j^2\,
\mathbb E_{S_k^*}\delta_k^2
+O(\varepsilon^5).} \tag{9.5, proposed}
\]

The existing cubic control of optimal singles-stake adjustments should make their contribution to the quartic leading term vanish. In the notation of the original paper's Theorem 4.2 (`\alpha_j=C_j^{-1}a_j`), the conjectured explicit coefficient is

\[
\boxed{\frac{\varepsilon^4}{2}\sum_{j<k}
(a_j^\top C_j^{-1}a_j)(a_k^\top C_k^{-1}a_k).} \tag{9.6, proposed}
\]

**Proof work required:** verify that the `\varepsilon`-dependent shadow measures are sufficiently regular; carefully compare the isolated and truly optimal singles portfolios; establish uniform `O(\varepsilon^5)` remainder and positivity of available cash; check whether nontrivial support boundaries or tie cases alter the leading coefficient. The published paper's `O(\varepsilon^4)` result **is established**; the coefficient (9.5)–(9.6) should be treated as a proposed strengthening until all estimates are written down. Binary even-money independent bets provide an excellent explicit benchmark.

### 9.4 [PROVED UNDER STATED CONDITIONS] General utility: replace the multiplier by a marginal-utility probability — arXiv:2603.24064

For independent events with singles tickets and strictly increasing, differentiable, strictly concave `U`, take an optimal wealth `W^*` with **positive cash** and define

\[
Z_U=\mathbb E_P U'(W^*),\qquad
\boxed{S^U(\omega)=\frac{P(\omega)U'(W^*(\omega))}{Z_U}.} \tag{9.7}
\]

This is a probability distribution; for `U=log`, it specializes to the log-optimal shadow law (at positive cash, `Z_U=1`).

An elementary infinitesimal **directional comparison**, shifting wealth between positive cash and a single event-`j` wager, gives

\[
S_j^U(i)\le q_{ji},\qquad
x_{ji}^*>0\Longrightarrow S_j^U(i)=q_{ji}. \tag{9.8}
\]

Let `A_j` be the active event-`j` outcomes and `B_j` their complement. On inactive outcomes, terminal wealth has no dependence on which `i∈B_j` occurred; independence therefore implies `S_j^U(i)=\kappa_j p_{ji}` for a constant `\kappa_j`. Marginal normalization yields

\[
1=Q_{j,A_j}+\kappa_j P_{j,B_j},\qquad
\kappa_j=\frac{1-Q_{j,A_j}}{P_{j,B_j}}. \tag{9.9}
\]

Strict concavity makes marginal utility strictly lower in a strictly active state than at the inactive common wealth baseline. Together with (9.8) it yields

\[
\boxed{
\begin{cases}
p_{ji}/q_{ji}>P_{j,B_j}/(1-Q_{j,A_j}),&i\in A_j,\\
p_{ji}/q_{ji}\le P_{j,B_j}/(1-Q_{j,A_j}),&i\in B_j.
\end{cases}} \tag{9.10}
\]

This is the familiar utility-independent eventwise support threshold, expressed with a *genuine probability distribution* rather than an opaque multiplier. **It is multiplier-free but does use elementary directional derivatives** (unlike the strictly algebraic Gibbs proof for log utility). Positivity of cash, independent events, strict concavity, finite outcome space, and appropriate differentiability/interiority remain essential. The proof should be rechecked directly against the paper's exact support hypotheses.

A universal supporting-line certificate is available: if `S^U` prices every available contract at no more than one and every held contract at one, then for any feasible `W`,

\[
\begin{aligned}
\mathbb E_P[U(W)-U(W^*)]
&\le\mathbb E_P[U'(W^*)(W-W^*)]\\
&=Z_U(\mathbb E_{S^U}W-\mathbb E_{S^U}W^*)\le0.
\end{aligned}
\]

Hence the same *shadow-probability global certificate* idea extends beyond logarithmic utility, although its divergence is no longer necessarily ordinary KL.

### 9.5 [EXACT COROLLARY] Rényi feasibility of ordinary Kelly — arXiv:2604.11577

The paper studies `\mathbb E_pW^{-\lambda}\le1`, `\lambda>0`, in addition to log or CRRA objectives. At the unconstrained log optimum for `Q>1`, `W_i^*=p_i/s_i^*`, and

\[
\boxed{\mathbb E_p[(W^*)^{-\lambda}]
=\sum_i(s_i^*)^\lambda p_i^{1-\lambda}
=\exp\big((\lambda-1)D_\lambda(S^*\Vert P)\big).} \tag{9.11}
\]

`D_\lambda` is Rényi divergence (at `\lambda=1`, understand the limit and `E_pW^{-1}=1`). If `P\ne S^*` (positive unconstrained Kelly growth), then:

| Risk exponent | Risk constraint at unconstrained log-optimum | Effect |
|---|---|---|
| `0<λ<1` | Strictly satisfied | Unconstrained Kelly remains optimal |
| `λ=1` | Equality | Unconstrained Kelly remains optimal |
| `λ>1` | Violated | A constrained log-optimum is necessary |

When `P=S^*`, holding all cash is optimal and satisfies the risk constraint for every exponent. Equation (9.11) strengthens/organizes the paper's established `λ=1` special case, and may eliminate an initial numerical feasibility test in its log-utility solver.

**Exact KL-plus-Rényi reparameterization:** For any feasible positive `W`, let `M=E_{S^*}W≤1`, `R_i=s_i^*W_i/M`, `\alpha=1/(1+\lambda)`, and

\[
T_i=\frac{p_i^\alpha(s_i^*)^{1-\alpha}}{\sum_jp_j^\alpha(s_j^*)^{1-\alpha}}.
\]

Then directly from definitions,

\[
\boxed{
\begin{aligned}
G(W)&=D(P\Vert S^*)-D(P\Vert R)+\log M,\\
\log\mathbb E_p W^{-\lambda}
&=\lambda\left[D_{1+\lambda}(T\Vert R)
-D_{1/(1+\lambda)}(P\Vert S^*)-\log M\right].
\end{aligned}} \tag{9.12}
\]

The actual feasible set must **still** be enforced: not every abstract probability `R` is implementable by the given menu of nonnegative bets. If restricted to optimal active support, `M=1` and the objective becomes a KL projection with a Rényi-divergence constraint. The paper's one-dimensional calibration theorem is not automatically superseded by this representation.

**Coarsened alternative:** On the common active support `A`, the risk-constrained log problem can be written using `P^A,Q^A,z` as maximizing `D(P^A||Q^A)-D(P^A||z)` subject to

\[
\sum_{\xi\in A\cup\{\bot\}} P^A_\xi
\left(\frac{Q^A_\xi}{z_\xi}\right)^\lambda\le1,
\]

plus implementability inequalities `z_i≥c q_i`, `z_⊥=c(1-Q_A)`. This is a genuine fairly-priced reduced state space once the support is known, **not** a claim that the risk constraint is automatically trivial.

### 9.6 [MODEL EXTENSION] Cash-aware finite-horizon quantile Kelly — arXiv:2604.17577

The published quantile paper studies **Arrow–Debreu fully invested** wealth profiles `W≥0` satisfying `Σq_iW_i=1`, for arbitrary positive `q`. Cash-option portfolios instead satisfy

\[
W_i=c+x_i/q_i,\quad c+\sum_i x_i=1,
\quad \sum_iq_iW_i=1+c(Q-1).
\]

Thus its theorem does **not** automatically cover retained cash for `Q≠1`. A genuine model extension replaces its feasible simplex by

\[
\boxed{\mathcal W_{\rm cash}(q)=
\operatorname{conv}\{\mathbf 1,e_1/q_1,\ldots,e_n/q_n\}.} \tag{9.13}
\]

For a count vector `k` over `N` repeated trials, let `\widehat p_i=k_i/N` and `J={i:k_i>0}`. The unrestricted maximization of the chamber monomial `W^k` over this cash polytope is log-Kelly optimization for empirical law `\widehat p`, even if some entries are zero.

- If `Q_J=Σ_{i∈J}q_i<1`, one maximizing strategy is `c=0`, `x_i=\widehat p_i` on `J` (zero elsewhere); the same applies when `Q_J=1`, although additional cash implementations can exist.
- If `Q_J>1`, there is a unique `c_k∈(0,1]` satisfying `Σ_{i∈J}min(q_i,\widehat p_i/c_k)=1`, with `x_i=(\widehat p_i-c_kq_i)_+` on `J` and zero outside.
- The optimum monomial is `\exp\{N\mathfrak D(\widehat p\Vert s^{(k)})\}`, where the overround shadow `s_i^{(k)}=min(q_i,\widehat p_i/c_k)` on `J`, zero outside; in the underround `Q_J≤1` case use the appropriate extended subprobability law supported on `J`. Interpret `0 log(0/0)=0` on zero-count states.

**Important boundary qualification:** A chamber optimization has an *additional chamber-closure constraint*. The above solves only the **unrestricted** empirical-Kelly monomial problem. Its solution may lie outside the chamber; boundaries still require the quantile paper's arrangement/stratification methods, adapted to the new polytope. The original recursive boundary algorithm cannot be asserted unchanged.

**Expected asymptotic target [RESEARCH DIRECTION]:** for a fixed true full-support law `p` and a cash-optional overround market, optimal scaled log quantiles should converge to the cash-aware Kelly value `D(p||s^*(p))`, and maximizers' wealth profiles should converge to `W_i^*=max(c^*,p_i/q_i)` under appropriate compactness and boundary control. The published theorem proves the analogous statement on its **different** wealth simplex; the cash-optional extension still needs a full proof.

---
## 10. Extensions beyond the five manuscripts

### 10.1 [PROVED HERE] General finite payoff menus: shadow-measure duality

Let the joint finite state space be `Ω={1,...,n}` with `p_i>0`, `Σp_i=1`. Suppose the available **unit-cost** contracts `j=1,...,M` pay nonnegative amounts `a_{ij}≥0` in state `i`, and retaining cash pays one in every state. A feasible portfolio is `c+Σ_j x_j=1`, `c,x_j≥0`, generating

\[
W_i=c+\sum_{j=1}^M a_{ij}x_j.
\]

Define the shadow **subprobability deflator** set

\[
\mathcal S_A=\left\{s_i>0:\ \sum_i s_i\le1,
\ \sum_i s_i a_{ij}\le1\text{ for each }j\right\}.
\]

Then

\[
\boxed{\max_{c,x} \mathbb E_p\log W
=\min_{s\in\mathcal S_A}\sum_i p_i\log\frac{p_i}{s_i}.} \tag{10.1}
\]

**Elementary proof:** For every shadow `s`, `Σ_i s_iW_i ≤ c+Σx_j=1`; Gibbs gives the upper bound. An optimal `W^*>0` exists, because the portfolio simplex is compact, cash yields finite utility, and zero-wealth states are prohibitively bad under `p>0`. Set `s_i^*=p_i/W_i^*`. Compare the optimum along the feasible line segment from `W^*` to *each pure contract* and to cash: the one-sided directional inequality gives `Σ_i s_i^*a_{ij}≤1`, `Σ_i s_i^*≤1`. This is a finite elementary directional proof (not a claim of differentiation-free generality). Then `Σ_i p_i log(p_i/s_i^*)=G(W^*)`, proving equality. Strict convexity makes the dual minimizer unique.

The mutually exclusive overround model is `a_{ij}=1_{\{i=j\}}/q_i`, so the contract bounds become `s_i≤q_i`.

This generalization covers overlapping contracts, partial parlay menus, correlated states, and incomplete markets. **The duality theorem is established utility-duality theory**; its advantage here is one uniform, accessible proof. The threshold `min(q_i,p_i/c)` is special to the diagonal payoff matrix and generally does *not* survive arbitrary payoff menus.

### 10.2 [PROVED HERE] Value of information under bookmaker overround

Let an outcome `X` have marginal law `P`, and suppose a pre-bet signal `Z` produces posteriors `P_z`, while bookmaker prices `q` remain fixed. Define for `Q>1`

\[
V(P)=\min_{s\in\mathcal Q(q)}D(P\Vert s).
\]

The achievable benefit of observing the signal before wagering is

\[
\Delta=\mathbb E_Z V(P_Z)-V(P).
\]

The bettor can ignore the signal, so `Δ≥0`. Let `s^*` be the pre-signal KL-optimal shadow; then `V(P_z)≤D(P_z||s^*)`. The KL chain rule implies

\[
\mathbb E_Z D(P_Z\Vert s^*)
=D(P\Vert s^*)+I(X;Z).
\]

Thus

\[
\boxed{0\le\Delta\le I(X;Z).} \tag{10.2}
\]

For `Q≤1`, the optimal (sub)shadow is always `q`, independent of posterior, and **equality** `Δ=I(X;Z)` holds under the usual positivity/integrability assumptions.

More precisely, with `s_z^*` an optimal post-signal shadow,

\[
\boxed{I(X;Z)-\Delta
=\mathbb E_Z\big[D(P_Z\Vert s^*)-D(P_Z\Vert s_Z^*)\big]\ge0.} \tag{10.3}
\]

Example: `q=(.6,.6)` and an equiprobable signal yielding posteriors `(.55,.45)` and `(.45,.55)`. The signal has positive mutual information, but all conditional probabilities are below their prices, so the optimal strategy is always cash, and `Δ=0`. **Overround can make genuine information economically unusable.** Information-value results and constrained Kelly with side information have a substantial earlier literature; investigate novelty of this precise bound/identity before publishing.

### 10.3 [PROVED under standard minimax hypotheses] Robust Kelly as joint KL projection

Let `\mathcal P` be a nonempty compact convex family of strictly positive probability laws (preferably uniformly bounded away from zero, to avoid boundary technicalities), and keep a fixed overround `q`. A robust log-optimal strategy solves

\[
V_{\rm rob}=\max_{W\in\mathcal W(q)}\min_{p\in\mathcal P}\mathbb E_p\log W.
\]

Under the standard finite-dimensional convex/concave minimax conditions, combining minimax with (4.1) gives

\[
\boxed{V_{\rm rob}
=\min_{p\in\mathcal P,\,s\in\mathcal Q(q)}D(p\Vert s).} \tag{10.4}
\]

The divergence is jointly convex in `(p,s)`, making this an appealing computational formulation. Compactness and nonnegativity imply the geometric criterion

\[
\boxed{V_{\rm rob}>0\iff
\mathcal P\cap\{p\in\Delta_n:p_i\le q_i\ \forall i\}=\varnothing.} \tag{10.5}
\]

A uniformly favorable *individual outcome* is not needed; the robust advantage may come from a basket of outcomes. **Research task:** compare systematically with existing distributionally robust Kelly and information-projection literature, identify settings with tractable closed forms, and study robust support thresholds. The formula itself is a specialization of known minimax and entropy-duality principles.

### 10.4 [RESEARCH DIRECTION] Measurable/infinite-outcome generalization

Take positive densities `p,q` on `(Ω,μ)` with `∫p=1`, `Q=∫q<∞`, suitable log-integrability, and stake density `x≥0` with `c+∫x=1`. Then `W=c+x/q`. For `Q>1`, the natural candidate is a unique `c^*>0` solving

\[
\int_\Omega\min\{q,p/c^*\}\,d\mu=1,
\quad x^*=(p-c^*q)_+.
\]

The integral Gibbs certificate formally proves optimality. At `Q=1` the cash-implementation interval becomes `0≤c≤ess inf (p/q)`, which can degenerate to the single point zero (unlike the finite strictly positive case). A paper-ready theorem needs explicit function spaces, existence conditions, and treatment of infinite divergences.

### 10.5 [RESEARCH DIRECTION] Effective algorithm for simultaneous independent singles-only Kelly

**Distinguish two markets carefully:** Full multiplicatively priced parlays *factorize* exactly and their optimization is already eventwise. Simultaneous **singles-only** wagers do not factorize: their wealth is *additive* across events, and optimizing the magnitudes remains coupled even though the **active supports** decouple (under the earlier paper's positive-cash hypotheses).

For independent events `X_j` with probabilities `p_{ji}` and stakes `x_{ji}`, write

\[
W(X_1,\ldots,X_m)
=c+\sum_{j=1}^m \frac{x_{j,X_j}}{q_{j,X_j}},
\quad c=1-\sum_{j,i}x_{ji}>0.
\]

Define the eventwise Laplace factors

\[
L_j(t)=\sum_i p_{ji}\exp\left(-t\frac{x_{ji}}{q_{ji}}\right).
\]

The elementary identity `log w=∫_0^∞(e^{-t}-e^{-tw})dt/t` yields

\[
\boxed{\mathbb E_P\log W
=\int_0^\infty
\frac{e^{-t}-e^{-ct}\prod_jL_j(t)}{t}\,dt.} \tag{10.6}
\]

Similarly,

\[
\mathbb E_P\frac1W
=\int_0^\infty e^{-ct}\prod_jL_j(t)\,dt,
\]

and

\[
\mathbb E_P\frac{1_{\{X_j=i\}}}{W}
=\int_0^\infty p_{ji}e^{-t(c+x_{ji}/q_{ji})}
\prod_{k\ne j}L_k(t)\,dt. \tag{10.7}
\]

Under the cash budget `c=1-Σx`, the stake-direction score is

\[
\boxed{\frac{\partial G}{\partial x_{ji}}
=\frac1{q_{ji}}\mathbb E_P\frac{1_{\{X_j=i\}}}{W}
-\mathbb E_P\frac1W.} \tag{10.8}
\]

For positive optimal cash, `E_p[1/W^*]=1` and the active scores vanish, inactive scores are nonpositive. These are useful numerical conditions but do **not** themselves give a one-scalar closed form for all singles stakes. With `K` quadrature nodes, `L_j` and prefix/suffix products can evaluate all scores at roughly `O(KΣ_j n_j)` work rather than enumerating the joint state space of size `Π_j n_j`. This may be a practical fast algorithm, subject to quadrature accuracy, stability near `t=0`, tail error control, and outer optimization convergence.

**Open challenge:** Determine whether the support-invariance plus shadow-measure representation collapses singles-only stake calibration to one or a few scalar variables (perhaps total wager `1-c`), or whether the transform method can supply a provably fast approximate solver with error bounds. **Do not claim that knowing total wager automatically determines all singles-only stake magnitudes**; only the one-event problem enjoys the explicit clipping formula.

---

## 11. Literature and priority: careful positioning

The following is a *targeted working bibliography*, not an assertion of exhaustive priority.

1. **Kelly (1956),** information rate and optimal gambling; classical motivation for log-optimal growth.
2. **Cover & Thomas, [Elements of Information Theory](https://onlinelibrary.wiley.com/doi/10.1002/0471200611.ch6), Chapter 6:** fair-odds horse-race entropy identity and value of side information; treats subfair odds. The Chapter 6 Problem 2 **solutions manual** discusses normalized effective positions for subfair odds but turns to calculus/KKT rather than the specific capped-shadow Gibbs construction. Cite an exact edition/page after direct manual verification.
3. **Smoczynski & Tomkins (2010),** *An explicit solution to the problem of optimizing the allocations of a bettor's wealth when wagering on horse races*, *Mathematical Scientist* 35(1): explicit overround threshold and support search; abstract says derivation uses KKT. [Bibliographic record](https://www.researchgate.net/publication/268615950_An_explicit_solution_to_the_problem_of_optimizing_the_allocations_of_a_bettor%27s_wealth_when_wagering_on_horse_races).
4. **Bleuler, Lapidoth & Pfister (2020), [Conditional Rényi Divergences and Horse Betting](https://doi.org/10.3390/e22030316),** *Entropy* 22(3), 316. Information-theoretic treatment of horse-race betting; cash under subfair odds treated through constrained methods for some non-log utility parameters.
5. **Goll–Rüschendorf (2001)** and **He–Pearson (1991):** classical `f`-divergence/utility duality and short-sale-constrained securities pricing, respectively; confirm exact bibliographic titles/page references before citation.
6. **Harremoës (2016, 2017):** sufficiency, regret divergence, and information projections in portfolio optimization; verify exact article metadata before final manuscript bibliography.
7. **Vecer, [Analytical Solution for Kelly's Criterion for Multiple Outcomes](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5121817):** publicly posted **24 February 2025** on SSRN (date written December 30, 2024); later journal publication in 2026. Its unoverrounded likelihood-ratio/KL relation is an established classical identity, and the preprint predates Long's March 2026 paper. The current work should distinguish exact *results* from specific *methods of proof* rather than infer priority from journal publication dates.
8. **Vecer and collaborators' earlier fair-market log-utility papers** (2020 and 2022/2024) also discuss likelihood ratios, relative entropy, and portfolio representations. Verify dates and direct theorem statements before using them for novelty comparisons.
9. **Larsson, Ramdas & Ruf, [The numeraire e-variable and reverse information projection](https://arxiv.org/abs/2402.18810)** (2024 preprint; later published): broad supermartingale/numeraire and reverse-information-projection results, including shadow *subprobability* measures. This is the closest conceptual high-level ancestor of the general deflator viewpoint.

**Working originality statement:** The overround optimal-stake formula and abstract entropy duality are known. We have *not located* a prior occurrence of the **particular** sequence (i) cash as explicit all-outcome implicit state positions, (ii) shadow fair law formed by clipping `min(q_i,p_i/c)`, (iii) the elementary universal Gibbs upper bound with equality constructed algebraically, (iv) the probability decomposition `P=cS^*+X`, and (v) the exact coarsened active-states-plus-one-cash KL identity. This supports describing the derivation as a *particularly elementary proof/presentation*, **not** claiming a newly discovered general log-utility duality. The coarsening, projection stability, and regret formulas merit separate searches for precise prior equivalents if novelty language is contemplated.

---

## 12. Recommended revisions to each manuscript

### First priority: arXiv:2603.13581 (aim for a concise 8–10 page revision)

Proposed outline:

1. **Introduction:** foreground cash-as-implicit-wager and the difficulty created by `Σq>1`; acknowledge classical overround formula and utility duality.
2. **Model/geometry:** `y=x+cq`, `Σy=1+c(Q-1)`, `Y=conv{q,e_i}`; stress payoff vs cost equivalence.
3. **Threshold theorem:** construct root `Σ min(q_i,p_i/c)=1` and clipped stakes; preserve original transparent sorted greedy method.
4. **Global optimality:** replace the incomplete support-comparison proof with the one-line ratio/Jensen certificate (3.7).
5. **Three regimes and uniqueness:** complete `Q<1,=1,>1` classification; exact fair-case nonuniqueness; handle threshold ties.
6. **Information-theoretic shadow:** capped fair simplex, Gibbs proof (4.1)–(4.5), explicit `P=cS^*+X`.
7. **Coarsened cash state:** exact KL identity (6.3), sufficiency (6.5), regret and projection inequalities (5.1)–(5.5), in compact form.
8. **Short remarks:** broader payoff menus, Rényi/side-information directions, and proper literature positioning; avoid overwhelming an intentionally expository paper.

Keep the fixed-support Proposition 2 only if valuable as an independent elementary lemma, and repair its Jensen-feasibility wording. It could instead be replaced entirely by the stronger global proof plus a coarsening corollary. Preserve the greedy algorithm as a *computational* theorem, not the sole source of global optimality.

### Second priority: arXiv:2603.26620 (parlays)

- Replace the one-event KKT lemma and full-ticket KKT optimality verification with product-shadow Gibbs proof, where compatible with the paper's hypotheses.
- Repair strict inactive/tie and cash-only boundary statements.
- Add the **exact** supported-singles KL projection (9.2)–(9.4).
- Prove or refute the explicit quartic coefficient (9.5)–(9.6), using the exact binary model as a check.

### Third priority: arXiv:2603.24064 (utility support)

- Give marginal-utility shadow law (9.7) as a conceptual alternative to the explicit budget multiplier.
- Show normalization (9.9) and threshold (9.10) in detail; examine differentiability, tie cases, and positive-cash hypotheses.
- Use the supporting-line global certificate to streamline sufficiency arguments where possible.

### Fourth priority: arXiv:2604.11577 (risk constraints)

- Add the Rényi identity (9.11) and complete `λ≤1` vs `λ>1` unconstrained-feasibility classification in the positive-edge log case.
- Add compact KL/Rényi identity (9.12) as interpretation, possibly the coarsened probability problem.
- Do not assert a replacement for the existing scalar calibration solver without analyzing implementability and active constraints.

### Fifth priority: arXiv:2604.17577 (quantile Kelly)

- Keep the original `q·W=1` theorems intact.
- Study cash-optional wealth polytope as a **distinct model**, beginning with the empirical-law clipped solver for unrestricted chamber monomials.
- Rebuild exact chamber-boundary handling for the enlarged/different polytope; prove the new asymptotic target and optimizer convergence.
- This likely merits a substantial addendum or separate paper, not a casual corollary.

---

## 13. Specific audit tasks and computational verification checklist for the next AI

**A. Re-derive before trusting.** Starting from `W_i=c+x_i/q_i`, prove (3.7), (4.4)–(4.5), the attainment budget, (5.1), (5.3), and (6.3) without invoking multiplier/KKT results. Keep strict positivity, cutoff ties, cash-only, and `Q=1` distinct.

**B. Check example numerically.** With `p=(.5,.3,.2)`, `q=(.4,.45,.35)`, verify `c=5/6`, `s=(.4,.36,.24)`, `x=(1/6,0,0)`, `G*=D(p||s)=D((.5,.5)||(.4,.6))≈.020410997`; random feasible portfolios should not exceed it.

**C. Falsification attempts.** A preliminary numerical validation on 50 random five-outcome overround markets, each with ten random feasible competitor portfolios, confirmed budget feasibility, the KL optimum identity, the exact regret decomposition, and the KL/Rényi risk identity to floating-point precision. This is a sanity check, not a proof. Next generate random `n=2,...,8` positive probabilities and prices in all three `Q` regimes. Solve the constrained primal numerically; compare against the closed forms. Target: ties, `p_i≤q_i` all `i`, near-`Q=1`, `n=1`, strong overround, tiny inactive probability, and all-cash solution. Check every entropy identity to machine precision, respecting floating-point cutoff tolerance.

**D. Verify manuscript proof defects with primary text.** Proposition 2's fixed-cash Jensen equality ignores `y_i≥cq_i`; Theorem 3's support argument needs a universal comparison. The numerical counterexample in §2 proves the first defect. The global certificate repairs both.

**E. Parlay coefficient.** Carry out a full perturbation expansion on a fixed stable active set; compute local KL Hessians in the correct shadow coordinates; show cubic singles corrections do not change the quartic coefficient. Explicit independent even-money binary benchmark with small edge means `m_1,m_2`: test predicted leading loss `(1/2)m_1^2m_2^2`. Preliminary numerical tests using direct two-variable optimization are consistent, but they do not constitute a proof for the general model.

**F. Utility support.** Verify (9.7)–(9.10) with the exact independent-singles wealth definition and the paper's hypotheses. Check whether an optimal portfolio may have zero cash, and avoid extending the normalization identity beyond the positive-cash regime without an additional scalar factor.

**G. Risk Rényi.** Expand definitions algebraically to check (9.11) and (9.12); distinguish the *log-utility optimizer* from a CRRA optimizer. Investigate whether the new classification genuinely shortens the paper's solver.

**H. Quantile model.** Do not conflate the original full-investment simplex `q·W=1` with the cash polytope `conv{1,e_i/q_i}`. When empirical frequencies have zeros, treat the KL support and boundary states correctly. Re-evaluate exact chamber constraints, not just unconstrained monomial maximizers.

**I. Literature.** Search primary sources for precise formulations of the capped shadow law, *coarsened cash state*, projection inequality, and regret identity. Compare proof sequences and state assumptions, not just abstracts. Avoid priority assertions that rely solely on dates of later journal publications.

**J. Algorithms.** Implement scalar root vs greedy support vs median pivot algorithm, plus the independent-singles transform solver (10.6)–(10.8). Benchmark against direct joint-state enumeration at small sizes and against stochastic/Monte Carlo gradients at larger sizes; certify approximation error whenever possible.

---

## 14. Open problems, ranked

1. **Prove a sharp quartic KL-interaction theorem** for full parlays versus singles-only, including the explicit nonnegative leading coefficient and boundary conditions. Likely the highest-value theorem-level strengthening available immediately.
2. **Find a genuinely fast independent-singles-only optimization method** exploiting utility-invariant supports, product transforms, and/or a low-dimensional calibration. Determine whether total cash/total wager is a sufficient scalar (currently **not** established).
3. **Develop shadow-probability certificates for broad concave utility and risk constraints** without hiding the economic mechanism behind unexplained multipliers; determine which claims can be made entirely algebraic and which require directional derivatives.
4. **Complete cash-aware finite-horizon quantile theory** including exact boundary handling and asymptotic convergence to overround-correct Kelly wealth.
5. **Generalize coarsened entropy sufficiency** to overlapping payoff menus, partitions, restricted parlay orders, correlated laws, and other contract hypergraphs. Identify necessary and sufficient conditions for *lossless* state aggregation in the KL problem.
6. **Extend to robust information and signal design:** find exact criteria for economically usable information under constrained shadow measures; compare information shortfall `I-Δ` with data-processing inequalities and projection geometry.
7. **Extend to measurable/infinite outcomes**, clarify subprobabilities and possible zero ess-inf fair-price implementations.

### Suggested opening task for the receiving AI

> Read arXiv:2603.13581 and this handoff. Independently verify the clipped-shadow/Gibbs proof and the coarsened KL identity, including the `Q<1`, `Q=1`, and cutoff-tie cases. Then prioritize a proof of the explicit quartic KL-interaction coefficient in §9.3 under the exact low-edge hypotheses of arXiv:2603.26620. If that fails, identify the first mathematically incorrect step and produce a corrected theorem with precise assumptions. Keep all already-established results separate from new conditional claims, and avoid KKT/Lagrange multipliers for the primary single-event information-theoretic exposition.

---

## 15. Compact theorem map (for context restoration)

\[
\begin{gathered}
\text{ACTUAL CASH AS IMPLICIT WAGERS:}\qquad
 y_i=x_i+cq_i,\quad W_i=y_i/q_i,\\
\mathcal Y(q)=\operatorname{conv}\{q,e_1,\ldots,e_n\},\\[3pt]
Q>1:\quad c^*>0,\quad
\sum_i\min(q_i,p_i/c^*)=1,\\
s_i^*=\min(q_i,p_i/c^*),\quad
x_i^*=(p_i-c^*q_i)_+,\\
\boxed{p_i=c^*s_i^*+x_i^*,}\qquad
\boxed{W_i^*=p_i/s_i^*,}\\[3pt]
\boxed{G^*=\min_{s\le q,\,\sum s=1}D(p\Vert s)=D(p\Vert s^*),}\\
\boxed{\mathbb E_p(W/W^*)\le1,}\\
\boxed{G^*-G(W)=D(p\Vert R(W))-\log m(W),}\\[3pt]
\boxed{G^*=D\big((p_i)_{i\in A}\oplus P_B\,\Vert\,
(q_i)_{i\in A}\oplus(1-Q_A)\big),}\\
\boxed{G^*-G(W)=D(P^A\Vert z)\quad\text{for wagers restricted to }A.}
\end{gathered}
\]

**End of research handoff — 15 October 2026.**
