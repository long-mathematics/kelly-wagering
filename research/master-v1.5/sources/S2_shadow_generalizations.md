# Shadow-Price Information Geometry for Kelly Wagering
## Generalizations, exact algorithms, conjectures, and a research handoff

**Research snapshot:** 15 October 2026  
**Focus:** Mathematical generalization of the cash-inclusive multinomial Kelly construction, its KL/reverse-information-projection interpretation, faster optimization, rigorous numerical certificates, sufficient coarsenings, structured closed forms, and extensions to CRRA, independent multi-event wagers, overlapping events, and sequential models.

> **Status and intended use.** This is a self-contained working research document for continuation by another mathematician or AI. It distinguishes algebraic identities and short proofs from algorithmic proposals and originality questions. Several theorems below are derived here and have not undergone independent peer review. **Do not equate a proof sketch or numerical test with literature novelty.**

---

## 0. Executive summary

The central organizing observation is that a log-optimal payoff vector can be represented by an admissible **shadow state-price vector**

\[
 s_i^* = \frac{p_i}{W_i^*}.
\]

If a unit-budget portfolio produces terminal wealth \(W\), then the shadow-price polar imposes \(s\cdot W\leq 1\). This produces an exact variational identity

\[
 \boxed{\sup_W E_P\log W = \inf_{s\in\mathcal S}\sum_i p_i\log\frac{p_i}{s_i}}
\]

and, for any feasible \(W,s\), an exact primal–dual gap decomposition

\[
 \boxed{D(P\Vert s)-E_P\log W
 =D_{\rm KL}\!\left(P\middle\Vert \frac{s\odot W}{s\cdot W}\right)-\log(s\cdot W).}
\]

In particular, the overround multinomial capped-simplex geometry is **one instance** of a more general dual geometry. This viewpoint suggests:

1. **Certified optimization:** an inexpensive computable certificate \(0\le G^*-G(W)\le\log L(W)\) for arbitrary finite securities, plus rigorous active-security screening.
2. **Exact dimension reduction:** aggregate states with identical security payoff profiles; more generally, level sets of optimal wealth provide information-theoretically sufficient coarsenings.
3. **Tree-structured closed forms:** for laminar (nested/disjoint) offered events, construct optimal cash, stakes, payoffs, and prices by recursive scalar thresholds. For rational data, the optimizer has a piecewise rational description.
4. **CRRA/Rényi generalization:** replace KL by a suitable Rényi divergence; retain a two-term exact primal–dual gap and obtain a useful general drawdown-feasibility theorem.
5. **Structured multi-event algorithms:** explore Laplace-transform separation for simultaneous independent events with singles-only wagers, exploiting already-proved eventwise support invariance without incorrectly asserting full separation.
6. **Conjecture and convergence machinery:** use dual slacks, exact arithmetic, stability inequalities, and security-wise KL decompositions to turn numerical discoveries into proofs.

**Most immediate work:** (A) rigorously formalize and benchmark the laminar recursion; (B) derive a sharp algorithm for multiple independent singles-only multinomial wagers; (C) investigate the minimal nonlaminar overlap patterns which force genuinely algebraic (rather than rational) solutions.

---

## 1. Source research and historical position

### Author's related papers

