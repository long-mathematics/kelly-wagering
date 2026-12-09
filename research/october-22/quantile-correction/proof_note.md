# The leading optimizer correction in finite-horizon quantile Kelly

Research derivation and audit record — 22 October 2026

## Status and scope

This note gives a proof of the leading optimizer correction and the next optimal-value term under the sole assumption that the ordinary-Kelly log payoff is nonlattice. It also derives a phase-dependent variational limit in the lattice case, including a rational ternary median example where a nonradial correction persists at order n^{-1/2}.

The lattice result determines the radial coefficient and the set of possible leading transverse radii. It does not assert that every direction on a limiting sphere is attained by exact optimizers, nor that the scalar maximizing radius is always unique. Selecting transverse directions requires finer asymptotics. Endpoint-phase second-order optimal values are not covered by the interior-phase value formula.

These are proofs derived in this research session, not an independently refereed manuscript. The accompanying numerical program is a floating-point diagnostic, not an exact algebraic or interval certificate. The original repository was not modified.

## 1. Model and notation

Fix a finite number m of outcomes, p_i>0 with sum p_i=1, positive prices q_i, and a fixed confidence level alpha in (0,1). A single wealth profile W is repeated independently n times, with

\[
 q\cdot W=1,\qquad X_n(W)=\prod_i W_i^{N_i},\qquad N\sim\operatorname{Multinomial}(n,p).
\]

For real-valued variables use the upper quantile

\[
 Q_\alpha(Y)=\sup\{y:\Pr(Y\ge y)\ge\alpha\}.
\]

Write

\[
 c_i=\log(p_i/q_i),\quad \mu=E_pc,\quad \ell_i=c_i-\mu,
 \quad\sigma^2=E_p\ell^2,\quad\kappa_3=E_p\ell^3,
 \quad z=\Phi^{-1}(1-\alpha).
\]

Throughout the nondegenerate results assume sigma>0, equivalently q is not proportional to p. Let

\[
 H=\{x:E_px=0\},\qquad
 \langle x,y\rangle_p=\sum_i p_ix_iy_i,\qquad \|x\|_p^2=E_px^2.
\]

Parametrize positive profiles by

\[
 W_i(x)=\frac{p_i}{q_i}\frac{e^{x_i}}{E_pe^x},\qquad x\in H,
 \quad K(x)=\log E_pe^x.
\]

Then r_i=q_iW_i=p_ie^{x_i}/E_pe^x, and

\[
 K(x)=D(p\Vert r),\qquad
 \log X_n(W(x))=n\mu+\sum_{t=1}^n(\ell+x)_{I_t}-nK(x). \tag{1}
\]

For a bounded local parameter h in H put x=h/sqrt(n), and set

\[
 F_n(h)=\log Q_\alpha(X_n(W(h/\sqrt n))).
\]

Finally,

\[
 V_{n,\alpha}=\frac1n\log\max_W Q_\alpha(X_n(W)).
\]

## 2. Uniform localization of exact optimizers

For any nonzero centered finite-state score u, standardizing u_I gives

\[
 \max_i\frac{|u_i|}{\|u\|_p}\le p_{\min}^{-1/2}.
\]

Consequently Berry–Esseen and quantile inversion imply, uniformly over all centered scores u,

\[
 Q_\alpha\left(\sum_{t=1}^n u_{I_t}\right)
 =z\sqrt n\,\|u\|_p+O(\|u\|_p). \tag{2}
\]

The upper-quantile convention is handled by applying the same CDF approximation to left limits. For u=0 the identity is exact.

Proper-support profiles eventually have zero alpha-quantile, since their probability of avoiding all omitted outcomes is at most (1-p_min)^n. Ordinary Kelly has a strictly positive quantile. Hence exact optimizers are positive for all sufficiently large n.

If x_n is the centered parameter of an exact optimizer, comparison with x=0 in (1)–(2) gives

\[
 K(x_n)\le \frac{|z|}{\sqrt n}\|x_n\|_p
   +\frac Cn(2\sigma+\|x_n\|_p). \tag{3}
\]

