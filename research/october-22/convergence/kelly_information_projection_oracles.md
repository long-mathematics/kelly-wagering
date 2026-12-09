# Certified information-projection algorithms for finite Kelly markets

**Research note — October 22, 2026.** Working mathematical draft; this note establishes a general *accuracy-parameterized* solver and oracle reductions, not publication priority, a strongly polynomial algorithm, or a completed production implementation. Existing general duality and the Cover stopping rule are classical. The market-specific constructions build on Christopher D. Long's Kelly research master, version 1.5 (October 16, 2026), especially §§4–5, 8–11, 26.

## 1. Model and shadow duality

Let \(\Omega\) be finite, \(p_\omega>0\), \(\sum p_\omega=1\). Securities \(a_j:\Omega\to[0,B]\) have unit cost, \(a_0\equiv1\), and \(B\ge1\). For \(x\in\Delta_M\), set \(W_x=\sum_jx_ja_j\), \(G(x)=E_P\log W_x\), \(v_j(x)=E_P(a_j/W_x)\). Require positive wealth whenever a score is evaluated. The cash portfolio makes the primal feasible.

**Theorem 1 (shadow projection and certificate).** With
\[
 \mathcal S=\{s\in\mathbb R_+^\Omega:\ \sum_\omega s_\omega a_j(\omega)\le1\ \text{for all }j\},
 \quad F(s)=\sum_\omega p_\omega\log(p_\omega/s_\omega),
\]
(where \(F=+\infty\) if \(s_\omega=0\) for a positive-probability state),
\[
 G^*=\min_{s\in\mathcal S}F(s),\qquad s_\omega^*=p_\omega/W_{x^*}(\omega).
\]
Optimal terminal wealth and the dual shadow are unique, though portfolio allocations need not be. For any positive-wealth portfolio, \(L(x)=\max_jv_j(x)\ge1\), and
\[
 0\le G^*-G(x)\le\log L(x)\le L(x)-1.
\]
**Proof.** The Jensen bound applied to \(\sum p_\omega\log(s_\omega W_x(\omega)/p_\omega)\) is at most \(\log\sum s_\omega W_x(\omega)\le0\). At an optimal \(x^*\), directional derivatives toward each pure security imply \(v_j(x^*)\le1\); hence \(p/W_{x^*}\in\mathcal S\), with equality. For arbitrary \(x\), \(\widehat s=p/(L W_x)\in\mathcal S\) and \(F(\widehat s)=G(x)+\log L\). Strict convexity of \(F\) and concavity of \(G\) on attainable wealth yield uniqueness. \(\square\)

**Subprobability caution.** Cash implies \(\sum s_\omega\le1\), not equality. At zero cash the dual optimal shadow can have total mass strictly less than one. Thus \(F\) is a raw KL functional; it is ordinary probability-to-probability KL only when total shadow mass is one.

For indicator wager \(E\) quoted at unit-payoff price \(q_E\), normalize \(a_E=\mathbf1_E/q_E\). Then \(v_E=s_x(E)/q_E\), with \(s_x=p/W_x\). The separation/pricing problem is therefore precisely to maximize shadow mass divided by price over the offered events. An omitted event of score \(>1\) improves a restricted optimum; if all omitted scores are \(\le1\), the restricted optimum is global.

## 2. Weak, certifying market-pricing oracle

At a portfolio \(x\) with cash floor \(x_0\ge\delta>0\), an **\(\alpha\)-certified score oracle** returns numbers \(\widetilde v_j\) together with rigorous guarantees \(|\widetilde v_j-v_j(x)|\le\alpha\) for every offered security. An equivalent weak oracle may return an approximately maximizing index plus certified upper and lower bounds for its score and the current portfolio's mean score. The complexity \(T_{\rm oracle}(\delta,\alpha)\) must include the work needed to check *all* offered claims, not only the currently funded ones. The scores at a rational portfolio are rational when the complete finite state law and payoffs are rational; interval bounds are needed for analytic/transcendental expectation oracles.

In numerical implementations an explicit *upper* bound for the maximum score gives a shadow certificate \(\widehat s=p/(L_{\rm upper}W_x)\). It is invalid to turn approximate or incomplete scores into a proof by tolerance clipping.

