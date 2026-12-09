# How much does each simultaneous single shrink?

Working derivation from the October 22, 2026 parlay reassessment. It extends the fixed-support, small-edge calculation in the [parlay preprint](https://arxiv.org/abs/2603.26620v1) using the support identity in the [independent-events preprint](https://arxiv.org/abs/2603.24064v1).

## Exact contraction

Consider independent finite events. In event $j$, outcome $i$ has positive probability $p_{ji}$ and positive state price $q_{ji}$. One unit of stake pays $1/q_{ji}$ if the outcome occurs and zero otherwise. Each event has strict overround, $\sum_i q_{ji}>1$. Allocate a unit budget to cash and nonnegative singles to maximize expected log wealth. Write $s^0_{ji}$ and $c_j$ for isolated optimal stakes and cash, and $s_{ji}$ and $c$ for simultaneous optimal stakes and cash.

Each event has an unfunded outcome. Otherwise a sufficiently small constant payoff in that event could be replaced with cash at a strictly lower cost. Full product support then implies $c>0$, since the all-unfunded outcome would otherwise have zero wealth. Write

$$
B_j=c+\sum_{k\ne j}s_{k,I_k}/q_{k,I_k},\qquad H(z)=\mathbb E[(B_j+z)^{-1}],\qquad \Phi(z)=1/H(z).
$$

The budget multiplier is one. Indeed, weighting the stationarity conditions by each funded position and summing gives $\mathbb E[W/W]=1$. Cash stationarity gives $\mathbb E[1/W]=1$. Independence gives $p_{ji}H(z_i)=q_{ji}$ for funded outcomes, where $z_i=s_{ji}/q_{ji}$. For unfunded outcomes $p_{ji}H(0)\le q_{ji}$. With $A$ the funded set and $U$ its nonempty complement, cash stationarity becomes $1=q_j(A)+p_j(U)H(0)$. Thus $1/H(0)=p_j(U)/(1-q_j(A))$. The strict decrease of $H$ makes $A$ precisely the outcomes above this threshold in $p_{ji}/q_{ji}$. The isolated cash and stakes therefore satisfy $c_j=\Phi(0)$ and $s^0_{ji}=(p_{ji}-c_jq_{ji})_{+}$.

For each funded outcome, $\Phi(z_i)=p_{ji}/q_{ji}$. Differentiating and integrating gives

$$
\Phi'(z)=1+\frac{\mathrm{Var}((B_j+z)^{-1})}{H(z)^2},\qquad
s^0_{ji}-s_{ji}=q_{ji}\int_0^{z_i}\frac{\mathrm{Var}((B_j+t)^{-1})}{H(t)^2}\,dt.
$$

Hence every stake contracts weakly. Every positive stake contracts strictly when the background payoff $B_j$ is nonconstant. This conclusion holds at arbitrary edges under the stated model.

There is also an ordering *within* an event. Write $m_k=\mathbb E[(B_j+z)^{-k}]$. Then $\Phi''=2(m_2^2-m_1m_3)/m_1^3\le0$ by Cauchy–Schwarz. Consequently $g(d)=\Phi^{-1}(c_j+d)$ is convex with $g(0)=0$. On funded outcomes the ratio $s_{ji}/s^0_{ji}=g(d)/d$ is nondecreasing in $d=p_{ji}/q_{ji}-c_j$. After normalization to unit mass, the simultaneous stake distribution dominates the isolated one in likelihood-ratio order on the funded outcomes. The ordering is strict between distinct funded ratios if the background is nonconstant.

## Shadow marginals and the price of excluding parlays

Let $P$ be the product probability law, $F_j(i)=\max(c_j,p_{ji}/q_{ji})$ the isolated wealth, and $h_j(i)=p_{ji}/F_j(i)$. Isolated cash stationarity normalizes $h_j$. Set $Q_0=\bigotimes_j h_j$. For the optimal singles wealth $W$, the law $Q=P/W$ normalizes by simultaneous cash stationarity. Its marginal at $i$ in event $j$ is $p_{ji}H(z_i)$, equal to $q_{ji}$ on the funded set and $p_{ji}/c_j$ elsewhere. Thus $Q$ and $Q_0$ have the same marginals.

For any coupling $L$ of those marginals, each unit of stake has expected payout at most one under $L$, so $\mathbb E_L W'\le1$ for every feasible singles wealth $W'$. Jensen's inequality gives $\mathbb E_P\log W'\le D(P\Vert L)$ for positive $L$ (a zero mass makes the right side infinite). Equality holds at $W$ and $Q$. This identifies the minimizing coupling. Under $Q_0$, every funded single pays its price exactly, so $R=Q_0 W$ is also a probability law. The full multiplicative parlay menu attains wealth $\prod_j F_j=P/Q_0$. Its expected log-growth advantage over singles is therefore exactly $D(P\Vert R)$.

## A rational example

Take two identical independent events, each with probabilities $(2/3,1/3)$ and prices $(1/2,2/3)$. In isolation each puts $1/3$ on its first outcome. Simultaneously each puts $3/10$ there and the portfolio retains $2/5$ cash. In product order (win–win, win–lose, lose–win, lose–lose), wealth is $(8/5,1,1,2/5)$. Dividing the product probabilities by wealth gives $(5/18,2/9,2/9,5/18)$. Both marginals are $(1/2,1/2)$, which prices the funded outcomes exactly and satisfies the inactive inequalities. These first-order conditions certify optimality by concavity.

### A December comparison with unequal odds

In the December 6 example the two independent win probabilities are $3/4$ and $3/5$, with decimal odds $3/2$ and $2$ on wins. The isolated stakes are $1/4$ and $1/5$. With only these two win tickets and cash, let $a,b$ be the stakes. The four wealths are $1+a/2+b$, $1+a/2-b$, $1-a+b$ and $1-a-b$, with probabilities $9/20$, $3/10$, $3/20$ and $1/10$. Setting the two derivatives of expected log wealth to zero gives approximately $a=0.23902804$, $b=0.19321318$. The negative Hessian is a positive weighted sum of outer products of the payoff vectors, which span the plane. Thus the interior solution is the unique optimum.

With the two-leg parlay at multiplicative odds, allocate $3/5$ to cash, $1/5$ to A alone, $3/20$ to B alone and $1/20$ to the parlay. The expected log growth is approximately 0.03655227 against 0.03584070 for singles. The difference of 0.00071157 per round is specific to these inputs.

## Boundary correction for the v1 parlay paper

Proposition 2.1 permits positive optimal cash. Its displayed range must allow $c=1$ for no trade, and its inactive inequality must allow equality at a threshold tie. For example, $p=(1/2,1/2)$ and $q=(1/2,3/4)$ have the all-cash optimum and a tie on the first outcome. In an exactly fair market, uniqueness of optimal *wealth* also permits multiple portfolios representing that wealth. The archived source retains the original statement. [Proposition and proof](../papers/2603.26620-parlays-whitrow/arxiv-v1/optimal_parlay_whitrow_revised.tex)
