# Finite-horizon quantile targets

Working results from the October 22, 2026 quantile and complexity reassessments. The [quantile preprint](https://arxiv.org/abs/2604.17577v1) defines the upper quantile as the largest threshold reached with probability at least $\alpha$. Its finite-horizon model repeats one portfolio across independent draws.

## One period is a knapsack problem

In a complete finite market, choose nonnegative wealth $W_i$ at positive state prices $q_i$ with $\sum_i q_iW_i=1$. Outcome probabilities $p_i$ are positive and sum to one. Fix $T>0$ and $0<\alpha\le1$. The set $S$ on which $W_i\ge T$ must satisfy $q(S)\le1/T$. Conversely, for any nonempty such set, putting wealth $1/q(S)$ on $S$ and zero elsewhere attains the threshold throughout $S$. Thus feasibility is equivalent to finding $S$ with $q(S)\le1/T$ and $p(S)\ge\alpha$. The optimal upper quantile is $1/\min_{S:p(S)\ge\alpha}q(S)$.

With rational data in binary and a variable number of outcomes, the decision problem is NP-complete even for $T=2$, $\alpha=1/2$, and $p=q$. A subset is a polynomial-size certificate. For positive integer PARTITION weights $a_i$ of total $A$, take $p_i=q_i=a_i/A$. The two inequalities force subset weight exactly $A/2$. This reduction gives weak NP-hardness. For fixed outcome count, all subsets can be enumerated.

**Strict majority.** The strict test $p(S)>1/2$ is impossible for fair $p=q$ and $q(S)\le1/2$. It is NP-complete with just two mispriced states. Double the input weights if necessary to obtain even total $A$. Set $\delta=1/(4A)$, assign $p_i=q_i=(1-\delta)a_i/A$ to the original states, and add two states with probability–price pairs $(3\delta/4,\delta/4)$ and $(\delta/4,3\delta/4)$. A partition plus the first extra state costs $1/2-\delta/4$ and has mass $1/2+\delta/4$. A subset below half the original weight has probability at most $(1-\delta)(1/2-1/A)+\delta<1/2$. A subset above half already costs at least $(1-\delta)(1/2+1/A)>1/2$. Thus strict feasibility also decides PARTITION.

The ratio $p_i/q_i$ supplies the classical fractional-knapsack bound. Discard individually unaffordable states and fill by decreasing ratio. If the split item is $j$, the feasible full prefix $S$ and singleton $\{j\}$ together have at least the fractional upper-bound value. The better of the two attains at least half the optimal success probability. An exact fill or affordable whole list needs no rounding. This concerns how to choose a success set. The ordinary log-optimal wealth profile can have zero success probability even when such a set has mass arbitrarily close to one.

## A ternary counterexample to radial optimality

Take $p=(1/3,1/3,1/3)$, $q=(1/7,2/7,4/7)$, horizon $60$, and $\alpha=49/100$. The radial family through ordinary Kelly consists of $W(s)=7(s,1,s^{-1})/(s+2+4/s)$ for $s>0$. Write $K=N_1-N_3$ for the difference of counts. Its distribution is symmetric and $\Pr(K>0)<\alpha\le\Pr(K\ge0)$. Thus the radial quantile is $(7/(s+2+4/s))^{60}$, including at $s=1$. Its maximum is $(7/6)^{60}$ at $s=2$.

Set $t=1001/1000$ and choose the feasible profile $7(2t,t^{-2},t/2)/(4t+2t^{-2})$. Relative to its normalization factor raised to the sixtieth power, terminal wealth is $2^Kt^{60-3N_2}$. On the event $E$ consisting of $K\ge1$ or $K=0$ with $N_1=N_3\ge21$, this factor is at least $t^6$. For $K\ge1$ use $2\ge t^{126}$ and $60-3N_2\ge-120$. On the tied portion $N_2\le18$. Exact multinomial summation gives $\Pr(E)>49/100$. Hence the quantile exceeds the best radial value by a factor at least

$$
\left(\frac{3t^2}{2t^3+1}\right)^{60}t^6 > 1.0059.
$$

This finite example rules out radial optimality in general. The [exact checker](verify_examples.py) enumerates all count triples using integers and verifies the bound using fractions.

## Sensitivity at a quantile tie

For a positive feasible profile, write $W_i(z)=e^{z_i}/\sum_j q_je^{z_j}$ and $r_i=q_iW_i(z)$. Let $B$ be the block of count vectors tied at the upper quantile, $b$ the mass strictly above it, and $\theta=(\alpha-b)/\Pr(B)$. Along a direction $v$, the right derivative of the log terminal-wealth quantile is

$$
Q^+_{\theta}(N\cdot v\mid B)-n\sum_i r_i v_i.
$$

There are finitely many counts. For all sufficiently small positive steps, counts strictly above and below the block remain separated. Within the block their log wealth sorts by $N\cdot v$. The derivative of the common budget-normalization term is $n\sum_i r_i v_i$. This argument also covers $\theta=1$ and exact ties in the directional scores.
