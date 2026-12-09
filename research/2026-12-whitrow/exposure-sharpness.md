# A sharp universal bound in terms of total exposure

**Date:** 9 December 2026.

**Status:** New proof and sharpness construction. The model is simultaneous
singles on finitely many independent events, with positive probabilities,
positive prices, strict eventwise overround, nonnegative stakes and log utility.

## 1. Every funded stake retains at least the cash fraction

Let $c>0$ be optimal simultaneous cash, let $\theta_j\in(0,1]$ be
isolated optimal cash on event $j$, and let

$$
R_{ji}=\frac{s_{ji}}{s^0_{ji}}
$$

for a positive isolated stake. The support theorem makes the simultaneous
stake positive too. Let $z=s_{ji}/\pi_{ji}$ and
$d=s^0_{ji}/\pi_{ji}$. For the background payoff

$$
B_j=c+\sum_{k\ne j}s_{k,I_k}/\pi_{k,I_k},
\qquad H_j(z)=E[(B_j+z)^{-1}],
$$

the exact stationarity identity is

$$
H_j(0)=\theta_j^{-1},\qquad
d=H_j(z)^{-1}-\theta_j.
$$

Since $B_j\ge c$, a direct subtraction gives

$$
H_j(0)-H_j(z)
=zE\frac1{B_j(B_j+z)}
\le\frac zc H_j(z).
$$

Therefore $H_j(z)^{-1}\le\theta_j(1+z/c)$ and
$d\le\theta_j z/c$. Combine this with exact contraction $z\le d$:

$$
\boxed{\frac c{\theta_j}\le R_{ji}\le1.}
$$

In particular every funded ratio lies in $[c,1]$. Consequently, for the
collection of all funded outcomes in all events,

$$
\boxed{\max R_{ji}-\min R_{ji}\le1-c.}
$$

No bound on the odds, number of events, individual probabilities or distance
from an entry threshold is needed. The right side is exactly the total dollar
stake. It is a universal bound on the spread of the shrinkage ratios, rather
than an assertion of exact proportionality.

The predetermined common factor $(1+c)/2$ has

$$
\max_{j,i}\left|R_{ji}-\frac{1+c}{2}\right|\le\frac{1-c}{2}.
$$

If a bound computed before simultaneous optimization is wanted, let
$T_0=\sum_j(1-\theta_j)$, the sum of isolated stakes. Componentwise
contraction gives $c\ge1-T_0$. Thus, when $T_0<1$,

$$
R_{ji}\ge\frac{1-T_0}{\theta_j}\ge1-T_0,
\qquad \max R_{ji}-\min R_{ji}\le T_0.
$$

At an entry tie the ratio $0/0$ itself is undefined. These inequalities are
uniform over positive stakes approaching the tie and so do not require a
lower bound on their sizes.

## 2. Two events show that the exposure constant cannot improve

Fix $0<\beta<1$ and $0<q<\beta$. Event A is an even-money probe,
with success probability $1/2+\varepsilon$ and success price $1/2$;
its failure price is $3/4$. Event B has success probability $\beta$,
success price $q$, and failure price $1-q/2$. The two events are
independent. Both events have strict overround and positive probabilities for
$0<\varepsilon<1/2$.

The isolated success stakes are

$$
a^0=2\varepsilon,\qquad
b^0=\frac{\beta-q}{1-q},
$$

and the isolated B cash is $\theta_B=(1-\beta)/(1-q)$. For small
positive $\varepsilon$, the two successes are the only funded singles.
Write their simultaneous stakes as $a(\varepsilon)$ and
$b(\varepsilon)$.

At $\varepsilon=0$, A has zero edge and is unfunded; B is isolated.
Its wealth factor is

$$
F_B=\begin{cases}\beta/q,&B\text{ succeeds},\\
(1-\beta)/(1-q),&B\text{ fails}.\end{cases}
$$

Define

$$
M_2=E F_B^{-2}
=\frac{q^2}{\beta}+\frac{(1-q)^2}{1-\beta}
=1+\frac{(\beta-q)^2}{\beta(1-\beta)}>1.
$$

