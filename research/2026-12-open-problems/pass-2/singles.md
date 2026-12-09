# Independent singles and restricted parlays, second pass

Assume finite independent events with full physical support, strictly positive ticket prices and a unit bankroll. The singles results use the coarsened strict-overround model of the [master, §§8–9](../../master-reference.md). Each event's unfunded outcomes are combined into category zero. Its effective quote is one minus the sum of its active quotes. The [first pass](../singles.md) gives the support test, the neutral-edge contraction, and the two- and three-binary cross-price result.

## Q1. Global geometric convergence in growth for every fixed book

Consider the actual cyclic sweep which updates both cash and one event, then normalizes **every** holding after each block. Assume each coarsened category has positive physical mass and price, with strictly larger physical-to-price ratios on the active categories than at baseline. Write the cash and risky payoff holdings as a vector $u$ of dimension $d$, the corresponding cash and indicator vector as $D$, and the vector of their unit prices as $v$. Introduce

$$
J(u)=E\log(D^T u)-v^Tu+1.
$$

On the unit budget this is exactly expected log wealth. The optimal scale on any positive-wealth ray is the one of cost one. The coarsened indicators and cash are linearly independent because the all-baseline state and every state with exactly one active category have positive mass. Thus $A=E[DD^T]$ is positive definite.

At a block with other risky payoff $Y$, change variables from cash and this block's increments to the category-specific baselines $a_i=c+g_i$, with $a_0=c$. Up to a constant the block objective becomes $\sum_i[p_i E\log(a_i+Y)-q_i a_i]$, using the effective baseline price. Solving $E[(a_i+Y)^{-1}]=q_i/p_i$ uniquely maximizes it. The roots satisfy $a_i>a_0$ on the active categories, so the raw update has zero gradient in the cash and updated risky coordinates. Its subsequent normalization maximizes $J$ on its ray. Each of these two steps increases $J$.

Here are computable constants. Put $M_0=\max_j 1/v_j$, let $r_-,r_+$ be the extrema of all coarsened ratios, and let $p_0$ be the physical probability that every event is at baseline. A normalized portfolio has wealth at most $M_0$. A raw updated wealth is at most $M=M_0+r_+$, since $a_i\le r_i$. Its cash is at least $p_0r_-$ by the reciprocal equation. Its cost is at most $1+2r_+$ because the carried risky holdings cost at most one. For a positive-cash normalized start take

$$
\ell=\min(c_{\rm start},p_0r_-/(1+2r_+)),\quad
\mu=\lambda_{\min}(A)/M^2,\quad L=\lambda_{\max}(A)/\ell^2.
$$

All subsequent raw and normalized wealths and their line segments lie in $[\ell,M]$. The eigenvalues of $-\nabla^2J=E[DD^T/(D^Tu)^2]$ there lie between $\mu$ and $L$. For a zero-cash start, the first block still has positive roots and positive normalized cash. Start the bound there using the ensuing cyclic order.

Let $u^+$ be the end of a complete sweep of $m$ events and $S=J(u^+)-J(u)$. Strong concavity along each raw block step and each rescaling gives $S\ge(\mu/2)\sum_{s=1}^{2m}\|\Delta_s\|_2^2$, since the directional derivative at the end of each such step vanishes along it. Each coordinate's gradient was zero just after its most recent raw update. Lipschitz continuity therefore bounds each final gradient component by $L\sum_s\|\Delta_s\|_2$. Consequently

$$
\|\nabla J(u^+)\|_2^2\le 4md L^2 S/\mu .
$$

Strong concavity on the segment to the normalized optimum gives $J^*-J(u^+)\le \|\nabla J(u^+)\|_2^2/(2\mu)$; this upper bound on the gap uses only the upper wealth bound on that segment. Hence

$$
J^*-J(u^+)\le \frac{C}{1+C}\,[J^*-J(u)],\qquad C=2md(L/\mu)^2.
$$

