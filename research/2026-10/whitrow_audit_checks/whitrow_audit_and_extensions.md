# Whitrow asymptotics: proof audit and information-geometric extensions

**Date:** October 22, 2026  
**Status:** Research audit and derivations, not a revised submission or an external referee report. Original repository files have not been changed. Mathematical derivations and numerical checks are distinguished from literature priority.

## 1. Source and audit scope

The principal source is Christopher D. Long, *Optimal Parlay Wagering and Whitrow Asymptotics: A State-Price and Implicit-Cash Treatment*, arXiv:2603.26620v1, repository path `papers/2603.26620-parlays-whitrow/arxiv-v1/optimal_parlay_whitrow_revised.tex`, blob `d35f78917d6e916df47f323730b40169f2a0fd82`.

The companion source is *Utility-Invariant Support Selection and Eventwise Decoupling for Simultaneous Independent Multi-Outcome Bets*, arXiv:2603.24064v1, especially its threshold identity. The repository preserves the original submissions and distinguishes them from later research.

The previous response's componentwise contraction, inverse-wealth variance identity, increasing retention ratio, shadow-marginal preservation, reverse-KL coupling, and sharp quartic coefficient are correct under the stated positive-cash/proper-support hypotheses. Strict overround gives a convenient sufficient hypothesis that eliminates those two separate conditions in the logarithmic problem.

Necessary repairs to the original manuscript:

1. Proposition 2.1 must permit cash equal to 1. Positive cash alone does not imply uniqueness of stakes in a fair market. Under strict overround the cash/stake solution is unique; without it, distinguish wealth uniqueness from portfolio uniqueness.
2. The inactive KKT inequality is weak, not strict. Equality occurs at a threshold tie.
3. In the cubic proof, `E[Z_j u_j] V_j` is generally order epsilon cubed, not order epsilon to the fourth. Its contribution is already correctly retained in the displayed score decomposition; the explanatory sentence is wrong.
4. Independence factors cross expectations; it does not make products of nonzero means vanish. The cross terms in the second moment of the background are order epsilon to the fourth.
5. The vector-valued mean-value identity with one common intermediate point is not justified. Replace it with the integral of the Jacobian along the segment.
6. Moment expansions alone do not justify the asserted differentiability in epsilon needed for the implicit-function theorem. This can be repaired without adding smoothness: uniform strong concavity and the score expansion give the claimed stake expansion directly.
7. The quartic proof's assertion that every mixed moment contains a first moment is false: `E[u_j^2 u_k^2]` does not. The quartic conclusion survives. Shadow-centered orthogonality below replaces this argument entirely.
8. The two-positive-binary-bet formula is correct. State the positive-edge, nondegenerate domain when presenting it as a no-short-selling solution.

These repairs do not overturn the principal asymptotic conclusions.

## 2. Setup and the positive-cash lemma

There are finitely many independent events. Event j has strictly positive probabilities p_ji and prices pi_ji. For the main exact results assume

\[
\sum_i\pi_{ji}>1
\]

for each event. Singles stakes satisfy c + sum(s_ji) = 1, with c,s nonnegative, and wealth is

\[
W=c+\sum_j\frac{s_{j,I_j}}{\pi_{j,I_j}}.
\]

Every log-optimal wealth is positive in every state, since the all-cash portfolio has finite value. No event can have every outcome funded: reducing all of its top-ups by a sufficiently small common amount t and adding the released cost to cash increases wealth in every state by `(sum_i pi_ji - 1)t`. Hence each event has an unfunded outcome. Independence and positive probabilities make the simultaneous occurrence of such outcomes possible. Consequently optimal cash is positive.

Let c_j be the isolated Kelly cash, including c_j=1 in a no-trade event, and define

\[
s^0_{ji}=(p_{ji}-c_j\pi_{ji})_+,
\qquad F_j(i)=c_j+s^0_{ji}/\pi_{ji},
\qquad q_j(i)=p_{ji}/F_j(i).
\]

