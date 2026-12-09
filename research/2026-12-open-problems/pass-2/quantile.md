# Quantile optimization, exact floor risk, and Hayes's game

## Exact optimum at Hayes's starting fortune

Let P give heads probability 2/3 and let Q give heads probability 1/3. At fortune x, a stake b pays +2b or −b. The bankroll is a nonnegative martingale under Q. For any admissible strategy stopping when it reaches one, bounded-time stopping gives Q(τ≤t)≤x. Write $L_t$ for the number of heads minus the number of tails through time t. Summing over the disjoint stopping prefixes gives

$$
E_P[2^{-L_\tau}\mathbf{1}_{\{\tau<\infty\}}]=Q(\tau<\infty)\le x.
$$

The same argument conditions on any independent randomization of the bettor. If the expected hitting time is finite, the bounded coin increments give Wald's identity $E_P τ=3 E_P L_τ$. The lower bound is automatic if the mean time is infinite.

For each integer k and each integer l, the line through the points at l=k,k+1 gives

$$
l≥ k+2-2^{k+1}2^{-l}.
$$

This follows from strict convexity of the function −log₂ u and the absence of any value of $2^{-l}$ strictly between the consecutive knots. Equality occurs exactly at the two knots. Hence at $2^{-(k+1)}≤x≤2^{-k}$,

$$
T(x)≥3(k+2-2^{k+1}x).
$$

Equality for a policy of finite mean requires and suffices that Q(τ<∞)=x and $L_τ∈\{k,k+1\}$ almost surely under P.

