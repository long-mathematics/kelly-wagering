# Global linear convergence and finite support identification for fully corrective Kelly pricing

**Research theorem note, October 22, 2026.** Conditional exact-real-arithmetic results, plus a certificate-compatible inexact extension. Mathematical originality has not been established. No claim of uniform polynomial bit-complexity or complete implementation.

## 1. Fixed-dividend market and information projection

Let \(\Omega\) be finite, \(p_\omega>0\), \(\sum p_\omega=1\). Let the nonnegative unit-cost payoff vectors \(a_j\) satisfy \(0\le a_j(\omega)\le B\), \(B\ge 1\), with cash \(a_0\equiv 1\). For \(x\in\Delta_M\), set \(W_x=\sum_j x_ja_j\) and \(G(x)=\sum_\omega p_\omega\log W_x(\omega)\). The optimum wealth vector is unique, with shadow \(s^*_\omega=p_\omega/W^*_\omega\) satisfying \(\beta_j:=\langle s^*,a_j\rangle\le1\), equality on funded securities. At any positive-wealth candidate \(x\), the scores \(v_j(x)=\sum p_\omega a_j(\omega)/W_x(\omega)\) satisfy \(h(x):=G^*-G(x)\le\log L(x)\le L(x)-1\), \(L(x)=\max_jv_j(x)\). A complete pricing oracle returns a maximizer and a certified upper enclosure of \(L(x)\).

Assume an optimal portfolio \(\alpha\) supported on \(S\), \(|S|=k\), with strictly positive \(\alpha_j\), and **strict complementarity relative to this support**:

\[\beta_j=1\ (j\in S),\qquad \beta_j\le1-\Delta\ (j\notin S),\qquad \Delta>0.\tag{SC}\]

For \(k\ge2\), assume its active payoff columns are affinely independent in \(L^2(P)\). Precisely, with \(\mu=\min_{j\in S}\alpha_j>0\), let

\[\sigma=\inf_{\sum_{j\in S}u_j=0,\ \|u\|_2=1}\big\|\sum_{j\in S}u_ja_j\big\|_{L^2(P)}>0.\tag{AC}\]

This implies uniqueness of the optimal allocation; the uniqueness of the optimal **wealth** already follows without (SC)/(AC). If \(k=1\), the active-rank assumption is unnecessary.

## 2. Kelly information-geometric error bound

**Lemma 1 (off-support mass and wealth error).** For every positive-wealth feasible portfolio \(x\), writing \(b(x)=\sum_{j\notin S}x_j\),

\[\boxed{h(x)\ge\Delta b(x)+\frac{1}{2B^2}\|W_x-W^*\|_{L^2(P)}^2.}\tag{1}\]

*Proof.* As a function of wealth, \(f(W)=-\mathbb E\log W\) has Hessian \(\operatorname{diag}(p_\omega/W_\omega^2)\succeq B^{-2}\operatorname{diag}(p_\omega)\) along every feasible positive-wealth segment. Its linear term at the optimum is
\[\langle\nabla f(W^*),W_x-W^*\rangle=1-\sum_jx_j\beta_j\ge\Delta b(x),\]
because \(\sum_j\alpha_j\beta_j=1\). Combine strong convexity and this supporting-price identity. Equivalently, the linear term is the expected shadow-slack cost in the reverse-KL decomposition. \(\square\)

For \(k\ge2\), put \(r=\sigma\mu/B\) and

\[\boxed{\theta=\min\{\Delta/2,\ r\Delta/4,\ r^2/32\}.}\tag{2}\]

For \(k=1\), put \(\theta=\Delta/2\).

**Lemma 2 (support-gap separation).** Any positive-wealth portfolio represented without at least one security from \(S\) has \(h(x)\ge\theta\).

