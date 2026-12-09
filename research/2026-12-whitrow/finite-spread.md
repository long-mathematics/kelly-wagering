# Finite-edge Whitrow ratios: sharp harmonic envelopes and maximal failure

Working proof note, 9 December 2026. This note builds on the exact contraction identity already in `research/independent-singles.md`. It does not alter the frozen arXiv sources. The setting is independent finite events, positive outcome probabilities, nonnegative singles and cash, and strict overround in every event.

## 1. Notation and exact reduction

For event $j$, write $\theta$ for isolated optimal cash and $d_i=(p_i/q_i-\theta)_+$ for its isolated funded payout increments. At the simultaneous optimum write $z_i$ for the corresponding payout increments and $B$ for cash plus the other events' payouts. The exact support theorem and cash stationarity give

$$
\theta=\frac1{E_P(1/B)},\qquad
d_i=\Phi(z_i)-\theta,\qquad
\Phi(z)=\frac1{E_P[1/(B+z)]}.
$$

Every positive stake retention ratio is

$$
R(z_i)=\frac{z_i}{\Phi(z_i)-\theta}.
$$

The quotient extends continuously to $z=0$; this extension describes entry and exit without dividing by a minimum positive stake.

## 2. An exact additional harmonic representation

Define a probability law on the background by

$$
d\nu(B)=\frac{\theta}{B}\,dP(B).
$$

It has arithmetic mean $E_\nu B=\theta$. For $z>0$,

$$
E_\nu\frac1{B+z}=\frac{1-\theta E_P[1/(B+z)]}{z}.
$$

Consequently

$$
\boxed{\quad R(z)=\frac{1}{\theta}\left(\frac1{E_\nu[1/(B+z)]}-z\right).\quad}
$$

This shows that $R$ is increasing and concave as a function of the **simultaneous** payout increment $z$. Indeed the harmonic transform $\Psi(z)=1/E_\nu[1/(B+z)]$ satisfies $\Psi'\ge1$ and $\Psi''\le0$. The inequalities are strict when $B$ is nonconstant. It also gives

$$
R(0)=\frac{(E_P B^{-1})^2}{E_P B^{-2}},\qquad
\lim_{z\to\infty}R(z)=1.
$$

Concavity in $z$ must not be asserted automatically in the isolated increment $d=\Phi(z)-\theta$.

## 3. Improved explicit finite spread bound

Suppose $c\le B\le c+K$, with $c\ge L>0$. The Kantorovich bound for a variable in $[u,v]$ is $E X^2/(E X)^2-1\le(v-u)^2/(4uv)$. Apply it under $\nu$ to $X=(B+z)^{-1}$ in the preceding identity. This gives

$$
0\le R'(z)\le \frac{K^2}{4\theta(c+z)(c+K+z)}.
$$

Because $\Phi'\ge1$, $z_2-z_1\le d_2-d_1$. Therefore

$$
\boxed{\quad 0\le\frac{z_2}{d_2}-\frac{z_1}{d_1}
\le\frac{K^2}{4\theta L(L+K)}(d_2-d_1),\quad 0\le d_1\le d_2.\quad}
$$

At $d_1=0$ use the continuous extension. The prior pass-2 bound has $L^2$ where this bound has $\theta L$; since $\theta\ge c\ge L$, this is an improvement.

A second bound, useful when actual simultaneous increments or their certified enclosures are available, follows by integration:

$$
R(z_2)-R(z_1)\le\frac{K}{4\theta}
\log\frac{(L+z_2)(L+K+z_1)}{(L+K+z_2)(L+z_1)}.
$$

The input-only constants from the existing notes are

$$
L=\max\left(1-\sum_k(1-\theta_k),\ \max_h\theta_h\prod_{k\ne h}p_{k0}\right)>0,
\qquad K_j=\sum_{k\ne j}\max_i d_{ki},
$$

where $p_{k0}$ is the isolated inactive mass. They ensure $L\le c$ and background width at most $K_j$. Thus the displayed bound requires only isolated solutions and event inputs.