**At x=7/18 take k=1. The lower bound is 13/3.** Hayes exhibited the first stake 5/36, reaching 2/3 on heads and 1/4 on tails. Using Hayes's exact continuation values 2 and 6 gives 13/3. Thus 5/36 is an optimal first stake, and the price of the 14/3 threshold strategy in Hayes's comparison is exactly 14/13. This proves optimality of the previously known upper-bound policy. [Hayes, Lemmas 3.1–3.6](https://arxiv.org/pdf/1112.0829)

**Uniqueness at 7/18.** Equality forces $L_\tau\in\{1,2\}$ almost surely and $Q(\tau<\infty)=x$. At every surviving prefix $e$ at depth $m$, conditional hitting probability under $Q$ is at most current wealth $x_e$. Partitioning at time $m$ and using $E_Q W_{m\wedge\tau}=x$ forces equality at every such prefix, since stopped wealth is at least one. If its net head count is $l$, changing measure on the subsequent stopping prefixes gives

$$
x_e=E_P[2^{l-L_\tau}\mid e]\in[2^{l-2},2^{l-1}].
$$

In particular first-tail wealth is between $1/8$ and $1/4$, so first-head wealth $x_H=7/6-2x_T$ is between $2/3$ and $11/12$. Hayes’s Lemma 3.3 forces a wager to the target from $x_H$. The head-tail prefix then has wealth $(3x_H-1)/2$ and count zero, which bounds this wealth by $1/2$. Hence $x_H=2/3$ and the unique first stake is $5/36$. Tails gives $1/4$, and a head followed by a tail gives $1/2$. The unique dyadic policies in Hayes’s Lemma 3.1 and the target wager at $2/3$ determine all remaining pre-target actions, up to null events. Conditioning on an independent strategy seed gives the same conclusion for randomized policies. [Hayes, Lemmas 3.1 and 3.3](https://arxiv.org/pdf/1112.0829)

### Sharp worst starting fortune for the threshold one-half

Write H for the hitting time in expectation when the bettor uses Kelly below 1/2 and bets just enough to reach the target from 1/2 or above. Then

$$
\sup_{0<x<1} H(x)/T(x)=3/2 .
$$

Use the supersolution U(1)=0 and $U(x)=3\log_2(1/x)+3/2$ below 1. Below 1/2 the Kelly step satisfies the time recursion for U exactly. At $1/2≤x<1$ the required inequality $U(x)≥1+U((3x-1)/2)/3$ follows from $2x^3≤3x-1$, since $(x-1)(2x^2+2x-1)≤0$. Iterating up to bounded horizons and using U≥0 gives H≤U. The likelihood lower bound and Jensen give $T(x)≥3\log_2(1/x)$. This yields H/T≤3/2 for $x≤1/2$. Above 1/2, Hayes proves the target bet optimal. Its only nonabsorbing branch maps x to $(3x-1)/2$, reaching the lower half after finitely many consecutive losses. Applying the two time recursions backwards preserves H≤(3/2)T. [Hayes, Lemma 3.3](https://arxiv.org/pdf/1112.0829)

For sharpness, H(y) tends to 3/2 as y approaches 1 from below, by the bound U and the waiting time for the first head. With $1/4<x<1/2$, the threshold strategy first doubles in mean time 3, so H(x)=3+H(2x) tends to 9/2 as x increases to 1/2. Meanwhile T(x) tends to 3. To see the upper limit, start at $1/2-ε$. After j consecutive losses aim for the ideal winning fortune $2^{-j}$. The losing fortune after j losses is $2^{-(j+1)}-(3/2)^j ε$. Fix m and take ε small enough that this is at least half the ideal fortune for j≤m. All prescribed wagers up to loss m are affordable (the displayed *next* losing fortune is positive). On the first win continue optimally from the exact dyadic fortune. After m losses switch to Kelly, whose remaining expected time is at most 3(m+2), at most three more than at the ideal fortune. The policy's expected cost is at most $3+3·3^{-m}$. Monotonicity gives the lower bound of 3. Let m increase.

Consequently the best allowable threshold has worst-start price at most 3/2 in this game. The sharp price when the threshold may be optimized remains open.

## Exact infinite-horizon floor risk can remove an ordinary Kelly ticket

Repeat a constant portfolio with cash c and stakes x_i≥0 summing with cash to one. The wealth in state i is $c+x_i/q_i$. Take $p=(4/5,1/10,1/10)$, $q=(1/3,1/4,3/5)$, initial wealth one, floor $a=1/2$, and budget $β=1/16$ on *ever going strictly below* the floor. Every feasible wealth has $W_i≥1/2$, since each first-round outcome has probability greater than β.

First maximize expected log subject only to this necessary one-period lower bound. Any optimum leaves a ticket unfunded. Otherwise remove a sufficiently small common payout from every ticket and reinvest all proceeds in cash. Since Σq_i>1, all wealths strictly increase. At any optimum minimum wealth then equals cash, so we may impose c≥1/2. The point c=x₁=1/2, x₂=x₃=0 gives W=(2,1/2,1/2). The derivatives for cash and the three tickets are respectively (4/5,6/5,4/5,1/3). The supporting tangent strictly favors ticket 1 for the entire budget remaining after the cash floor. This proves uniqueness in the relaxation.

The portfolio's base-two log wealth walks up one with probability 4/5 and down one with probability 1/5. At the first strict crossing it reaches −2. The martingale $4^{-S_t}$, stopped at that crossing, is bounded by 16 and tends to zero on noncrossing paths by the law of large numbers. Therefore the infinite-horizon crossing probability is 1/16 exactly. The relaxation's optimizer solves the exact problem, attaining $(3/5)\log 2$.

For ordinary Kelly the prefix cutoff $p_3/(1-q_1-q_2)=6/25$ lies strictly between $p_2/q_2=2/5$ and $p_3/q_3=1/6$, below $p_1/q_1$. The archive's moment support theorem consequently funds both tickets 1 and 2 at the calibrated exponent $\log β/\log a=4$. At that optimizer c=W₃≥(1/10)^{1/4}>14/25. The supporting tangent gives a per-round log-growth advantage for the exact optimum greater than $(6/5-4/5)(14/25-1/2)=3/125$ nats. This resolves support transfer negatively even for an infinite horizon and a binding exact risk budget. [Moment support theorem](https://arxiv.org/abs/2604.11577) · [Busseti, Ryu and Boyd](https://web.stanford.edu/~boyd/papers/kelly.html)

### Finite certificates for a general constant portfolio

For a compact payoff set and a finite iid alphabet, the optimum with a strict crossing budget through N rounds decreases to the infinite-horizon optimum as N increases, provided the feasible set includes cash and wealth is nonnegative. Each finite-horizon crossing probability is lower semicontinuous in wealth. Indeed each bad path is defined by a strict inequality in a prefix product. The feasible sets are nested compact sets and their intersection is the exact infinite-horizon feasible set. Upper semicontinuity of expected log (with log zero equal to minus infinity for positive-probability states) and compactness identify the limit of optimal values. For rational polytopes, rational p, a, β the finite optimizations are exact semialgebraic problems. Enumerate candidate sets of bad prefix-count vectors, compute their union probability by a count-state recursion absorbing at the first bad label, and impose product≥a at every label outside the chosen set. Retain sets whose union probability is at most β. Clearing denominators in expected log gives a monomial objective. This enumeration is finite and can be costly.

A fixed positive candidate W with $ρ=E W^{-r}<1$, $r>0$, has a certified tail error at most $a^rρ^N$ beyond its computed N-round risk. Conditional on survival and accumulated log wealth S_N, Ville's inequality bounds future crossing by $a^r e^{-r S_N}$. Integrate on survival and then remove that indicator for the bound. This gives an explicit lower-bound portfolio certificate whenever its computed risk plus the tail bound is at most β. Convergence of optimal upper bounds alone gives no uniform rate or a lower-bound stopping rule at a binding budget.

## Quantile optimization by branching on a small infeasible system

Let K be a compact convex set of feasible nonnegative one-period wealth vectors with affine dimension d. Coordinates may be zero. For the count outcomes i of a horizon let g_i be the terminal geometric mean (positive-count coordinates only) and w_i>0 its probability. The g_i are continuous and concave on K. Write M for the number of count outcomes. The upper confidence-α quantile is the highest level reached on mass at least α. The procedure below applies to cash-inclusive and simultaneous-bet convex payoff polytopes. Geometric optimization with a limited number of violations has a classical basis-removal theory. Here the budget is multinomial probability mass. [Matoušek](https://doi.org/10.1007/BF02570713)

At a node, a set D of outcomes is allowed to fail, with total mass ≤1−α. The remaining set R is nonempty. Compute $v_R=\max_{W∈K}\min_{i∈R} g_i(W)$, record its value and an attaining W, and find an inclusion-minimal B inside R with $v_B=v_R$. One deterministic implementation starts with R and deletes each constraint whose removal preserves the value. Use value +∞ for the empty collection in this deletion test. Any constraint that fails a deletion test stays indispensable as the survivors shrink. The strict superlevel sets $\{W∈K:g_i(W)>v_R\}$ have empty intersection on B. Removing any member restores a common point of strict improvement. Helly's theorem in the affine hull gives $|B|≤d+1$.

Branch by adding one member of B to D whenever the new total mass is affordable. Start with empty D, cache repeated deletion sets, and take the largest recorded value. Every recorded wealth attains its guaranteed level on enough mass. Conversely an optimal W★ with strictly larger value than a node has $g_i(W^*)≤v_R$ for at least one member i of B. Starting from the root and following a member actually below the optimal level can only spend the mass of failing outcomes under W★. Thus an affordable branch always continues until its node value reaches the optimum. Ties at the quantile remain in the passing set. The procedure terminates because each child drops a new outcome; it requires no ordering chamber enumeration.

A data-dependent depth bound K₀ is the largest number of smallest masses whose sum is at most 1−α (zero if the smallest is unaffordable). Before caching there are at most $\sum_{j=0}^{K₀}(d+1)^j$ nodes. A second bound after caching is the number of affordable deletion sets; only nodes reached from a computed certificate are visited. At most M+1 max–min calls per visited node suffice, and each call is a convex optimization. Rational affine wealth polytopes and rational input admit exact comparisons by raising the geometric means to the fixed horizon power and solving real polynomial inequalities. These are search-tree and oracle-call bounds. Total bit complexity sensitive solely to relevant chambers, or a uniformly cheap per-node exact solver, remains open.

## A fixed market with two different phase-zero subsequences

Use the October correction note's notation for the optimized log quantile per round $V_n$, centered Kelly log-score sum $S_n$, lattice quantile $b_n$, fractional mass $\theta_n$, normal quantile $z=\Phi^{-1}(1-\alpha)$, and mean log score $\mu$. The residual in question is

$$
A_n=nV_n-n\mu-b_n-z^2/2 .
$$

For one fixed three-state market there is a single confidence $\alpha$ such that $\theta_n\to0$ along two subsequences, with $A_n\to d/2$ on one and $\liminf A_n\ge3d/4$ on the other. Thus the limiting phase alone cannot determine the coefficient. [October correction note, §§8–11](../../october-22/quantile-correction/proof_note.md)

Fix $d>0$, $0<r<1/2$, $p=(r/2,(1-r)/2,1/2)$, and $q=(p_1,p_2,e^{-d}/2)$ in the fully invested model. The Kelly log scores are $(0,0,d)$, with $\mu=\sigma=d/2$. The number $J$ of state-3 occurrences has law $\mathrm{Bin}(n,1/2)$, $S_n=d(J-n/2)$, and $b_n=d(k-n/2)$ for the upper $\alpha$-quantile count $k$. Let $\pi_{n,k}=\Pr(J=k)$. On the exceptional subsequence we arrange

$$
0<\alpha-\Pr(J\ge k+1)<\pi_{n,k}r^{n-k}.
$$

Here the right side is the unconditional mass of the outcome counts $J=k$ with every other outcome in state 1. To choose a fixed $\alpha$, start with a closed interval strictly inside $(1/4,2/5)$ with nonempty interior. Inside each current interval choose a successor interval just above a binomial upper tail $t=\Pr(J\ge k+1)$ at a larger horizon, with both new endpoints strictly between $t$ and $t+\pi_{n,k}r^{n-k}$. This is possible at arbitrarily large horizons since consecutive binomial tails are spaced by at most $O(n^{-1/2})$ and cover $[0,1]$. Take any point of the nested intersection. At these horizons $k=n/2+O(\sqrt n)$ by the fixed-confidence binomial quantile estimate, and $0<\theta_n<r^{n-k}\to0$.

Set $v=(2(1-r)d,-2rd,0)$, $\ell=(-d/2,-d/2,d/2)$, and tilt the ordinary Kelly wealth by

$$
W_i=(p_i/q_i)\,e^{u_i}/Z,\qquad
u_i=z\ell_i/(\sigma\sqrt n)+v_i/n,\qquad Z=\sum_i p_i e^{u_i}.
$$

The tilt preserves the budget. Both components are centered, and $n\log Z=z^2/2+o(1)$ by Taylor expansion. At $J=k$, the all-state-1 split has additional transverse score $(n-k)v_1/n=(1-r)d+o(1)$. For $J=j\ge k+1$, the least score uses only state 2 outside state 3. That least score increases with $j$ for large $n$ because its step tends to $d$. At $j=k+1$ the score relative to the unperturbed $k$-layer has transverse and layer gain $d+(n-k-1)v_2/n=(1-r)d+o(1)$. In both comparisons the radial term relative to $n\mu+b_n$ tends to $z^2$ because $b_n/(\sigma\sqrt n)\to z$. The upper layers plus the one extreme split have mass exceeding $\alpha$. Subtracting $n\log Z$ proves $\liminf A_n\ge (1-r)d$ on this subsequence. Taking $r=1/4$ gives the stated example. Letting $r$ decrease across fixed markets shows the existing upper bound $d$ cannot be lowered uniformly.

For the *same* fixed $\alpha$, every interior phase is a subsequential limit. On even horizons $n=2m$ the October continuity correction (25), with third cumulant zero, gives

$$
\theta_{2m}=(k-m)-z\sqrt{m/2}+1/2+o(1).
$$

The positive sequence $z\sqrt{m/2}$ is unbounded with consecutive gaps tending to zero. Its fractional parts approach any prescribed interior point of the circle infinitely often, by taking the first crossing of successive integer translates. Since $\theta_n\in(0,1]$, any prescribed interior phase follows by taking the corresponding residues in this display. For each integer $j\ge3$, apply the interior theorem on a subsequence with $\theta_n\to1/j$. It gives $A_n\to K_d(1/j)$. In the wrapped-normal formula $0\le K_d(\theta)\le d/2$ for $0<\theta<1/2$. For every fixed transverse radius $\tau>0$, its quantile $Y_{d,\theta}(\tau)\to d/2$ as $\theta\downarrow0$, so $\liminf K_d(\theta)\ge d/2-\tau^2/2$. Sending $\tau$ to zero gives $K_d(1/j)\to d/2$. Choose one successively larger horizon from each interior subsequence with phase and value within $1/j$ of their limits. This proves the second accumulation value.

The exceptional example gives a lower bound on the larger subsequence. The exact coefficient as a function of the rate of phase decay and the conditional tail geometry remains open. Selection of directions modulo symmetries and higher-order errors for fixed nonlattice laws also remain open.

## Uniqueness of the transverse maximizing radius at every span

Fix a span $d>0$ and $0<\theta<1/2$. On the circle of circumference $d$, let $f(t,y)$ be the density of a wrapped $N(0,t)$ at $y$ and let $Y(t)$ satisfy $\int_0^{Y(t)} f(t,y)\,dy=1/2-\theta$. This is the October note's $Y_{d,\theta}(\sqrt t)$. In particular $0<Y(t)<d/2$. We prove that $Y(t)-t/2$ is strictly concave for $t>0$, so the positive maximizing radius is unique.

Write $A(t,y)=-\partial_y\log f(t,y)$ for $0<y<d/2$. Put $h=2\pi/d$ and $u=hy$. The logarithmic derivative of Jacobi's theta product gives

$$
A(t,y)=h\sin u\sum_{j\ge1}
\frac{1}{\cosh((2j-1)h^2t/2)+\cos u}.
$$

Indeed the nome of the circular heat kernel is $\exp(-h^2t/2)$. Every term is positive and has strictly negative time derivative; on compact positive time intervals these derivatives converge locally uniformly by exponential decay. Hence $A>0$ and $A_t<0$ throughout the open half-circle. [NIST DLMF, Eq. 20.5.12](https://dlmf.nist.gov/20.5.E12)

The heat-kernel logarithmic derivative is the classical Hopf–Cole transformation. We use it to show that $A_{yy}\le0$ on the half-circle. [Hopf (1950)](https://doi.org/10.1002/cpa.3160030302) · [Cole (1951)](https://doi.org/10.1090/qam/42889)

Approximate the initial point mass by smooth probability densities proportional to $\exp(\kappa\cos(hy))$ and evolve each density by the heat equation $f_t=f_{yy}/2$. For the associated smooth $A$, logarithmic differentiation gives $A_t=A_{yy}/2-AA_y$. Consequently $B=A_{yy}$ satisfies

$$
B_t=B_{yy}/2-A B_y-3A_y B.
$$

At initial time $A=\kappa h\sin(hy)$, so $B\le0$ on $[0,d/2]$. Symmetry of the periodic density about both endpoints makes $A$ and its second spatial derivative odd there, giving $B=0$ at both boundaries for all times. On a fixed finite time interval the coefficients are bounded. Multiplying $B$ by a decaying exponential to make the zeroth-order coefficient nonpositive, the parabolic maximum principle gives $B\le0$. At every fixed positive time, convolution with the smooth circle heat kernel and its first three derivatives converges uniformly to that kernel and its derivatives as $\kappa\to\infty$. Positivity gives the required inequality for the limiting logarithmic derivative.

Differentiating the fixed-mass equation and using $f_y(t,0)=0$ gives $Y'=A(t,Y)/2$. Along this curve,

$$
\frac{d}{dt}A(t,Y)=A_t+\tfrac12 A A_y
=\tfrac12(A_{yy}-A A_y).
$$

When $A_y>0$ the last expression is strictly negative. When $A_y\le0$ the middle expression is strictly negative because $A_t<0$. Thus $Y''<0$ everywhere. The October small-radius expansion gives $Y(t)=\sqrt t\,\Phi^{-1}(1-\theta)+o(\sqrt t)$ as $t\downarrow0$. The objective is positive near zero and eventually becomes negative since $Y<d/2$. Its maximum is attained at a unique positive $t$ and therefore a unique positive radius. For $1/2\le\theta<1$ the October proof gives the unique zero radius. This scalar result leaves selection among transverse directions at a fixed radius open.

## A dimension-independent quantile bound

In a finite iid market let $W^*>0$ maximize expected log on a convex feasible wealth set and let $L_n^*=\sum_{t=1}^n\log W^*_{I_t}$. For every fixed feasible $W$, the one-sided derivative of expected log along the segment from $W^*$ to $W$ gives $E(W/W^*)\le1$. Independence makes the product of these ratios through n rounds have expectation at most one. The same conclusion holds by conditional expectation for predictable feasible competitors in the same iid market. For the upper $\alpha$-quantile $Q_\alpha$, Markov's inequality gives, for $0<\delta<\alpha$,

$$
Q_\alpha(L_n^*)\le nV_n\le
Q_{\alpha-\delta}(L_n^*)+\log(1/\delta).
$$

Indeed, from any competitor event of mass at least $\alpha$ exceeding a proposed log threshold (including equality), discard paths whose wealth ratio strictly exceeds $1/\delta$. The rest have mass at least $\alpha-\delta$ and satisfy the corresponding baseline threshold. Portfolios with a zero return are covered if their log wealth is interpreted as minus infinity. These inequalities use the standard numeraire property of log-optimal wealth. [Algoet and Cover](https://doi.org/10.1214/aop/1176991793)

If the one-round Kelly score has mean $\mu$ and standard deviation $\sigma$, elementary Chebyshev bounds with $\delta=\alpha/2$ give

$$
\mu-\frac{\sigma}{\sqrt{n(1-\alpha)}}\ \le\ V_n\ \le\
\mu+\sigma\sqrt{\frac{2}{n\alpha}}+\frac{\log(2/\alpha)}{n}.
$$

Thus a uniform bound on the variance gives a uniform first-order law across growing dimensions and vanishing probabilities. If the scores have standard deviations bounded above and away from zero and uniformly bounded standardized third absolute moment, Berry–Esseen inversion at the two central levels $\alpha$ and $\alpha-1/\sqrt n$ bounds both baseline quantiles by $n\mu+\sigma\sqrt n\,z+O(1)$ for fixed confidence. The sandwich then yields

$$
V_n=\mu+\sigma z/\sqrt n+O((\log n)/n)
$$

uniformly over that class, with no dimension or minimum-probability parameter. The earlier nearly-lattice example still precludes a uniform nonlattice second-order coefficient under these moment hypotheses.

Reproduce the finite algebra, the exceptional count certificate and the comparison with exhaustive quantile search using [the standard-library checker](check_second_quantile.py).