Then

\[
q_j(i)=\min\{\pi_{ji},p_{ji}/c_j\},\quad \sum_iq_j(i)=1.
\]

Write P for the true product law and Q_0 for the product of the q_j. The full-parlay optimizer has wealth

\[
F=\prod_jF_j,\qquad P=Q_0F.
\]

Pointwise multiplication of a measure and a positive function is used throughout.

## 3. Exact contraction and its equality/shape statements

Let s,c be the simultaneous singles optimum. Fix an event j and set

\[
B_j=c+\sum_{k\ne j}s_{k,I_k}/\pi_{k,I_k},\quad
H_j(z)=\mathbb E_P(B_j+z)^{-1},\quad \Phi_j(z)=H_j(z)^{-1}.
\]

The log multiplier is 1: multiply each active stationarity equation by its stake, include cash, and sum. Thus `E_P(1/W)=1`. An active outcome satisfies

\[
(p_{ji}/\pi_{ji})H_j(s_{ji}/\pi_{ji})=1.
\]

If A is the funded set for j, conditioning the cash equation gives

\[
1=\sum_{i\in A}\pi_{ji}+
\left(1-\sum_{i\in A}p_{ji}\right)H_j(0).
\]

The active and inactive inequalities identify exactly the isolated support and show

\[
H_j(0)=1/c_j.
\]

This step establishes support invariance; it does not assume it.

Put

\[
K_j(z)=\frac{\operatorname{Var}_P((B_j+z)^{-1})}
{[\mathbb E_P(B_j+z)^{-1}]^2}.
\]

Differentiation gives

\[
\Phi_j'(z)=1+K_j(z),
\]

and, writing M_r(z)=E_P(B_j+z)^{-r},

\[
\Phi_j''(z)=-2\frac{M_1M_3-M_2^2}{M_1^3}\le0.
\]

The last inequality is Cauchy--Schwarz. It is strict if B_j is nonconstant.

For every funded outcome,

\[
\boxed{\ s^0_{ji}-s_{ji}
=\pi_{ji}\int_0^{s_{ji}/\pi_{ji}}K_j(t)\,dt.\ }
\]

Consequently, with kappa_j=K_j(0),

\[
\boxed{\ \frac{s^0_{ji}}{1+\kappa_j}\le s_{ji}\le s^0_{ji}.\ }
\]

The same inequalities hold trivially at inactive outcomes. If B_j is nonconstant, every positive stake contracts strictly.

More precisely, define `g_j(d)=Phi_j^{-1}(c_j+d)` for d>=0. Then g_j(0)=0, g_j is increasing and convex, and

\[
\frac1{1+\kappa_j}\le g_j'(d)\le1,
\qquad \frac{s_{ji}}{\pi_{ji}}=g_j\left(\frac{s^0_{ji}}{\pi_{ji}}\right).
\]

Thus the retention ratio `s_ji/s^0_ji` increases with the likelihood ratio p_ji/pi_ji. If the background is nonconstant, it increases strictly between distinct funded ratios. Exact proportionality within an event then occurs only if all its funded likelihood ratios coincide (including the trivial one-funded-outcome case). If the background is constant, contraction disappears.

