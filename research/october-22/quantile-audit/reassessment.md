# Quantile Kelly: audit and information-geometric reassessment

Date: 22 October 2026.

Source audited: Christopher D. Long, *Exact Finite-Horizon Quantile Kelly for Repeated Multi-Outcome Events*, arXiv:2604.17577v1; repository source `papers/2604.17577-quantile-kelly/arxiv-v1/finite_horizon_quantile_kelly_arxiv_proofread_v4.tex`, blob `6188164d028e32fd17c4e58d484973b8e23e0710`.

This is a mathematical audit and derivation record, not an independently refereed manuscript. The original repository files were not modified. Numerical checks are floating-point corroboration, not exact or interval-arithmetic certificates.

## 1. Notation

Let q_i>0, let W_i>=0 with sum_i q_i W_i=1, and let N take values in C_n={k in N_0^m: sum_i k_i=n}. Put a_k=k/n and pi_k=P(N=k). Except in the asymptotic sections, the distribution pi can be arbitrary: independence and multinomial probabilities are unnecessary.

Terminal wealth is X(W)=product_i W_i^{N_i}, with 0^0=1. The upper quantile is Q_alpha(X)=sup{t:P(X>=t)>=alpha}. Define

\[
 D(r\Vert q)=\sum_i r_i\log(r_i/q_i),\qquad
 V_{n,\alpha}=\frac1n\log\max_W Q_\alpha(X(W)).
\]

Here q need not sum to one; D(r||q) differs from KL divergence to normalized q by the constant -log(sum q_i).

## 2. A defect in the original recursive-stratum argument

The manuscript defines a child of sigma to be any stratum tau contained in the relative boundary of closure(sigma), where relative boundary is taken in the affine span of the wealth-coordinate closure. This is not the same as a boundary in logarithmic ratio coordinates.

For m=3, n=2, q=(1,1,1), consider

\[
 \sigma=\left\{\frac{(t^2,t,1)}{t^2+t+1}:t>1\right\}.
\]

It is an arrangement stratum: W_1>W_2>W_3 and W_1W_3=W_2^2, with all remaining degree-two monomial comparisons fixed. The curve is not a line. For example the three points at t=2,3,4 have linearly independent barycentric coordinate vectors (determinant -2/(7*13*21)). Its affine hull is therefore the entire two-dimensional wealth plane. Its closure has empty relative interior in that plane, so its relative boundary is its entire closure. Consequently sigma is a child of itself under the stated definition. The claimed strict rank drop is false as written.

For p=(0.6,0.3,0.1) and alpha=1/2, the quantile along this curve is W_1W_2=t^3/(t^2+t+1)^2. It has its unique interior maximum at t=(1+sqrt(13))/2. Thus the interior-maximizer alternative and the child-limit alternative can both hold under the written child definition, contradicting the stated dichotomy as well as the rank assertion.

This is a defect of the recursion, not a counterexample to the main chamber theorem or the existence of an exact finite reduction. The projection construction below replaces the recursion and avoids the boundary-definition issue entirely.

Two further corrections/simplifications:

* The chamber-coverage proof must choose approximating positive profiles off the finite arrangement, rather than an arbitrary approximating sequence.
* The boundary-domination inequality can be replaced by equality because the quantile functional is continuous in W, as the next identity shows.

## 3. Quantiles are finite max-min expressions

For every W,

\[
 Q_\alpha(X(W))
 =\max_{A\subseteq C_n:\pi(A)\ge\alpha}\min_{k\in A}W^k. \tag{1}
\]

A set with probability at least alpha certifies its minimum wealth as an attainable quantile threshold. Conversely, the upper-level set at the actual quantile has the required mass and its minimum is that quantile.

Each minimum in (1) is a minimum of finitely many continuous monomials, and the outer maximum is finite. Thus Q_alpha is continuous on the entire closed wealth simplex, including zero coordinates and ties. In particular it attains its maximum. It is homogeneous of degree n in W.

On a stratum where Q_alpha(W)=W^k, continuity gives the same equality on the closure. No separate one-sided boundary lemma is necessary.