- Christopher D. Long, [*Single-Event Multinomial Full Kelly via Implicit State Positions*](https://arxiv.org/abs/2603.13581). Cash is an implicit baseline position; support is selected by likelihood-ratio thresholds.
- Christopher D. Long, [*Utility-Invariant Support Selection and Eventwise Decoupling for Simultaneous Independent Multi-Outcome Bets*](https://arxiv.org/abs/2603.24064). For independent events and positive optimal cash, the active outcomes in each event equal those from isolated single-event problems, across a broad class of increasing concave utilities. **This is support decoupling, not automatically full optimizer decoupling.**
- Christopher D. Long, [*Optimal Parlay Wagering and Whitrow Asymptotics: A State-Price and Implicit-Cash Treatment*](https://arxiv.org/abs/2603.26620). With the complete parlay menu and multiplicative prices, full optimal wealth and stakes factorize across independent events; forbidding parlays introduces a small perturbative drag near zero edge.
- Christopher D. Long, [*Risk-Constrained Kelly for Mutually Exclusive Outcomes: CRRA Support Invariance and Logarithmic One-Dimensional Calibration*](https://arxiv.org/abs/2604.11577). CRRA support invariance and a one-dimensional outer calibration for log-utility drawdown constraints.

### Relevant literature to check carefully before originality claims

- T. Cover and J. Thomas, *Elements of Information Theory*, especially gambling/horse-race treatment and its solutions manual, Chapter 6 Problem 2 (subfair odds, cash, Kuhn–Tucker water-filling). Their normalization involving all original bookmaker quotes gives competing entropy and normalization terms; the fair shadow reference measure avoids this obstruction.
- M. Larsson, A. Ramdas, J. Ruf, [*The numeraire e-variable and reverse information projection*](https://arxiv.org/abs/2402.18810). General numeraire/reverse information projection (RIPr) and power-utility/Rényi analogues, often with **subprobability**, not probability, dual measures. Any general duality novelty claim must be checked against this work.
- T. Vidal, D. Gribel, P. Jaillet, [*Separable Convex Optimization with Nested Lower and Upper Constraints*](https://arxiv.org/abs/1703.01484). General efficient algorithms for nested convex resource allocation.
- T. Vidal, P. Jaillet, N. Maculan, [*A Decomposition Algorithm for Nested Resource Allocation Problems*](https://arxiv.org/abs/1404.6694).
- Z. Wu, K. Nip, Q. He, [*A New Combinatorial Algorithm for Separable Convex Resource Allocation with Nested Bound Constraints*](https://doi.org/10.1287/ijoc.2020.1006). Modern efficient exact combinatorial procedures.
- Classical iterative proportional fitting, EM, multiplicative-weights, mirror descent, column generation, and log-optimal/numeraire portfolio theory. The optimization methods are generally classical even if the present financial interpretation or specialized formulas are useful.

**Novelty posture:** The abstract polar duality, numeraire connection, EM-like iteration, and broad Rényi correspondence are substantially anticipated in existing literatures. The research frontier is **explicit special-market solutions, exact quantitative decompositions, useful stability/screening theorems, and fast algorithms exploiting known support structure**.

---

## 2. Original single-event multinomial construction

Let outcomes \(i=1,\ldots,n\) have \(p_i,q_i>0\), \(\sum_i p_i=1\), and bookmaker overround \(\sum_iq_i>1\). A cash-inclusive portfolio obeys

\[
 c\ge0,\qquad x_i\ge0,\qquad c+\sum_i x_i=1,\qquad
 W_i=c+\frac{x_i}{q_i}.
\]

Define \(A=\{i:x_i^*>0\}\), \(B=A^c\). There is a unique positive threshold \(c^*\) solving

\[
 \boxed{\sum_i\min\left(q_i,\frac{p_i}{c^*}\right)=1.}
 \tag{2.1}
\]

Equivalently,

\[
 \boxed{s_i^*=\min\left(q_i,\frac{p_i}{c^*}\right),\quad
 A=\left\{i:\frac{p_i}{q_i}>c^*\right\},\quad
 x_i^*=(p_i-c^*q_i)_+.}
 \tag{2.2}
\]

The dual shadow vector \(s^*\) is a probability distribution: \(\sum_i s_i^*=1\). On the active outcomes \(s_i^*=q_i\), while on the inactive ones \(s_i^*=p_i/c^*\). Moreover \(W_i^*=p_i/s_i^*\).

For the active set,

\[
 Q_A=\sum_{i\in A}q_i<1,\quad
 P_B=\sum_{i\in B}p_i>0,\quad
 \boxed{c^*=\frac{P_B}{1-Q_A}.}
 \tag{2.3}
\]

Once ratios \(p_i/q_i\) are sorted, a one-pass support selection yields the exact closed-form stakes. Threshold ties \(p_i=c^*q_i\) receive zero explicit stake.

### 2.1 Universal coarsened fair-market embedding for a restricted subset

Fix **any** subset \(T\) with \(Q_T=\sum_{i\in T}q_i<1\), and restrict wagers to \(T\). Set

\[
 z_i=x_i+cq_i\quad(i\in T),\qquad
 z_\bot=c(1-Q_T),
\]

\[
 P^T=(p_i)_{i\in T}\oplus P_{T^c},\quad
 Q^T=(q_i)_{i\in T}\oplus(1-Q_T).
\]

Both \(P^T,Q^T,Z\) are probability distributions, and elementary algebra yields

\[
 \boxed{G(c,x)=D_{\rm KL}(P^T\Vert Q^T)-D_{\rm KL}(P^T\Vert Z).}
 \tag{2.4}
\]

This holds **regardless of whether \(T\) is the optimal active set**.

**Essential caveat:** Not every \(Z\) in the simplex is an admissible real portfolio. The inverse map requires

\[
 c=\frac{z_\bot}{1-Q_T},\qquad
 x_i=z_i-\frac{q_i z_\bot}{1-Q_T}\ge0.
\]

The unconstrained fair-market optimum \(Z=P^T\) is attainable precisely when

\[
 \boxed{p_i\ge q_i\frac{P_{T^c}}{1-Q_T}\quad(i\in T).}
 \tag{2.5}
\]

Only then may one assert that the restricted optimal growth equals \(D_{\rm KL}(P^T\Vert Q^T)\), with \(c_T=P_{T^c}/(1-Q_T)\) and \(x_i=p_i-c_Tq_i\).

### 2.2 Exact three-term regret and statistical sufficiency

For any original-market portfolio, let

\[
 m=\sum_i s_i^*W_i\le1,\qquad r_i=\frac{s_i^*W_i}{m}.
\]

Write \(R_B=\sum_{i\in B}r_i\) and \(\overline R=(r_i)_{i\in A}\oplus R_B\). The KL chain rule gives

\[
 \boxed{\begin{aligned}
 G^*-G(W)
 ={}&D_{\rm KL}(P^A\Vert\overline R)\\
 &+P_BD_{\rm KL}\big(P(\cdot\mid B)\Vert R(\cdot\mid B)\big)\\
 &-\log m.
 \end{aligned}}
 \tag{2.6}
\]

Here

\[
 \boxed{m=1-\sum_{i\in B}x_i\left(1-\frac{p_i}{c^*q_i}\right).}
 \tag{2.7}
\]

The terms are (i) aggregate allocation error, (ii) unnecessary differentiation among inactive outcomes, and (iii) spending on states strictly overpriced relative to the fair shadow market.

If all explicit wagers lie in \(A\), then \(m=1\), \(R(\cdot\mid B)=P(\cdot\mid B)\), and

\[
 \boxed{G^*-G(W)=D_{\rm KL}(P^A\Vert Z).}
 \tag{2.8}
\]

On \(B\), \(p_i/s_i^*=c^*\) is constant. Thus the map sending all inactive outcomes to one aggregate symbol is **sufficient** for the binary experiment \((P,S^*)\), and

\[
 D_{\rm KL}(P\Vert S^*)=D_{\rm KL}(P^A\Vert Q^A).
\]

These identities motivate all subsequent generalizations.

---

## 3. General convex payoff markets: universal log/KL duality

### Assumptions

Work on a finite state space, with strictly positive physical probabilities \(p_i\). Let \(\mathcal W\subset[0,\infty)^n\) be a **compact convex** family of attainable unit-budget wealth vectors, containing the riskless payoff \(\mathbf1\). Nonzero utility requires positive terminal wealth; cash ensures a strictly positive feasible vector. Define

\[
 \mathcal S=\{s\in(0,\infty)^n:s\cdot W\le1\ \text{for every }W\in\mathcal W\}.
 \tag{3.1}
\]

Since \(\mathbf1\in\mathcal W\), \(\sum_i s_i\le1\). **Do not impose equality in general:** optimal shadow prices may form a subprobability vector if holding cash is suboptimal or all wealth is deployed into attractive securities.

### Theorem 3.1 — exact duality

\[
 \boxed{G^*:=\max_{W\in\mathcal W}\sum_i p_i\log W_i
 =\min_{s\in\mathcal S}\sum_i p_i\log\frac{p_i}{s_i}.}
 \tag{3.2}
\]

The optimal payoff vector is unique, and the optimal shadow prices are

\[
 \boxed{s_i^*=\frac{p_i}{W_i^*}.}
 \tag{3.3}
\]

The portfolio allocation coefficients need not be unique if securities are redundant.

**Proof sketch.** For arbitrary \(W,s\), put \(m=s\cdot W\le1\) and \(R_i=s_iW_i/m\). Then

\[
 \boxed{\sum_i p_i\log\frac{p_i}{s_i}-G(W)
 =D_{\rm KL}(P\Vert R)-\log m\ge0.}
 \tag{3.4}
\]

For optimal \(W^*\), first-order concavity gives

\[
 \sum_i\frac{p_i}{W_i^*}(W_i-W_i^*)\le0
 \quad\text{for all }W\in\mathcal W,
\]

so \(s^*=p/W^*\) belongs to the shadow polar, \(s^*\cdot W^*=1\), and \(R=P\). This proves equality.

The identity (3.4) is the **exact primal–dual gap theorem**, requiring no first-order optimality assumptions on the candidate portfolio. It is more broadly applicable than the special bookmaker KL embedding.

### Finite security representation

If available securities are nonnegative payoff vectors \(a^{(0)}=\mathbf1,a^{(1)},\ldots,a^{(k)}\), portfolios are

\[
 W=\sum_{j=0}^k x_ja^{(j)},\quad x_j\ge0,\quad\sum_jx_j=1,
\]

and the shadow polar is the explicitly constrained polytope

\[
 \boxed{\mathcal S=\{s>0:\sum_i s_i a_i^{(j)}\le1\ \text{for each }j\}.}
 \tag{3.5}
\]

For an event \(E\) with unit-investment payoff \(\mathbf1_E/q_E\), its inequality is simply

\[
 \boxed{s(E)\le q_E.}
 \tag{3.6}
\]

Hence single-outcome wagers, overlapping events, parlays, and many contingent-claim markets fit the same framework.

---

## 4. Computational consequences valid for arbitrary finite securities

### 4.1 An inexpensive **rigorous approximation certificate**

For any feasible \(W>0\), compute the unit-security marginal returns

\[
 g_j(W)=\sum_i\frac{p_i a_i^{(j)}}{W_i},\qquad
 L(W)=\max_jg_j(W).
\]

Because \(\sum_jx_jg_j(W)=1\), \(L(W)\ge1\). Define the feasible dual vector \(\widehat s_i=p_i/(L(W)W_i)\). Applying (3.2) gives

\[
 \boxed{0\le G^*-G(W)\le\log L(W)\le L(W)-1.}
 \tag{4.1}
\]

Also

\[
 \boxed{W\text{ is globally optimal}\iff L(W)=1.}
 \tag{4.2}
\]

This certificate is cheap, works for **any** feasible numeric optimizer, and requires no support information. For example, \(L\le1+10^{-6}\) certifies less than \(10^{-6}\) expected log-growth loss per round.

### 4.2 Monotone multiplicative iteration (EM-like)

If \(x^{(0)}\) has strictly positive allocations on all securities to be considered, set

\[
 \boxed{x_j^{(t+1)}=x_j^{(t)}g_j(W^{(t)}).}
 \tag{4.3}
\]

This remains on the budget simplex, and Jensen's inequality proves

\[
 \boxed{G(W^{(t+1)})-G(W^{(t)})
 \ge D_{\rm KL}(x^{(t+1)}\Vert x^{(t)})\ge0.}
 \tag{4.4}
\]

Here the KL divergence is taken between the **stake allocations**. The algorithm is related to standard EM/multiplicative mixture optimization, not a proposed novel generic algorithm. Zero initial allocations never revive, so keep candidate securities present or use active-set augmentation.

**Open:** prove practical global complexity rates under nondegeneracy/strict-complementarity assumptions, compare with Newton, coordinate descent, mirror descent and primal–dual methods, and implement an adaptive stopping rule using \(\log L(W^{(t)})\).

### 4.3 Rigorous screening of inactive securities

The dual objective \(F(s)=\sum_i p_i\log(p_i/s_i)\) has Hessian \(\mathrm{diag}(p_i/s_i^2)\). All feasible \(s_i\le1\), so it is strongly convex in the weighted Euclidean norm. For \(\widehat s=p/(LW)\),

\[
 \boxed{\sum_i p_i(\widehat s_i-s_i^*)^2\le2\log L(W).}
 \tag{4.5}
\]

Cauchy–Schwarz then gives for any event \(E\),

\[
 \boxed{|\widehat S(E)-S^*(E)|
 \le\sqrt{2\log L(W)\sum_{i\in E}\frac1{p_i}}.}
 \tag{4.6}
\]

Consequently, if

\[
 \boxed{\widehat S(E)+\sqrt{2\log L(W)\sum_{i\in E}p_i^{-1}}<q_E,}
 \tag{4.7}
\]

then the optimal constraint \(S^*(E)\le q_E\) is strictly slack. **Every optimal portfolio has zero stake in the event wager \(E\).** (Strict inequality is important.) The bound can be weak for rare states; improved, event-adapted certificates are an open problem.

### 4.4 Column generation and exact support verification

Solve a restricted subset of securities \(\mathcal J\), obtaining \(W_{\mathcal J}^*\) and \(s_i^{\mathcal J}=p_i/W_{\mathcal J,i}^*\). An omitted event \(E\) has marginal value

\[
 g_E=\frac{S^{\mathcal J}(E)}{q_E}.
\]

- If every omitted event has \(g_E\le1\), the restricted solution is **already globally optimal**.
- If some has \(g_E>1\), adding that security strictly improves attainable log growth.
- If \(L=\max\{1,\max_{E\notin\mathcal J}g_E\}\), the improvement available from adding **all** omitted securities is at most \(\log L\).

Thus support conjectures may be proved by solving a small symbolic subproblem and checking finitely many exact inequalities. In an exponentially large family of securities, the hard subproblem is a **pricing oracle** finding the maximum \(S(E)/q_E\).

### 4.5 Security-wise KL decomposition of dual error

Let \(x^*\) be any optimal allocation and \(s^*=p/W^*\). For each active security \(j\), define

\[
 \nu_{j,i}^*=s_i^* a_i^{(j)},\quad
 m_j(s)=\sum_i s_i a_i^{(j)},\quad
 \nu_{j,i}(s)=\frac{s_i a_i^{(j)}}{m_j(s)}.
\]

Complementary slackness implies \(\sum_i\nu_{j,i}^*=1\). Exact algebra produces

\[
 \boxed{F(s)-F(s^*)=
 \sum_{j:x_j^*>0}x_j^*
 \left[D_{\rm KL}(\nu_j^*\Vert\nu_j(s))-\log m_j(s)\right].}
 \tag{4.8}
\]

Every summand is nonnegative. Hence, by Pinsker,

\[
 F(s)-F(s^*)\ge
 \frac12\sum_{j:x_j^*>0}x_j^*
 \|\nu_j^*-\nu_j(s)\|_1^2.
 \tag{4.9}
\]

This splits shadow-measure approximation error **security by security**, potentially sharper than global projection bounds. Investigate error bounds adapted to sparse, hierarchical, or overlapping security families.

---

## 5. Sufficient statistics, payoff coarsening, and state-space reduction

### 5.1 General optimal-level-set sufficiency

For log utility, \(p_i/s_i^*=W_i^*\). If \(W^*\) is constant on a cell \(C\), then on that cell \(s_i^*=p_i/W_C^*\). Therefore

\[
 \boxed{P(\cdot\mid C)=S^*(\cdot\mid C).}
\]

Any partition into optimal-wealth level sets is sufficient for distinguishing \(P\) from the optimal shadow measure. With generalized KL if the shadow measure is subprobabilistic,

\[
 \boxed{D(P\Vert s^*)=D(P_{\mathcal C}\Vert s^*_{\mathcal C}).}
 \tag{5.1}
\]

In particular, the original active/inactive partition is the special case in which all inactive states share the same cash payoff.

A KL chain rule over **any** partition \(\mathcal C\) decomposes primal regret into between-cell mismatch, within-cell mismatch, and \(-\log(s^*\cdot W)\). Recursive partitions produce a multiscale information-theoretic error accounting.

### 5.2 Payoff-profile coarsening needs no knowledge of the optimum

If two elementary outcomes have the same payoff under **every** offered security,

\[
 a_i^{(j)}=a_{i'}^{(j)}\quad\forall j,
\]

then they necessarily have the same wealth under **every** admissible portfolio. They may be merged, replacing \(p_i,p_{i'}\) by their sum, without changing the optimization problem or optimal stakes.

For \(k\) binary event securities there are at most \(2^k\) membership signatures; actual profile counts may be far smaller than the elementary state count. For \(k\) laminar event securities, there are at most \(k+1\) distinct membership profiles, hence at most \(k+1\) aggregate atoms. This can eliminate exponential outcome enumeration in large finite-product models when event probabilities are available analytically.

**Do not conflate:** payoff-profile coarsening works *a priori* for every portfolio; optimal-level-set sufficiency is an *a posteriori* statement about the optimum.

---

## 6. Laminar event wagers: recursive threshold solution and new closed forms

**Candidate theorem with a short primal–dual proof, numerically cross-checked.** This is an especially promising structured extension. The proof and code should be independently checked, and the prior literature on tree-constrained separable convex optimization examined closely.

### 6.1 Setup

The offered events form a **laminar family**: any two are nested or disjoint. A wager on event \(E\) has state-price \(q_E>0\) and pays \(1/q_E\) on \(E\), zero elsewhere. Add the root \(\Omega\) with a *cash* capacity of \(1\). The root is not itself an offered risky security in this formulation. Draw the inclusion tree, adding all elementary state leaves.

The shadow objective and constraints are

\[
 \boxed{\min_{s>0}\sum_i p_i\log\frac{p_i}{s_i},\quad
 s(\Omega)\le1,\quad s(E)\le q_E\ \text{for each offered event}.}
 \tag{6.1}
\]

### 6.2 Recursive mass functions and thresholds

At state leaf \(i\), define the incoming-price mass function

\[
 M_i(t)=\begin{cases}
 \min\{p_i/t,q_{\{i\}}\},&\text{if singleton }\{i\}\text{ is offered},\\
 p_i/t,&\text{otherwise},
 \end{cases}\qquad (t>0).
\]

If the singleton is offered set \(\tau_i=p_i/q_{\{i\}}\); otherwise set \(\tau_i=0\). **Singleton events must be capped just like internal events.**

For an internal event node \(E\) with children \(C\), recursively define

\[
 H_E(t)=\sum_{C\text{ child of }E}M_C(t).
\]

For an offered node \(E\) define

\[
 \boxed{\tau_E=\inf\{t>0:H_E(t)\le q_E\},\qquad
 M_E(t)=\min\{H_E(t),q_E\}.}
 \tag{6.2}
\]

When the cap already holds as \(t\downarrow0\), set \(\tau_E=0\). At the root, use the same construction with \(q_\Omega=1\). Interpret \(M_E(t)\) as the optimized total shadow mass in subtree \(E\) given an incoming inherited wealth level \(t\).

Top-down, initialize \(t_{\rm parent(\Omega)}=0\), and set

\[
 \boxed{t_E=\max\{t_{\rm parent(E)},\tau_E\}.}
 \tag{6.3}
\]

At each state leaf \(i\), \(W_i^*=t_i\). The stakes are

\[
 \boxed{c^*=\tau_\Omega,\qquad
 x_E^*=q_E\big(t_E-t_{\rm parent(E)}\big)\quad\text{for offered nodes }E.}
 \tag{6.4}
\]

For a singleton offered wager \(\{i\}\), this stake formula uses its own leaf threshold. Unoffered leaves have no stake coordinate.

### 6.3 Proof route

1. The recursively capped functions ensure that the candidate \(s_i^*=p_i/W_i^*\) satisfies **all** shadow-mass bounds, including the root.
2. If \(x_E^*>0\), then \(t_E>t_{\rm parent(E)}\), which forces the corresponding cap to bind: \(S^*(E)=q_E\).
3. If \(c^*>0\), then the root mass satisfies \(\sum_i s_i^*=1\).
4. Since \(W_i^*=c^*+\sum_{E\ni i}x_E^*/q_E\), the mass identity
   \(\sum_i s_i^*W_i^*=1\), together with the binding constraints for every positive allocation, establishes \(c^*+\sum_E x_E^*=1\).
5. All primal, dual, and complementary-slackness requirements therefore hold; global optimality follows from (3.4).

This is a natural place to seek an **elementary KL-only optimality proof** avoiding differentiability/KKT machinery, since (3.4) supplies the final certificate.

### 6.4 Why closed forms emerge

All mass functions are piecewise of the form

\[
 \boxed{A+B/t.}
\]

On any known breakpoint interval, a new threshold solves

\[
 A+B/t=q_E\quad\Longrightarrow\quad
 \boxed{\tau_E=\frac{B}{q_E-A}.}
 \tag{6.5}
\]

Thus the recursion uses a finite number of comparisons, additions, and rational operations. Its exact output is **piecewise rational** in \(p\) and \(q\), and all optimal stakes are rational when the input data are rational. Breakpoint merging yields a finite polynomial-time algorithm. **An optimal asymptotic bound, such as \(O(k\log k)\), has not been proved here.**

This is already stronger than simply solving a generic convex program numerically. It is analogous to hierarchical water-filling.

### 6.5 Worked example

\[
 P=(0.40,0.30,0.20,0.10).
\]

Wager capacities:

| Event | Price \(q_E\) |
|:--|--:|
| \(\{1\}\) | 0.20 |
| \(\{1,2\}\) | 0.45 |
| \(\{3\}\) | 0.35 |
| \(\{4\}\) | 0.35 |

Thresholds are

\[
 \tau_{\{1\}}=2,\quad \tau_{\{1,2\}}=6/5,\quad
 \tau_{\{3\}}=4/7,\quad \tau_{\{4\}}=2/7,\quad
 \tau_\Omega=1/2.
\]

The optimal portfolio and payoff are

\[
 \boxed{(c^*,x_{\{1\}}^*,x_{\{1,2\}}^*,x_{\{3\}}^*,x_{\{4\}}^*)=(0.5,0.16,0.315,0.025,0),}
\]

\[
 \boxed{W^*=(2,6/5,4/7,1/2),\qquad s^*=(0.2,0.25,0.35,0.2).}
\]

Cash plus explicit stakes sum to one; direct inspection confirms all active capacity constraints bind.

**Numerical audit in this research session:** A prototype recursive solver was compared with direct SLSQP optimization on 100 randomized small laminar-tree markets. Feasibility, budget, shadow inequalities, and objective agreement passed. This is a **finite sanity check**, not a formal proof, large-instance benchmark, or complexity analysis.

### 6.6 Further questions

- Prove sharp time and memory complexity for a merged sorted-breakpoint representation.
- Derive explicit semialgebraic regions of parameter space with constant active subtree structure.
- Treat leaves that represent entire indistinguishable residual atoms rather than enumerating outcomes.
- Decide whether the fast recursion survives additional lower bounds, bankroll limits, fixed transaction fees (convexity is lost for fixed fees), or fractional Kelly constraints.
- Explore bounded-treewidth and nearly laminar event systems. Determine where rational solutions cease and higher-degree algebraic equations become unavoidable.

---

## 7. CRRA utility, Rényi duality, and exact regret geometry

Let relative risk aversion \(\gamma>0\), \(\alpha=1-\gamma<1\), and \(\alpha\ne0\). Define the log-certainty-equivalent objective

\[
 F_\alpha(W)=\frac1\alpha\log E_P[W^\alpha].
\]

It has the same maximizers as \(E_P[(W^\alpha-1)/\alpha]\). Let \(r=1/(1-\alpha)=1/\gamma\) and, for positive subprobability \(s\),

\[
 D_r(P\Vert s)=\frac1{r-1}\log\sum_i p_i^r s_i^{1-r}.
\]

### Theorem 7.1 — CRRA/Rényi shadow duality

For compact convex payoff sets containing cash and positive optimal payoffs,

\[
 \boxed{\sup_{W\in\mathcal W}F_\alpha(W)=\inf_{s\in\mathcal S}D_{1/(1-\alpha)}(P\Vert s).}
 \tag{7.1}
\]

The optimizer has shadow prices

\[
 \boxed{s_i^*=\frac{p_i(W_i^*)^{\alpha-1}}{E_P[(W^*)^\alpha]}.}
 \tag{7.2}
\]

**Existing literature warning:** General power-utility/Rényi reverse projections are studied by Larsson–Ramdas–Ruf and others. Position this as the finite-market specialization unless more specific originality is established.

### Theorem 7.2 — exact Rényi primal–dual gap

For any feasible \(W,s\), set

\[
 m=\sum_i s_iW_i,\qquad
 R_i=\frac{s_iW_i}{m},\qquad
 A=\sum_i p_i^r s_i^{1-r},\qquad
 T_i=\frac{p_i^r s_i^{1-r}}{A}.
\]

Then

\[
 \boxed{D_r(P\Vert s)-F_\alpha(W)
 =D_{1-\alpha}(T\Vert R)-\log m.}
 \tag{7.3}
\]

**Direct proof:** Since \(r(1-\alpha)=1\),

\[
 E_P[W^\alpha]
 =A^{1-\alpha}m^\alpha\sum_i T_i^{1-\alpha}R_i^\alpha.
\]

Taking logarithms establishes (7.3). Both terms are nonnegative. The divergence orders are reciprocally related:

\[
 \boxed{r=1/\gamma\quad\text{(dual projection)},\qquad
 1-\alpha=\gamma\quad\text{(mismatch penalty)}.}
\]

As \(\gamma\to1\), \(T\to P\) and the KL identity (3.4) is recovered. The exact gap identity should be checked for independent precedence in the literature.

### Theorem 7.3 — automatic feasibility of CRRA drawdown constraints

**Statement.** If \(W^*>0\) maximizes CRRA expected utility over a convex payoff family containing \(1\), and \(\gamma\ge1\), then

\[
 \boxed{E_P[(W^*)^{-\lambda}]\le1\qquad(0<\lambda\le\gamma).}
 \tag{7.4}
\]

Hence the drawdown-surrogate constraint \(E_P[W^{-\lambda}]\le1\) **cannot change** the unconstrained CRRA optimum for \(0<\lambda\le\gamma\).

**Proof.** The directional derivative at \(W^*\) toward cash gives

\[
 E_P[(W^*)^{-\gamma}(1-W^*)]\le0.
\]

Writing \(X=1/W^*\), we get \(E[X^\gamma]\le E[X^{\gamma-1}]\). For \(\gamma\ge1\), Lyapunov's inequality yields

\[
 E[X^{\gamma-1}]\le(E[X^\gamma])^{(\gamma-1)/\gamma}.
\]

Thus \(E[X^\gamma]\le1\), and another Lyapunov inequality gives (7.4). Strict slack holds for nonconstant \(W^*\) when \(\gamma>1\) and the relevant inequality is strict. At \(\gamma=1\), the old log-Kelly observation at \(\lambda=1\) extends to **all** \(0<\lambda\le1\).

This is a concrete candidate addition to the risk-constrained paper. The proof does **not** establish the result for \(0<\gamma<1\).

---

## 8. Multiple independent multinomial events: fast algorithms and transform ideas

**Key distinction between existing results.** For the complete parlay menu with multiplicative pricing, the author's parlay theorem gives exact eventwise factorization. For simultaneous independent events with **only single-event outcome wagers**, the author's support theorem provides eventwise support invariance, but **the stake amounts remain coupled** via the logarithm of total terminal wealth. Avoid claiming factorization without proof.

### 8.1 Basic independent singles-only problem

For independent events \(I_\ell\sim p_{\ell,i}\), \(\ell=1,\ldots,m\), with single-leg prices \(q_{\ell,i}\), define

\[
 W=c+\sum_{\ell=1}^m Y_\ell,\qquad
 Y_\ell=\frac{x_{\ell,I_\ell}}{q_{\ell,I_\ell}},\qquad
 c+\sum_{\ell,i}x_{\ell,i}=1.
\]

The objective is \(G=E\log W\). Independence yields the exact Laplace transform

\[
 E[e^{-tW}]=e^{-ct}\prod_{\ell=1}^m \phi_\ell(t),\qquad
 \phi_\ell(t)=\sum_i p_{\ell,i}e^{-t x_{\ell,i}/q_{\ell,i}}.
 \tag{8.1}
\]

For \(W>0\), Frullani's integral gives

\[
 \boxed{G=\int_0^\infty\frac{e^{-t}-e^{-ct}\prod_\ell\phi_\ell(t)}{t}\,dt.}
 \tag{8.2}
\]

Likewise,

\[
 E[1/W]=\int_0^\infty e^{-ct}\prod_\ell\phi_\ell(t)\,dt,
\]

and

\[
 E[\mathbf1_{\{I_\ell=i\}}/W]
 =p_{\ell,i}\int_0^\infty e^{-t(c+x_{\ell,i}/q_{\ell,i})}
 \prod_{r\ne\ell}\phi_r(t)\,dt.
 \tag{8.3}
\]

If cash is positive at the optimum, the active first-order conditions become

\[
 \boxed{\frac{p_{\ell,i}}{q_{\ell,i}}
 E[1/W\mid I_\ell=i]=1
 \quad\text{for }x_{\ell,i}>0,}
 \tag{8.4}
\]

with \(\le1\) for inactive securities, and \(E[1/W]=1\) for cash.

These identities replace summation over \(\prod_\ell n_\ell\) joint states by **one-dimensional integrals whose integrands factor by event**. Using \(N\) quadrature nodes, evaluating the objective and all derivatives can be organized around approximately \(O(N\sum_\ell n_\ell)\) eventwise operations, rather than enumeration of all joint outcomes. Special care is necessary when \(c\) is small and the integral tail decays slowly.

### 8.2 Proposed scalar cash/total-stake reduction (NOT YET ESTABLISHED)

The known active-set independence permits preselection of each event's active prefix. The next target is a stronger result:

> **Research question.** Conditional on the total cash \(c\), or on one common dual scalar, can each event's stake vector be determined independently by a one-dimensional transform or auxiliary conditional expectation, leaving a single outer root solve?

The transform identities (8.1)–(8.4) permit eventwise gradient evaluations, but the factors \(\prod_{r\ne\ell}\phi_r(t)\) still couple all events for each \(t\). **They do not by themselves prove scalar separation.** A successful algorithm might use a shared transform \(K(t)\) updated by fixed-point iteration, functional Newton steps, low-rank quadrature, or a contraction argument.

Possible approach:

1. Determine each event's active support using the author's exact support theorem.
2. Parameterize the active stakes via implicit state positions and the cash baseline.
3. Evaluate the expected log growth and gradient through the factorized Laplace transform.
4. Search for a low-dimensional common sufficient statistic (cash, total stake, one or a few transform moments).
5. Derive and prove an explicit stable reduced solver; use the certificate (4.1) to rigorously bound errors.
6. Benchmark against full joint-outcome summation, generic convex optimization, and the complete-parlay closed form.

The desired statement is stronger than the known support-invariance theorem and should be treated as open.

### 8.3 Approximation/convergence directions

- **Low-edge perturbation:** use the complete-parlay exact optimizer as a reference for singles-only models and extract explicit higher-order corrections beyond those in the author's Whitrow-asymptotics paper.
- **Few quadrature nodes:** obtain deterministic error estimates for the Laplace integrals and derivatives.
- **Many independent events:** develop concentration/cumulant approximations to \(E\log(c+\sum Y_\ell)\), with rigorous remainder estimates when terminal wealth is bounded away from zero.
- **Support stability:** quantify the margin by which a security's true derivative lies above/below its activation threshold, and prove small perturbations cannot change the support.
- **Numerically certified continuation:** solve along a parameter path, carry active supports forward, and revalidate with exact dual inequalities.

---

## 9. Further generalizations to study

### 9.1 General overlapping and nonlaminar events

The shadow polytope is simply \(\{s>0:s(\Omega)\le1,\ s(E_j)\le q_j\}\). Investigate event-family structure, treewidth, sparse hypergraphs, matroid/polymatroid-like constraints where appropriate, and whether shadow projection permits symbolic or combinatorial methods. **Do not assume generic event constraints define a polymatroid.** Establish precisely which families inherit total-unimodularity-like or submodularity properties useful for optimization.

Study smallest nonlaminar examples (e.g., overlapping pairs of events) to determine algebraic degree of the optimal wealth and whether rational closed forms persist. Unlike laminar markets, nonlinear stationarity systems may genuinely require solving polynomial equations.

### 9.2 Continuous outcomes

Replace \(s_i^*=p_i/W_i^*\) by \(dS^*/dP=1/W^*\), or \(dP/dS^*=W^*\) where defined. The numeraire/e-variable literature provides an appropriate general framework for existence and subprobability shadows. Study measure-theoretic sufficiency of level sets and conditional KL chain rules under integrability and absolute-continuity hypotheses.

### 9.3 Robust Kelly and composite hypotheses

If the physical probability law lies in a convex ambiguity set \(\mathcal P\), study

\[
 \max_{W\in\mathcal W}\min_{P\in\mathcal P} E_P\log W.
\]

Under the appropriate finite-dimensional compactness/convexity/minimax conditions this equals a joint minimization of the corresponding shadow divergence over \(P\) and \(s\in\mathcal S\). Distinguish reverse information projection for composite hypotheses from the special bookmaker projection. Investigate whether the least favorable physical law and the optimal shadow measure share useful coarsenings.

### 9.4 Sequential betting, e-values, and numeraire portfolios

Develop conditional shadow prices and temporal information decompositions. The numeraire e-variable literature is directly relevant. Potential targets: additive KL-regret over filtration steps, time-uniform certificates, and the conditions for multiplying eventwise or sequential optimizers.

### 9.5 Other utility functions

For smooth strictly increasing concave \(U\), \(s_i^*\) is proportional to \(p_iU'(W_i^*)\), with normalization chosen so \(s^*\cdot W^*=1\). A generic Bregman-type utility gap may be available; determine precisely when it decomposes into nonnegative divergences with a clean shadow-budget term. Do not assume a literal KL identity outside log utility or the stated Rényi identity outside CRRA.

---

## 10. Conjecture resolution, approximation guarantees, and symbolic certification

Recommended approach for each proposed conjecture about support, uniqueness, convergence, or exact form:

1. **Identify the structural family.** Are security events disjoint, laminar, independent, sparse-overlap, or arbitrary?
2. **Remove duplicate payoff profiles.** Work with the coarsest exact state partition available a priori.
3. **Derive the shadow polytope explicitly.** Identify all event-mass inequalities and the root subprobability constraint.
4. **Conjecture the active constraints.** Use numerical experiments or a tree threshold algorithm to obtain a candidate.
5. **Solve the restricted primal exactly if possible.** Use rational arithmetic, symbolic threshold comparisons, or algebraic root isolation.
6. **Construct an exact shadow vector.** Typically \(s_i=p_i/W_i\).
7. **Verify all shadow constraints, all active equalities, and budget normalization.** The exact primal–dual identity then proves global optimality. This is preferable to an unverified numerical optimizer.
8. **If approximate, report \(\log L(W)\) and a dual feasible value.** Give a certified growth interval; use (4.7) to eliminate provably inactive securities.
9. **For convergence claims, identify the norm and rate assumptions.** A monotone iteration is not automatically geometrically convergent. Check strict complementarity, conditioning, degeneracy, and support-identification behavior.
10. **For novelty, compare against RIPr/numeraire, nested resource allocation, EM, and water-filling literature.** Distinguish a genuinely stronger structural theorem from a different proof of known duality.

A useful proof template is always

\[
 \text{candidate portfolio }W\quad+\quad
 \text{candidate shadow }s\quad+\quad
 s\cdot W=1\quad+\quad
 s_iW_i=p_i.
\]

These properties establish exact log-optimality provided both candidates are feasible.

---

## 11. Practical computational experiments (reproducible plan)

### Benchmark classes

**B1.** Single-event multinomial markets: recover exact sorted-ratio optimizer and KL regret, including ties and extreme overround.  
**B2.** Laminar trees of increasing size: star, chain, balanced tree, random nested trees, with singleton and nonsingleton quoted events, redundant constraints, zero-cash optima, and near-tie thresholds.  
**B3.** Sparse nonlaminar overlap: a few intersecting events, then bounded-treewidth incidence hypergraphs.  
**B4.** Independent multi-event singles-only wagering: 2–50 events, variable outcome counts, moderate/extreme odds, fixed/vanishing cash.  
**B5.** CRRA and drawdown-surrogate constraints: verify generalized Rényi gap identities and the \(\lambda\le\gamma\) automatic-feasibility theorem.

### Methods to compare

- Generic high-precision constrained convex optimization as a baseline.
- Generic SLSQP/interior-point or CVX-based log optimization.
- Exact one-pass multinomial threshold algorithm.
- Laminar threshold recursion using piecewise rational breakpoint profiles.
- Multiplicative EM-style iteration with \(\log L\) stopping.
- Restricted support plus column generation.
- Full joint-state evaluation vs. Laplace-transform/quadrature gradients in independent-event models.

### Required metrics

Wall-clock time, total arithmetic operations or evaluations, memory usage, objective error, \(\log L\) certificate, primal budget violation, maximal dual constraint violation, support accuracy, sensitivity to near ties, and exact arithmetic vs. floating-point behavior. Do not claim a speedup from fewer symbolic equations without measuring total numerical work.

**Existing limited check:** In the session preparing this document, a prototype laminar recursion passed 100 randomly constructed small-tree comparisons against direct numerical optimization. The check is deliberately described as preliminary.

---

## 12. Proposed sequence of mathematical papers or additions

**A. Near-term revision of the single-event paper.** Add the capped-simplex shadow KL theorem, arbitrary-subset fair embedding with its feasibility qualification, sufficiency of inactive-outcome coarsening, and exact three-term regret. Explain the connection to Cover–Thomas and generalized numeraire duality without overstating novelty.

**B. Short generalization note.** Establish finite-security primal–dual KL gap; computable \(\log L\) certificate; exact security-wise gap decomposition; and safe screening. Investigate which pieces already occur in general mixture/EM optimization and projection papers.

**C. Main algorithmic paper candidate.** Laminar event families: recursive water filling, exact rational formulas, active-set phase diagrams, optimal complexity, direct KL optimality proof, and systematic benchmarks against modern nested-resource-allocation solvers.

**D. Independent-events algorithmic paper candidate.** Support preselection from the existing theorem; transform-domain gradient evaluation; attempt scalar or low-dimensional cash calibration; certified convergence and asymptotics. **The low-dimensional reduction is an explicit open research goal, not a result yet.**

**E. CRRA/risk-constrained addition.** General automatic drawdown-surrogate feasibility \(\lambda\le\gamma\) for \(\gamma\ge1\); exact Rényi primal–dual gap; possible improved stability or support results.

---

## 13. Audit checklist and caveats for an incoming AI

- The dual shadow prices are **subprobabilities** in general. Requiring \(\sum s_i=1\) without an active cash constraint can make duality false.
- The restricted fair-market embedding is **not a bijection onto the entire probability simplex**; the inverse nonnegativity inequalities in (2.5) are essential.
- For general convex payoff markets, \(W^*\) and \(s^*\) are unique under positive \(p_i\), but the security stake vector \(x^*\) can be nonunique due to redundant payoffs.
- Log-utility convergence and active-set identification are different mathematical claims. Monotone log growth does not automatically imply a rate or finite support identification.
- The laminar algorithm must treat **offered singleton bets as capacity-constrained leaf nodes**. Omitting those caps produces an incorrect recursion.
- The laminar result includes valid **zero-cash** optima. In that case the optimal shadow vector may have total mass strictly less than one.
- The tree root is modeled as cash (capacity \(1\)); an *additional* quoted wager on all of \(\Omega\) needs a separate treatment or a modified root arrangement.
- **Support invariance is not full separation.** The independent singles-only model still has a coupled log objective and coupled gradient conditions.
- The Rényi duality formulas require \(\alpha<1,\alpha\ne0\), positivity, and the stated convexity/existence conditions. At \(\alpha=0\) take the KL limit.
- The automatic-feasibility theorem has the hypothesis \(\gamma\ge1\); the proof does not justify arbitrary \(0<\gamma<1\).
- Numerical cross-checks are evidence of implementation plausibility, not rigorous proof. Precise novelty assessment remains outstanding for the exact security-wise decomposition and laminar rational threshold formulation.

---

## 14. Immediate handoff prompt for another AI

> We are studying structural generalizations of Christopher D. Long's cash-inclusive Kelly wagering theory. Read this document as a research state transfer. Our basic mathematical tool is the finite convex payoff/shadow-price polar \(s_i^*=p_i/W_i^*\), with exact gap \(D(P\Vert s)-E\log W=D_{\rm KL}(P\Vert sW/(s\cdot W))-\log(s\cdot W)\). We have rigorous candidate results: a \(\log L(W)\) global numerical certificate; strong-convexity screening; exact coarsening; a laminar-family recursive threshold solution with piecewise rational closed forms; a security-wise KL gap; an exact CRRA/Rényi gap; and automatic CRRA drawdown-surrogate feasibility for \(\gamma\ge1,\lambda\le\gamma\). We also have an **open** algorithmic goal for independent multinomial singles-only wagers: convert known eventwise support invariance into genuinely fast optimization, perhaps using the factorized Laplace-transform identity or a scalar cash calibration. Independently audit the proposed lemmas, prioritize finding a nontrivial new theorem rather than re-proving general convex duality, check the relevant literature, and focus first on (i) optimal laminar algorithm complexity and extensions beyond laminarity, or (ii) an eventwise-separated singles-only solver with certified error. Do not treat possible novelty or scalar cash reduction as already established.

---

## 15. Compact equation index

| Purpose | Formula |
|---|---|
| Optimal log shadow prices | \(s_i^*=p_i/W_i^*\) |
| General log primal–dual gap | \(F(s)-G(W)=D_{\rm KL}(P\Vert sW/m)-\log m\), \(m=s\cdot W\) |
| Universal numerical certificate | \(G^*-G(W)\le\log\max_j\sum_i p_i a_i^{(j)}/W_i\) |
| Event shadow constraints | \(S(E_j)\le q_j\) |
| Restricted fair-market coarsening | \(G=D(P^T\Vert Q^T)-D(P^T\Vert Z)\) |
| Multinomial support | \(x_i^*=(p_i-c^*q_i)_+\) |
| General sufficient partition | Optimal wealth constant on a cell \(\implies P(\cdot\mid C)=S^*(\cdot\mid C)\) |
| Multiplicative update | \(x_j^+ = x_j\sum_i p_i a_i^{(j)}/W_i\) |
| Laminar recursion | \(M_E(t)=\min\{\sum_C M_C(t),q_E\}\), \(t_E=\max\{t_{\rm parent},\tau_E\}\) |
| Laminar stakes | \(c^*=\tau_\Omega\), \(x_E^*=q_E(t_E-t_{\rm parent})\) |
| CRRA/Rényi gap | \(D_{1/\gamma}(P\Vert s)-F_{1-\gamma}(W)=D_\gamma(T\Vert R)-\log m\) |
| CRRA drawdown feasibility | \(E[(W^*)^{-\lambda}]\le1\) for \(\gamma\ge1,0<\lambda\le\gamma\) |
| Independent event transform | \(E[e^{-tW}]=e^{-ct}\prod_\ell\phi_\ell(t)\) |

**End of research handoff.**
