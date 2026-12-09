# Why dependence and price assumptions cannot be omitted

**Date:** 9 December 2026.

**Status:** New research derivations with exact rational verification. These are
counterexamples to an assumption-free extension, not claims that every dependent
or nonproduct-priced market has been structurally classified.

## 1. Attribution and the precise target

Whitrow's original observation concerns simultaneous singles. On p. 616 he
reports near-proportionality to isolated Kelly stakes for a small number of bets
and a total stake appreciably below the bankroll. On p. 622 he proposes proving
that empirical observation, explicitly presenting it as tentative. The paper
does not pose a restricted-parlay question. A maximum parlay length is a related
research target in this repository, and the distinction should be retained.

The original source is Chris Whitrow, *Algorithms for Optimal Allocation of Bets
on Many Simultaneous Events*, JRSS C **56** (2007), 607–623,
[DOI](https://doi.org/10.1111/j.1467-9876.2007.00594.x).
An [author-uploaded full-text copy](https://www.academia.edu/1027427/Algorithms_for_optimal_allocation_of_bets_on_many_simultaneous_events)
allows the statements on pp. 616 and 622 to be checked.

Complete product-priced parlay replication has an antecedent in Andrew Grant,
David Johnstone and Oh Kang Kwon, *Optimal Betting Strategies for Simultaneous
Games*, Decision Analysis **5** (2008), 10–18,
[DOI](https://doi.org/10.1287/deca.1080.0106).

Restricted parlay optimization itself is also not new. Jeff Decary, David
Bergman and Bin Zou, *Log-Optimal Portfolio Construction for Binary Options with
Combinatorial Constraints*, preprint dated 20 September 2025,
[primary PDF](https://jeffdecary.github.io/files/Decary2025_JMP.pdf), explicitly
impose a maximum parlay length, a maximum number of tickets, and a maximum number
of underlying options. Their Theorem 5.2 uses the sum of isolated Kelly growth
rates as a complete-menu upper bound; their algorithm addresses the resulting
combinatorial selection problem. This antecedent should be distinguished from
sharp finite-edge bounds for the loss caused by a specified menu.

## 2. A dependence counterexample with an exact optimum

Let $m\ge2$ and let $Y=(Y_1,\ldots,Y_m)$ take values in
$\{-1,+1\}^m$. Write $\chi(Y)=\prod_jY_j$. For $0<\theta<1$ take the
strictly positive law

$$
P(Y=y)=2^{-m}(1+\theta\chi(y)).
$$

Every proper subset of coordinates is independent and uniform. The complete
law is not independent. Offer both outcome tickets in every event at the common
unit-payout price $\pi=(1+\delta)/2$, with $\delta>0$, and price every
parlay multiplicatively. Define

$$
n=2^{m-1},\qquad p=\frac{1+\theta}{2},\qquad
a=n\pi^m=\frac{(1+\delta)^m}{2},
$$

and assume $1/2<a<p<1$. Such $\delta$ exist for every fixed
$m$ and $\theta>0$.

### Every cap below $m$ has zero optimal growth

For any proper ticket on $k\ge1$ coordinates, its true probability is
$2^{-k}$ and its price is $\pi^k$. At all cash its gross-payoff score is

$$
\frac{2^{-k}}{\pi^k}=(1+\delta)^{-k}<1.
$$

The first-order inequalities for the concave log objective therefore certify
that all cash is the unique optimum whenever the maximum allowed length is at
most $m-1$. In particular, every isolated Kelly stake is zero.

### The full optimum is explicit

Hold cash

$$
c=\frac{1-p}{1-a},
$$

and put the same dollar stake

$$
x=\frac{p-a}{(1-a)n}=\frac{1-c}{n}>0
$$

on each of the $n$ complete state tickets of positive parity. Buy no other
ticket. The resulting wealth is

$$
W(y)=\begin{cases}p/a,&\chi(y)=+1,\\c,&\chi(y)=-1.\end{cases}
$$

To certify global optimality, form the shadow law $Q=P/W$. Its mass at a
positive-parity state is $a/n=\pi^m$; its mass at a negative-parity
state is $(1-a)/n$. It has total mass one and every proper marginal is
uniform. Thus:

- cash has score one;
- every funded complete positive-parity ticket has score one;
- a proper ticket on $k$ coordinates has score $(1+\delta)^{-k}<1$;
- a complete negative-parity ticket has score $(1-a)/a<1$.

These are all the full-menu KKT conditions. Concavity certifies the displayed
portfolio. Consequently the exact loss caused by any cap below $m$ is

$$
G_{\rm full}-G_{\le m-1}
=D_{\rm Bern}(p\Vert a)
=p\log\frac pa+(1-p)\log\frac{1-p}{1-a}>0.
$$

This law has no marginal Kelly opportunity at all. All isolated-wealth
variances and all interaction-energy expressions formed from the isolated
factors therefore vanish. A positive full-menu advantage remains: dependence
can create an opportunity carried entirely by a missing interaction order.

### Exact rational fixture

For $m=2$, $\theta=1/2$, $\delta=1/10$, use the state order
$(++,+-,-+,--)$. The probabilities are $(3/8,1/8,1/8,3/8)$;
every single outcome price is $11/20$ and every two-leg price is $121/400$.
Here $p=3/4$, $a=121/200$, the cash is $50/79$, and the two
funded complete tickets $++$ and $--$ receive $29/158$ each. Wealth is
$150/121$ on positive parity and $50/79$ on negative parity. The checker
verifies every ticket inequality using rational arithmetic.

## 3. The coefficient of the dependence penalty is sharp

The product of the one-coordinate marginals is uniform, $P_0(y)=2^{-m}$.
The total correlation is exactly

$$
I(P)=D(P\Vert P_0)
=D_{\rm Bern}(p\Vert 1/2)
=\frac{(1+\theta)\log(1+\theta)+(1-\theta)\log(1-\theta)}2.
$$

At fair prices $\delta=0$, the same proof gives
$G_{\rm full}-G_{\le m-1}=I(P)$. All-cash wealth is still optimal for the
capped market, although portfolio representations can now be nonunique.
As $\delta\downarrow0$ through strictly overround prices, the exact gap
$D_{\rm Bern}(p\Vert a)$ tends to $I(P)$. Therefore a uniform upper
bound whose only nonzero term in this family is $C I(P)$ requires $C\ge1$,
even when every event is required to have strict overround.

The phenomenon is not bounded by a universal constant depending only on the
parlay cap. Fix $r\ge1$ and take $b$ independent blocks, each consisting of
$r+1$ parity-coupled bits with the same parameters above. Every ticket using
at most $r$ coordinates has uniform outcome probability, so the cap-$r$
optimum is all cash. The product of the blockwise full optima is feasible in the
full menu and is optimal by taking the product of their feasible shadow laws.
Its growth is $bD_{\rm Bern}(p\Vert a)$. Thus the gap can grow without
bound as the number of blocks grows, while all isolated stakes remain zero.

## 4. Independent events with a nonproduct price

Take two independent fair binary events, so each of the four states has
probability $1/4$. Each single-outcome ticket has price $3/5$, giving
strict overround in both events. Price the complete $++$ ticket at $1/8$,
and each of the other three complete tickets at $9/25$, the product of the
single prices. Both isolated optima and the simultaneous singles optimum are
all cash.

In the full menu the exact optimum puts $1/7$ on the $++$ ticket and
keeps $6/7$ in cash. Wealth is $2$ in state $++$ and $6/7$ in the
other three states. Its shadow masses are

$$
Q=(1/8,7/24,7/24,7/24).
$$

They sum to one. The funded complete ticket has score one. Either positive
single outcome has score $25/36$, either negative single outcome has score
$35/36$, and each other complete ticket has score $175/216$. All omitted
scores are strictly below one. These exact KKT inequalities certify optimality.
The growth gap is

$$
G_{\rm full}-G_{\le1}
=\frac14\log2+\frac34\log\frac67>0.
$$

Once again every isolated risk parameter is zero. This time the physical law
is independent; the sole departure is a nonproduct price on one ticket. Hence
a growth-gap theorem in terms of isolated factors alone must either assume
product prices or include an additional price-distortion term.

## Verification

Run `python research/2026-12-whitrow/verify_dependence.py` from the repository
root. The script checks probabilities, allocation budgets, all state wealths,
shadow normalization, and every proper/full ticket KKT inequality exactly using
`fractions.Fraction`. The logarithmic values printed at the end are descriptive
floating-point evaluations; they are not used for certification.