## 4. The fixed-cover KL projection theorem

For a nonempty A, put P_A=conv{a_k:k in A}, let

\[
 r_A=\arg\min_{r\in P_A}D(r\Vert q),\qquad d_A=D(r_A\Vert q).
\]

The minimizer exists and is unique by compactness and strict convexity. Let S be the union of the coordinate supports of points in P_A. Then (r_A)_i>0 for every i in S. Indeed, if a coordinate in S were zero, moving a small distance toward a point positive there would produce a negative epsilon log epsilon term in the objective, dominating the O(epsilon) changes on positive coordinates.

### Theorem

\[
 \max_{q\cdot W=1}\min_{a\in P_A}a\cdot\log W=d_A,
 \qquad W_A=r_A/q. \tag{2}
\]

The fixed-cover optimizer is unique, including its zero coordinates outside S. Consequently

\[
 V_{n,\alpha}
 =\max_{A:\pi(A)\ge\alpha}\min_{r\in P_A}D(r\Vert q). \tag{3}
\]

Every global quantile optimizer has the form r_A/q for an optimal cover A.

### Proof

For any feasible W, qW is a probability vector and

\[
 \min_{a\in P_A}a\cdot\log W
 \le r_A\cdot\log W
 =d_A-D(r_A\Vert qW)\le d_A.
\]

The first-order optimality condition at r_A, evaluated on its support, is

\[
 (a-r_A)\cdot\log(r_A/q)\ge0\quad(a\in P_A).
\]

Therefore W_A=r_A/q has minimum log wealth at least d_A. Since r_A is a convex combination of points of P_A, the minimum is exactly d_A. Equality in the KL upper bound forces qW=r_A, proving uniqueness. Combining with (1) proves (3).

Given a global optimizer W, take its full upper-level set at the optimal quantile. If W did not solve that fixed-cover problem, improving its minimum on the cover would improve the global quantile. Thus W=r_A/q.

### A regret bound and a computable certificate

For f_A(W)=min_{a in P_A} a.log W,

\[
 d_A-f_A(W)\ge D(r_A\Vert qW). \tag{4}
\]

This is a fixed-cover regret estimate, not an unqualified global quantile-regret estimate.

For any r in P_A positive on S, define

\[
 U(r)=D(r\Vert q),\qquad
 L(r)=\min_{k\in A}a_k\cdot\log(r/q),\qquad g(r)=U(r)-L(r).
\]

Then L(r)<=d_A<=U(r). The KL projection inequality also gives

\[
 D(r\Vert r_A)\le U(r)-d_A\le g(r),\qquad
 \|r-r_A\|_1\le\sqrt{2g(r)}. \tag{5}
\]

A pricing/separation oracle for this projection chooses a count vector minimizing a_k.log(r/q). This supplies a useful fully corrective or conditional-gradient implementation for each fixed cover. It does not remove the combinatorial global cover-selection problem.

This is a forward KL projection in the variable r. It is related to, but not identical to, the reverse-KL shadow optimization used in cash/overround Kelly problems.

## 5. A universal finite candidate catalogue

### Theorem

Every positive local maximum, and hence every global maximum, belongs to the following list depending only on n and q:

1. For each nonempty support S, the flat profile W_i=1/q(S) on S and zero elsewhere.
2. For each nonempty T subset C_n with |T|<=m-1, the profile r_T/q, where r_T minimizes D(r||q) over conv{a_k:k in T}.

With M=binomial(n+m-1,m-1), the number of listed candidates before deduplication is at most

\[
 B_{m,n}=(2^m-1)+\sum_{j=1}^{m-1}\binom Mj. \tag{6}
\]

### Proof

First, any positive local quantile maximum W is also a local maximum of f_A for its upper-level cover A: f_A<=log Q_alpha/n everywhere and they agree at W. Since f_A is concave in W on the convex simplex, a local maximum is global. Fixed-cover uniqueness therefore gives W=r_A/q.

