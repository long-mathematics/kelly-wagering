# Four conjectures on hedging an existing book

These results use the finite-state model in the [hedging draft](../manuscripts/hedging_framework_manuscript_revised.tex). Execution costs are deducted from wealth in the dynamic model. The static budgeted examples specify their costs separately.

## 1. Dynamic shadow prices on a finite tree

Assume the exogenous information tree and horizon are finite, terminal probabilities are positive and terminal utility is increasing, concave and differentiable with positive derivative. Use the draft's additive wealth update $W'=W+A_v h-\kappa_v(h)$ at node $v$, convex feasible orders $K_v$ independent of wealth, componentwise convex costs, and an attained optimal contingent plan. Suppose every wealth-floor constraint affected by a variation is strictly slack along this plan at every descendant of every positive-probability node. The declaration of a plan on histories permits later orders to be held fixed when varying one earlier order.

At terminal history $l$ set $s_{l,i}=p_i U'(W_{l,i})$, using the draft's terminal-state weights $p_i$. At each node define $s_v$ as the conditional average of these terminal vectors. These positive vectors form a martingale under the exogenous transition law. At every node the chosen order maximizes

$$
s_v\cdot(A_v h-\kappa_v(h))\quad\text{over }h\in K_v.
$$

Indeed, move a fraction $\epsilon$ of the way to any candidate order and retain all later orders. The descendant floor slack and finiteness make this feasible for small $\epsilon$ under the draft's continuity assumptions. By componentwise convexity, terminal wealth on each affected leaf improves by at least $\epsilon$ times the difference in the two net payoffs (a signed vector comparison). By monotonicity and differentiability, a strictly positive $s_v$-value of that difference would strictly raise expected utility. Optimality rules this out. Conversely, concavity of terminal utility bounds the value of any other contingent plan by its linearized gain. Conditional expectations split that gain into the sum of the supported nodewise order gains, each nonpositive. This proves both support and intertemporal consistency in the stated class. Binding wealth floors can attach value to feasible continuations and require extra multipliers.

## 2. Smooth depth alone can leave the no-trade region with empty interior

Take one date, equally likely states, log utility, a two-sided order $h$ around zero with payoff $(h,-h)$ and cash cost $k h^2/2$ in both states, $k>0$. For an interior positive endowment $(w_1,w_2)$ the derivative at zero is $(1/w_1-1/w_2)/2$. Concavity makes zero optimal precisely on the line $w_1=w_2$. Thus smooth convex depth costs alone do not guarantee an open region of inaction.

If the cost instead includes a spread $\delta |h|$ with $0<\delta<1$, the two one-sided derivatives give the exact band

$$
|1/w_1-1/w_2|\le \delta(1/w_1+1/w_2).
$$

For a finite-tree interior plan, the corresponding node test uses the continuation prices above. This supplies a nontrivial region in the spread model. Its geometry with wealth floors and general state transitions remains a separate problem.

## 3. When independent blocks decouple

Let terminal wealth be an additive sum of independent block endowments and payoffs $G_j(h_j)$. Give each block its own feasible order set and let the sole common constraint be $\sum_j C_j(h_j)\le B$. Under CARA utility $-e^{-aW}$ with $a>0$, maximizing utility is equivalent to minimizing $\sum_j \log E e^{-aG_j(h_j)}$. For affine block payoffs and convex costs this is a convex program. Under attainment and a budget constraint qualification, each block minimizes its own summand plus $\lambda C_j$ for a common scalar multiplier $\lambda$. This proves the decoupling claim for these hypotheses by exact factorization of the Laplace transform.

Independence alone does not suffice for log utility. In one equally likely binary block give the bettor endowment $(4,1)$ and a free ticket with net payoff $(2,-1)$, with order $h\in[0,1/2]$. Add an independent background $Z$. With $Z=3$ the marginal log gain at zero is $(2/7-1/4)/2=1/56>0$. If $Z$ is equally likely to be zero or six, the same gain is $(2/4-1+2/10-1/7)/4<0$. Wealth is positive throughout. Concavity entails a funded order in the first case and zero in the second. Expected background wealth and the slack budget are identical.

## 4. Ordered-finish thresholds with a pre-existing book

For one horse let $j=1,\ldots,m$ be finish classes from best to worst. A unit ticket on the first $j$ classes costs $q_j$, with $0=q_0<q_1<\cdots<q_m=1$ and the last ticket representing cash. Write $d_j=q_j-q_{j-1}>0$. Allow arbitrary positive pre-existing wealth $e_\omega$ in each elementary state, including different endowments within a finish class. For budget $B>0$, the new payoff increments satisfy $y_1\ge\cdots\ge y_m\ge0$ and $\sum d_j y_j=B$. A ticket at boundary $j$ has units $y_j-y_{j+1}$, with $y_{m+1}=0$.

For fixed budget multiplier $\lambda>0$ start with singleton blocks. For each consecutive block $I$ choose $t_I=0$ if its derivative at zero is nonpositive. Otherwise take the unique positive root of

$$
\sum_{\omega:\,j(\omega)\in I}p_\omega U'(e_\omega+t_I)=\lambda\sum_{j\in I}d_j .
$$

Here all classes have positive mass and $U'$ is positive, continuous and strictly decreasing to zero. Merge adjacent blocks whose fitted levels increase and recompute the pooled root. Assign the final levels to their classes. Choose $\lambda$ to exhaust the budget, which is possible by continuity and the limits as $\lambda$ goes to zero and infinity.

For a fixed multiplier this pools a separable concave objective under decreasing order. To verify it, first allow block roots below zero by extending each block's individual derivative below zero continuously and strictly decreasing as its argument increases, unbounded as its argument tends to minus infinity. At a pooled root the sum of penalized derivatives is zero, and the sum on every proper prefix is nonpositive. The latter invariant holds on singletons and persists on merging a lower-root left block with a higher-root right block: the merged root lies between them, so left prefixes still have nonpositive sums and right suffixes have nonnegative sums. After pooling, replace negative fitted levels by zero. Their derivative sums only decrease. Every cumulative prefix derivative is now nonpositive, and it vanishes at every strictly positive downward jump. These are precisely the first-order conditions obtained by increasing one prefix ticket. This also justifies pooling with the levels clipped at zero (adjacent terminal zero blocks may be left separate). The ticket is funded exactly at a strict fitted drop. This extends the archived nested-chain example to a general endowment. Several horses with overlapping finish claims need additional conditions. [Fixed-dividend ordered-finish archive](../master-reference.md#sec-wps-algorithms)
