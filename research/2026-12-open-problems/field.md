# Betting, risk and allocation questions from the literature

The numbering follows the [research register](../../docs/OPEN_PROBLEMS.md). A reduction to a classical theorem is credited to its source. Sections 1, 2, 5, 7 and 9 below give bounds or subclasses. The index links the other four literature problems to their proofs and checks.

## 1. Bracketing the growth cost of exact bankroll-floor risk

Fix a family of constant portfolios, repeated independently with finitely many positive one-round wealth multipliers $W$. Suppose every permitted multiplier is at least $e^{-D}>0$. Write the floor as $e^{-h}$ times initial wealth and risk budget as $\beta=e^{-b}$, with $h,b>0$. For each $\lambda>0$ let $V(\lambda)$ be the best expected log growth under $E W^{-\lambda}\le1$ in this family. If it includes cash, the optimal exact infinite-horizon growth satisfies

$$
V(b/h)\ \le\ V_{\rm exact}\ \le\ V\bigl(b/(h+D)\bigr).
$$

Thus the difference of two tractable moment-constrained optima bounds the growth cost of using the conservative one. With convex allocations and affine positive payoffs, both are convex optimization problems. The bound can be coarse when the worst permitted one-period loss is large.

For a positive-growth portfolio with some losses, strict convexity yields a unique positive root $r$ of $E W^{-r}=1$. For the sum $S_t$ of log returns, $e^{-rS_t}$ is a martingale. Stop when $S_t<-h$. At crossing, $-S_t$ lies between $h$ and $h+D$. Before crossing, the stopped martingale is bounded, and on a path that never crosses it tends to zero by the law of large numbers. Optional stopping at bounded times followed by dominated convergence therefore gives

$$
e^{-r(h+D)}\le \Pr(\text{ever cross})\le e^{-rh}.
$$

The upper probability bound gives the sufficient moment constraint. The lower probability bound gives the necessary one since $E W^{-\lambda}\le1$ precisely for $0\le\lambda\le r$. Portfolios with no loss satisfy both constraints. Nonpositive-growth portfolios cannot improve on cash. This uses the classical adjustment-coefficient argument. The archive's separate [three-outcome result](quantile.md) tests whether the moment constraint preserves the optimal funded tickets. [Busseti, Ryu and Boyd](https://web.stanford.edu/~boyd/papers/kelly.html)

### Exact infinite-horizon floor frontier for a three-outcome family

Take p=(1/3,2/7,8/21) and unit-payout prices q=(1/6,1/14,1), with cash available. Allocate 1/2 to cash and stakes (1/4,1/4,0), giving one-period wealth W=(2,4,1/2). The fair shadow h=p/W=(1/6,1/14,16/21) sums to one and never exceeds the prices. Every feasible portfolio V therefore satisfies Σ h_i V_i ≤ 1, and Jensen's inequality gives E log(V/W) ≤ 0. Strict concavity gives unique optimal wealth with expected growth (11/21) log 2.

For every integer k≥1 set the initial-wealth floor a=2⁻ᵏ and the strict-crossing probability budget β=a/2. The base-two log-wealth walk has increments 1,2,−1 with positive drift 11/21. On first crossing strictly below the floor, log wealth hits −(k+1) exactly, since its only downward step has size one. Inverse wealth is a martingale. Stop it at the earlier of the first crossing and time t; the stopped value is at most 2^{k+1}. On noncrossing paths inverse wealth tends to zero almost surely by positive drift. Dominated convergence gives P(ever cross) = 2^{−k−1} = β. Thus the exact risk-constrained optimum is ordinary Kelly at every one of these floor and budget pairs.

The calibrated moment exponent is λ=(k+1)/k>1. The strictly convex function E[W^{-s}] equals one at both s=0 and s=1, hence exceeds one at λ. The conservative optimum strictly loses growth. For k=1 the loss has an explicit bound. Any moment-feasible V has V₃≥√(8/21)>3/5. Extend R_i=h_iV_i to a probability distribution with a slack state of mass 1−Σ R_i, and append a zero to p. The expected log-growth loss is exactly D(p∥R). Pinsker's inequality in natural logs yields