The map also shows that eventwise payout variance cannot increase: for an independent copy D' of D, variance equals one half the expectation of `(D-D')^2`, and g_j is 1-Lipschitz.

These exact results require only that the distinguished event be independent of its entire background. The background can itself be a correlated portfolio in a more general market, provided the same cash/stake stationarity conditions hold.

## 4. Shadow marginals and the two information projections

Define the singles shadow

\[
Q_*(I)=P(I)/W_*(I).
\]

Cash stationarity normalizes it. Conditioning on event j gives

\[
(Q_*)_j(i)=p_{ji}H_j(s_{ji}/\pi_{ji})
=\begin{cases}\pi_{ji},&s_{ji}>0,\\p_{ji}/c_j,&s_{ji}=0.\end{cases}
\]

Hence

\[
\boxed{(Q_*)_j=q_j\quad\hbox{for every }j.}
\]

For any probability Q with Q_j(i)<=pi_ji and any feasible singles wealth W, `E_Q W<=1`. Jensen gives

\[
\mathbb E_P\log W-D(P\|Q)
=\mathbb E_P\log\frac{WQ}{P}\le\log\mathbb E_QW\le0.
\]

Equality is attained at W_* and Q_*. Therefore

\[
V_{\rm sing}=\min_{Q:\,Q_j\le\pi_j}D(P\|Q)
=\min_{Q:\,Q_j=q_j\ \forall j}D(P\|Q).
\]

This is a reverse-KL coupling problem. The full-parlay shadow is Q_0, the independent coupling of the same marginals.

A second, different projection identity is useful. Since every funded single is priced exactly by Q_0,

\[
R_*=Q_0W_*\quad\hbox{is a probability law},
\]

and

\[
\boxed{V_{\rm par}-V_{\rm sing}=D(P\|R_*).}
\]

Thus the loss is an ordinary KL approximation error for a density relative to Q_0 constrained to be additive. It is **not**, in general, the mutual information `D(Q_*||Q_0)`.

The gap is strictly positive exactly when at least two isolated wealth factors F_j are nonconstant. Indeed, a product of two nonconstant positive factors has a nonzero rectangular mixed difference and cannot be additive. Conversely, a product with at most one nonconstant factor is already attainable by singles.

## 5. A support-free, intrinsic Whitrow expansion

Define

\[
u_j=F_j-1,\quad
v_j=\mathbb E_{q_j}u_j^2=\chi^2(p_j\|q_j),\quad
\eta=\sum_j\|u_j\|_\infty,\quad S_{-j}=\sum_{k\ne j}v_k.
\]

Important exact identities are

\[
\mathbb E_{q_j}u_j=0,\quad
\mathbb E_{p_j}u_j=v_j,\quad
\operatorname{Var}_{p_j}u_j=v_j+\mathbb E_{q_j}u_j^3-v_j^2.
\]

For all sufficiently small eta, with an absolute constant in the remainder, every positive isolated stake satisfies

\[
\boxed{\frac{s_{ji}}{s^0_{ji}}
=1-S_{-j}+O(\eta S_{-j}).}
\]

No differentiability in a common edge parameter, fixed support, or lower bound on individual positive stakes is required. The estimate is uniform in the number of events when eta is small. Zero isolated stakes remain zero.

### Proof

Let b_j=1-c_j and D_j^0=s^0_{j,I_j}/pi_{j,I_j}. There is an inactive outcome, so b_j<=||u_j||_infty and D_j^0<=2||u_j||_infty. Exact contraction implies total simultaneous stakes are at most sum b_j<=eta. Hence cash is at least 1-eta and all denominators B_j+t encountered in the variance identity lie in `[1-eta,1+2eta]`.

For random X and an independent copy X',

\[
\operatorname{Var}(f(X))=\tfrac12\mathbb E(f(X)-f(X'))^2.
\]

Apply this to f(x)=1/(x+t). Its derivative on the displayed interval has absolute value `1+O(eta)`. Consequently

\[
K_j(t)=(1+O(\eta))\operatorname{Var}(B_j).
\]

Independence and the 1-Lipschitz maps g_k give first

\[
\kappa_j\le C\sum_{k\ne j}\operatorname{Var}_{p_k}(D_k^0)
\le C\sum_kv_k\le C\eta^2.
\]

Since `g_k' >= 1/(1+kappa_k)`, the same independent-copy identity gives

\[
\operatorname{Var}_{p_k}(g_k(D_k^0))
=(1+O(\eta^2))\operatorname{Var}_{p_k}(D_k^0).
\]

The exact variance identity for u_k then yields

\[
\operatorname{Var}(B_j)=(1+O(\eta))S_{-j}.
\]

