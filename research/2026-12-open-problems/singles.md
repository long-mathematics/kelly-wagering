# Independent singles, restricted parlays, and utility factorization

The starting models and conjecture numbers are in the [master queue](https://github.com/long-mathematics/kelly-wagering/blob/6cf3a6072d1e6ca5be2863d297e223f3480d50f8/research/master-reference.md#sec-plan) and the [independent-singles follow-up](https://github.com/long-mathematics/kelly-wagering/blob/6cf3a6072d1e6ca5be2863d297e223f3480d50f8/research/independent-singles.md). The arguments below assume finite full-support laws unless stated otherwise.

## Q9. A negative cross-event dollar response

**The unrestricted conjecture is false.** Consider three independent events with unnormalized category probabilities $(1,1,45)$, $(1,40)$ and $(1,1)$ respectively. Let $A,B,C$ denote their zero-based category labels. Buyable tickets pay one unit on their indicated outcome. In the following vector the first entry represents cash,

$$
D=(1,\mathbf1_{A=1},\mathbf1_{A=2},B,C),\qquad
X=D\cdot(1,1,8,16,48),\qquad h=E_P[1/X].
$$

Choose the portfolio of payoff units $u=h(1,1,8,16,48)$, so its wealth is $W=hX$. Set the price of funded ticket $j$ to $q_j=E_P[D_j/W]$. In each event set the quote for category zero to $(1+s_0)/2$, where $s_0=E_P[\mathbf1_{\{\mathrm{category}=0\}}/W]$ for that event. Since $E_P[1/W]=1$, these category-zero quotes lie strictly above their shadow masses, and all three events have strict overround. The funded tickets and cash satisfy their first-order conditions. Their total cost is $E_P[W/W]=1$. Concavity certifies global optimality.

To calculate a price derivative, maximize $E\log(D\cdot u)-(1,q)\cdot u+1$ over the active coordinates. Scaling the optimizer shows its cost is one. The derivative of its stationarity equations with respect to funded prices uses $H=E_P[DD^T/X^2]$. This Gram matrix is positive definite because the five payoff columns are linearly independent on the twelve states. Hence $du_i/dq_j=-h^2(H^{-1})_{ij}$ for funded indices. All active coordinates are positive and every inactive inequality is strict, so this derivative applies within an open price neighborhood. For dollar stake $x_1=q_1u_1$ and price $q_4$ on the other event, exact rational arithmetic gives

$$
(H^{-1})_{14}=\frac{677983628433890280180416}{605057184840152151960509}>0,
$$

$$
\frac{\partial x_1}{\partial\log q_4}
=-q_1q_4h^2(H^{-1})_{14}
=-\frac{14190577006254640410079860051266824}{2103406357753254217474198211293494399375}.
$$

**A positive subcase.** The conjectured sign does hold for a pair of binary events, or three binary events, with one funded outcome in each. Under the law proportional to $P/W^2$, eliminate cash and the possible third indicator from the Gram matrix by weighted least squares. The off-diagonal element of the resulting two-by-two Gram matrix is proportional to the residual covariance. A constant and one binary indicator span every function of that indicator, so this covariance is the average of the two indicators' conditional covariances. Conditional on the third outcome, the table is proportional to $P_A(i)P_B(j)/(b+ai+dj)^2$ for $b>0$ and $a,d\ge0$. Its diagonal product is at least its off-diagonal product because $(b+a)(b+d)\ge b(b+a+d)$. Thus the residual covariance is nonnegative. Inverting a two-by-two positive definite matrix reverses the off-diagonal sign. The unchanged sign of the inverse block under Schur complementation proves the price-response assertion.

The [standard-library checker](verify_singles.py) reconstructs quotes, verifies budget and support, and obtains the inverse entry by exact cofactors. The counterexample addresses the sign in dollars with a price change on a single funded ticket.

## Whitrow's question. A computable spread bound up to a threshold

In an independent strict-overround book, denote by $\theta_j$ isolated optimal cash, by $p_{j0}$ the total probability of its unfunded outcomes, and by $d_{ji}=(p_{ji}/q_{ji}-\theta_j)_+$ the isolated funded payoff increment. Write $g_{ji}$ for its simultaneous counterpart and $c$ for simultaneous cash. Stakes divided by each other equal $g_{ji}/d_{ji}$ when $d_{ji}>0$. For any event $j$ compute

$$
L=\max\left(1-\sum_k(1-\theta_k),\ \max_h\theta_h\prod_{k\ne h}p_{k0}\right),\qquad
K_j=\sum_{k\ne j}\max_i d_{ki}.
$$

The archived contraction bound $g_{ki}\le d_{ki}$ and the budget give the first lower bound on $c$. On the event that all other blocks are inactive, the conditional reciprocal background payoff is $1/c$. Thus $1/\theta_h=E[1/B_h]\ge\prod_{k\ne h}p_{k0}/c$, giving $0<L\le c$. The background payoff $B_j=c+\sum_{k\ne j}g_{k,X_k}$ lies in $[c,c+K_j]$.

Put $\Phi(t)=1/E[(B_j+t)^{-1}]$. The known stationarity equation is $d_{ji}=\Phi(g_{ji})-\Phi(0)$. For a random variable $Z$ in $[a,b]$ with $a>0$, $E[Z^2]\le (a+b)E[Z]-ab$. Maximizing the resulting ratio over $E[Z]$ gives $E[Z^2]/(E[Z])^2\le(a+b)^2/(4ab)$. Apply this to $Z=(B_j+t)^{-1}$ to bound $\Phi'(t)$ between 1 and $(2L+K_j)^2/[4L(L+K_j)]$ for every $t\ge0$. Integration yields

$$
1-\left(\frac{K_j}{2L+K_j}\right)^2
\ \le\ \frac{g_{ji}}{d_{ji}}\ \le\ 1.
$$

Consequently, the within-event spread of the ratios is at most $(K_j/(2L+K_j))^2$. This also controls spreads across events by taking the largest eventwise bound. The inequality remains valid arbitrarily close to entry for positive stakes. At the tie both stakes are zero and their quotient is undefined. When the background is fixed the one-sided limiting ratio is $1/\Phi'(0)$. The bound is explicit but can be weak for small cash. Optimal market-specific constants remain open.

## How much growth can a cap on parlay length cost?

Assume independent legs and multiplicative prices on every available ticket, including all tickets of length at most $r$. Assume isolated cash $c_j>0$. Let $g_j(i)$ in this section denote the **isolated** nonnegative payoff purchased in outcome $i$. Write $F_j=c_j+g_j$ and $F=\prod_jF_j$ for the full-menu optimal wealth. Expand the product, retain terms using at most $r$ noncash legs and return the purchase cost of all omitted terms to cash. The resulting $W$ is feasible for the capped menu. Define

$$
f=\prod_j c_j,\quad t_j=\max_i\frac{g_j(i)}{c_j+g_j(i)},\quad
\eta=\Pr\left(\sum_j\mathrm{Bern}(t_j)>r\right),\quad
A=\Pr\left(\sum_j\mathrm{Bern}(1-c_j)>r\right)
$$

using independent Bernoulli variables in each tail. In the purchase-cost expansion $1-c_j$ is the total noncash dollar stake, so $A$ is exactly the refunded cost. At a fixed outcome the omitted fraction of wealth $F$ is the same count tail with success parameters $g_j(i)/(c_j+g_j(i))$. Monotonicity bounds that fraction by $\eta$. Thus $U=W/F$ lies in $[1-\eta,1+A/f]$. The full-menu product shadow $Q_0=P/F$ prices cash and each retained funded ticket exactly, giving $E_P U=1$. With $G$ denoting optimum expected log wealth, Taylor's theorem applied to $-\log$ at 1 gives

$$
0\le G_{\rm full}-G_{\le r}\le E_P[-\log U]
\le B_r:=\frac{\max(\eta,A/f)^2}{2(1-\eta)^2}.
$$

For fixed leg count with each $\max_i g_j(i)$ and $1-c_j$ of order $O(\epsilon)$, both tails are $O(\epsilon^{r+1})$ by expansion. The gap is consequently $O(\epsilon^{2r+2})$. A matching general lower bound and the leading coefficient are separate questions.

**Dependence.** Let the physical law now be $P$, with product of its marginals $P_0$. Construct $F,W,Q_0=P_0/F$ using $P_0$. For any feasible full-menu payoff $Y$, $E_{Q_0}Y\le1$ by product pricing and the isolated shadow inequalities. Jensen gives $E_P\log Y\le D(P\Vert Q_0)$. Subtract $E_P\log W$ and use the oscillation of $\log U$ to obtain

$$
G_{\rm full}(P)-G_{\le r}(P)
\le D(P\Vert P_0)+B_r+\|P-P_0\|_{\rm TV}\log\frac{1+A/f}{1-\eta}.
$$

Here total variation is half the sum of absolute mass differences. **Nonmultiplicative prices.** If each ticket's quote differs from the reference product quote by a factor in $[e^{-\kappa},e^\kappa]$, comparing the same dollar allocations bounds every positive portfolio's statewise gross-wealth ratio by the same factors. Each of the two optimum log values therefore changes by at most $\kappa$. Adding $2\kappa$ to the displayed gap bound allows both departures at once. These are error bounds for an unchanged ticket set, without new stake or liquidity constraints.

## Q1. Global contraction of a complete normalized sweep near zero edges

Fix the numbers of coarsened categories in each event and a lower bound $\kappa>0$ on **all** coarsened quote masses, including the single combined inactive category. Coarsened quotes sum to one in each event. Write $r_{ji}=p_{ji}/q_{ji}$, and suppose each active $r_{ji}>r_{j0}$. There exists $\epsilon>0$, depending only on the category counts and $\kappa$, such that if $\max_{ji}|r_{ji}-1|<\epsilon$, the complete cyclic normalized cash-plus-event sweep in §9.2 of the master is a contraction with Lipschitz constant at most $1/2$ in the ordinary supremum norm **on risky payoff coordinates**. Cash is recovered by the budget.

**Proof.** For fixed quotes the input set is the compact convex simplex $K_q=\{g\ge0:\sum q_{ji}g_{ji}\le1\}$, summing over active coordinates. At a block, solve $E[(a_i+Y)^{-1}]=1/r_{ji}$ for each category including the baseline, where $Y$ is the sum of other blocks' increments. Set cash to $a_0$ and the new increments to $a_i-a_0$, then divide every coordinate by the resulting cost. The roots are positive because $Y=0$ with positive probability. For $r$ near one, this probability is at least $(\kappa/2)^{m-1}$ for $m$ events. The equation gives $a_i\ge r_{ji}\Pr(Y=0)$, and the normalizing cost is at least $a_0$. The updated coordinates are nonnegative and normalized, so every block maps back into $K_q$. For all these markets $K_q$ lies in a common bounded box because active quotes are at least $\kappa$.

The derivative in $a_i$ of the root equation is strictly negative. The implicit-function theorem gives continuous input-coordinate derivatives across this compact parameter and input family, including its boundary by local smooth extension. Composition gives the same for a complete sweep. When $p=q$ each block's roots coincide, so it sets every risky increment in its block to zero. Later normalizations preserve zeros. A complete sweep is identically zero in the risky coordinates; the input derivative is zero, including on the boundary by the same extension. Compactness now gives a uniform neighborhood of the neutral family with sweep Jacobian operator norm at most $1/2$. Integrating on segments of $K_q$ proves the assertion. The archive's actual optimizer is a fixed point by stationarity.

**An explicit sufficient radius.** The following constants give a constructive version of the preceding neighborhood. Assume $m\ge2$ and let

$$
b=\frac12(\kappa/2)^{m-1},\quad
D=2(m-1)+2(m-1)/b,\quad
M=[4(m-1)+2D]/b^2,\quad
K=\max(1,M,1/b+D/(\kappa b^2)).
$$

It suffices to take

$$
\epsilon\le\min\left(\tfrac12,\ \frac{1}{2K^{m-1}[M+2mD/b^{m+2}]}\right).
$$

To verify the bound, consider an input perturbation of supremum norm one at a block. Its contribution $V$ to the other blocks' total payoff has $|V|\le m-1$. For a given target ratio $r$ let $a$ be its scalar root. The derivative in that input direction is $-E_a V$, where $E_a$ reweights the other blocks' law by $(a+Y)^{-2}$. All roots and all normalizing costs are at least $b$. The harmonic-mean slope is at least one, so $0\le a_i-a_0\le r_i-r_0\le2\epsilon$. Also

$$
\left|\frac{d}{da}E_a V\right|
=2|\operatorname{Cov}_a(V,(a+Y)^{-1})|
\le 2(m-1)/b .
$$

Thus the derivative of each temporary increment is at most $4\epsilon(m-1)/b$ in absolute value. The norm of the derivative of temporary cost is at most $D$, since $|da_0|\le m-1$, the block's coarsened quote mass is at most one, and other blocks have total quote mass at most $m-1$. Dividing by cost, a freshly updated coordinate has magnitude at most $2\epsilon/b$ and derivative norm at most $\epsilon M$. A carried coordinate, whose input is at most $1/\kappa$, has derivative norm at most $1/b+D/(\kappa b^2)$. Every individual block Jacobian therefore has operator norm at most $K$.

After its own update a coordinate has magnitude at most $2\epsilon/b^m$ throughout the rest of the sweep. At its update $s$, its derivative with respect to the original input has norm at most $\epsilon M K^{s-1}$. At a later step $t$ the old derivative is amplified by at most $1/b$, with an added term at most $(2\epsilon D/b^{m+2})K^{t-1}$ due to normalization. Since $K\ge1/b$, induction bounds the row norm at the end of the sweep by $\epsilon K^{m-1}[M+2mD/b^{m+2}]$. This proves the stated global contraction factor. The bound can be extremely small. Useful dimension-uniform radii, rare categories and large edges remain open.

## Q5. A balanced many-event resolvent with the all-inactive term retained

For the other blocks in a given update, let $Y=\sum_k Z_k$ for independent nonnegative $Z_k\le b_k$. Write $\mu=EY>0$, $v=\operatorname{Var}Y$, $D=\sum b_k^2$, $p_0=\Pr(Y=0)$, and suppose any positive value of $Y$ is at least $b_{\min}>0$. For every $z>0$,

$$
E[(z+Y)^{-1}]
=\frac1{z+\mu}+\frac{v}{(z+\mu)^3}
+\frac{\mu^3p_0}{z(z+\mu)^3}+R,
$$

$$
|R|\le\frac{3\sqrt\pi (D/2)^{3/2}}{(z+\mu)^4}
+\frac{\mu^3 e^{-\mu^2/(2D)}}{(z+\mu)^3(z+b_{\min})}.
$$

Indeed, expand the reciprocal about $z+\mu$ to quadratic order. The exact remainder on a sample is $-(Y-\mu)^3/[(z+\mu)^3(z+Y)]$. The contribution at $Y=0$ is precisely the displayed positive correction. On $Y\ge\mu/2$ the remaining expected absolute error is at most $2E|Y-\mu|^3/(z+\mu)^4$. Integrate the two-sided Hoeffding tail $2\exp(-2t^2/D)$ to get $E|Y-\mu|^3\le(3\sqrt\pi/2)(D/2)^{3/2}$. On $0<Y<\mu/2$ use $z+Y\ge z+b_{\min}$ and the one-sided Hoeffding inequality.

If there are at most $m$ terms, $\max b_k\le C/m$, $b_{\min}\ge c_1/m$ and $\mu\ge\mu_0>0$, then $R=O(m^{-3/2}+m e^{-c_2m})$ uniformly in $z>0$ with $c_2=\mu_0^2/(2C^2)$. The expansion applies block by block with its own mean and variance, even if cash is exponentially small. Under the same bounds, two leave-one-out means differ by $O(1/m)$ and their variances by $O(1/m^2)$. Thus their smooth approximants differ by $O(1/m)$ uniformly in $z$. The explicit all-inactive corrections must still be included separately. This supplies a controlled approximation under stated balance hypotheses. Proving these hypotheses from broad classes of input odds and replacing the positive-increment floor are open.

## Q6. Relative dual screening with no elementary-state probability floor

Suppose optimal wealth is bounded below by $L>0$ and a positive dual candidate $\hat s$ has componentwise density $\hat s_i/p_i\le1/\hat L$. The cash lower bound in the Whitrow section supplies $L$ for independent strict-overround singles. For the scaled portfolio shadow $\hat s_i=p_i/(L_{\rm score}\hat W_i)$ used in the master, take $\hat L=L_{\rm score}\min_i\hat W_i$ or use a certified cash floor. Let $a=\min(L,\hat L)$ and assume the candidate has certified dual suboptimality at most $\delta$. The optimal shadow satisfies $s_i^*=p_i/W_i^*\le p_i/L$. Along the segment of shadows the Hessian of $F(s)=D(P\Vert s)$ therefore dominates the diagonal matrix of $a^2/p_i$. First-order optimality and Cauchy–Schwarz give, for each event $E$,

$$
|s^*(E)-\hat s(E)|\le \sqrt{2\delta P(E)}/a .
$$

If $\hat s(E)+\sqrt{2\delta P(E)}/a<q_E$, the ticket is unfunded in every optimum. Only the marginal probability of the event appears, so a floor on each product-state probability is unnecessary. The bound is useful when a genuine wealth floor is available, for example $1-\sum_j(1-\theta_j)>0$. If the only certified floor is exponentially small it can be loose. A ticket priced exactly at its shadow value still requires a primal test to determine funding.

The exponent $1/2$ on $\delta$ is optimal for unconstrained positive feasible dual candidates given only their objective gap. For two equiprobable states, cash and loose singleton caps of $0.8$, the optimal shadow is $(1/2,1/2)$. The feasible perturbation $(1/2+t,1/2-t)$ changes the first mass by $t$, while its gap is $-\tfrac12\log(1-4t^2)=2t^2+O(t^4)$. Sharper constants using finer structure can still improve near-tie certification.

**Some control of the wealth tail is necessary.** With three states take $p=(1-2t,t,t)$, $0<t<1/4$, and all three quotes equal to $1/2$. Only state one is funded. The optimum has cash $4t$, first-state wealth $2(1-2t)$, and shadow $s^*=(1/2,1/4,1/4)$. The probability vector $\hat s=(1/2,3/8,1/8)$ respects every ticket cap. Its dual gap is $t\log(4/3)$, approaching zero, but its second-state shadow mass differs by $1/8$ for every $t$. Thus no modulus in the gap alone can control every event mass over even these single-event markets. An upper bound on physical rare-state payoffs alone also does not prevent the example, since optimal wealth is below two throughout.

## Q7. Characterizations using realizable optima

Let $U'$ be continuous, strictly positive and strictly decreasing on $(0,\infty)$. The following arguments use unit initial wealth and freely selectable beliefs and positive quotes within the stated classes.

**Additive independent singles force CARA.** Suppose the normalized marginal-utility shadow $S\propto P U'(W)$ factors at every strictly positive-cash optimum of every independent two-binary-event singles market with strict overround. For arbitrary $a,d>0$ and $0<c<1<c+a+d$, prescribe $W=c+aI+dJ$. Give the two independent indicators common physical success probability $t$ and form $S_t\propto P_t U'(W)$. Price each success ticket at its $S_t$ marginal and each failure ticket strictly above its $S_t$ marginal. The cost of the prescribed profile is $c+a S_t(I=1)+d S_t(J=1)$, a continuous function of $t$ tending to $c$ and $c+a+d$ at the two endpoints. It equals one somewhere in $(0,1)$. The gradient of utility prices every funded ticket at its quote; the unfunded tickets have strict slack. Concavity therefore makes $W$ an attained optimum at unit budget.

Product factorization on these optima gives the rectangle identity $U'(c)U'(c+a+d)=U'(c+a)U'(c+d)$. With $h=\log U'$, the increment $h(c+a)-h(c)$ thus equals the increment at base $c+d$. For fixed $a$, any two bases below 1 can be compared through a common higher base whose right endpoint exceeds 1. Any two bases at or above 1 compare through a common lower base below 1. Bases on opposite sides compare directly. Hence increments are independent of the base. Continuity yields $h(c)=A-Bc$, $B>0$, precisely constant absolute risk aversion. Conversely an exponential marginal utility factors at every additive wealth profile under a product law.

**Product optimal wealth forces CRRA.** Suppose the optimal wealth matrix has rank one in every complete, fairly priced independent two-binary-event product market in which the optimizer is interior. A joint unit state ticket costs $Q_{ij}=q_i q'_j$ for positive probability vectors $q,q'$. The criterion is necessary already for the stronger claim that the product of isolated solutions is jointly optimal. Write $I=(U')^{-1}$ and let $J$ be the open interval $\log U'((0,\infty))$. Set $z_0=\log U'(1)$ and choose any additive rectangle $z,z+a,z+d,z+a+d\in J$, $a,d>0$, straddling $z_0$ in its interior. Write $M_{ij}=e^{z+ai+dj}$ and prescribe $W_{ij}=I(M_{ij})$. By varying both Bernoulli success probabilities of the product price law $Q$ continuously from zero to one, $E_Q W$ moves continuously between the two diagonal corner wealths, on opposite sides of 1. Choose positive prices with $E_Q W=1$. Define physical $P_{ij}\propto Q_{ij}/M_{ij}$. It is a product law. Then $P_{ij}U'(W_{ij})$ is proportional to $Q_{ij}$, the complete-market first-order condition. Strict concavity gives the unique optimal wealth.

Rank-one wealth gives the additive rectangle identity for $k(z)=\log I(e^z)$. For any allowed step $a>0$, all increments $k(z+a)-k(z)$ are equal. To compare two bases below $z_0$ choose a common higher allowable base whose right endpoint exceeds $z_0$; such bases exist arbitrarily near the upper end of the base interval. For two bases above $z_0$ choose a common lower allowable base below $z_0$. Across $z_0$ the comparison is direct. Continuity and the midpoint identity imply $k(z)=A-Bz$ on $J$, with $B>0$. Inverting gives $U'(w)=Cw^{-1/B}$ on all positive wealth, including the logarithmic utility at exponent one. Conversely this marginal utility gives product optimal wealth in the fair complete interior model.

The necessity also applies if the postulated rank-one property covers every strictly-overround complete product menu with arbitrary positive quotes and positive optimal wealth. Approach any of the interior fair markets constructed above by inflating all leg quotes by a factor tending down to one and pricing parlays by their products. The feasible dollar-allocation simplex is fixed and state payoffs converge uniformly. Extend $U$ at zero by its one-sided limit, possibly minus infinity. Compactness, upper semicontinuity, and the fair optimizer as a positive comparison portfolio imply every limit of optimizing allocations attains the fair optimum. Its wealth is unique and strictly positive, so neighboring optima have positive wealth. Rank-one matrices form a closed set. The fair characterization follows. These statements rely on the ability to vary the markets. A single fixed book, a restricted menu, or a class excluding the required perturbations does not support the same necessity argument.
