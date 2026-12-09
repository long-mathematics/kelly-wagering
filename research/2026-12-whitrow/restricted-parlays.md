# Finite-edge bounds for restricted independent parlay menus

Working proof note, 9 December 2026. This file develops bounds and exact
zero-loss criteria. It does not claim a general closed formula for every
restricted optimal ticket book, nor a near-linear solver for such a book.

## 1. Setting

For each independent finite event, let the physical law be positive and let
all outcome-ticket prices be positive. Let the isolated Kelly optimum have
cash `c_j>0`, stakes `s_ji>=0`, and wealth

\[
F_j(i)=c_j+g_j(i),\qquad g_j(i)=s_{ji}/\pi_{ji}.
\]

Use the canonical positive-cash representation with an unfunded outcome,
so `c_j=min_i F_j(i)`; strict overround ensures this. Define

\[
Q_j(i)=P_j(i)/F_j(i),\quad b_j=1-c_j=E_{Q_j}g_j,
\quad u_j=F_j-1,\quad v_j=E_{Q_j}u_j^2.
\]

Cash stationarity makes `Q_j` a positive probability law. It prices each
funded outcome exactly and every other outcome weakly below its quoted
price. Consequently `Q=product_j Q_j` prices every multiplicatively priced
ticket weakly below cost. The full-menu optimum has wealth

\[
F=\prod_j F_j=P/Q,
\]

attained by the outer product of the isolated portfolios.

Let `D` be a downward-closed family of event subsets containing the empty
set. Exactly all tickets supported on subsets in `D` are available, at
multiplicative prices. For a cap `r`, take `D={S:|S|<=r}`. Denote the loss
in optimal expected log growth by `Delta_D=V_full-V_D`.

No assertion below requires the restricted optimizer to exclude singly
inactive legs. It may use any of its quoted tickets.

## 2. A finite-edge upper bound without a minimum-wealth denominator

Expand the optimal full product portfolio into tickets. Discard the tickets
whose support is not in `D` and divide every retained stake, including cash,
by the total retained cost. The resulting portfolio is feasible.

Let `B_j` be independent Bernoulli variables of success probability `b_j`,
and define the omitted cost

\[
A=\Pr(\{j:B_j=1\}\notin D).
\]

For each outcome put `t_j(i)=g_j(i)/F_j(i)` and `t_j=max_i t_j(i)`.
With independent Bernoulli variables of success probabilities `t_j`, put