*Proof.* If \(k=1\), absence of its unique active security makes \(b=1\), so Lemma 1 gives \(h\ge\Delta\). For \(k\ge2\), suppose \(h<\theta\). Then \(b\le h/\Delta<1\). Renormalize the mass on \(S\): \(z_j=x_j/(1-b)\) for \(j\in S\), zero otherwise. If \(j_0\in S\) is missing then \(\|z-\alpha\|_2\ge\alpha_{j_0}\ge\mu\); hence \(\|W_z-W^*\|_P\ge\sigma\mu\). But \(W_x=(1-b)W_z+bW_{\mathrm{bad}}\), and \(0\le W_{\mathrm{bad}},W_z\le B\) coordinatewise, so
\[\|W_z-W^*\|_P\le B b+B\sqrt{2h}\le B(h/\Delta+\sqrt{2h})<B(r/4+r/4)<\sigma\mu,\]
a contradiction. \(\square\)

Note that the lemma is a **representation-sensitive** statement and requires (SC): it fails under alternative optimal representations involving tight, unfunded duplicate or crossing securities.

## 3. Global monotone wealth floor and one-atom gain

Suppose \(G(x)\ge0\). Since \(W_x(\omega)\le B\),
\[0\le\sum p_\omega\log W_x(\omega)\le p_i\log W_x(i)+(1-p_i)\log B\]
and thus, conservatively,
\[W_x(i)\ge\ell:=B^{-1/p_{\min}},\qquad p_{\min}=\min_i p_i.\tag{3}\]

Set \(C=4B^2/\ell^2\). For any unit-cost security \(a_j\) with directional gain \(g=v_j(x)-1>0\), the feasible cash-preserving mixture \(x_\gamma=(1-\gamma)x+\gamma e_j\), with
\[\gamma=\min\{\ell/(2B),\ g/C\},\]
satisfies \(W_{x_\gamma}\ge\ell/2\), and the one-dimensional second derivative of \(G\) on the segment up to \(\gamma\) has magnitude at most \(C\). Hence
\[\boxed{G(x_\gamma)-G(x)\ge\min\{g^2/(2C),\ g\ell/(4B)\}.}\tag{4}\]
This step needs no positive cash at the optimum. A better data-dependent lower wealth bound can replace \(\ell\).

## 4. Exact fully corrective column generation: geometric contraction and finite termination

Initialize a selected set \(T_0=\{0\}\) (cash). At round \(t\), let \(x_t\) be the **exact** maximizer of \(G\) over portfolios supported on \(T_t\); compute \(j_t\in\arg\max_jv_j(x_t)\). If \(L(x_t)=1\), return. Otherwise set \(T_{t+1}=T_t\cup\{j_t\}\) and fully reoptimize.

**Theorem 3 (global support-sensitive linear rate).** Under (SC), (AC) when \(k\ge2\), and the market assumptions above, every nonterminal iteration satisfies
\[\boxed{h_{t+1}\le(1-\rho)h_t,\qquad \rho=\min\{\theta/(2C),\ \ell/(4B)\}>0.}\tag{5}\]
Moreover, the exact full-market optimum is reached after finitely many oracle additions. For \(B>1\), a valid upper bound is
\[\boxed{N\le1+\left\lceil\frac{\max\{0,\log((\log B)/\theta)\}}{-\log(1-\rho)}\right\rceil.}\tag{6}\]
If \(B=1\), cash is already optimal. The number of **outer pricing calls** has no explicit dependence on \(M\), but \(\Delta\), \(\mu\) and \(\sigma\) may of course deteriorate for larger families.