## 4. Sharp pointwise envelope with harmonic mean known

Let $a\le B\le b$ and $1/E_P B^{-1}=\theta$. Necessarily $a\le\theta\le b$. For $X=1/B$, the map $x\mapsto x/(1+zx)$ is concave. Its graph lies above its endpoint chord. As $E X=1/\theta$, this proves

$$
E_P\frac1{B+z}\ge
\frac{ab/\theta+z}{(a+z)(b+z)}.
$$

Jensen supplies the opposite estimate $E_P[1/(B+z)]\le1/(\theta+z)$. Combining them gives

$$
z\le d(z)\le\frac{\theta z(a+b-\theta+z)}{ab+\theta z}
$$

and

$$
\boxed{\quad \frac{ab+\theta z}{\theta(a+b-\theta+z)}\le R(z)\le1.\quad}
$$

The lower envelope is sharp simultaneously for every $z\ge0$: equality holds for the two-point background

$$
P(B=a)=\frac{a(b-\theta)}{\theta(b-a)},\qquad
P(B=b)=\frac{b(\theta-a)}{\theta(b-a)}.
$$

The upper envelope is attained by the constant background $B=\theta$.

For a known isolated increment $d>0$, the sharp lower payout bound is

$$
z\ge z_{a,b,\theta}(d):=
\frac{d-(a+b-\theta)+\sqrt{(a+b-\theta-d)^2+4dab/\theta}}2.
$$

No unknown minimum positive stake occurs in these bounds.

### Eliminating the unknown simultaneous cash

When only $L$, $K$ and $\theta$ are known, actual cash belongs to

$$
J=[\max(L,\theta-K),\theta].
$$

For each $a\in J$ put $b=a+K$. A sharp bound over **all background laws with harmonic mean $\theta$, width at most $K$, and lower endpoint at least $L$** is

$$
R_i\ge\inf_{a\in J}\frac{z_{a,a+K,\theta}(d_i)}{d_i}.
$$

This is a compact, one-dimensional minimization of an explicit algebraic function. The claim of sharpness refers to these moment/range data, not to every fuller market-specific probability specification: the minimizing two-point background is admissible in this larger class and realizes equality.

The sharp lower bound uniform over $d\ge0$ is especially simple. Set

$$
\bar\kappa=\max_{a\in J}
\frac{(\theta-a)(a+K-\theta)}{a(a+K)}.
$$

Then $R_i\ge1/(1+\bar\kappa)$. If $K<\theta$, the unconstrained maximizing point is

$$
a_*=\frac{\theta-K+\sqrt{\theta^2-K^2}}2.
$$

Use $a=\max(L,a_*)$ in the displayed maximum. If $K\ge\theta$, use $a=L$. In the first case with $L\le a_*$,

$$
\frac1{1+\bar\kappa}=\frac{1+\sqrt{1-(K/\theta)^2}}2.
$$

For $K=0$ the background is constant and $R\equiv1$.

### Optional spectral form of the entire retention curve

For a finite background under the law $\nu$ of Section 2, let $D$ be the diagonal matrix of background values and let $v$ have coordinates $\sqrt{\nu_i}$. In an orthonormal basis beginning with $v$, write

$$
D=\begin{pmatrix}\theta&b^T\\b&C\end{pmatrix}.
$$

The upper-left entry is $E_\nu B=\theta$. The resolvent Schur complement gives

$$
\frac1{E_\nu[1/(B+z)]}=z+\theta-b^T(C+zI)^{-1}b.
$$

Therefore the retention defect has an exact finite Stieltjes representation

$$
\boxed{\quad 1-R(z)=\frac1\theta b^T(C+zI)^{-1}b
=\sum_\ell\frac{a_\ell}{z+\lambda_\ell},\qquad a_\ell\ge0.\quad}
$$

All $\lambda_\ell$ lie between the minimum and maximum background values by the Rayleigh quotient bound for the compression $C$. In particular $(-1)^{k+1}R^{(k)}(z)\ge0$ for every integer $k\ge1$. This finite matrix identity proves the derivative signs directly and can also produce certified finite-increment spread bounds. The spectral form is supplementary to the exposure theorem and does not assert new priority for general Stieltjes-transform theory.