### A direct differentiation proves the entering-stake limit

Use net returns $Z_A\in\{-1,1\}$ and
$Z_B\in\{-1,(1-q)/q\}$. The active equations are

$$
E\frac{Z_A}{1+aZ_A+bZ_B}=0,\qquad
E\frac{Z_B}{1+aZ_A+bZ_B}=0.
$$

They have positive state wealth in a neighborhood of
$(\varepsilon,a,b)=(0,0,b^0)$. Their Jacobian in $(a,b)$ at that
point is diagonal, with entries $-M_2$ and
$-E[Z_B^2/F_B^2]<0$. The cross entry vanishes because
$E Z_A=0$ at $\varepsilon=0$. Their derivatives in
$\varepsilon$ are $(2E F_B^{-1},0)=(2,0)$.
The implicit-function theorem therefore gives

$$
a(\varepsilon)=\frac{2\varepsilon}{M_2}+O(\varepsilon^2),
\qquad b(\varepsilon)=b^0+O(\varepsilon^2).
$$

This branch is the actual constrained optimum. The entering stake $a$ is
positive, $b$ and cash remain positive, and the failure-ticket inequalities
are strict at zero and hence nearby. Their gross scores at zero are $2/3$
for A failure and $(1-q)/(1-q/2)<1$ for B failure. Active stationarity
and the budget identity give cash score one. Concavity then certifies global
optimality, and strict concavity on the two-success payoff plane gives
uniqueness.

It follows that

$$
\lim_{\varepsilon\downarrow0}R_A=M_2^{-1},\qquad
\lim_{\varepsilon\downarrow0}R_B=1,\qquad
\lim_{\varepsilon\downarrow0}c=\frac{1-\beta}{1-q}.
$$

Now let $q\downarrow0$. Then $M_2^{-1}\to1-\beta$,
$c\to1-\beta$, and the ratio spread tends to $\beta=1-c$.
Thus only two events are needed to approach the universal spread bound.
The second event has increasingly long odds; a restriction on the odds can
support a stronger bound.

## 3. Sharpness at an exactly prescribed cash fraction

The preceding limit can be strengthened from cash approaching a target to
cash exactly equal to that target throughout the construction. Fix
$\gamma\in(0,1)$. For any $q\in(0,1)$ set

$$
\beta_0(q)=1-\gamma(1-q).
$$

At $\varepsilon=0$ this gives B cash exactly $\gamma$.
The optimum constructed above depends smoothly on both
$\varepsilon$ and $\beta$ locally. At zero,

$$
\frac{\partial c}{\partial\beta}=-\frac1{1-q}\ne0.
$$

A further application of the implicit-function theorem therefore adjusts
$\beta=\beta(\varepsilon,q)$ so that optimal simultaneous cash remains
exactly $\gamma$ for every sufficiently small positive
$\varepsilon$, with $\beta(0,q)=\beta_0(q)$. All the strict
probability, price, funding and overround conditions persist. Along this
curve the ratio limits as $\varepsilon\downarrow0$ remain
$M_2(\beta_0(q),q)^{-1}$ and one, because the first probe stake is zero
for every $\beta$ at $\varepsilon=0$ and the B stake is its isolated
optimum there.

As $q\downarrow0$, $\beta_0(q)\to1-\gamma$ and
$M_2(\beta_0(q),q)^{-1}\to\gamma$. Hence

$$
\boxed{\sup_{\text{admissible markets with cash }c=\gamma}
\left(\max R_{ji}-\min R_{ji}\right)=1-\gamma.}
$$

The supremum is over finite independent strict-overround singles markets;
two events suffice. Consequently the best universal worst-case error of a
single proportionality factor, measured as maximum absolute error in the
ratios and optimized over that factor, is $(1-\gamma)/2$.

This is compatible with much smaller errors in regular small-edge families:
without an odds bound, a small stake need not be a small statewise payoff.
The exposure theorem isolates exactly what can be guaranteed from total
stake alone.