*Proof.* The exact restricted optimizer satisfies \(v_j(x_t)\le1\) for every selected \(j\). Since \(\sum_j(x_t)_jv_j(x_t)=1\), the maximizing security is new whenever \(L(x_t)>1\). The standard convex-support inequality gives \(h_t\le L(x_t)-1=:g_t\). By Lemma 2, if \(h_t>0\) then \(T_t\) cannot contain all of \(S\), so \(h_t\ge\theta\) (if \(S\subseteq T_t\), the restricted problem already contains an optimum). Exact correction after adding \(j_t\) improves growth at least as much as the safeguarded mixture (4), giving
\[h_t-h_{t+1}\ge\min\{g_t^2/(2C),\ g_t\ell/(4B)\}\ge h_t\min\{\theta/(2C),\ell/(4B)\}=\rho h_t.\]
Since cash starts at growth zero and every payoff is at most \(B\), \(0\le h_0\le\log B\). Geometric reduction forces \(h_t<\theta\) after the specified finite number of rounds, contradicting Lemma 2 unless \(h_t=0\). \(\square\)

This theorem is **conditional**, and fully corrective restricted solves are not constant-time. The qualitative finite termination also follows abstractly for finite menus from monotone addition without column removal; the quantitative menu-size-free bound is the useful part here.

## 5. Certified inexact full correction, still geometric before identification

A more implementable policy uses only finite accuracy. Let \(\varepsilon>0\) be the requested final certified upper bound on \(L-1\). Choose
\[\tau\le\min\{\theta/4,\ \varepsilon^2\ell^2p_{\min}^2/(8B^4)\},\qquad\alpha\le\min\{\theta/4,\varepsilon/2\}.\tag{7}\]

At each restricted correction produce a portfolio on \(T_t\) with (i) \(G(x_t)\ge\) the previously accepted trial growth (and hence \(\ge0\)), and (ii) the restricted KKT bound
\[\max_{j\in T_t}v_j(x_t)\le1+\tau.\tag{8}\]
Call a certified additive \(\alpha\)-accurate oracle, returning \(j_t\) with \(v_{j_t}(x_t)\ge L(x_t)-\alpha\) and a rigorous upper enclosure \(U_t\) of \(L(x_t)\) satisfying \(U_t-L(x_t)\le\alpha\). Stop when \(U_t-1\le\varepsilon\); otherwise add the selected security and perform the safeguarded mixture (4), then reoptimize the enlarged selected set while preserving that trial growth. If a selected index would be returned, improve restricted accuracy or upper score precision as necessary; under (7) it cannot happen before inclusion of the entire optimal support.

