# Four conjectures on hedging an existing book

The [first pass](../hedging.md) describes the additive execution model and its examples. The following statements retain an exogenous finite tree with strictly positive branch probabilities. State-contingent wealth has one coordinate for each possible event outcome.

## H1. Binding floors and dynamic supporting prices

At node $v$ an order $h_v\in K_v$ adds the net vector $F_v(h_v)=A_vh_v-\kappa_v(h_v)$, where $K_v$ is convex and each component cost is convex and continuous. Floors constrain post-order wealth at specified nodes, componentwise. Assume an attained optimum, finite-dimensional relative Slater feasibility (one admissible plan in the relative interior of the order domain strictly satisfies the floor inequalities), and positive differentiable marginal terminal utilities. Terminal value is the expected weighted sum of the component utilities. Both objective and post-order wealth coordinates are concave in the entire contingent plan.

There are nonnegative vectors $\mu_v$ supported on binding floor coordinates. If $\pi_v$ is the probability of reaching $v$, normalize these Lagrange multipliers per unit of $\pi_v$. Let $b_l$ be the vector of weighted terminal marginal utilities at leaf $l$. Then

$$
s_v=E[b_l\mid v]+\sum_{u\,\text{at or below }v}(\pi_u/\pi_v)\mu_u.
$$

At an internal node $s_v-E[s_{\rm child}\mid v]=\mu_v$. At a leaf $s_l=b_l+\mu_l$. Each $s_v>0$ supports the executed order by maximizing $s_v\cdot F_v(h)$ on $K_v$. Binding floors can therefore introduce a downward drift in these positive supporting prices. Strict slack gives the martingale in the first pass.

To prove support, use the maximizing Lagrangian with the floor slacks added with nonnegative multipliers. Slater duality and complementary slackness make the plan a maximizer of that Lagrangian over the product of the order sets. Replacing one order by a short convex interpolation toward another increases the net vector by at least that fraction of the difference in net payoffs. First-order expansion of terminal utility and the descendant floor terms rules out any positive $s_v$-weighted difference. Conversely, for a feasible candidate, a family of such prices and complementary multipliers certifies optimality. The concave tangent bound on terminal utility and the exact sum of floor-slack changes bound every alternative Lagrangian gain above by the sum of the supported node gains. Their sum is nonpositive. This proof concerns hard floors on a finite tree, with exogenous transitions and order sets independent of wealth.

## H2. No trade on an entire tree

Suppose orders of either sign near zero are allowed in every coordinate, $F_v(0)=0$, and the candidate plan is to hold throughout. Let execution charge the same scalar cash cost in every wealth coordinate. Write it as a differentiable convex depth cost with derivative zero at zero, plus $\sum_j\delta_{vj}|h_j|$ with $\delta_{vj}\ge0$. If all floors are slack, compute $s_v=E[b_l\mid v]$ under the hold plan. Then holding at all nodes is optimal exactly when, at every node and for every order coordinate $j$,

$$
|(A_v^\top s_v)_j|\le\delta_{vj}\sum_i s_{vi}.
$$

These inequalities are the subgradient conditions for zero to maximize each concave supported order gain. H1 supplies necessity and sufficiency. As inequalities in terminal marginal-price vectors they define an intersection of half-spaces, so membership can be checked by one backward conditional-expectation pass. A log utility turns endowments into reciprocal coordinates before applying these linear inequalities. With binding floors and H1's qualification the same test uses the existence of nonnegative complementary floor multipliers in the price recursion, which is linear once the hold plan is specified. This characterizes complete inaction in this model. The boundaries between different partially funded policies with general transitions and order constraints remain open.

## H3. Mean-preserving independent background risk characterizes CARA

Suppose $g=U'$ is positive, strictly decreasing and twice continuously differentiable on $(0,\infty)$. In each equally likely two-state market with positive endowments $x,y$, a small long-only order pays $(a,-b)$, $a,b>0$. Compare entry with and without an independent symmetric background paying $\pm\epsilon$, for all $x,y$ and sufficiently small positive $\epsilon$. Universal preservation of the zero-versus-positive entry decision in these tests holds exactly for constant absolute risk aversion (CARA).

Indeed the cutoff $b/a$ is $g(x)/g(y)$ without background. With background replace each $g(t)$ by $[g(t+\epsilon)+g(t-\epsilon)]/2$. Strict concavity and feasibility near zero justify the derivative test, including zero marginal gain. Equality of the cutoffs for every $a,b$ and the second-order expansion imply $g''(x)/g(x)=g''(y)/g(y)$ for all $x,y$. Thus $g''=kg$. If $k<0$, a nonzero sinusoid cannot remain positive on the half-line. If $k=0$, an affine strictly decreasing function cannot stay positive there. For $k>0$ the coefficient of the increasing exponential must vanish to preserve positivity and decrease at infinity. Therefore $g(t)=B e^{-\sqrt{k}t}$ with $B>0$. Conversely an independent additive background with finite exponential moment multiplies marginal utilities by a single positive constant under CARA. The global positive wealth domain matters in this converse-to-invariance proof. Independence of blocks with interacting constraints still does not separate their decisions.

## H4. Thresholds for a branching laminar finish menu

Let a finite laminar family of finish claims form a rooted inclusion tree with cash at the root ($q_{\rm root}=1$). Children partition part of their parent. At each node let its shell contain the states in that node outside its children. Assume every shell has positive probability and the residual price $d_v=q_v-\sum_{u\,\text{child of }v}q_u$ is strictly positive. Positive endowment $e_i$ may vary arbitrarily within shells. Write $y_v$ for cumulative unit payoffs after buying all ancestors and $v$. Long-only orders mean $y_v\ge y_{\rm parent}$, starting from zero. The ticket units are their differences, while the total cost telescopes to $\sum_v d_v y_v$.

For budget multiplier $\lambda>0$ define $f_v(t)=\sum_{i\ {\rm in\ shell}\ v}p_i U(e_i+t)-\lambda d_vt$. Assume continuous strictly decreasing positive marginal utility tending to zero. Compute from leaves toward the root

$$
B_v(t)=f_v(t)+\sum_{u\ {\rm child}} F_u(t),\qquad
z_v=\arg\max_{t\ge0} B_v(t),\qquad
F_v(t)=B_v(\max(t,z_v)).
$$

Here $F_v(t)$ is the optimum subtree value given inherited lower bound $t$. It is concave, nonincreasing, constant up to $z_v$ and equal to $B_v$ above it. Induction proves the formulas: once the node sets its own level, each child receives that level as a lower bound. Positive shell mass makes $B_v$ strictly concave, and $d_v>0$ ensures its tail decreases. Scalar roots or the endpoint zero determine each threshold. Recover the optimum from the root downward by $y_v=\max(y_{\rm parent},z_v)$. Choose $\lambda$ so that the total price is the budget. Such a multiplier exists for each positive budget by concave budget duality with a strictly feasible zero-cost order and strictly increasing utility. An order is positive exactly where its threshold exceeds the inherited level. This covers branching menus with unequal existing wealth. General crossing claims for several horses need different conditions.