On H the function K is coercive, has its unique zero at 0, and grows at least linearly outside a bounded set: max_i x_i >= a||x||_p for some a>0 and K(x)>=max_i x_i+log p_min. Equation (3) first bounds x_n, then forces x_n to zero. Since K(x)>=c||x||_p^2 near zero, (3) then yields

\[
 \boxed{h_n:=\sqrt n\,x_n=O(1).} \tag{4}
\]

Thus only bounded local h need to be analyzed.

## 3. A universal radial first-order condition

The radial coefficient is determined without any arithmetic assumption.

Let u_n=ell+x_n, so u_n is the centered log-payoff of the optimal profile. Scaling u_n by a positive scalar t changes its quantile linearly. In the parametrization (1), the derivative of the objective along x(t)=tu_n-ell at t=1 gives the exact identity

\[
 Q_\alpha\left(\sum_{s=1}^n(u_n)_{I_s}\right)
    =nE_{r_n}u_n,\qquad r_n=qW_n. \tag{5}
\]

This derivative exists even if the quantile is tied, because positive scaling preserves all score orderings.

By (2) and (4), the left side is z sigma sqrt(n)+O(1). Expanding the right side using r_n=p exp(h_n/sqrt(n))/E_p exp(h_n/sqrt(n)) gives

\[
 nE_{r_n}u_n=\sqrt n\,\langle h_n,\ell\rangle_p+O(1).
\]

Therefore every exact optimizer satisfies

\[
 \boxed{\beta_n:=\frac{\langle h_n,\ell\rangle_p}{\sigma}
       =z+O(n^{-1/2}).} \tag{6}
\]

Any leading departure from the Gaussian answer must be orthogonal to ell in the Fisher metric.

## 4. Uniform first-order Edgeworth lemma near a nonlattice score

### Lemma

Suppose ell_I is nonlattice: its support is not contained in a+d Z for any d>0. For each fixed R, consider the triangular family

\[
 Y_{n,h}=(\ell+h/\sqrt n)_I,\qquad h\in H,\quad\|h\|_p\le R.
\]

Let sigma_{n,h}^2=E Y_{n,h}^2 and kappa_{n,h}=E Y_{n,h}^3. Uniformly in h and t,

\[
 \Pr\left\{\frac{\sum_{s=1}^nY_{n,h,s}}{\sigma_{n,h}\sqrt n}\le t\right\}
 =\Phi(t)+\frac{\kappa_{n,h}}{6\sigma_{n,h}^3\sqrt n}
       (1-t^2)\phi(t)+o(n^{-1/2}). \tag{7}
\]

No quantitative Diophantine or strong Cramer condition is required.

### Proof

Normalize each row to variance one. All row variables are uniformly bounded, their variances stay bounded away from zero, and their characteristic functions converge uniformly on each bounded frequency interval to that of ell_I/sigma.

For every fixed 0<delta<A<infinity, nonlatticeness gives

\[
 \sup_{\delta\le|t|\le A}|E e^{it\ell_I/\sigma}|<1.
\]

The same strict bound, weakened slightly, holds for every sufficiently large row uniformly in h.

Apply Esseen smoothing with cutoff A sqrt(n). At low normalized frequencies, the uniformly bounded fourth moments give the usual cubic characteristic-function expansion, whose integrated remainder is O(n^{-1}). Between a small power of n and delta sqrt(n), Gaussian decay makes the integral negligible. Between delta sqrt(n) and A sqrt(n), the preceding strict bound gives exponentially small contributions. The smoothing remainder is C/(A sqrt(n)), with C independent of A because the Edgeworth approximant has uniformly bounded derivative.

Thus for every fixed A,

\[
 \limsup_{n\to\infty}\sqrt n\sup_{h,t}|\text{CDF}-\text{Edgeworth}|\le C/A.
\]

Let A tend to infinity after n. This proves (7). This order of limits is why no bound on large-frequency recurrences is needed. A signed Edgeworth approximant can be used in the standard smoothing inequality; alternatively, modify its exponentially small tails to obtain a monotone approximant without changing the stated error.