Thus K_j(t)=(1+O(eta))S_{-j} uniformly. Integrating the exact contraction identity gives

\[
s^0_{ji}=s_{ji}[1+S_{-j}+O(\eta S_{-j})].
\]

Since sum v_k<=eta^2, inversion proves the claim.

### Relation to the original theorem

Under the manuscript's moment assumptions, on a regular fixed support,

\[
s_j^0=\alpha_j\varepsilon+O(\varepsilon^2),\quad
\alpha_j=C_j^{-1}a_j,\quad
v_j=t_j\varepsilon^2+O(\varepsilon^3),\quad
t_j=a_j^TC_j^{-1}a_j.
\]

For a fixed number of events eta=O(epsilon), so the intrinsic theorem immediately yields

\[
s_j=s_j^0-\Bigl(\sum_{k\ne j}t_k\Bigr)\alpha_j\varepsilon^3
+O(\varepsilon^4).
\]

The first-order stake formula can be obtained without the implicit-function theorem. Bounded returns and a uniformly positive second-moment matrix make the objective uniformly strongly concave on the budget simplex. Its gradient at zero is O(epsilon), so the optimizer is O(epsilon); expanding its active score then gives `0=mu-Ms+O(||s||^2)`.

### A common proportionality factor

If S=sum_j v_j, then

\[
\left|\frac{s_{ji}}{s^0_{ji}}-(1-S)\right|
\le v_j+C\eta S.
\]

Thus a nearly common fraction emerges when no individual event contributes much of the total shadow chi-square discrepancy. This distinguishes the empirical common-factor observation from the exact eventwise statement.

## 6. Sharp value loss without fixed-support assumptions

Under Q_0 the u_j are independent and centered. Put

\[
F=\prod_j(1+u_j),\quad T_1=1+\sum_ju_j,\quad H_1=F-T_1.
\]

Different products `u_A=product_{j in A}u_j` are orthogonal. Therefore

\[
\mathbb E_{Q_0}H_1^2
=\sum_{|A|\ge2}\prod_{j\in A}v_j
=\prod_j(1+v_j)-1-\sum_jv_j.
\]

For sufficiently small eta, T_1 is a feasible singles portfolio (stack the isolated stakes), and both F and W_* are uniformly `1+O(eta)`. Both have Q_0-mean 1. The Bregman identity for f(x)=x log x is

\[
D(Q_0F\|Q_0W)=\mathbb E_{Q_0}[F\log(F/W)-F+W].
\]

On an interval `1+O(eta)`, f''(x)=1+O(eta), so this is

\[
(\tfrac12+O(\eta))\mathbb E_{Q_0}(F-W)^2.
\]

The function H_1 is orthogonal to every additive function. In particular,

\[
\mathbb E_{Q_0}(F-W_*)^2
=\mathbb E_{Q_0}H_1^2+\mathbb E_{Q_0}(T_1-W_*)^2.
\]

Use W_* for the lower bound and T_1 for the upper bound. This proves

\[
\boxed{V_{\rm par}-V_{\rm sing}
=(\tfrac12+O(\eta))\left[\prod_j(1+v_j)-1-\sum_jv_j\right].}
\]

The constants are uniform for small eta, including changing supports. This implies

\[
V_{\rm par}-V_{\rm sing}
=\frac{\varepsilon^4}{2}\sum_{j<k}t_jt_k+O(\varepsilon^5)
\]

under the manuscript's regular fixed-m setting.

In that setting, moving from isolated singles to optimal simultaneous singles changes stakes by O(epsilon^3), so it improves growth only by O(epsilon^6). More precisely,

\[
G_{\rm sing}(s^*)-G_{\rm sing}(s^0)
=\frac{\varepsilon^6}{2}\sum_jt_j\left(\sum_{k\ne j}t_k\right)^2+O(\varepsilon^7),
\]

using the repaired cubic stake expansion and the limiting Hessian `-diag(C_j)`.