Put S=supp(r_A), s=|S| and u=log(r_A/q) on S. The projection condition says a.u>=r_A.u for every a in P_A. In a convex representation of r_A, only equality points can have positive coefficients. Thus r_A belongs to the convex hull of count vectors on the supporting hyperplane a.u=r_A.u.

If u is constant on S, W is flat on S. Otherwise the equations sum_{i in S}a_i=1 and a.u=r_A.u are independent. The equality face has dimension at most s-2. Caratheodory's theorem provides a representation by at most s-1<=m-1 count vectors. Restricting the projection to their hull leaves the same minimizer.

The critical count set T generally does NOT itself have probability alpha. Its role is a geometric support certificate. Probability must be checked separately.

### Stronger frontier formula

For each catalogue point r_j=qW_j, define

\[
 d_j=D(r_j\Vert q),\qquad
 A_j=\{k:W_j^k\ge e^{nd_j}\},\qquad b_j=\pi(A_j).
\]

Then

\[
 \boxed{V_{n,\alpha}=\max_{j:b_j\ge\alpha}d_j.} \tag{7}
\]

Indeed b_j>=alpha certifies Q_alpha(W_j)>=exp(nd_j), so the right side is a lower bound. At a global optimizer, the projection theorem identifies its quantile exactly as exp(nD(r_j||q)); the corresponding j is feasible in (7), giving equality.

Consequences:

* One catalogue gives the entire confidence frontier, not just one alpha.
* For fixed n,q, optimal quantile values belong to a finite palette of at most B_{m,n} values, independently of the physical law.
* Candidate upper-level sets A_j and values d_j can be precomputed once. Under multinomial sampling, b_j(p) is a polynomial of degree n in p. Selection changes only when a relevant b_j(p) crosses alpha.
* At fixed p, sort candidates by b_j, and take running maxima of d_j. Ordinary Pareto domination prunes the full confidence frontier.
* The necessary support test is p(S)^n>=alpha. For n>log(alpha)/log(1-p_min), every proper-support profile has zero alpha-quantile.
* Independence is unnecessary for (1)-(7): only the count distribution changes.
* The same catalogue applies to a robust chance constraint over a family of count distributions: replace b_j by inf_pi pi(A_j). The proof uses covers having probability at least alpha under every allowed law.

The bound is polynomial in the numeric horizon n for fixed m. It is not a uniform polynomial bound in variable m, nor in log n. It also does not prove the manuscript's literal instance-adaptive, local-violation pruning conjecture.

## 6. Exact algebraic structure for rational prices

Suppose q is rational. Choose an affinely independent minimal critical set k^0,...,k^{t-1}, with positive barycentric coordinates for r. For j>=1 put d^j=k^j-k^0. Criticality gives

\[
 \sum_i d_i^j\log(r_i/q_i)=0.
\]

Exponentiating yields polynomial equations

\[
 \prod_{d_i^j>0}(r_i/q_i)^{d_i^j}
 =\prod_{d_i^j<0}(r_i/q_i)^{-d_i^j}. \tag{8}
\]

Each side has degree at most n. In the t-1 barycentric variables, the Jacobian is nonsingular at the solution: up to nonzero row factors it is the positive-definite Hessian of D restricted to the affinely independent simplex. Bezout's bound therefore gives algebraic degree at most n^{t-1} for this isolated solution, hence at most n^{m-2} for a nonflat candidate. Flat candidates are rational.

The candidate payoff exp(nd_j) is algebraic as well. Although its entropy expression has algebraic exponents, a tied critical count k satisfies

\[
 e^{nd_j}=\prod_i(r_i/q_i)^{k_i},
\]

which has integer exponents. Consequently exact tail comparisons can be made algebraically. With rational p,alpha, the scenario masses can also be compared exactly. This explains how an exact implementation can be built; the accompanying Python checks are not such an implementation.

In the ternary case, every nonflat candidate uses one or two counts. For a segment r(t)=a+t(b-a), the derivative

\[
 f(t)=\sum_i(b_i-a_i)\log(r_i(t)/q_i)
\]