The argument permits individual finite-n rows to be lattice. Only the limiting score must be nonlattice.

### Quantile corollary

The error in (7) is uniform for both CDFs and left CDFs. The approximant has positive derivative near z. Inversion therefore gives a standardized quantile error o(n^{-1/2}), hence an unnormalized error o(1):

\[
 Q_\alpha\left(\sum_{s=1}^nY_{n,h,s}\right)
 =z\sigma_{n,h}\sqrt n
   +\frac{\kappa_{n,h}}{6\sigma_{n,h}^2}(z^2-1)+o(1). \tag{8}
\]

All errors remain uniform for bounded h.

## 5. Nonlattice optimizer and optimal-value theorem

Define

\[
 C_\alpha=\frac{\kappa_3}{6\sigma^2}(z^2-1),\qquad
 h_*=(z/\sigma)\ell.
\]

Expanding the variance and the entropy normalization in (8) gives

\[
 F_n(h)=n\mu+\sigma z\sqrt n+C_\alpha
       +\frac z\sigma\langle\ell,h\rangle_p
       -\frac12\|h\|_p^2+o(1). \tag{9}
\]

Equivalently,

\[
 F_n(h)=n\mu+\sigma z\sqrt n+C_\alpha+\frac{z^2}{2}
       -\frac12\|h-h_*\|_p^2+o(1). \tag{10}
\]

The error is uniform on bounded subsets of H. Localization (4), comparison with h_*, and (10) prove, for every exact maximizing sequence,

\[
 \boxed{h_n\longrightarrow(z/\sigma)\ell.} \tag{11}
\]

Equivalently,

\[
 \boxed{q_iW_{n,i}
 =p_i+\frac{z}{\sigma\sqrt n}p_i\ell_i+o(n^{-1/2}).} \tag{12}
\]

Also,

\[
 \boxed{V_{n,\alpha}
 =\mu+\frac{\sigma z}{\sqrt n}
 +\frac1n\left[\frac{z^2}{2}
      +\frac{\kappa_3}{6\sigma^2}(z^2-1)\right]+o(n^{-1}).} \tag{13}
\]

The optimized quantile divided by the ordinary-Kelly quantile tends to exp(z^2/2). At the median z=0, all exact optimizers satisfy W_n-W^K=o(n^{-1/2}), and

\[
 V_{n,1/2}=\mu-\frac{\kappa_3}{6\sigma^2n}+o(n^{-1}).
\]

This does not give an O(n^{-1}) optimizer rate at the median. Such a rate would require more than the first-order Edgeworth error used here.

There is also a local regret identity: for bounded h,

\[
 \log\frac{\max_WQ_\alpha(X_n(W))}{Q_\alpha(X_n(W(h/\sqrt n)))}
 =\tfrac12\|h-h_*\|_p^2+o(1)
\]

uniformly on compact sets. This is the local Fisher-metric stability of the nonlattice optimizer.

## 6. Lattice notation and phase

Suppose ell_I has maximal span d>0: ell_i=a+d k_i with integers k_i and gcd of their differences equal to one. Write

\[
 S_n=\sum_{s=1}^n\ell_{I_s},\qquad
 b_n=Q_\alpha(S_n),\qquad
 \pi_n=\Pr(S_n=b_n).
\]

The proportion of the tied quantile layer needed to reach confidence alpha is

\[
 \boxed{\theta_n=
  \frac{\alpha-\Pr(S_n>b_n)}{\Pr(S_n=b_n)}\in(0,1].} \tag{14}
\]

We have b_n=sigma z sqrt(n)+O(1), and the lattice local CLT gives

\[
 \pi_n\sim\frac{d\phi(z)}{\sigma\sqrt n}.
\]

Decompose a local perturbation uniquely as

\[
 h=\beta\ell/\sigma+v,\qquad
 \langle v,\ell\rangle_p=0,\quad E_pv=0,\quad\tau=\|v\|_p.
\]