G_exact − G_moment ≥ 2(R₃−p₃)² > 2(8/105)² = 128/11025.

This bounds the growth lost by the moment restriction in a specified infinite-horizon family with strict crossing and cash. Floor risk measured from a running maximum has a different stopping time.

## 2. Learning a changing edge under a floor constraint

Here is an achievable rate in a specified feedback model. Outcomes have $d$ categories, the full realized outcome is observed after each wager, and $p_t$ denotes its law conditional on the history available before the wager. Write $V=\sum_{t=2}^T\|p_t-p_{t-1}\|_1$ and suppose $V$ is bounded by a deterministic budget. Use a nonempty compact family $K$ of allocations with $|\log W_i(f)|\le L$, on which $E_{p_t}W(f)^{-b/h}\le1$ for **every** possible current law. Cash can always be included. Products of the negative wealth moment form a nonnegative supermartingale, so any predictable choice from $K$ has crossing risk at most $e^{-b}$ for floor $e^{-h}$.

For each $t>1$, optimize expected log growth in $K$ under empirical frequencies from the previous $m=\min(w,t-1)$ observations. The comparator is the best allocation in the *same* $K$ for the true current law. Expected cumulative regret is bounded by

$$
2L\left[1+\sqrt d\,(2\sqrt w+T/\sqrt w)+w V\right].
$$

At each $t>1$ the loss relative to the comparator is at most $2L\|\widehat p_t-p_t\|_1$. Empirical frequencies minus the average of past conditional laws form a sum of martingale differences on the chosen window. Their expected squared Euclidean norm after averaging is at most $1/m$, hence their expected 1-norm is at most $\sqrt{d/m}$. The drift of the conditional-law averages contributes at most $wV$ on summing windows. The first round costs at most $2L$. Optimizing the integer $w$ trades off sampling and drift. This bound leaves a genuine gap to a comparator constrained only by the *actual* floor-crossing probability.