is strictly increasing because f'(t)=sum_i(b_i-a_i)^2/r_i(t)>0. Endpoint signs decide boundary minimizers; otherwise one scalar root is needed. For rational q that root has degree at most n.

## 7. Exact verification of the previous ternary example

Take p=(1/5,1/5,3/5), q=(2/5,2/5,1/5), n=2 and alpha=7/10. The proposed optimum is

\[
 r=(1/4,1/4,1/2),\quad W=(5/8,5/8,5/2),\quad Q_{.7}=25/16.
\]

It is a mixture of empirical laws (1/2,0,1/2) and (0,1/2,1/2). The three count outcomes 33,13,23 have probabilities .36,.24,.24 and wealth at least 25/16, proving feasibility.

For optimality, any cover of mass at least .7 must include 33, since its complement has mass .64. If it includes both 13 and 23, its minimum wealth is at most

\[
 \min(W_1W_3,W_2W_3)\le \frac{(W_1+W_2)W_3}{2}\le25/16
\]

under the stated budget. If it omits 13, it must include 23 and 12: without 23 total mass is at most .52, and after including 33,23 it needs at least .10 from outcomes of masses .04,.08,.04, forcing 12. Therefore its minimum is at most min(W_1W_2,W_2W_3)<=25/24. The case omitting 23 is symmetric. This proves the exact optimum without numerical optimization.

## 8. A global Berry-Esseen quantile bound

From here assume iid categorical draws with p_i>0 and fixed alpha in (0,1). Let

\[
 z_\alpha=\Phi^{-1}(1-\alpha),\quad
 L(W)=\sum_i p_i\log W_i,\quad
 \sigma(W)^2=\operatorname{Var}_p(\log W_I).
\]

### Uniform theorem

There are C,N depending only on p,alpha such that, for every positive feasible W and n>=N,

\[
 \left|\frac1n\log Q_\alpha(X_n(W))
 -L(W)-\frac{z_\alpha\sigma(W)}{\sqrt n}\right|
 \le\frac{C\sigma(W)}n. \tag{9}
\]

This is global over the positive simplex, not merely uniform on an interior compact set.

### Proof

If sigma=0 the statement is exact. Otherwise standardize Y=(log W_I-L(W))/sigma. Since E Y^2=1, each |Y_i|<=1/sqrt(p_i), and

\[
 E|Y|^3\le1/\sqrt{p_{\min}}.
\]

Berry-Esseen therefore bounds the CDF error of the standardized n-term sum by C_0/sqrt(np_min), uniformly in W. The same bound holds for left CDFs by taking limits, which handles the upper-quantile convention and atoms. Inverting the normal CDF at the fixed probability 1-alpha gives an O(n^{-1/2}) standardized-quantile error. Undoing the normalization gives (9). No nonlattice assumption is required.

### Nondegenerate consequence

Write W^K=p/q, L*=sum p log(p/q), and sigma_K^2=Var_p(log(p_I/q_I)). If sigma_K>0,

\[
 V_{n,\alpha}=L^*+z_\alpha\sigma_K/\sqrt n+O(n^{-1}),\qquad
 \|W_n-W^K\|=O(n^{-1/2}) \tag{10}
\]

for every exact maximizing sequence.

For completeness, a proof avoiding the manuscript's boundary argument is available. Center ell_i=log(p_i/q_i)-L* under p and write a positive profile as

\[
 W_i=\frac{p_i}{q_i}\frac{e^{x_i}}{E_p e^x},\qquad E_p x=0.
\]

Then L(W)=L*-K(x), K(x)=log E_p e^x, and sigma(W)=||ell+x||_{L^2(p)}. Comparing an optimizer with x=0 using (9) gives

\[
 K(x)\le \frac{|z_\alpha|}{\sqrt n}\|x\|_p
 +\frac Cn(2\|ell\|_p+\|x\|_p). \tag{11}
\]

On the finite-dimensional centered subspace, K is coercive and grows at least linearly outside a bounded set; near zero it is bounded below by a positive constant times ||x||_p^2. Equation (11) first gives x->0 and then ||x||_p=O(n^{-1/2}). Proper-support profiles are excluded for all large n by their survival probability <=(1-p_min)^n. Substitution in (9) proves (10).