**Theorem 4 (inexact support-sensitive outer rate).** On every round with \(S\nsubseteq T_t\), the chosen security lies outside \(T_t\), and its directional gain obeys \(g_t\ge3h_t/4\ge3\theta/4\). Consequently
\[\boxed{h_{t+1}\le(1-\rho')h_t,\qquad\rho'=\min\{9\theta/(32C),\ 3\ell/(16B)\}.}\tag{9}\]
Every such addition improves growth by at least
\[\boxed{\kappa=\min\{9\theta^2/(32C),\ 3\theta\ell/(16B)\}>0.}\tag{10}\]
Thus there are at most \(\lceil\log B/\kappa\rceil\) support-expansion rounds before \(S\) is contained in the selected menu or the global certificate has already succeeded.

Once \(S\subseteq T_t\), restricted score accuracy \(\tau\) implies \(h_t\le\tau\) by the restricted entropy certificate. Strong convexity yields \(\|W_x-W^*\|_P\le B\sqrt{2\tau}\). Since \(W_x\ge\ell\), while optimal cash dual feasibility gives \(W^*\ge p_{\min}\), for every (including omitted) security
\[|v_j(x)-\beta_j|\le\frac{B}{\ell p_{\min}}\|W_x-W^*\|_P\le\frac{B^2\sqrt{2\tau}}{\ell p_{\min}}\le\varepsilon/2.\]
Therefore \(L(x)-1\le\varepsilon/2\), and the certified upper enclosure yields \(U-1\le\varepsilon\).

*Proof of Theorem 4.* If \(S\nsubseteq T_t\), Lemma 2 gives \(h_t\ge\theta\). Concavity gives \(L-1\ge h_t\). Therefore \(v_{j_t}-1\ge h_t-\alpha\ge3h_t/4\ge3\theta/4>\tau\), so \(j_t\notin T_t\). Apply (4) and the monotone restricted correction. The bounds in (9)–(10) follow. Since \(G(x_t)\in[0,\log B]\), only finitely many expansion rounds occur. With \(S\subseteq T_t\), the previous paragraph proves the terminal certificate. \(\square\)

**Important precision qualification:** the theorem assumes fully reliable score enclosures and monotone acceptance checks, and a restricted solver that actually achieves its KKT tolerance. It gives no cost bound for producing them. The constants \(p_{\min}\), \(\ell\), \(\Delta\), \(\mu\), \(\sigma\) can be extremely adverse. The theoretical parameters need not be known by the algorithm if correction tolerances and oracle accuracy are refined adaptively.

## 6. Structure-specific pricing costs and limitations

The oracle must compute the score of the most violated available security, or return a certified enclosure of its maximum. Complexity for one oracle call is distinct from the number of additions, restricted correction cost and input construction.

| Market class | Pricing/derivative construction | Qualification |
|---|---|---|
| Explicit sparse payoff matrix | \(O(\mathrm{nnz}(A))\) score scan | Requires wealth from supplied states |
| Single multinomial strict-overround | \(O(n)\) total direct solve | Special structure; no column-generation overhead needed |
| Laminar event family | \(O(N\log N)\) direct heap algorithm in existing record | Requires supplied laminar tree |
| Arbitrary top-\(r\) fixed-dividend subset probabilities | \(O(nm^{r-1}+m^r)\) after inclusion marginals, fixed \(r\) | Funded horse count \(m\); dense input preprocessing separate |
| Product-weight top-\(r\) | \(O(nr+rm^r)\) or transformed quadrature \(O(Knr)\) | Factored-law hypothesis |
| Rank-\(R\) WPS ordered-triple probabilities | Approximate \(O(KRn)\) | Requires exact/sufficiently certified nonnegative tensor decomposition and quadrature |
| Bounded treewidth graphical laws and payoff factors | \(O(K(n+M)d^{w+1})\) | Supplied decomposition, bounded domains and certified integration; explicit/succinct menu pricing separate |
| Arbitrary succinct claim family | No general polynomial bound | Max-score separation can encode independent set |

All approximate quadrature scores used in a certificate must carry rigorous upper error enclosures. A fast approximate expectation without such an enclosure is not itself a certified oracle. Zero optimal cash is permitted; nonnegative offered payoffs and a positive cash starter are essential here.

## 7. Comparison to prior literature and proposed next results

The global linear convergence of away-step/fully corrective Frank–Wolfe on strongly convex smooth polytopes is classical: Lacoste-Julien and Jaggi (NeurIPS 2015), https://arxiv.org/abs/1511.05932 . Logarithmic objectives with potentially noninjective payoff maps are treated by Zhao, *New Analysis of an Away-Step Frank–Wolfe Method for Minimizing Log-Homogeneous Barriers*, Math. Oper. Res. (2025), https://doi.org/10.1287/moor.2023.0281 . Thus this is **not** a claim to discover global linear FW/AFW convergence. Our elementary theorem uses the Kelly shadow slack to derive a support-based objective gap, and gives an explicit menu-cardinality-free outer bound for (inexact) full correction under strict complementarity and active affine independence. Historical priority of that particular combination remains to be checked.

Next: (a) improve the very conservative global wealth floor via relative-smoothness/self-concordance, (b) remove strict complementarity by working with minimal exposed faces and quotient payoff ranks, (c) use our certified inclusion-marginal, product-weight, and WPS pricing oracles in a benchmarked implementation, (d) quantify bit complexity including inexact restricted correction and quadrature, and (e) seek dimension-free or support-rank convergence constants for broad polymatroid classes.