## 7. A hierarchy for limited parlay menus

Here assume a fixed finite market with probabilities and prices bounded away from zero near epsilon=0, isolated stakes O(epsilon), and the variance expansions above. These regularity assumptions are stronger than those needed for Sections 3--6.

Let D be a downward-closed family of subsets of the event set, containing the empty set. Exactly the tickets supported on subsets in D are available, at multiplicative prices. Define

\[
T_D=\sum_{A\in D}u_A,\quad H_D=F-T_D,\quad
E_D=\sum_{A\notin D}\prod_{j\in A}v_j.
\]

For sufficiently small epsilon, T_D is a feasible portfolio. To see this, write `u_j=D_j^0-b_j`. The coefficient of the raw ticket on T in D is

\[
\left(\prod_{j\in T}s^0_{j,i_j}\right)
\sum_{\substack{A\in D\\A\supseteq T}}
\prod_{j\in A\setminus T}(-b_j).
\]

The inner sum equals `1+O(epsilon)`, hence is positive. Downward closure ensures that no unavailable raw ticket appears. All its funded legs are shadow-fair, so its total cost equals `E_{Q_0}T_D=1`.

Every available wealth lies in the span of functions depending on allowed subsets. If A is missing and T is allowed, A is not a subset of T. Integrating the centered u_j for some j in A\T proves orthogonality. Therefore H_D is orthogonal to every available wealth and `E_{Q_0}H_D^2=E_D`.

For an arbitrary feasible wealth W, let a=E_{Q_0}W<=1. Then

\[
V_{\rm par}-G(W)
=1-a+\mathbb E_{Q_0}[F\log(F/W)-F+W].
\]

Uniform bounds on payouts give a global lower bound `||F-W||_2^2/(2M)`. The feasible candidate T_D gives an upper bound O(E_D). At the optimizer, fixed finite full-support regularity therefore implies `W=1+O(epsilon)` uniformly. Applying the local Bregman expansion and orthogonality gives

\[
\boxed{V_{\rm par}-V_D=(\tfrac12+O(\varepsilon))E_D.}
\]

If d is the smallest cardinality of a missing subset, then

\[
V_{\rm par}-V_D
=\frac{\varepsilon^{2d}}2
\sum_{\substack{A\notin D\\|A|=d}}\prod_{j\in A}t_j
+O(\varepsilon^{2d+1}).
\]

In particular, allowing all tickets of at most r legs gives

\[
\boxed{V_{\rm par}-V_{\le r}
=\frac{\varepsilon^{2r+2}}2
\sum_{|A|=r+1}\prod_{j\in A}t_j
+O(\varepsilon^{2r+3}),\quad r<m.}
\]

Singles leave a fourth-order loss; singles plus doubles leave a sixth-order loss; singles, doubles and triples leave an eighth-order loss. This is a value hierarchy, not a claim that higher-order tickets activate in successive threshold phases.

## 8. General utilities and Rényi coupling

For a differentiable, strictly increasing, strictly concave utility U, assume the singles optimum has positive cash. Set

\[
Q_U(I)=\frac{P(I)U'(W_U(I))}{\mathbb E_PU'(W_U)}.
\]

The same conditional stationarity calculation shows

\[
\boxed{(Q_U)_j=q_j\quad\hbox{for every }j,}
\]

where q_j is the isolated **Kelly** capped shadow, independent of U. This is the shadow-law formulation of the companion paper's utility-invariant threshold identity, not a new support theorem.

For CRRA utility `U_gamma'(w)=w^{-gamma}`, gamma>0, put alpha=1/gamma. With

\[
D_\alpha(P\|Q)=\frac1{\alpha-1}\log\sum_I P(I)^\alpha Q(I)^{1-\alpha},
\]

and the continuous alpha=1 convention, the normalized marginal-utility shadow solves

\[
\boxed{Q_\gamma=\arg\min_{Q:\,Q_j=q_j}D_{1/\gamma}(P\|Q).}
\]