## 9. Sharper proportional-price asymptotics

Suppose q=cp, c>0, so W^K_i=1/c and L*=-log c.

### All-n entropy bound

For every n,

\[
 0\le V_{n,\alpha}-L^*\le\frac{\log(1/\alpha)}n. \tag{12}
\]

Indeed E_p X_n(W)=c^{-n}, so Markov's inequality bounds the quantile by c^{-n}/alpha. For a global optimizer r_n=qW_n, the projection theorem gives V_{n,alpha}=D(r_n||p)-log c, and consequently

\[
 D(r_n\Vert p)\le\log(1/\alpha)/n,\qquad
 \|r_n-p\|_1\le\sqrt{2\log(1/\alpha)/n}. \tag{13}
\]

This is sharper and simpler than the p_min-dependent bound in the preceding response.

### Three distinct regimes

For fixed p,alpha and n->infinity:

* If alpha<1/2, then
  \[
  V_{n,\alpha}=L^*+\frac{z_\alpha^2}{2n}+O(n^{-3/2}). \tag{14}
  \]
  For every optimizer, the Fisher-distance radius satisfies
  \[
  \left(\sum_i\frac{(r_{n,i}-p_i)^2}{p_i}\right)^{1/2}
  =z_\alpha/\sqrt n+O(n^{-1}).
  \]
* If alpha=1/2, then
  \[
  0\le V_{n,1/2}-L^*=O(n^{-2}),\quad
  \|r_n-p\|=O(n^{-1}). \tag{15}
  \]
* If alpha>1/2, the constant profile W^K is the unique exact optimizer for every sufficiently large n. Thus V_{n,alpha}=L* eventually, exactly.

### Proof

Parametrize a positive profile by

\[
 W_i=\frac{e^{sv_i}}{cE_p e^{sv}},\quad s\ge0,\quad E_pv=0,\quad E_pv^2=1.
\]

The set of possible v is compact. Put t_n(v)=Q_alpha(n^{-1}sum_{t=1}^n v_{I_t}). Uniform Berry-Esseen gives

\[
 t_n(v)=z_\alpha/\sqrt n+O(n^{-1})
\]

uniformly in v. The scaled objective above L* is exactly

\[
 s\,t_n(v)-K_v(s),\qquad K_v(s)=\log E_p e^{sv}.
\]

Uniformly in v, K_v(s)=s^2/2+O(s^3) and K_v'(s)=s+O(s^2). If t_n(v)<=0, s=0 is the unique radial maximizer. If t_n(v)>0 is small, its unique maximizer has s=t_n(v)+O(t_n(v)^2), and its value is t_n(v)^2/2+O(t_n(v)^3). These assertions follow from strict convexity and K'_v(0)=0, K''_v(0)=1. Uniformity follows from compactness and bounded v_i.

The three regimes now follow from the sign of z_alpha. In the median regime t_n(v)=O(n^{-1}); if z_alpha<0 then t_n(v)<0 for every direction eventually. Boundary profiles have zero quantile for all sufficiently large n. The Fisher-distance formula follows by expanding r_i=p_i exp(sv_i)/E_p exp(sv).

Sharpness: for p=q=(1/2,1/2), the optimal median value is exactly 1 for even n. For odd n the optimum shadow law is ((n+1)/(2n),(n-1)/(2n)) up to permutation, and

\[
 V_{n,1/2}=\frac1{2n^2}+O(n^{-4}).
\]

## 10. A counterexample to an unqualified smooth higher-order expansion

Take p=(1/2,1/2), q=(1/3,2/3), alpha=1/2. The ordinary Kelly point lies strictly inside the chamber W_1>W_2. Thus the local chamber geometry is nondegenerate even in the strongest elementary sense.

The exact optimal shadow law is

\[
 r_n=\begin{cases}(1/2,1/2),& n\text{ even},\\
 ((n+1)/(2n),(n-1)/(2n)),&n\text{ odd}.
 \end{cases}
\]