Then ||h||_p^2=beta^2+tau^2. If m>=3, every tau>=0 is realizable by some transverse v; for m=2 only tau=0 is possible.

## 7. Conditional Gaussian layers: the key lattice lemma

For a fixed transverse v with tau>0, put T_n(v)=n^{-1/2}sum v_{I_s}. For every fixed integer j,

\[
 \mathcal L\left(T_n(v)\mid S_n=b_n+dj\right)
 \Longrightarrow N(0,\tau^2),\qquad
 \frac{\Pr(S_n=b_n+dj)}{\pi_n}\to1. \tag{15}
\]

Both statements hold for convergent triangular sequences of bounded v and bounded j, provided the limiting tau is positive.

### Proof by Fourier inversion

Invert the lattice coordinate over one fundamental frequency interval. Away from the unique resonance at zero, maximal span gives a characteristic-function modulus uniformly below one. At frequencies of size n^{-1/2}, the joint characteristic function has Gaussian expansion. The mixed covariance vanishes because E_p(ell v)=0. After integrating the lattice coordinate, its normal factor is d phi(z)/(sigma sqrt(n)); the remaining conditional characteristic function tends to exp(-tau^2 t^2/2). Levy continuity gives (15). Compactness supplies the asserted triangular-array uniformity.

### A summable bound for remote layers

Passing from finitely many layers to an infinite sum requires more than conditional weak convergence. For bounded v and bounded local thresholds, there are C,c>0 such that the crossing contribution from layer j is bounded by

\[
 \sqrt n\Pr\{S_n=b_n+dj,\ |T_n(v)|\ge c_0|j|-C_0\}
 \le C e^{-c j^2} \tag{16}
\]

outside a fixed bounded set of j.

To see this, use exponential tilting by exp(t T_n(v)), with t proportional to |j| and sign chosen for the required tail. The original moment generating function is at most exp(Ct^2), since v is centered and bounded. Under the tilt, the categorical probabilities stay in a compact positive simplex whenever |j|<=C_1 sqrt(n). The maximal lattice point probability is then uniformly O(n^{-1/2}). Markov's inequality, with a sufficiently small proportionality constant in t, gives exp(-c j^2)/sqrt(n). Layers with |j|>C_1 sqrt(n) cannot cross the threshold at all, because T_n(v) is bounded by a constant times sqrt(n). This proves (16).

The local atom bound under tilted laws follows directly by integrating the absolute characteristic function over the lattice fundamental interval; it is uniform for probabilities in a compact positive simplex.

## 8. The explicit lattice quantile-response function

For tau>0 define

\[
 H_{d,\tau}(y)=\sum_{j\in\mathbb Z}
 \left[\overline\Phi\left(\frac{y-dj}{\tau}\right)
       -\mathbf1_{\{j\ge1\}}\right]. \tag{17}
\]

The series is absolutely convergent. It is continuous and strictly decreasing in y, with

\[
 H_{d,\tau}(0)=\tfrac12,\quad
 H_{d,\tau}(d/2)=0,\quad
 H_{d,\tau}(-d/2)=1,\quad
 H_{d,\tau}(y+d)=H_{d,\tau}(y)-1.
\]

For 0<theta<1 define Y_{d,theta}(tau) as its unique solution to H_{d,tau}(Y)=theta, and set Y_{d,theta}(0)=0. In particular |Y|<d/2 for tau>0. The equivalent Fourier representation is

\[
 H_{d,\tau}(y)=\tfrac12-\frac yd
 -\sum_{k\ge1}\frac{e^{-2\pi^2k^2\tau^2/d^2}}{\pi k}
                      \sin(2\pi ky/d). \tag{18}
\]

The direct paired normal-tail series is preferable for small tau; the Fourier series is preferable for larger tau.

For fixed interior theta, as tau decreases to zero,

\[
 Y_{d,\theta}(\tau)
 =\tau\Phi^{-1}(1-\theta)+o(\tau). \tag{19}
\]