The optimum log certainty equivalent equals that minimum. Indeed, over a fair budget `E_QW<=1`, the optimal wealth is proportional to `(P/Q)^{1/gamma}` and its certainty equivalent is `exp D_{1/gamma}(P||Q)`. At Q_gamma the actual constrained optimizer attains this bound. Restricting from capped marginals to the attained fixed marginals preserves the minimum.

The full multiplicative menu has product shadow Q_0 for every gamma. Its wealth factors as the product of the isolated CRRA wealth factors. The exact log-specific componentwise contraction must not be inferred for all utilities merely from this shadow-marginal theorem.

## 9. Tensorization for arbitrary independent nonnegative payoffs

The structural product theorem does not need outcome-indicator securities or positive cash. For each independent block j, take a finite menu of nonnegative gross returns R_ja, purchased with nonnegative weights summing to 1. Suppose an optimal wealth F_j is strictly positive. For log utility its KKT conditions are

\[
\mathbb E(R_{ja}/F_j)\le1,
\]

with equality on funded assets. If every cross-block product asset is available, any full-menu wealth W satisfies

\[
\mathbb E\frac{W}{\prod_jF_j}
=\sum_\gamma x_\gamma\prod_j\mathbb E\frac{R_{j,\gamma_j}}{F_j}\le1.
\]

Jensen proves optimality of the product wealth, attained by outer-product weights. This is a shorter and more general proof of the manuscript's exact parlay result.

For CRRA, the same argument uses

\[
\mathbb E[R_{ja}F_j^{-\gamma}]\le\lambda_j,
\qquad \lambda_j=\mathbb EF_j^{1-\gamma}.
\]

The full KKT multiplier is the product of the lambda_j. Certainty equivalents multiply. This produces an optimizer; redundant asset menus need not have unique portfolio weights.

## 10. Dependence robustness

Let P be any positive joint law and P_ind its product of marginals. Let W_0 be the optimizer for P_ind in a fixed menu, and W_P the optimizer for P in the same menu. The numeraire inequality gives

\[
\mathbb E_{P_{\rm ind}}(W_P/W_0)\le1.
\]

Applying the entropy variational inequality yields

\[
\boxed{0\le\mathbb E_P\log(W_P/W_0)\le D(P\|P_{\rm ind}).}
\]

Thus the log-growth regret from imposing the independence model is at most the total correlation. This is a regret statement, not persistence of the componentwise stake or support conclusions under correlation.

For the full multiplicative menu, the product of the isolated marginal Kelly portfolios has expected log growth equal to the sum of isolated values even under P. Hence

\[
\sum_jV_j\le V_{\rm par}(P)\le\sum_jV_j+D(P\|P_{\rm ind}).
\]

## 11. A refined explicit approximation

In the original regular low-edge setting, the first within-event departure from a scalar contraction can be identified. Write

\[
\kappa_j=K_j(0),\qquad
\beta_j=-K_j'(0)/2
=\frac{H_j(0)M_{3,j}(0)-M_{2,j}(0)^2}{H_j(0)^3}\ge0.
\]

Inverting the scalar equation gives

\[
s_{ji}
=\frac{s^0_{ji}}{1+\kappa_j}
+\frac{\beta_j(s^0_{ji})^2}{\pi_{ji}(1+\kappa_j)^3}
+O(\varepsilon^5).
\]

Here beta_j = `(sum_{k!=j} t_k) epsilon^2 + O(epsilon^3)`. Thus the first nonproportional component is fourth order and has the quadratic shape `(s^0_ji)^2/pi_ji`, with a nonnegative coefficient.

For an explicit approximation, compute kappa and beta from the background formed by stacking the **isolated** stakes. This changes kappa by O(epsilon^4), hence changes the stake approximation only by O(epsilon^5); the same replacement is valid for beta. The approximation therefore has fifth-order stake error. It assumes the stacked isolated portfolio has positive cash, which holds in the small-edge regime.