Writing L*=D(p||q), we get

\[
 V_{n,1/2}-L^*
 =\begin{cases}0,&n\text{ even},\\
 \frac{\log2}{2n}+\frac1{2n^2}+O(n^{-4}),&n\text{ odd}.
 \end{cases} \tag{16}
\]

Thus n(V-L*) has subsequential limits 0 and (log 2)/2; n(r_n-p) also has distinct even/odd limits. A fixed-coefficient 1/n expansion is false under the manuscript's stated local nondegeneracy condition. The corrected target must explicitly allow lattice/periodic terms, subsequences, or an appropriate smoothing convention. The O(n^{-1}) remainder in (10) is not affected.

## 11. Complete adaptive trees simplify to quantile hedging

For a finite complete wagering tree, let q_{v,e}>0 be the price of edge e from node v and let

\[
 Q_\omega=\prod_{(v,e)\in\omega}q_{v,e}
\]

be the leaf price. Any nonnegative terminal payoff X with sum_omega Q_omega X_omega=1 can be replicated by a nonnegative locally budgeted strategy; conversely every such strategy has this terminal price. This follows by backward induction.

For a success set A,

\[
 \max_{\text{strategies}}\min_{\omega\in A}X_\omega
 =\frac1{Q(A)},\qquad
 X_\omega=\frac{1_A(\omega)}{Q(A)}. \tag{17}
\]

Therefore

\[
 \max_{\text{adaptive}}Q_\alpha(X)
 =\frac1{\min_{A:P(A)\ge\alpha}Q(A)}. \tag{18}
\]

The previous flow-entropy theorem is correct but unnecessary in this complete-tree setting. Its objective telescopes by the KL chain rule:

\[
 \sum_v\beta_vD(r_v\Vert q_v)=D(\lambda\Vert Q),
 \quad \min_{\lambda\in\Delta(A)}D(\lambda\Vert Q)=-\log Q(A),
\]

with lambda_omega=Q_omega/Q(A) on A. This is the complete-market quantile-hedging structure; it should be situated relative to Follmer-Leukert rather than presented as a wholly new entropy algorithm. In finite atomic markets the event-selection step is a discrete cover/knapsack problem, not automatically a randomized Neyman-Pearson threshold solution.

## 12. A quantitative price of the fixed-profile restriction

In the iid setting, let C_n be the best quantile when one profile is repeated and let A_n be the best quantile when a complete adaptive strategy is allowed. If sigma_K>0, then

\[
 \log C_n=nL^*+z_\alpha\sigma_K\sqrt n+O(1),
\]

while

\[
 \log A_n=nL^*+z_\alpha\sigma_K\sqrt n+\tfrac12\log n+O(1).
 \tag{19}
\]

Consequently

\[
 A_n/C_n=\Theta(\sqrt n). \tag{20}
\]

### Elementary proof of the adaptive estimate

Let S_n=sum_t log(p_{I_t}/q_{I_t}) and s_n=nL*+z_alpha sigma_K sqrt n. For every event B,

\[
 Q(B)=E_P[e^{-S_n}1_B].
\]

Berry-Esseen implies: (i) every interval of fixed length has S_n-probability O(n^{-1/2}), uniformly in its location; (ii) for a sufficiently large fixed K, P(S_n>=s_n-K)>=alpha; and (iii) P(S_n>s_n+K)<=alpha-c/sqrt n for some c>0 and all large n.

Choose B={S_n>=s_n-K}. Splitting its range into unit intervals gives

\[
 Q(B)\le C e^{-s_n}/\sqrt n.
\]

Conversely any A with P(A)>=alpha must have at least c/sqrt n of its probability at S_n<=s_n+K. Therefore

\[
 Q(A)\ge c e^{-s_n-K}/\sqrt n.
\]

Thus min_{P(A)>=alpha}Q(A) is Theta(e^{-s_n}/sqrt n), proving (19). This proof does not require randomized event selection or a nonlattice assumption. Combining with (10) proves (20).