## 3. Universal algorithm and quantitative complexity

The cash-floor device gives a genuinely terminating, explicitly accuracy-controlled implementation even if the unconstrained optimum has zero cash.

For \(0<\delta<1\) write
\[
 x(z)=\delta e_0+(1-\delta)z,\quad z\in\Delta_M,\quad H(z)=G(x(z)).
\]
Thus \(\delta\le W_{x(z)}(\omega)\le B\). Let
\[
 g_\delta(z)=(1-\delta)\left(\max_jv_j(x(z))-\sum_jz_jv_j(x(z))\right)
 =(1-\delta)L(x(z))-1+\delta v_0(x(z)).
\]
The second equality follows from \(\sum_jx_jv_j=1\). Define \(C=((1-\delta)B/\delta)^2\).

**Theorem 2 (universal cash-floored information-projection solver).** For \(0<\varepsilon\le1\), take \(\delta=\varepsilon/4\), \(\eta=\varepsilon/2\), and exact score queries. Start at \(z=e_0\). At each iteration compute all scores, choose \(j\in\arg\max v_j\), and compute \(g=g_\delta(z)\). If \(g\le\eta\), output \(x(z)\). Otherwise set
\[
 \gamma=\min(1,g/C),\qquad z\leftarrow(1-\gamma)z+\gamma e_j.
\]
The method terminates after at most
\[
 1+\left\lceil\frac{\log B}{\min\{\eta^2/(2C),\eta/2\}}\right\rceil
\]
score-oracle queries and returns a portfolio satisfying \(0\le G^*-G(x)\le\varepsilon\). All step calculations and the conservative output certificate can be rational when the scores and inputs are rational; evaluating logarithms is unnecessary.

**Proof.** If \(x^*\) is optimal then \(\delta e_0+(1-\delta)x^*\) has wealth at least \((1-\delta)W_{x^*}\), hence the optimum on the cash-floored simplex is at least \(G^*+\log(1-\delta)\). By concavity, its gap from \(H(z)\) is at most the Frank–Wolfe directional gap \(g_\delta(z)\). Thus
\[
 G^*-H(z)\le g_\delta(z)-\log(1-\delta)
 \le g_\delta(z)+\delta/(1-\delta).
\]
For \(\delta=\varepsilon/4\), \(\delta/(1-\delta)\le\varepsilon/3\), so termination at \(g\le\eta\) proves the claim. Along a vertex direction \(e_j-z\), \(|H''|\le C\), because \(0\le a_j,a(z)\le B\) and \(W\ge\delta\). Therefore the step gains at least
\[
 \gamma g-C\gamma^2/2\ge\min\{g^2/(2C),g/2\}.
\]
While \(g>\eta\), every step improves \(H\) by at least \(\min\{\eta^2/(2C),\eta/2\}\). Initially \(H(e_0)=0\), and always \(H\le\log B\). This bounds the number of nonterminating steps. \(\square\)

**Theorem 3 (inexact certified pricing).** Retain \(\delta,\eta,C\) above and request oracle accuracy \(\alpha\le\eta/8\). Choose \(j\) maximizing \(\widetilde v_j\), and put
\[
 \widetilde g=(1-\delta)(\widetilde v_j-\sum_kz_k\widetilde v_k),\quad
 u=\widetilde g+2(1-\delta)\alpha,\quad
 \ell=\max\{0,\widetilde g-2(1-\delta)\alpha\}.
\]
If \(u\le\eta\), stop; otherwise take \(\gamma=\min(1,\ell/C)\) in the direction \(e_j-z\). This also terminates with \(\varepsilon\)-optimality, in at most
\[
 1+\left\lceil\frac{\log B}{\min\{\eta^2/(8C),\eta/4\}}\right\rceil
\]
oracle calls.