## 5. No universal finite-edge proportionality: exact six-state family

Fix rational $0<\epsilon\le1/4$. Let $A$ be uniform on $\{0,1,2\}$ and let $B\in\{0,1\}$ be independent, with $P(B=0)=\epsilon$. Set

$$
z_0=0,\qquad z_1=\epsilon^3,\qquad z_2=\epsilon^{-1},
\qquad X=\epsilon^2+z_A+(1-\epsilon^2)B.
$$

Put $h=E_P(1/X)$ and $W=hX$. This is realized by cash $h\epsilon^2$, payoff holdings $h\epsilon^3$ and $h/\epsilon$ on $A=1,2$, and payoff holding $h(1-\epsilon^2)$ on $B=1$. Price each of these funded unit-payout claims by

$$
q_E=E_P[\mathbf1_E/W].
$$

For the two inactive claims $A=0$ and $B=0$, let $s_E=E_P[\mathbf1_E/W]$ and set their prices to $q_E=(1+s_E)/2$. All inputs are rational. Since $E_P(1/W)=1$, each event's total quote is

$$
1-s_E+(1+s_E)/2=\frac32-\frac{s_E}2>1.
$$

All funded claims and cash satisfy their KKT equalities; inactive claims have strict slack. The cost is exactly $E_P(W/W)=1$. Thus this is the global Kelly optimum. The four payoff columns are independent on the six states, making the optimum unique.

For event $A$, the raw background is $\epsilon^2$ with probability $\epsilon$ and $1$ with probability $1-\epsilon$. Its harmonic mean is

$$
\theta=\frac{\epsilon}{1+\epsilon-\epsilon^2}.
$$

Scaling by $h$ cancels from retention ratios. The sharp two-point formula gives exactly

$$
R(z)=\frac{\epsilon+\epsilon^2-\epsilon^3+z}
{1+\epsilon^2-\theta+z}.
$$

For the small funded outcome,

$$
R(\epsilon^3)=\frac{\epsilon+\epsilon^2}{1+\epsilon^2-\theta+\epsilon^3}
\le\frac{\epsilon(1+\epsilon)}{1-\epsilon}\le2\epsilon.
$$

For the large funded outcome, writing $C=1-\epsilon-\theta+\epsilon^3$, one has $0<C<1$ and

$$
R(\epsilon^{-1})=1-\frac{C}{1+\epsilon^2-\theta+\epsilon^{-1}}\ge1-\epsilon.
$$

Therefore

$$
\boxed{\quad R(\epsilon^{-1})-R(\epsilon^3)\ge1-3\epsilon\longrightarrow1.\quad}
$$

Every ratio is between zero and one, so the supremum of the within-event spread over admissible independent strict-overround books is **exactly one**, already for two events with three and two outcomes. Any approximation by one proportionality constant has worst ratio error at least half this spread, approaching $1/2$. Universal exact proportionality fails whenever the background is nonconstant and two distinct funded likelihood ratios occur; universal small-error proportionality at arbitrary edges is impossible.

This negative theorem is compatible with Whitrow's low-exposure observation and the existing cubic small-edge law. It identifies the necessary scope restriction rather than contradicting the asymptotic theorem.

## 6. Sharp exposure-only theorem, including within one event

The representation in Section 2 immediately gives the particularly useful bound

$$
\boxed{\quad \frac{c}{\theta_j}\le R_{ji}\le1.\quad}
$$

Indeed $B_j\ge c$, so the $\nu$-harmonic mean of $B_j+z$ is at least $c+z$. Since every isolated cash fraction satisfies $\theta_j\le1$, all funded-stake ratios lie in $[c,1]$. Writing $S=1-c$ for **actual total simultaneous dollars invested**, both the within-event and global ratio spreads satisfy

$$
\boxed{\quad \max R-\min R\le S.\quad}
$$