Indeed, on the scale y=tau s all nonzero layers have exponentially small crossing probabilities, leaving H=barPhi(s)+o(1).

Define

\[
 J_{d,\theta}(\tau)=Y_{d,\theta}(\tau)-\tau^2/2,
 \quad K_d(\theta)=\max_{\tau\ge0}J_{d,\theta}(\tau),
 \quad \mathcal T_d(\theta)=\operatorname{argmax}_{\tau\ge0}J_{d,\theta}(\tau). \tag{20}
\]

The maximum exists: J is continuous at zero for interior theta and tends to minus infinity. Moreover, any positive maximizing radius is less than sqrt(d).

The following classification is exact:

* For 1/2<=theta<1, K_d(theta)=0 and T_d(theta)={0}. This follows from Y<=0 for tau>0.
* For 0<theta<1/2, K_d(theta)>0 and every maximizing radius is strictly positive. This follows from the positive linear term in (19), which dominates tau^2/2 near zero.

No claim of uniqueness of the positive scalar maximizer is needed.

## 9. Lattice local variational theorem

Consider a subsequence such that theta_n tends to theta in (0,1). Uniformly for bounded h=beta ell/sigma+v,

\[
 \boxed{F_n(h)-(n\mu+b_n)
 \longrightarrow
 z\beta+Y_{d,\theta}(\|v\|_p)
       -\tfrac12\beta^2-\tfrac12\|v\|_p^2.} \tag{21}
\]

### Proof

Before entropy normalization, the score is

\[
 S_n+\frac1{\sqrt n}\sum h_{I_s}
 =\left(1+\frac\beta{\sigma\sqrt n}\right)S_n+T_n(v).
\]

At a threshold b_n+beta z+y, the tail probability minus P(S_n>b_n), divided by pi_n, converges to H_{d,tau}(y) when tau>0. For each fixed layer this follows from (15); summing is justified by (16). Since H is strictly decreasing, quantile inversion gives the offset beta z+Y_{d,theta}(tau).

If v tends to zero, bracket the quantile by thresholds with offsets beta z plus or minus epsilon, where 0<epsilon<d/2. Conditional convergence on the zero layer and the remote-layer bound show limiting normalized tail increments 0 and 1 respectively. Interior theta lies strictly between them, so the quantile offset tends to beta z. This also proves uniformity at tau=0, by a compactness/subsequence argument.

Finally nK(h/sqrt(n))=||h||_p^2/2+o(1) uniformly for bounded h. This proves (21).

### Optimizer and value conclusions for m>=3

Every exact maximizing sequence has

\[
 \beta_n\to z,\qquad
 \operatorname{dist}(\|v_n\|_p,\mathcal T_d(\theta))\to0. \tag{22}
\]

Also,

\[
 \boxed{nV_{n,\alpha}
 =n\mu+b_n+\frac{z^2}{2}+K_d(\theta)+o(1).} \tag{23}
\]

These follow from (4), compact-uniform convergence (21), and comparison with a fixed maximizing h. The limiting objective depends on the transverse direction only through its Fisher norm. It therefore does not select the direction itself.

The best radial strategy has log quantile n mu+b_n+z^2/2+o(1). Hence the global-to-radial quantile ratio tends to exp(K_d(theta)). It is strictly greater than one exactly when theta<1/2.

For m=2, replace the transverse maximization by tau=0; the result agrees with the binary correction theorem.

## 10. Endpoint phases and the limit of this result

The value formula (23) is asserted only for interior limiting phases. The leading optimizer nevertheless has a simple conclusion at both endpoints.

If theta_n tends to 0 or 1, then every exact optimizer has ||v_n||_p tending to zero, and hence h_n tends to z ell/sigma.

To prove this, suppose along a further subsequence ||v_n|| tends to tau>0. The positive-tau version of the tail calculation remains valid at the endpoints. At phase 0 its quantile response is Y=d/2; at phase 1 it is Y=-d/2. At phase 0, replacing tau by any smaller fixed positive radius improves the limiting objective by the reduction in quadratic cost. At phase 1 the radial profile already improves the limiting objective. Both contradict optimality.