**Proof.** The true Frank–Wolfe gap differs from \(\widetilde g\) by at most \(2(1-\delta)\alpha\); the true directional derivative of the chosen security is at least \(\ell\). If \(u>\eta\), then \(\ell>\eta-4(1-\delta)\alpha\ge\eta/2\). The preceding curvature proof yields gain at least \(\min\{\eta^2/(8C),\eta/4\}\). When \(u\le\eta\), the true gap is \(\le\eta\), so the same bias bound certifies the output. \(\square\)

**Scope.** This is an *arithmetic/oracle* complexity bound, weak (roughly fourth-power inverse-accuracy dependence after substituting \(\delta\asymp\eta\asymp\varepsilon\)). It is **not** a strongly polynomial or polynomial *bit-time* bound in the input encoding, nor a good practical recommendation in place of sparse Newton. Exact rational iterates can develop large numerators/denominators. Nevertheless it is an unconditional certifying fallback whenever the required oracle exists, and the mathematical termination bound is independent of the number of securities apart from oracle cost.

## 4. Certified Laplace-moment oracle

There is a generic way to turn efficiently evaluable exponential moments into certified score bounds.

**Theorem 4 (explicit uniform quadrature).** Suppose \(W\in[\delta,B]\) and \(0\le a_j\le B\). For all securities simultaneously let
\[
 f_j(t)=E_P[a_j e^{-tW}],\qquad v_j=\int_0^\infty f_j(t)\,dt.
\]
For prescribed \(0<\alpha<1\) set
\[
 T=\frac1\delta\log\frac{3B}{\delta\alpha},\qquad
 K=\left\lceil\sqrt{\frac{B^3T^3}{8\alpha}}\right\rceil,
 \quad h=T/K,\quad t_r=(r+1/2)h.
\]
The composite midpoint approximation \(h\sum_{r=0}^{K-1}f_j(t_r)\) differs from \(v_j\) by at most \(2\alpha/3\). If each approximated \(f_j(t_r)\) has rigorously enclosed absolute error at most \(\alpha/(3T)\), the final approximate score differs from \(v_j\) by at most \(\alpha\).

**Proof.** Since \(0\le f_j(t)\le B e^{-\delta t}\), the discarded tail has size \(\le B e^{-\delta T}/\delta=\alpha/3\). Also \(|f_j''(t)|=E[a_j W^2e^{-tW}]\le B^3\). The composite midpoint error on \([0,T]\) is at most \(B^3T^3/(24K^2)\le\alpha/3\). Weighted accumulation of node evaluation errors contributes at most \(hK\cdot\alpha/(3T)=\alpha/3\). \(\square\)

Here all integrands are nonnegative, avoiding the near-zero cancellation in the Frullani integral for \(E\log W\). Each exponential of a rational argument admits arbitrary rigorously bounded interval evaluation, and nonnegative dynamic-programming recurrences preserve interval monotonicity. The theorem supplies an **explicit analytic quadrature certificate**; translating it into a fast numerically stable interval implementation and deriving satisfactory bit-precision bounds remain separate tasks.

**Laplace-separation principle.** If a market representation computes all the marked moments \(E[a_j e^{-tW}]\), including cash, at one \(t\) using \(Q\) arithmetic operations with certified node values, its uniform score oracle costs \(O(KQ)\) operations, plus error-control and bit costs. Combined with Theorem 3, this yields a fully specified accuracy-parameterized algorithm at \(O(I K Q)\) oracle arithmetic complexity.

## 5. Proven tractable classes and scope of complexity

In the following table, \(n\) typically denotes horses or underlying variables, \(m\) is current funded horse support, \(r\) is finishing-set size, \(R\) is supplied nonnegative tensor rank, \(d\) is local alphabet size, and \(w\) is the treewidth of the *combined probability and payoff factor graph*. \(I\) is the explicit outer iteration bound of Theorem 3 and \(K\) that of Theorem 4. Unless otherwise indicated, costs are arithmetic operations and exact price oracles assume rational data. \(\mathcal L_r(m)=\sum_{h=0}^{\min(r,m)}\binom{m}{h}\).