\[
\eta=\Pr(\{j:B'_j=1\}\notin D).
\]

Then `0<=A<=eta<1`. With the continuous zero convention when `eta=0`,

\[
\boxed{
0\le\Delta_D
\le \log(1-A)-\frac{A}{\eta}\log(1-\eta)
\le\frac{A(\eta-A)}{2(1-\eta)^2}.}
\tag{U}
\]

These constants use only isolated solutions and Bernoulli probabilities.
For a maximum-leg cap both tails are computable by the ordinary
`O(m(r+1))` Poisson-binomial recurrence, without enumerating the product outcome
space. For a general family the cost of evaluating its Bernoulli probability
depends on the representation of the family.

### Proof

At a realized state `I`, the fraction of full wealth contributed by omitted
tickets is

\[
T(I)=\sum_{S\notin D}\prod_{j\in S}t_j(I_j)
                         \prod_{j\notin S}(1-t_j(I_j)).
\]

The complement of a downward-closed family is increasing. Therefore
`0<=T(I)<=eta`. Moreover,

\[
E_{P_j}t_j(I_j)=\sum_i Q_j(i)g_j(i)=b_j.
\]

Independence and the multilinearity of the displayed expression give the
exact identity `E_P T=A`. The retained normalized wealth is

\[
W_D^{\rm keep}=\frac{F(1-T)}{1-A},
\]

so its exact growth loss is

\[
L_{\rm keep}=\log(1-A)-E_P\log(1-T).
\tag{U1}
\]

The empty ticket has positive full-product stake, so `A<1`; similarly each
`t_j<1` and `eta<1`. Convexity gives the chord inequality

\[
-\log(1-T)\le-\frac{T}{\eta}\log(1-\eta).
\]

Taking expectations proves the first upper bound. To prove the second,
apply the second-derivative bound `f''(t)<=1/(1-eta)^2` to
`f(t)=-log(1-t)` on `[0,eta]`, for a random variable supported on the two
endpoints with mean `A`. Its variance is `A(eta-A)`.

Equivalently, directly applying Taylor to `W_D^keep/F` gives the somewhat
stronger intermediate bound

\[
L_{\rm keep}\le\frac{\operatorname{Var}_P T}{2(1-\eta)^2},
\]

and `Var(T)<=A(eta-A)` follows from `T^2<=eta T`.

The chord bound is the best possible bound on (U1) using only the range
`0<=T<=eta` and its mean `A`: equality holds when `T` is supported on
`{0,eta}`. This is a sharp statement about the retained-portfolio loss,
not a claim that the retained portfolio is always the optimal capped one.

### Large-edge sharpness for every maximum-leg cap

Fix `m`, `r<m`, and a binary success-ticket price `q in (0,1)`. Take `m`
identical independent events with success probability `p>q`, and give the
losing ticket any fixed quote greater than `1-q`. Let `p` tend to one.
Then `c=(1-p)/(1-q)`, `b=1-c`, and `t=1-cq/p`. The retained probabilities
satisfy

\[
1-A\sim {m\choose r}c^{m-r},\qquad
1-\eta\sim {m\choose r}(qc)^{m-r}.
\]

It follows that the upper bound in (U) tends to `(m-r)log(1/q)`.
The actual loss has the same limit. Full growth tends to `m log(1/q)`.
On the all-success state, every capped unit-cost portfolio has wealth at
most `q^{-r}`, and all its other state payoffs have a common finite bound
because the quoted prices are fixed. This proves the limiting upper bound
`limsup V_r<=r log(1/q)`. For the converse, put a cash fraction `1-p` beside
one fixed `r`-fold all-success parlay. Its loss-event contribution to growth
is `O((1-p)|log(1-p)|)` and its growth tends to `r log(1/q)`.
Thus (U) is asymptotically exact for the optimal capped growth gap in this
large-edge family, for every `m` and `r<m`.

Letting `q` also tend to zero shows that no finite upper bound depending
only on `m` and `r` can control the absolute growth loss over all edges and
positive quotes.

## 3. Missing interactions give a computable global lower bound

Write `u_S=product_{j in S}u_j`, with `u_empty=1`, and set

\[
T_D=\sum_{S\in D}u_S,\qquad
H_D=F-T_D=\sum_{S\notin D}u_S,
\]

\[
E_D=E_QH_D^2=\sum_{S\notin D}\prod_{j\in S}v_j.
\]

The products are orthogonal in `L^2(Q)`. More strongly, `H_D` is orthogonal
to every payoff available in the restricted menu, including cash. This
follows because for a missing `S` and an allowed `T`, downward closure
implies `S` is not a subset of `T`; at least one centered factor integrates
out independently.

For any real `lambda` for which `1+lambda H_D` is everywhere positive,

\[
\boxed{\Delta_D\ge E_P\log(1+\lambda H_D).}
\tag{L1}
\]

The best lower bound in this one-parameter family is a strictly concave
scalar optimization when `E_D>0`. It has derivative `E_D>0` at zero; its
unique maximizing root on the positive domain is determined by

\[
E_P\frac{H_D}{1+\lambda H_D}=0.
\]

Since `E_Q H_D=0` and `H_D` is nonzero, it has both signs. Its physical law
has positive mass at its negative minimum. The derivative tends to minus
infinity at the positive domain endpoint, establishing existence and
uniqueness of that root.

An explicit bound requiring no root solve is

\[
\boxed{\Delta_D\ge\frac{E_D}{2(B+R)}},
\qquad B=\max F,\quad R=\|H_D\|_\infty.
\tag{L2}
\]

One may replace `R` by any upper bound, in particular the isolated-input
quantity

\[
\overline R_D=\sum_{S\notin D}\prod_{j\in S}a_j,
\qquad a_j=\|F_j-1\|_\infty.
\tag{L3}
\]

Here `B=product_j max F_j`. For a cap, `E_D` and `Rbar_D` are tails of
elementary-symmetric polynomials and can be calculated without joint
outcome enumeration. Neither bound contains the reciprocal of a minimum
quoted ticket price, a minimum physical atom, or a minimum positive stake.

### Proof

The law `S_lambda=Q(1+lambda H_D)` is positive and normalized. For every
available ticket its expected payoff under `S_lambda` equals that under
`Q`, by orthogonality. Hence `S_lambda` is a feasible shadow pricing law.
For any feasible positive wealth `W`,

\[
E_P\left[\frac W F(1+\lambda H_D)\right]
 = E_Q W\le1.
\]

Jensen gives `E_P log(F/W)>=E_P log(1+lambda H_D)`, proving (L1).
Orthogonality also gives

\[
E_PH_D=E_QFH_D=E_D,\qquad E_PH_D^2\le B E_D.
\]

Set `lambda=1/(B+R)` and `alpha=R/(B+R)<1`. For `|x|<=alpha`,

\[
\log(1+x)\ge x-\frac{x^2}{2(1-\alpha)}.
\]

This follows by integrating `x-log(1+x)=int_0^x t/(1+t) dt`.
Substituting the two moment identities proves (L2). The same proof works
with `Rbar_D>=R`.

### Local certificates from forbidden subsets

For any missing subset `A`, use `h=u_A` instead of `H_D`. It is still
orthogonal to every allowed payoff, and the same argument gives

\[
\Delta_D\ge\sup_{\lambda:\,1+\lambda u_A>0}
 E_{P_A}\log(1+\lambda u_A)
\ge \frac{\prod_{j\in A}v_j}
 {2\left(\prod_{j\in A}\max F_j+\prod_{j\in A}a_j\right)}.
\]

This certificate uses only the outcomes on `A`. For pairwise disjoint
missing subsets, the scalar lower bounds add: multiply their positive
dual factors `1+lambda_A u_A`. Under `Q` their product has mean one.
Every nonconstant term in its expansion has the centered support of a
union containing a missing subset, hence is orthogonal to every allowed
payoff. It therefore remains a feasible shadow, and its logarithm is the
sum of the group logarithms. This can avoid a weak global maximum-payoff
constant when many events are present.

## 4. Exact criterion for zero loss

Let `J={j:v_j>0}` be the set of nonconstant isolated wealth factors. Then

\[
\boxed{\Delta_D=0\quad\Longleftrightarrow\quad J\in D.}
\tag{Z}
\]

If `J` is allowed, all its subsets are allowed and the product portfolio on
`J` is feasible. Factors outside `J` equal one. Conversely, if `J` is
missing then its term in `E_D` is positive, so (L2) proves strict loss.
For a cap this becomes `Delta_r=0` exactly when at most `r` events have
nonconstant isolated wealth. This does not require a small-edge limit.

## 5. A support-free, dimension-uniform sharp small-exposure bound

Put

\[
Z=\prod_j(1+a_j),\qquad a_j=\|u_j\|_\infty.
\]

If `Z<2`, the centered projection `T_D` is itself a feasible restricted
portfolio and

\[
\boxed{
\frac{E_D}{2(B+\overline R_D)}
\le\Delta_D\le\frac{E_D}{2(2-Z)}.}
\tag{S}
\]

In particular, as `sum_j a_j` tends to zero,

\[
\Delta_D=\left(\frac12+O\left(\sum_j a_j\right)\right)E_D
\]

with an absolute, dimension-independent remainder constant. This result
allows the number of events to vary and permits funded legs to enter or
exit. It needs neither a fixed active set nor a lower bound on a joint
physical atom.

### Proof of feasibility and upper bound

Since `c_j=min F_j`, one has `b_j=1-c_j<=a_j`. Expand each
`u_j=g_j-b_j`. For a raw support `T in D`, the coefficient of
`product_{j in T}g_j` in `T_D` is

\[
k_T=\sum_{\substack{A\subseteq T^c\\T\cup A\in D}}
          (-1)^{|A|}\prod_{j\in A}b_j.
\]

The empty term is one and the total absolute value of the other terms is
at most `product_j(1+b_j)-1<=Z-1`. Thus `k_T>=2-Z>0`.
Downward closure ensures that no unavailable raw ticket appears. Every
raw term uses only funded isolated legs and is shadow-tight. Consequently
its total purchase cost is `E_Q T_D=1`.

The cash coefficient is at least `2-Z`, so `T_D>=2-Z` statewise. Also

\[
\min F=\prod_j(1-b_j)\ge2-\prod_j(1+b_j)\ge2-Z,
\]

because the sum of the first two products is twice the sum of the
even-degree elementary-symmetric terms, hence at least two. The scalar
Bregman divergence for `x log x` satisfies

\[
x\log(x/y)-x+y\le\frac{(x-y)^2}{2\min(x,y)}.
\]

Both `F` and `T_D` have `Q`-mean one. Therefore their log-growth difference
is at most `E_Q(F-T_D)^2/[2(2-Z)]=E_D/[2(2-Z)]`.
The lower bound is (L2)-(L3). Finally `B<=Z` and
`Rbar_D<=Z-1`, while `Z-1=O(sum_j a_j)` near zero.

For a fixed smooth family with `v_j=epsilon^2 t_j+O(epsilon^3)` and
`a_j=O(epsilon)`, if `d` is the smallest cardinality of a missing subset,
this proves the sharp coefficient

\[
\Delta_D=\frac{\epsilon^{2d}}2
 \sum_{\substack{S\notin D\\|S|=d}}\prod_{j\in S}t_j
 +O(\epsilon^{2d+1}).
\]

For a cap `r`, take `d=r+1`. This recovers the fourth/sixth/eighth-order
hierarchy while strengthening the uniformity available in the prior
fixed-market proof.

## 6. Limits of the conclusions

The scalar dual family in (L1) gives a certified lower bound, not always
the exact restricted optimum. Even for three binary events and cap two,
the most favorable coupling with all proper shadow marginals fixed can
produce a candidate wealth requiring a negative raw-ticket coefficient.
For example, numerically take shadow success probabilities
`(2/3,9/10,1/5)` and physical success probabilities
`(9/10,99/100,2/5)`. Writing `H=product_j(F_j-1)`, the maximizing scalar is
approximately `2.4078225991`; the corresponding wealth
`F/(1+lambda H)` has singleton-three coefficient approximately
`-0.0124068466`. This is a diagnostic observation only, included to guard
against mistaking the lower bound for an unconditional closed formula.

The statements above concern independent events and multiplicative prices.
They extend to arbitrary downward-closed support menus within that model.
Dependence and nonmultiplicative quotes require separate comparison
arguments; the orthogonal product decomposition is not unchanged there.

The companion `verify_restricted_bounds.py` checks exact rational
identities for finite markets and high-precision evaluations of the bounds.
Such checks support, but do not replace, the proofs.