This proves global linear convergence of growth on every such fixed market, at arbitrarily large edges. The constants can deteriorate substantially with the number or rarity of categories. There is also a local contraction of the map itself. Use the uniform lower cash bound for starts near the strictly positive optimum $u^*$. Taylor expansion at $u^*$ in the normalized affine space gives $\|DT(u^*)\|_{H}\le\sqrt{C/(1+C)}<1$ for $H=-\nabla^2J(u^*)$, since the raw stationarity equations give $\nabla J(u^*)=0$ and $T(u^*)=u^*$. Continuity of the derivative of the scalar roots gives strict contraction in this fixed norm on a neighborhood. The strong-concavity estimate concerns objective gaps. The next example distinguishes global pairwise contraction. Cyclic strong-convexity rate arguments have prior literature; the proof here treats the overlapping cash coordinate and the rescaling in this particular sweep. [Beck and Tetruashvili (2013)](https://doi.org/10.1137/120887679)

**No global pairwise contraction in any fixed norm for a balanced large-edge book.** Use three identical binary events, each with physical success probability $3/4$, success price $1/8$, and loss price $15/16$. Each book has strict overround, with success funded and effective coarsened loss price $7/8$. Start the three-block sweep in order $1,2,3$ at risky payoff holdings $(1/32,6,1/32)$ and cash $31/128$. This is interior to the normalized simplex. In these three risky coordinates the [rational interval certificate](verify_sweep.py) gives

$$
-0.44<\det(I+DT)<-0.43.
$$

Consequently $\det(tI+DT)$ changes sign between $1$ and a sufficiently large positive $t$. Thus $DT$ has a real eigenvalue less than $-1$, and its operator norm exceeds one for every fixed vector norm. Any global Lipschitz constant on this simplex is at least that spectral radius, by differentiating at the interior point. The small-edge result and the local full-edge contraction near the optimizer still apply under their respective hypotheses.

The certificate reconstructs all six roots and the derivatives from the market inputs. For each $r$ bracket the root between $r\Pr(Y=0)/2$ and $r$ and bisect using rational comparisons. When carried holdings are intervals, upper background endpoints give the lower root and lower endpoints the upper root. Implicit differentiation gives $da=-E[(a+Y)^{-2}dY]/E[(a+Y)^{-2}]$. Differentiate the normalized holdings using the quotient rule. The first Jacobian column is zero since the first block replaces all of its own risky input. The checker bounds the remaining two-by-two determinant, rounding all interval operations outward to a dyadic grid. This disproves contraction on the entire simplex under event symmetry and positive lower inactive masses alone. Determining a sharp sufficient balance or edge condition remains open.

## Q5. Exactly which small positive payoffs can spoil the uniform remainder?

Let $Y=\sum_{j=1}^m Z_j$, with independent $0\le Z_j\le C/m$ and $\mu=EY\ge\mu_0>0$. For $z>0$ let $R(z)$ be what remains after removing the three first-pass terms

$$
\frac1{z+\mu}+\frac{\operatorname{Var}(Y)}{(z+\mu)^3}
 +\frac{\mu^3\Pr(Y=0)}{z(z+\mu)^3}
$$

from $E[1/(z+Y)]$. Define $T=E[1/Y;\,0<Y<\mu/2]$. With a constant $K$ depending only on $C,\mu_0$,

$$
T/8-Km^{-3/2}\ \le\ \sup_{z>0}|R(z)|\ \le\ T+Km^{-3/2}.
$$

Indeed the exact remainder after removing the atom is $E[(\mu-Y)^3/((z+\mu)^3(z+Y));Y>0]$. On $Y\ge\mu/2$ its absolute expectation is at most $2E|Y-\mu|^3/\mu_0^4=O(m^{-3/2})$ by integrating Hoeffding's tail. On $0<Y<\mu/2$ it is nonnegative and bounded above by $T$. Let $z\downarrow0$ and use monotone convergence on this latter event to get the lower bound. Thus $T=O(m^{-3/2})$ is necessary and sufficient for this uniform remainder rate. No minimum nonzero increment is required. [Hoeffding (1963)](https://doi.org/10.1080/01621459.1963.10500830)

There is a check from individual input laws. On $0<Y<\mu/2$ at least one $Z_j>0$, $1/Y\le 1/Z_j$ for each positive term and $Y-Z_j<\mu/2$. The mean of $Y-Z_j$ is at least $\mu-C/m$. Independence and Hoeffding give, for all sufficiently large $m$,

$$
T\le e^{-\mu_0^2 m/(8C^2)}\sum_j E[1/Z_j;Z_j>0].
$$

Conversely, take $m-1$ independent fair increments equal to zero or $1/m$, and one independent fair increment equal to zero or $2^{-m^2}$. Then $\mu\ge1/4$ for $m\ge2$, $C=1$, and $T\ge 2^{m^2-m}$ for $m\ge3$. Removing the exact all-zero atom still leaves a divergent uniform error. Inferring the mean and upper balance assumptions for general market-input sequences remains open.

## Q6. Screening a ticket by a single moment

Let $W>0$ be any unit-cost attainable primal wealth, $s$ any feasible dual shadow (possibly a subprobability), and $F(s)=\sum_i p_i\log(p_i/s_i)$. A feasible dual candidate $\hat s$ supplies the computable gap $\delta=F(\hat s)-E_P\log W$. Define $R_i=s_iW_i$ and put $1-\sum_iR_i$ on an extra atom of physical probability zero. This is a probability law by feasibility. Then $F(s)-E_P\log W=D(P\Vert R)$. For a ticket on $E$ priced at $q>0$, define $Z_i=\mathbf1_E(i)/W_i$, with $Z=0$ on the extra atom. We have $E_R Z=s(E)$.

For any $\lambda\ge0$ with $1-\lambda(Z_i-q)>0$ at every state, define

$$
B(\lambda)=E_P\log[1-\lambda(Z-q)].
$$

If $B(\lambda)>\delta$, the ticket is unfunded in every optimum. Indeed if $s(E)\ge q$, put $f=1-\lambda(Z-q)$. Then $E_R f\le1$, giving $E_P\log f\le D(P\Vert R)$ by Jensen. Every minimizing shadow has gap at most $\delta$, so it has mass strictly below $q$ on $E$. This test requires no independently certified lower bound on optimal wealth, and uses the candidate wealth only on $E$.

The optimized test is sharp given just this one moment and the entropy gap. In the nontrivial regime $E_PZ<q<\max_i Z_i$, $B$ is strictly concave, $B'(0)>0$, and $B'$ tends to minus infinity at the upper endpoint of its domain. Its unique maximizer satisfies $E_P[(Z-q)/(1-\lambda(Z-q))]=0$. On the original atoms let $R_i=p_i/[1-\lambda(Z_i-q)]$. This identity implies $\sum R_i=1$, $E_RZ=q$, and $D(P\Vert R)=B(\lambda)$. Other dual constraints can strengthen the test. If $E_P Z\ge q$ the relaxed minimum gap is zero by taking $R=P$. When $q\ge\max Z$ and $P(Z<q)>0$, the supremum is infinite if $q=\max Z$, and binding is impossible if $q>\max Z$. Exact price ties can still have zero stakes. The one-moment likelihood optimization is classical; this application uses a unit-cost wealth to screen market tickets. [Owen (1988)](https://doi.org/10.1093/biomet/75.2.237)

## Q7. What a fixed book can identify

In any unit-budget finite menu whose unit-cost tickets and cash have maximum state payoff $M<\infty$, all attainable wealth is at most $M$. The same holds uniformly over any collection of menus with a common such bound. Take either $u'(w)=e^{-w}$ or $u'(w)=w^{-\gamma}$ with $\gamma>0$. Replace this derivative by $u'(w)\exp[-(w-M)_+^2]$. The resulting utility is strictly increasing and strictly concave. Up to an additive constant it gives exactly the same utilities and marginal utilities on all attainable positive wealths, for every choice of beliefs in those markets. It is respectively non-CARA or non-CRRA on the full wealth domain. Thus the rich-price characterizations in the first pass cannot identify global utility from a fixed bounded-price menu, even with all full-support beliefs and exact optimal shadows. The statement concerns the global utility and leaves identification on the reachable wealth interval open.

## Q9. Four binary events suffice for a negative cross-price derivative

Take independent Bernoulli indicators $(B_1,B_2,B_3,B_4)$ with respective success odds $(1,16,16,1/16)$. Set

$$
D=(1,B_1,B_2,B_3,B_4),\qquad X=1+B_1/8+32 B_2+32 B_3+128 B_4,\qquad h=E[1/X].
$$

Price the success tickets at $q_j=E[B_j/(hX)]$ and each losing ticket at $1-q_j/2$. Cash and all four success tickets satisfy stationarity for wealth $W=hX$, and the losing tickets have strict slack because $E[1/W]=1$. The proposed holdings cost $E[W/W]=1$ and each book has strict overround. The payoff columns have full rank. The unique optimum and its support therefore persist smoothly under small funded price changes, with the holdings varying smoothly on the same support. Implicit differentiation of $E[D/W]=v$ gives

$$
\frac{\partial x_1}{\partial\log q_4}
=-q_1q_4h^2\left[(E[DD^T/X^2])^{-1}\right]_{1,4}
\ \in\ (-4\cdot10^{-7},-3\cdot10^{-7}),
$$

with zero-based cash coordinate and dollar stake $x_1$. The [rational checker](verify_second_singles.py) proves the interval by cofactors on the 16 states. With the first pass's positive result for two and three binary events, four is the smallest number of binary events permitting this failure under strict positive support and one funded outcome per event.

**An arbitrary-event-count positive case.** Consider two binary target events with the same physical success probability and the same strictly positive funded increment. Allow any other independent categorical events, each with arbitrary positive supported increments. Under the law proportional to $P/W^2$, project the two indicators onto cash and the linear span of all funded nuisance indicators. They have the same conditional mean $m$ given all nuisance events, by symmetry. The cross moment of their linear-regression residuals is

$$
E[\operatorname{Cov}(B_i,B_j\mid \text{nuisance})]+E[(m-\operatorname{Proj} m)^2].
$$

The first term is positive: each conditional binary table is proportional to the product physical table divided by $(b+gB_i+gB_j)^2$ with $b>0$, and $(b+g)^2>b(b+2g)$. Its determinant is positive. The residual covariance is therefore positive; the Schur complement and inversion of its positive-definite two-by-two block yield a strictly positive cross-dollar price derivative. The counterexample compares different target increments.

## Whitrow's question. Within-event spread is one order smaller

Use the first pass's notation. The background for a fixed event satisfies $L\le B\le c+K$ with $c\ge L>0$ and $c\le B\le c+K$. Set $\Phi(z)=1/E[(B+z)^{-1}]$, $d(z)=\Phi(z)-\Phi(0)$ and $s(z)=z/d(z)$ for $z>0$. These are the isolated increment and the simultaneous-to-isolated ratio at simultaneous increment $z$. For any $0<z_1\le z_2$,

$$
0\le s(z_2)-s(z_1)\le \frac{K^2}{4L^2(L+K)}(z_2-z_1)
\le\frac{K^2}{4L^2(L+K)}(d(z_2)-d(z_1)).
$$

Indeed, put $V=(B+z)^{-1}$ and weight its law by $V/EV$. Direct differentiation gives $-\Phi''(z)=2\operatorname{Var}_{\rm tilted}(V)/EV$. Bounding the variance by one quarter the squared range yields $-\Phi''(z)\le K^2/[2(c+z)^2(c+K+z)]$. Also $\Phi'\ge1$ by Cauchy–Schwarz. Write $s(z)=1/A(z)$ with $A(z)=\int_0^1\Phi'(uz)\,du\ge1$ and differentiate. Both inequalities follow, including the one-sided limit at entry.

If $B=1+O(\epsilon)$ uniformly and $0\le z\le C\epsilon$, the same identity gives $-\Phi''(z)=2\operatorname{Var}(B)+O(\epsilon^3)$ uniformly. To see this, expand $V=1-(B+z-1)+O(\epsilon^2)$ pointwise. The tilt changes weights by $1+O(\epsilon)$, while squared centered deviations are $O(\epsilon^2)$. Also $\Phi'=1+O(\epsilon^2)$ by the exact variance formula $\Phi'=1+\operatorname{Var}(V)/(EV)^2$. Hence

$$
s(z_2)-s(z_1)=\operatorname{Var}(B)\,[d(z_2)-d(z_1)]+O(\epsilon^3 |d(z_2)-d(z_1)|).
$$

In particular the within-event ratio spread is $O(\epsilon^3)$, and the leading variance-times-edge difference is explicit. This refines the prior $O(\epsilon^2)$ spread bound. Arbitrary-edge optimal market-specific constants remain open. [Whitrow (2007)](https://doi.org/10.1111/j.1467-9876.2007.00594.x)

## Maximum parlay length. A sharp lower order and leading coefficient

Let $Q=\bigotimes_j Q_j$ be a strictly positive product of isolated shadow price laws. For each isolated optimum let $F_j=c_j+g_j$ with $c_j>0$ and nonnegative outcome payoffs $g_j$ purchased only on shadow-tight tickets. As usual $E_{Q_j}F_j=1$, $P_j=F_j Q_j$, and $Q_j$ is dominated by each quoted outcome price. Take $P=\bigotimes_jP_j$ and multiplicative ticket prices. Full-menu optimal wealth is $F=\prod_j F_j$. This follows from attainability at unit cost and the feasible shadow $P/F=Q$. Let $r$ be the maximum number of legs and assume all tickets of length at most $r$ are offered. Write

$$
H_r=\sum_{|S|\le r}\prod_{j\in S}(F_j-1),\qquad
V_r=\sum_{|S|>r}\prod_{j\in S}\operatorname{Var}_{Q_j}(F_j).
$$

The centered products for different subsets are mutually orthogonal under $Q$. Each product with more than $r$ factors is orthogonal to *every* payoff depending on at most $r$ events, since one centered independent factor integrates to zero. Thus $H_r$ is the orthogonal projection of $F$ onto the span of such payoffs and $V_r=E_Q[(F-H_r)^2]$. Every capped portfolio lies in this span.

Let $f=\min F$, $b=\max F$, and let $M$ bound all unit-budget capped payoffs, for example the maximum gross payoff per dollar among its tickets and cash. For every capped positive wealth $W$, $U=W/F$ has $E_PU=E_QW\le1$. Taylor's theorem for $-\log U$ then gives

$$
G_{\rm full}-G_{\le r}\ge
\frac{V_r}{2b\max(1,M/f)^2}.
$$

Indeed $E_P[(U-1)^2]=E_Q[(F-W)^2/F]\ge V_r/b$. The bound is strictly positive whenever at least $r+1$ legs have nonconstant isolated wealth. With at most $r$ nonconstant legs $F$ itself is feasible by its product expansion, dropping the other $F_j\equiv1$.

There is also a feasible projected payoff near neutral markets. Put $a_j=E_{Q_j}g_j=1-c_j$. Expanding $F_j-1=g_j-a_j$ shows that the coefficient of $\prod_{j\in D}g_j$ in $H_r$ for $|D|\le r$ equals

$$
\sum_{B\subseteq D^c,\ |B|\le r-|D|}(-1)^{|B|}\prod_{j\in B} a_j .
$$

All these coefficients are positive if $\prod_j(1+a_j)<2$, by bounding the sum of all nonconstant terms in absolute value. Each term then is a nonnegative linear combination of available tight tickets, including cash, and $E_QH_r=1$ proves the exact cost. Writing $m_r=\min(1,\min H_r/F)>0$, the same Taylor argument gives the upper bound $G_{\rm full}-G_{\le r}\le V_r/(2f m_r^2)$.

For the leading coefficient, fix the finite laws $Q_j$ and a one-sided family $F_j=1+\epsilon h_j$, $E_{Q_j}h_j=0$. Suppose $g_j=\epsilon v_j$ with fixed $v_j\ge0$ and funded quotes equal to $Q_j$ on its support, so $h_j=v_j-E_{Q_j}v_j$. Allow losing quotes above the shadow, including strict overround. The product law $Q$ bounds all unit-budget payoffs by $1/\min_x Q(x)$. For small $\epsilon$, $H_r$ is feasible and $\|F-H_r\|_\infty=O(\epsilon^{r+1})$. Its upper bound on the loss is $O(\epsilon^{2r+2})$. Applying the preceding Taylor lower argument to an actual capped optimum $W^*$ now gives $E_Q[(F-W^*)^2]=O(\epsilon^{2r+2})$. Fixed positive atom masses imply $\|W^*-F\|_\infty=O(\epsilon^{r+1})$. Therefore the lower Taylor factor for $W^*/F$ and upper factor for $H_r/F$ both tend to $1/2$ with error $O(\epsilon)$, since $F=1+O(\epsilon)$. Orthogonality gives

$$
G_{\rm full}-G_{\le r}
=\frac{\epsilon^{2r+2}}2
  \sum_{|S|=r+1}\prod_{j\in S}\operatorname{Var}_{Q_j}(h_j)
 +O(\epsilon^{2r+3}).
$$

Thus the exponent from the first-pass upper bound is attained for every cap below the number of nonconstant legs in this family. The result is for independent events, multiplicative prices, and a fixed finite positive shadow. The general case with dependent legs or nonmultiplicative quotes has different projection and pricing identities.

**Exact arbitrary-edge family.** Take $m$ binary legs with independent uniform signs $Y_j$ under $Q$, success indicators $B_j=(1+Y_j)/2$ and $F_j=1+e_jY_j$ for arbitrary $0<e_j<1$. A success ticket has price $1/2$ and a losing ticket may have price above $1/2$. Consider cap $r=m-1$. Write $t=\prod_j e_j$ and $\chi=\prod_jY_j$. Then

$$
W^*=\frac F{1+t\chi},\qquad
G_{\rm full}-G_{\le m-1}
=\tfrac12[(1+t)\log(1+t)+(1-t)\log(1-t)].
$$

To prove attainability write $W^*=F(1-t\chi)/(1-t^2)$. In the success indicators, the coefficient on $\prod_{j\in D}B_j$ is

$$
\frac{2^{|D|}\prod_{k\notin D}(1-e_k)}{1-t^2}
\left(\prod_{j\in D}e_j-(-1)^{m-|D|}t\right).
$$

It is positive for every proper $D$ and zero for the full set. Under the probability law $S=Q(1+t\chi)$, every proper subset of signs has the same marginal as under $Q$. Hence $S$ is dual-feasible and prices at equality every term of this portfolio, including cash. Its cost is $E_SW^*=E_Q F=1$. Finally $P/W^*=S$ certifies optimality and $E_P\chi=t$ gives the stated loss. For two legs this includes the exact singles-only loss at arbitrary edges in the specified binary family.