| Market class | Pricing/score oracle | Result and qualification |
|---|---|---|
| Explicit finite states, explicit securities | \(O(\mathrm{nnz}(A))\) | Exact rational scores and an \(I\)-iteration certified solver; requires input enumeration, not sublinear in input. |
| Strict-overround multinomial | \(O(n)\) total | Exact piecewise-rational threshold/median-selection optimizer; best specialized result. |
| Laminar event tree | \(O((n+M)\log(n+M))\) total | Exact threshold/heap construction in arithmetic model; already derived in master §11. |
| Independent simultaneous singles, product law | \(O(K\sum_\ell n_\ell)\) per full score query | Certified approximate oracle from factored Laplace moments, all numbers of events; no asserted rapid linear convergence or strongly polynomial bit complexity. |
| Explicit top-\(r\) distribution, fixed \(r\) | Preprocess \(O(2^r\binom nr)\); on support \(m\): \(O(r\mathcal L_r(m)+n\mathcal L_{r-1}(m))\) | Exact inclusion-marginal/occupied-cell oracle; full costs depend on how \(m\) evolves. |
| Product-weight top-\(r\) subset law | \(O(nr+r\mathcal L_r(m))\) exact on support \(m\); or \(O(Knr)\) uniform marked Laplace oracle | Certified for rational weights; the latter is near-linear in \(n\) at fixed \(r,B,\varepsilon\), without a small-support assumption. |
| Exact nonnegative rank-\(R\) ordered WPS law | \(O(KRn)\) marked oracle | Distinct-rank eight-mask dynamic programming; rigorous scoring *possible* by Theorem 4. The integrated interval solver is not yet implemented. |
| Graphical-model probabilities and local wagers, known treewidth \(w\) | \(O(K(n+M)d^{w+1})\) marked oracle | **New structural extension:** rigorous accuracy-parameterized solver for fixed \(w,d,B,\varepsilon\). Requires a tree decomposition and finite factor representations. |
| Arbitrary dense WPS law | \(O(n^3)\) input and full-score evaluation | Certified generic solver is available in principle via exact summation, but not near-linear in \(n\). |
| Arbitrary succinct exponentially large event menu | May be NP-hard | Even finding a violated claim can encode independent set; no general polynomial pricing oracle expected. |

**Graphical-model claim and proof.** Let \(\Omega\) be assignments to \(n\) discrete variables, and suppose \(P(\omega)=Z^{-1}\prod_C\psi_C(\omega_C)\) and every offered payoff \(a_j\) depends only on a bounded-scope factor. Assume the union of scopes has a supplied tree decomposition of width \(w\). Then
\[
 E_P e^{-tW_x}=
 \frac{e^{-t x_0}}{Z}
 \sum_\omega \prod_C\psi_C(\omega_C)
 \prod_{j\ge1}e^{-t x_j a_j(\omega)}.
\]
The summation is a partition function of width \(w\). Standard variable elimination on the supplied decomposition uses \(O((n+M)d^{w+1})\) arithmetic operations, assuming bounded factor arities, and reverse differentiation of its arithmetic circuit obtains **all** marked moments \(E[a_j e^{-tW}]\) at the same asymptotic order for \(t>0\) (divide the derivative of the Laplace partition function by \(-t\)). Certified interval node evaluations plus Theorem 4 give a certified complete score oracle. With fixed \(w,d\), fixed accuracy and a bounded payoff scale, the arithmetic cost per outer iteration is linear in the number of explicitly represented model factors and wagers. This works for genuinely overlapping wagers, not only disjoint or laminar events.

## 6. Hardness boundary for unrestricted implicit menus

**Theorem 5 (NP-hard separation).** For a market whose offered securities are *all independent-set indicator wagers* of an input graph \(H\), all at one common positive payoff-unit price, deciding whether there exists a security with score \(>1\) at the all-cash portfolio is NP-complete (under the standard graph independent-set decision problem).

**Proof.** Given a graph on \(n\) vertices and target integer \(1\le k\le n\), take states to be vertices with uniform physical law \(p_i=1/n\). For each independent set \(E\) offer the normalized payoff \(a_E=\mathbf1_E/q\) at price \(q=(k-1/2)/n>0\). At all cash, \(W\equiv1\), so \(v_E=|E|/(k-1/2)\). Hence \(v_E>1\) iff \(|E|\ge k\). The offered menu is specified succinctly by the input graph, and its separation problem therefore encodes independent set. \(\square\)