There can be no sublinear worst-case guarantee with unrestricted drift against a law-informed floor-feasible comparator. In a fair two-outcome market, draw a hidden string of winners uniformly before play, then give round $t$ the deterministic outcome in that string. The informed comparator doubles wealth every round with no loss. Averaged over strings, every uninformed predictable bettor has expected log growth at most zero by conditional Jensen. Thus some deterministic sequence yields regret at least $T\log 2$. This is a worst-case obstruction. It gives no matching lower bound for small $V$. [Parameter-uncertainty baseline](https://doi.org/10.1287/deca.2013.0271) · [Robust Kelly over supplied laws](https://web.stanford.edu/~boyd/papers/robust_kelly.html)

## 5. What a bookmaker can learn from multi-outcome stakes

Assume a one-event mutually exclusive market, known unit customer wealth, no shorting and a known quote for every outcome. At fair quotes $\sum q_i=1$, optimal terminal wealth for a log bettor with positive belief $p$ is $W_i=p_i/q_i$. If observed dollar stakes are $x_i$ and unspent cash is $c=1-\sum x_i$, then **$p_i=x_i+cq_i$**. This identifies the whole belief from one observation, even when cash and ticket holdings can represent the same terminal wealth in several ways.

At strict overround, for a funded outcome the same identity holds when cash is positive. For inactive outcomes the stake reveals only $p_i\le c q_i$ and the remaining total mass. For example $q=(1/2,2/5,2/5)$ produces all cash for either $p=(2/5,3/10,3/10)$ or $(3/10,7/20,7/20)$. Thus exact identification from one such quote is impossible. Even full identification of bettor beliefs cannot identify the physical outcome law from *quotes and stakes alone* unless the model links those quantities.

For a finite grid of $K$ overround quotes, bounded customer stakes, a positive lower bound on each price, and prompt observation of the realized payout, each chosen quote yields a bounded realized bookmaker profit. Suppose a customer's type and the round outcome are fixed independently of the bookmaker's current randomization and each has well-defined counterfactual demand at each quote. After scaling profits to $[0,1]$, the classical adversarial bandit bound gives expected regret $O(\sqrt{TK\log K})$ against the best grid quote in hindsight (for an oblivious sequence). This solves the finite-grid immediate-settlement version without identifying the beliefs. Continuous quotes, feedback limited to stakes, settlement delays and inference about true probabilities require additional analysis. [Binary model and proposed extension](https://proceedings.mlr.press/v235/zhu24k.html) · [Auer, Cesa-Bianchi, Freund and Schapire](https://doi.org/10.1137/S0097539701398375)

## 7. Universal portfolios with streaming updates

A sharp restricted case is a horse race with one nonzero asset return each round. Put one pseudocount on each asset. Bet $(N_i+1)/(t-1+d)$ at round $t$, where $N_i$ counts its earlier wins. This is the uniform Dirichlet mixture. With final counts $n_i$, the realized multiplier factors common to every strategy cancel. The mixture likelihood is $(d-1)!\prod n_i!/(T+d-1)!$. The best constant portfolio's likelihood is $\prod (n_i/T)^{n_i}$. Multiplied by the multinomial coefficient, the latter is a probability of a count vector and hence at most one. Therefore regret is at most $\log {T+d-1\choose d-1}$. This uses $O(d)$ words and $O(1)$ counter updates, or $O(d)$ work to emit the entire portfolio.

With several nonzero returns in one round, the likelihood factor is a sum of coordinates, and the Dirichlet update becomes a mixture over latent winners. For instance a single return vector $(1,1,0)$ multiplies the uniform density by $f_1+f_2$, which is not one Dirichlet monomial. This identifies the step preventing the counting proof from resolving general streaming complexity. The general target stays open here. [Efficient near-optimal portfolios](https://doi.org/10.1287/moor.2023.0175) · [Log-barrier lower bound](https://proceedings.mlr.press/v178/zimmert22a.html)

## 9. Where heavy-traffic approximation needs uniform control

For a single unit-capacity resource under egalitarian processor sharing, Poisson arrivals and i.i.d. job sizes of finite positive mean, the classical stationary number of customers is geometric with traffic intensity $\rho<1$. Hence $\Pr((1-\rho)N>x)=\rho^{\lfloor x/(1-\rho)\rfloor+1}\to e^{-x}$ for $x\ge0$, independently of the job-size law. This is an existing single-resource result. Its proof uses a stationary formula unavailable for the general network. [Denisov and Sapozhnikov](https://www.math.uni-leipzig.de/~sapozhnikov/DenisovSapozhnikov.pdf)

For a phase-type approximation indexed by $k$, a sufficient missing estimate is uniformity in load. In a bounded-Lipschitz metric let $\mu_{\rho,k}$ be the scaled law of interest, $\mu_\rho$ the target-model law at the same load, and $\pi_k$ the limit for the approximating model. If the phase-type result applies to those laws, $\pi_k\to\pi$, and $\lim_{k\to\infty}\limsup_{\rho\uparrow1}d(\mu_{\rho,k},\mu_\rho)=0$, then the triangle inequality gives $\mu_\rho\to\pi$. A statement about stationary prelimit laws additionally needs a valid interchange of stationarity and the heavy-traffic limit. For the invariant law of a limiting diffusion the same comparison must concern that diffusion. Pointwise convergence in $k$ cannot replace a uniform estimate: $\min(1,1/[k(1-\rho)])$ has opposite iterated limits. We have neither the required network estimate nor a counterexample to general insensitivity. [Vlasiou, Zhang and Zwart, introduction and §7](https://doi.org/10.1007/s11134-026-09978-1)