Inverse moments can be evaluated through a one-dimensional Laplace integral:

\[
\mathbb E B^{-r}=\frac1{\Gamma(r)}\int_0^\infty t^{r-1}e^{-c_0t}
\prod_{k\ne j}\mathbb E\exp[-tD_k^0]dt.
\]

This avoids explicitly enumerating the product state space for these moments. No end-to-end certified complexity claim is made here.

## 12. Numerical checks and priorities

The accompanying scripts enumerate finite state spaces and solve the stationarity equations numerically. They are diagnostic checks, not proof certificates.

For the prior two-three-outcome example, the corrected high-precision simultaneous stakes are

- Event 1: `(0.23680251, 0.05962819, 0)` versus isolated `(0.254, 0.066, 0)`.
- Event 2: `(0.23830777, 0.09651411, 0)` versus isolated `(0.2548, 0.1052, 0)`.

The exact parlay growth gap is approximately `0.00191636532379795`.

Across 150 randomly generated markets with 2--4 three-outcome events, active-score residuals were at most about `1.1e-15`, shadow-marginal discrepancies at most `3.7e-15`, and the exact KL-gap identity agreed within `2.5e-16`. Contraction and its lower bound held within floating-point rounding. These computations use the predicted support; the analytic proof above, not the numerical experiment, certifies exclusion of the remaining legs.

CRRA checks at gamma=0.5, 2 and 4 verified shadow-marginal invariance and the Rényi/certainty-equivalent identity within about `3e-16` in the displayed example.

For four independent even-money favorable bets with first-order mean parameters `(0.6,0.8,1,1.2)`, the predicted fourth-order singles coefficient is `2.0552`; the measured normalized gap was `2.0570011` at epsilon=0.03. The predicted sixth-order coefficient after allowing doubles is `1.001088`; the measured normalized gap was `1.0006420`. Both approach the predicted values as epsilon decreases, until floating-point cancellation becomes relevant.

The refined fourth-order stake approximation exhibited fifth-order error in a three-event, two-active-outcome-per-event family.

### Recommended mathematical organization

Keep the paper centered on three results: exact contraction plus the intrinsic chi-square expansion; shadow-marginal preservation plus the exact KL-loss identity; and orthogonal interaction losses, with the limited-parlay hierarchy as a concise extension. The general payoff tensorization proof can replace the current product-menu KKT calculation. The CRRA and correlation results are natural short corollaries or an appendix rather than a second main narrative.

Whitrow's 2007 paper distinguishes the low-exposure near-Kelly observation from the crowded example's empirical raw-edge fits and explicitly cautions against extrapolating those fits. The intrinsic small-risk theorem addresses the former. It does not assert a universal common factor or a universal crowded-market raw-edge law.

### Literature positioning

The exact simultaneous/sequential multibet equivalence has the acknowledged antecedent Grant, Johnstone and Kwon (2008), *Optimal Betting Strategies for Simultaneous Games*, Decision Analysis 5(1), 10--18, DOI 10.1287/deca.1080.0106.

The empirical question is Chris Whitrow (2007), *Algorithms for optimal allocation of bets on many simultaneous events*, JRSS C 56(5), 607--623, DOI 10.1111/j.1467-9876.2007.00594.x, especially pp. 616 and 622.

General numeraire/reverse-information-projection and power-utility/Rényi duality are established theory: Martin Larsson, Aaditya Ramdas and Johannes Ruf, *The numeraire e-variable and reverse information projection*, arXiv:2402.18810; and related reverse information projection literature. General divergence-regularized coupling algorithms also have antecedents, including Dávid Terjék and Diego González-Sánchez, *Optimal transport with f-divergence regularization and generalized Sinkhorn algorithm*, arXiv:2105.14337.

The specific market identities, the support-free relative estimate, and the interaction-menu coefficients are the results to investigate for priority. The present search is not an exhaustive novelty determination.