The endpoint value problem is singular: at phase 0 and positive tau, Y=d/2, while at tau=0 the unperturbed quantile offset is zero. Joint limits theta_n->0 and tau_n->0 may require more information than theta_n's limit. No universal endpoint second-order value formula is claimed here.

Together with the interior theorem, this determines the leading radial coefficient and the set of possible transverse radii for every subsequential phase. In particular, a nonzero leading transverse correction is possible only at interior phases below one half.

## 11. Recovering the lattice phase from the usual Edgeworth correction

At a lattice value b=sigma z sqrt(n)+O(1), the continuity-corrected first-order expansion gives

\[
 \Pr(S_n>b)=\alpha-
 \frac{\phi(z)}{\sigma\sqrt n}
 \left[b-\sigma z\sqrt n+\frac d2-C_\alpha\right]
 +o(n^{-1/2}). \tag{24}
\]

Combining with the local mass expansion gives

\[
 \boxed{b_n=\sigma z\sqrt n+C_\alpha
                  +d(\theta_n-1/2)+o(1).} \tag{25}
\]

Thus (23), along interior phase subsequences, can also be written

\[
 V_{n,\alpha}=\mu+\frac{\sigma z}{\sqrt n}
 +\frac1n\left[C_\alpha+d(\theta-1/2)
                    +\frac{z^2}{2}+K_d(\theta)\right]+o(n^{-1}).
\]

Formula (24) follows by summing the lattice local Edgeworth expansion with Euler–Maclaurin, or from the classical continuity-corrected lattice Edgeworth expansion. Its half-span sign is fixed by the use of the strict tail P(S_n>b).

## 12. A rational ternary median counterexample to universal radial correction

Take

\[
 p=(1/2,1/4,1/4),\qquad q=(1/4,1/4,1/2),\qquad\alpha=1/2.
\]

Then W^K=(2,1,1/2), c=(d,0,-d) with d=log 2, and

\[
 \mu=d/4,\qquad\sigma^2=11d^2/16,
 \qquad\kappa_3=-9d^3/32,\qquad C_{1/2}=3d/44.
\]

Let K_n=N_1-N_3, so S_n=d(K_n-n/4). If m_n is the upper median of K_n, the lattice expansion gives

\[
 \theta_n=m_n-n/4+19/44+o(1).
\]

Since theta_n lies in (0,1], and each of the four residue cases stays a positive distance from both endpoints, this determines m_n uniquely for all sufficiently large n in each residue class:

| n mod 4 | m_n - n/4 | limiting theta | leading transverse correction |
|---|---:|---:|---|
| 0 | 0 | 19/44 | nonzero |
| 1 | -1/4 | 2/11 | nonzero |
| 2 | 1/2 | 41/44 | zero |
| 3 | 1/4 | 15/22 | zero |

The transverse space is one-dimensional, spanned by

\[
 v=(1,-4,2),\qquad E_pv=0,\quad E_p(\ell v)=0,
 \quad\|v\|_p^2=11/2.
\]

Therefore on the first two residue classes, all exact optimizers stay a positive distance from the radial prediction after scaling by sqrt(n). Their possible leading corrections have the form

\[
 h=\pm\frac\tau{\sqrt{11/2}}(1,-4,2),
 \qquad\tau\in\mathcal T_{\log2}(\theta),
\]

whereas on the other two classes h_n tends to zero. In price-weighted allocations this becomes

\[
 \sqrt n(r_n-p)
 \approx\pm\frac\tau{\sqrt{11/2}}(1/2,-1,1/2).
\]

This is an asymptotic counterexample, not just a finite-n failure. At the median the smooth Gaussian formula predicts h=0, but two infinite residue classes have a provably nonzero leading transverse correction.

Numerical maximization of the scalar limiting problem gives approximately:

| theta | a maximizing tau | K_d(theta) | exp(K_d(theta)) |
|---|---:|---:|---:|
| 19/44 | 0.1701209 | 0.01473134 | 1.01484038 |
| 2/11 | 0.2647958 | 0.17374868 | 1.18975652 |