This does **not** assert hardness for a market listing all securities explicitly: for an explicit matrix the full score scan is linear in its input size. Nor does it rule out further polynomial classes (interval, matroid, flow-defined, bounded-treewidth or other efficiently optimizable incidence families).

## 7. Certified sparse-support acceleration and failure modes

To improve practical performance, solve the current funded face with occupied-cell Newton/CG or exact coordinate/block updates; compute complete shadow prices of omitted claims; add a claim with rigorously positive directional improvement; allow reoptimization and justified pruning; and return once the upper score certificate or the cash-floor certificate is below tolerance. The exact-support version has finite support changes because each added violated claim strictly increases the restricted optimum, but no polynomial support-count bound follows.

One simple per-entry progress lemma may aid future analysis. If \(v_a(W)=1+\eta>1\) for a new unit-cost security and \(M_2=E[(a/W-1)^2]\), then along \(W_t=(1-t)W+ta\), \(0\le t\le1/2\),
\[
 G(W_t)-G(W)\ge t\eta-2t^2 M_2,
\]
by \(W_t/W\ge1/2\) and the second derivative bound \(-G''(t)\le4M_2\). With \(t=\min\{1/2,\eta/(4M_2)\}\), the gain is at least
\[
 \min\{\eta^2/(8M_2),\eta/4\}.
\]
It is **not** a polynomial support-complexity theorem without a uniform control of variance and violation size.

The safe numerical strategy uses rigorous *upper* score bounds and never assumes positive optimal cash. Low-rank approximations to the physical law need a separate certified model-error bound; a certificate computed under an approximating law is not a certificate under the true law.

## 8. Clear deliverables and unresolved statements

**Mathematically established by the constructions and proofs in this note:** a generic accuracy-parameterized conditional-gradient solver with explicit oracle-call bound, an inexact-score variant, an explicit uniform midpoint-quadrature error bound, a bounded-treewidth factored-market oracle reduction, and the NP-hard separation boundary for unrestricted implicit menus. These are mathematical constructions, not implemented or independently refereed software proofs.

**Inherited from the October 16 master:** general shadow duality, Cover certificate, certified inactive screening, piecewise-rational multinomial thresholds, laminar heap algorithm, two-event coupled theorem, top-\(r\) inclusion marginals, low-rank WPS dynamic-programming moment identities, exact zero-cash counterexample and raw-greedy counterexample.

**Still to establish for publication-quality and production claims:** stable verified interval implementations of node moments and the quadrature; full regression and benchmarks; tight dependence on \(\varepsilon,B,w,R\); bit-complexity accounting; numerical screening near degenerate supports; dynamic support complexity for sparse Newton; and historical priority for specific theorem formulations. Endogenous parimutuel markets fall outside this affine fixed-dividend framework.

**Implementation order:** (1) exact rational finite-state scoring and primal/dual regression; (2) occupied-cell top-2/top-3 solver with rigorous all-ticket pricing; (3) the analytic-score oracle with outward interval error; (4) structured rank-one/rank-\(R\), independent-event, and bounded-treewidth backends; (5) compare certified gap, wall time, memory and support stability against dense reference optimizers.

## References for context (not claims of priority)

- T. M. Cover, *An Algorithm for Maximizing Expected Log Investment Return*, IEEE Transactions on Information Theory **30** (1984), 369–373, https://isl.stanford.edu/~cover/papers/transIT/0369cove.pdf. Cover already studies multiplicative portfolio updates, a global upper bound from the gradient, and stopping criteria; the present work should not claim novelty for these ingredients.
- C. D. Long, *Single-Event Multinomial Full Kelly via Implicit State Positions*, https://arxiv.org/abs/2603.13581.
- C. D. Long, *Utility-Invariant Support Selection and Eventwise Decoupling for Simultaneous Independent Multi-Outcome Bets*, https://arxiv.org/abs/2603.24064.
- Internal working basis: *Kelly wagering: master research record*, version 1.5 (October 16, 2026), particularly §§4–5, 8–11, 26.