For q=cp, adaptive optimization instead gives A_n/c^{-n}->1/alpha: the minimum attainable success probability above alpha differs from alpha by at most max_i p_i^n, which tends to zero. For alpha>=1/2 the fixed-profile ratio C_n/c^{-n} tends to 1. For alpha<1/2 it tends to exp(z_alpha^2/2), by (14).

## 13. Complexity boundary and restricted menus

Already for n=1,

\[
 \max_W Q_\alpha(W_I)=\frac1{\min_{S:p(S)\ge\alpha}q(S)}.
\]

With p_i=q_i=a_i/sum_j a_j and alpha=1/2, deciding whether the optimum is at least 2 is exactly PARTITION. Thus the variable-m exact problem is weakly NP-hard even at a fixed median level. This is compatible with polynomial-in-n enumeration for fixed m, and with the existing knapsack literature on finite discrete quantile hedging.

For a compact convex restricted wealth set K uniformly bounded away from zero, define F_K(r)=max_{W in K} sum_i r_i log W_i. A standard compact concave-linear minimax argument gives

\[
 \max_{W\in K}\min_{a\in P_A}a\cdot\log W
 =\min_{r\in P_A}F_K(r).
\]

Thus a certified ordinary shadow-Kelly solver can serve as an inner oracle for each quantile cover. Merely closed or nonconvex wealth families retain the max-min identity but do not justify this minimax interchange. Boundary cases require a separate limiting argument or an explicit positive wealth floor.

## 14. Numerical audit record

The script `audit.py` uses exact rational multinomial probabilities and floating-point optimization/wealth comparisons. It compares three routes on twelve ternary n=2 instances:

1. the finite point/segment/flat candidate catalogue;
2. the entropy-threshold frontier formula (7);
3. independent SLSQP projections for every eligible scenario cover.

Across 317 eligible cover solves, the largest discrepancy between candidate value and the exhaustive upper bound was about 3.68e-15. The largest individual projection primal-dual gap was about 2.28e-7. The frontier and full-quantile evaluations differed by at most 1.60e-16. These are numerical diagnostics, not rigorous interval bounds.

The script also verifies the binary parity formula and computes exact-formula adaptive/constant-profile comparisons in the symmetric physical-law example. Results are stored in `results.json`.

## 15. Recommended manuscript architecture

Replace rather than append:

* Begin with the finite max-min identity, continuity and attainment.
* Make the KL projection theorem and fixed-cover gap certificate the main structural result.
* Replace weak boundary recursion by the universal finite catalogue and confidence-frontier formula.
* Retain a short chamber interpretation and the examples.
* Replace the qualitative asymptotic proof by (9)-(10), adding the proportional-price median refinement if space permits.
* Correct the higher-order conjecture to include lattice effects, using (16).
* Keep the complete-tree reduction and adaptive sqrt(n) comparison in a separate extension note or appendix.

The original frozen arXiv-v1 source should remain unchanged; a revised manuscript belongs in a separate revision directory.

## References and attribution boundaries

1. Christopher D. Long, *Exact Finite-Horizon Quantile Kelly for Repeated Multi-Outcome Events*, arXiv:2604.17577v1 (2026).
2. Qingyun Sun and Stephen Boyd, *Distributional Robust Kelly Gambling*, arXiv:1812.10371; the authors' Stanford manuscript page describes the robust convex formulation. Robust Kelly itself is prior literature.
3. Irina Shevtsova, *On the absolute constants in the Berry-Esseen type inequalities for identically distributed summands*, arXiv:1111.6554 (2011). Only a finite universal Berry-Esseen constant is needed here.
4. Hans Follmer and Peter Leukert, *Quantile hedging*, Finance and Stochastics 3 (1999), 251-273, DOI 10.1007/s007800050062.
5. *Optimal partial hedging in a discrete-time market as a knapsack problem*, arXiv:0910.5101. The discrete cover-selection/knapsack connection is not new.

The sparse catalogue, strengthened frontier, algebraic bounds, proportional-price refinements, and fixed-profile/adaptive comparison are derivations in this audit. Their priority has not been established by a comprehensive literature review.
