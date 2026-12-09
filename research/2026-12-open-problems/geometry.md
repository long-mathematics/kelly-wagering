# Signed feasible sets, crossing claims and algebraic degree

Working proofs, December 2026. Here Q numbers refer to the [register](../../docs/OPEN_PROBLEMS.md). The signed result below uses the archive's nonnegative-base theorem as a lemma. The algebraic-degree calculation applies a published theorem on hyperplane arrangements.

## Q10 and literature question 8. Signed sets with variable scales and zero shifts

Let $K$ be a nonempty compact convex subset of $\mathbb R^n$. For every vector $a>0$, ask for one $x^a\in K$ that minimizes $\sum_i a_i\phi(x_i/a_i)$ for **every** continuous convex $\phi:\mathbb R\to\mathbb R$. The minimizer may depend on $a$. This is the all-convex, real-valued, zero-shift question in the register. The related paper also discusses other classes of objectives and discrete sets. [Schoot Uiterkamp, §7](https://arxiv.org/abs/2201.06596)

**Characterization.** First require that $\sum_i x_i$ be constant on $K$. Set $C=\arg\min_{x\in K}\sum_i |x_i|$. Let $P$ be the coordinates positive somewhere on $C$ and $N$ those negative somewhere on $C$. These sets are disjoint. All other coordinates vanish on $C$. In the coordinates $(u,v)=(x_P,-x_N)$ the common-minimizer property holds if and only if both conditions below hold.

1. $C$ is a Cartesian product $B_+\times B_-$ of two nonnegative polymatroid bases, with the remaining coordinates fixed at zero.
2. For every $y\in K$, some $u\in B_+$ and $v\in B_-$ obey $u_i\le (y_i)_+$ on $P$ and $v_i\le(-y_i)_+$ on $N$. The vectors in this comparison can depend on $y$.

A nonnegative polymatroid base on a coordinate set $E$ consists of the nonnegative $z$ satisfying $z(S)\le r(S)$ for every subset and $z(E)=r(E)$, where $r$ is normalized, nondecreasing and submodular. An empty coordinate block has the unique empty base point.

**Why the product is necessary.** Applying both affine objectives $t$ and $-t$ forces constant total. Applying $|t|$ places every common minimizer in $C$. Two points of $C$ with opposite nonzero signs in one coordinate would have a midpoint with strictly smaller absolute sum. Consequently $P,N$ are disjoint, and the positive and negative block totals are each constant on $C$ (their sum and difference are constant).

Fix any positive scales. For $h\ge0$, the objectives $(t-h)_+$ see only $P$ on $C$, and $(-t-h)_+$ see only $N$. A common minimizer thus minimizes all upper-hinge objectives on each projected nonnegative block. Constant block total takes care of affine terms. On any bounded interval a continuous convex function is a uniform limit of convex piecewise-linear functions, each an affine term plus nonnegative multiples of hinges. The two projections consequently satisfy the all-convex common-minimizer property for all positive scales. By the [nonnegative theorem MJ-2, §22.2](../master-reference.md#sec-majorization), each projection is a base.

Take any strictly positive $u,v$ in the respective projections and choose $a_P=u$, $a_N=v$. Use the two one-sided squares $(t_+)^2$ and $((-t)_+)^2$. Within each projection the corresponding vector uniquely minimizes the weighted quadratic, by equality in Jensen's inequality and the fixed block total. The common optimizer therefore realizes that *pair* on $C$. Each projection contains a point strictly positive on its retained coordinates by averaging finitely many witnesses. Mixing with such a point and taking limits extends the product conclusion to coordinates on the boundary.

**Why the box condition is necessary.** For $S\subseteq P$ set $a_i=\epsilon$ on $S$, and choose all other scales larger than every coordinate magnitude on $K$. Apply $\phi(t)=(t-1)_+$. Its value converges uniformly to $\sum_{i\in S}(x_i)_+$ with error at most $|S|\epsilon$. Each common minimizer is in $C$, so for every $y\in K$,

$$
\sum_{i\in S}(y_i)_+\ \ge\ \min_{u\in B_+}u(S).
$$

Apply $(-t-1)_+$ in the same way on $N$. For a base of rank $r$, its minimum on $S$ is $r(E)-r(E\setminus S)$, by putting the complement first in the greedy order. A box $0\le z\le b$ meets the base precisely when $b(S)\ge r(E)-r(E\setminus S)$ for every $S$. To see sufficiency, maximize total mass in the box intersected with the polymatroid. Every coordinate below its box cap must lie in a tight rank set, or it could increase. Tight sets are closed under union. On their union $D$ the mass is $r(D)$, and outside $D$ the mass equals the box caps. The subset inequality on $E\setminus D$ gives total mass at least $r(E)$, as required. This proves condition 2.

**Sufficiency.** At given scales choose a common minimizer independently in each base by MJ-2, and join the pair in $C$. For any $y\in K$, use its box witnesses from condition 2. Every positive hinge of the joined vector is no larger than the same hinge at the positive witness, hence no larger than the full hinge at $y$. Negative hinges obey the same chain using the negative witness. All totals on $K$ agree. Positive and negative hinges with nonnegative thresholds, together with affine functions, generate convex piecewise-linear functions on any bounded interval (use $(t-h)_+=t-h+(h-t)_+$ for $h<0$). Approximation gives every continuous convex objective. This proves the characterization.

**Examples.** If $K$ has positive total $s$ and contains the whole simplex of nonnegative vectors with total $s$, then $C$ is that simplex. Every $y\in K$ has positive part of mass at least $s$, which supplies the box witness. This includes the archive's signed disk. For a failure of the box test take the segment in three dimensions from $x=(1/2,1/2,0)$ to $y=(0,2,-1)$. The total is one and the absolute sum increases strictly from $x$ towards $y$. Its core is the singleton $x$, a product of bases. Yet $y$ has zero positive mass in coordinate one, so the box cannot dominate $x$. See the [exact checks](verify_geometry.py).

## Q2, Q3 extensions and Q11. A crossing family with a fast exact solution

Offer cash and a unit digital on every nonempty subset of $n$ states. The cost of a digital on $k$ states is $g(k)$. Assume $g(0)=0$, $g(n)=1$, $g(1)>0$ and successive increments are nonnegative and nonincreasing. This is an implicitly specified market with only $n$ price inputs. Its shadow polytope has subset bounds $s(S)\le g(|S|)$. The extension is specifically for this symmetric price schedule.

Sort positive probabilities $p_i$ in decreasing order, and form $P_k=\sum_{i\le k}p_i$. Take the upper concave hull of the points $(g(k),P_k)$, including $(0,0)$. Repeated abscissae retain the highest ordinate. Equivalently, starting at index $l$, choose the last endpoint $r$ of largest slope $(P_r-P_l)/(g(r)-g(l))$ among indices with positive denominator. A flat tail in $g$ ends at $n$ and is absorbed in the final block. Assign each state in a block its slope $w_i=w$ and set $s_i=p_i/w$.

The block slopes decrease. The hull bounds each intermediate cumulative probability, so every prefix of $s$ has mass at most $g(k)$, with equality at block ends. Within each block the $s_i$ decrease. At a block boundary $k$, the last mass of the preceding block is at least $g(k)-g(k-1)$; the first of the next is at most $g(k+1)-g(k)$. Hence $s$ is globally decreasing and *all* subset bounds hold. Its mass is one. Buy cash $w_n$ and buy the prefix ticket of size $k$ in units $w_k-w_{k+1}$ whenever there is a drop. The resulting wealth is $w$. Its cash-plus-ticket cost equals $s\cdot w=1$ by tightness at those prefixes. The identity $p_i/w_i=s_i$ certifies log optimality by concavity.

The upper level sets are single tight prefix tickets. In particular for power utility of relative risk aversion $\gamma>0$, replace $w_i$ by $w_i^{1/\gamma}$ and divide by $\sum_i s_i w_i^{1/\gamma}$. The ordering and replication still hold, and the marginal-utility prices are proportional to $s$. Sorting costs $O(n\log n)$ comparisons, building the monotone hull and the first allocation costs $O(n)$ after sorting, and each additional power utility costs a linear pass and $n$ power evaluations in the real-arithmetic model. The price-schedule hypotheses take $O(n)$ to check. An explicitly listed exponential menu has a different input cost. A general bounded-treewidth algorithm, recognition for arbitrary nonlaminar prices, and a uniform speed comparison outside this class remain open.

**Product beliefs alone do not imply universal shadow prices.** In the [two-independent-event rational example](../independent-singles.md), log wealth on the four product states is $(8/5,1,1,2/5)$ in win-win to lose-lose order. All feasible singles wealths obey the rectangular identity $W_{11}+W_{00}=W_{10}+W_{01}$. If the same normalized shadow supported CRRA with $\gamma=2$, its positive wealth would be proportional to the componentwise square root of log wealth. But $\sqrt{8/5}+\sqrt{2/5}<2$ by strict concavity. Thus even at one full-support product belief a crossing singles menu can fail shadow universality. Funded tickets and normalized shadow prices are distinct objects. Classification for all product beliefs at specified quotes remains open.

## Q4. Degree for a specified active family

Fix a positive-dimensional face of portfolios, remove redundant allocation directions, and use $d$ affine coordinates $z$ for its **wealth**. Let $L_i(z)$ be the affine state-wealth functions. Delete nonzero constants and coalesce proportional functions by adding their probability weights. Let $\mathcal A$ be the resulting real arrangement $L_i=0$. Assume its normals span dimension $d$, a strictly feasible log optimum lies in the relative interior of the specified face on an open parameter region, and the physical weights are generic in the unrestricted probability simplex. The first-order equations there are $\sum_i p_i \nabla L_i/L_i=0$.

The generic number of isolated complex solutions away from zero wealth, with the full wealth vector as unknown, is

$$
D=(-1)^d\chi_{\mathcal A}(1).
$$

Here $\chi_{\mathcal A}$ is the characteristic polynomial of the affine intersection poset. This is the arrangement master-function theorem. For a real essential arrangement the answer is also the number of bounded chambers. One can obtain the polynomial from the intersection poset by Möbius inversion. For generic quotes use the generic intersection pattern of the specified family; a price specialization can change it. [Huh, introduction and Theorem 1](https://arxiv.org/abs/1207.0553)

Why does this count give the field degree of the **joint** generic solution? Off the arrangement, for fixed $z$, the critical equations are $d$ linear equations of rank $d$ in the unnormalized masses, since rescaling each normal by $1/L_i(z)$ preserves rank. Their kernel is a vector bundle over the irreducible arrangement complement. Its projectivization is irreducible, and restricting to the chart where the masses sum to one preserves irreducibility. The incidence map to the weights is generically finite of degree $D$ when $D>0$. Its function field then has that degree. A single named coordinate can have smaller degree. The same argument over the generic quote field applies after restricting to the open price region with fixed combinatorics. It does not compute degrees under arbitrary dependencies among the probability parameters or at an active-face transition.

For two crossing tickets with all four binary membership patterns and cash, the four lines $1+(i-q_1)z_1+(j-q_2)z_2=0$ are in general position when the price point avoids the lines through two square vertices. No three are concurrent, since any three vertices are affinely independent. Four generic lines have three bounded regions. At $q_1=q_2=1/2$ there are two pairs of parallels and one bounded region. The [archived cubic and even-money formulas](../master-reference.md#sec-special) realize both behaviors. This answers the generic-degree computation on a specified nondegenerate face using a classical invariant.