This does not need bounded odds, small payout increments, or a fixed support. In advance of simultaneous optimization one can substitute $S\le\sum_j(1-\theta_j)$, by componentwise contraction, and cap this last upper bound at one. The statement extends to a funding threshold via the one-sided ratio value. (This cash bound was independently obtained by the primary-source agent.)

### Sharpness within an event at every exposure level

Fix rational $0<\gamma<1$, and let rational $t\downarrow0$. Let $A$ have probabilities $((1-t)/2,(1-t)/2,t)$, let $P(B=0)=\gamma$ and $P(B=1)=1-\gamma$, independently, and set

$$
z_A\in\{0,t,t^{-4}\},\qquad X=1+z_A+(t^{-2}-1)B.
$$

Normalize $W=hX$, $h=E_P(1/X)$, and price all three positive holdings by their exact shadow masses as in Section 5; overprice the two unused outcome claims by $(1+s_E)/2$. This again gives a rational, strict-overround market with the displayed portfolio as its unique optimum. Its cash is $c=h\to\gamma$.

For event $A$, raw background lies at $a=1$ and $b=t^{-2}$, with harmonic mean

$$
\theta_{\rm raw}=\frac1{\gamma+(1-\gamma)t^2}.
$$

Its retention curve is exactly

$$
R(z)=\frac{\gamma t^{-2}+1-\gamma+z}
{1+t^{-2}-\theta_{\rm raw}+z}.
$$

Therefore

$$
R(t)\longrightarrow\gamma,\qquad
R(t^{-4})\longrightarrow1,\qquad
\operatorname{spread}_A\longrightarrow1-\gamma.
$$

Together with $1-c\to1-\gamma$, this proves the exposure-only bound is sharp even if both ratios are required to belong to the **same** event. The sharpness claim is a limiting best-constant statement: all finite members have full support, positive cash, and two positive funded stakes in $A$.

For sharpness as exposure itself tends to zero, choose $\gamma=1-\epsilon$ and $t=\epsilon^2$. Direct expansion gives

$$
1-c=\epsilon+O(\epsilon^2),\qquad
\operatorname{spread}_A=\epsilon+o(\epsilon).
$$

Thus no uniform $o(S)$ bound, and in particular no universal quadratic or cubic bound in total dollars $S$ alone, can hold. The stronger cubic **small-payoff** spread theorem remains valid; the sharpness family has increasingly large payouts on increasingly rare outcomes.

### Exact cash, rather than limiting cash

The preceding construction can be calibrated to have cash **exactly** $\gamma$ at every finite member. This refinement was supplied by the root agent. Keep the probabilities of $A$ and its increments as above, and define

$$
C_0=\sum_{i=0}^2\frac{P(A=i)}{1+z_i},\qquad
C_1=\sum_{i=0}^2\frac{P(A=i)}{t^{-2}+z_i}.
$$

For all sufficiently small $t$, $C_1<\gamma<C_0$. Set

$$
P(B=0)=\beta_t:=\frac{\gamma-C_1}{C_0-C_1},\qquad
P(B=1)=1-\beta_t.
$$

Then $\beta_t\to\gamma$ and

$$
h=E(1/X)=\beta_tC_0+(1-\beta_t)C_1=\gamma
$$

exactly. Thus normalized cash is exactly $\gamma$, and the ratio formula in the preceding construction holds with $\gamma$ on its right-hand side replaced by $\beta_t$. It still gives $R(t)\to\gamma$ and $R(t^{-4})\to1$. All probabilities and prices are rational whenever $\gamma,t$ are rational. In particular,

$$
\boxed{\quad \sup\{\text{within-event ratio spread}:\text{cash exactly }\gamma\}=1-\gamma.\quad}
$$

The supremum is over independent finite strict-overround books and is already attained as a limit of these six-state books. For irrational $\gamma$ the same formulas prove the real-input statement; rational $\gamma$ admits rational certificates throughout. Taking $\gamma=1-\epsilon$ and $t=\epsilon^2$ yields exact exposure $S=\epsilon$ and spread $\epsilon+O(\epsilon^2)$, so the sharp first-order exposure result also holds at exactly specified exposures.