These decimals are not interval-certified, and uniqueness is not claimed. Strict positivity and the residue-class conclusions follow analytically from the theorem, independently of these computations.

For a simple explicit positive lower bound in the first row, take tau=0.1 and y=0.015. The zero-layer tail is barPhi(0.15)>0.44, and the sum of adverse neighboring-layer tails is less than 10^{-9}; hence H_{log 2,0.1}(0.015)>19/44. Thus Y>0.015 and K_{log2}(19/44)>0.01. This already certifies a limiting multiplicative gain greater than e^{0.01} over the radial strategy on n divisible by four.

## 13. Numerical diagnostics

The script computes the scalar phase problem and evaluates fixed local perturbations directly by conditional binomial summation, without Monte Carlo.

For the rational median example, computed phases at n=1000,1001,1002,1003 were approximately

0.43182617, 0.18183140, 0.93178680, 0.68179620,

consistent with the four limits above. Direct evaluation of the predicted transverse radius on increasing horizons approaches the positive limiting gains, with oscillations caused by finer conditional count spacings.

A separate nonlattice test uses p=(1/3,1/3,1/3), q=(1/6,1/3,1/2), alpha=0.2. Its logarithmic payoff differences involve log 2 and log 3 and are noncommensurable. The predicted radial log gain is z^2/2=0.35416315, and adding a transverse perturbation of Fisher norm 0.3 lowers the limiting gain to 0.30916315. Direct evaluations show convergence but substantial nonmonotone finite-n resonances; nonlatticeness alone gives no useful uniform rate. In particular, a perturbed score can be unusually close to a lattice at an intermediate horizon. This is consistent with, not a contradiction to, the cutoff proof in Section 4.

## 14. What is settled and what remains

Settled by the proofs above:

1. The leading multivariate optimizer correction in every nonlattice market, without an added Diophantine hypothesis.
2. The complete 1/n optimal-value coefficient in that case.
3. A universal leading radial component in every nondegenerate market.
4. A one-dimensional phase-dependent variational law for leading lattice transverse radii, and an interior-phase 1/n value law.
5. A rational ternary median counterexample to the unrestricted radial conjecture.

Not settled here:

1. Higher-order selection among different transverse directions, or a proof of uniqueness of the scalar positive maximizing radius.
2. A universal second-order optimal-value formula at endpoint phases, especially theta_n->0 with simultaneously shrinking transverse perturbations.
3. Quantitative convergence rates under bare nonlatticeness; these depend on additional arithmetic information.
4. Higher-order optimizer expansions beyond the leading n^{-1/2} scale.

The proportional-price case sigma=0 is a separate degeneracy, already treated in the earlier audit: optimistic quantiles have a leading Fisher-radius correction, the median has the smaller O(n^{-1}) optimizer scale, and conservative quantiles eventually select the constant profile exactly.

## References and provenance

The optimization conclusions in this note are derived above. The classical probabilistic inputs are Berry–Esseen, Fourier smoothing, lattice local limits, and first-order Edgeworth expansion.

* C.-G. Esseen, *Fourier analysis of distribution functions: A mathematical study of the Laplace–Gaussian law*, Acta Mathematica 77 (1945), 1–125.
* D. Dolgopyat and K. Fernando, *An error term in the Central Limit Theorem for sums of discrete random variables*, arXiv:2303.10235. Its introduction records the nonlattice criterion for a first-order Edgeworth expansion and explains the higher-order arithmetic obstructions for finitely supported laws.
* J. E. Kolassa and P. McCullagh, *Edgeworth Series for Lattice Distributions*, Annals of Statistics 18 (1990), 981–985. Used for the continuity-corrected lattice expansion underlying (24).
* C. D. Long, *Exact Finite-Horizon Quantile Kelly for Repeated Multi-Outcome Events*, arXiv:2604.17577; and the conversation's 22 October 2026 information-geometric reassessment.
