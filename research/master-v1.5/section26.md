<a id="sec-wps-algorithms"></a>
## 26. Fixed-dividend place, show and WPS: coarsening, fast oracles, and support obstructions

**Provenance and scope (v1.5).** This section integrates the three substantive answers in the present place/show/WPS conversation: structural extensions; the proposed resolutions of old conjectures; and fast algorithms. It contains only material absent from the supplied v1.4 checkpoint, plus explicitly labeled audit repairs and local safeguards. S10 is the recovered, unchanged `place_show_wps_kelly_progress_updated.tex`; C-WPS is the new conversation-claim inventory. Earlier response statements that computations had already been checked had no accompanying scripts or raw results. Fresh executions are separately recorded in §17.11. All inherited v1.0–v1.4 proofs and experiments retain their earlier provenance.

The priority is a fast, reliably checked **expectation/derivative/pricing oracle**, followed by an optimization method that can use it. An inexpensive oracle is not by itself a fast optimizer. The elementary identities below establish arithmetic costs in explicitly stated input models; they do not establish fastest-known performance, uniform iteration counts or near-linear bit complexity. General finite-menu duality, Cover's update/certificate, information-regret bounds, and laminar utility transfer already appear in this master and in S10. They are prerequisites, not newly discovered general theorems.

### 26.1 Models and a cash-boundary safeguard

For top-k, let 1<=k<n, let Omega_k be all k-element subsets S of [n], and assume p_S>0 and sum_S p_S=1. Payoff-unit prices q_i are positive. Use **dollar stakes** x_i=q_i g_i and **payoff increments** g_i>=0:

\[
 W_S=c+\sum_{i\in S}g_i,\qquad c+\sum_iq_i g_i=1,\qquad c\ge0.
\tag{TK1}
\]

Place-only means k=2; show-only means k=3. S10 sometimes uses y for increments and elsewhere for dollars; TK1 removes that ambiguity. The dual is the already-established cap set

\[
 \mathcal H_k=\{h>0:\ \sum_S h_S\le1,\quad
 d_i(h):=\sum_{S\ni i}h_S\le q_i\},\qquad h_S^*=p_S/W_S^*.
\tag{TK2}
\]

Use the raw functional \(\mathfrak D(P\Vert h)\) of §2.5 when h is a subprobability. A positive funded increment gives d_i(h*)=q_i; positive cash gives sum h*=1. The **cash inequality is still required when cash is zero**.

For WPS, states are ordered triples (i,j,l) of distinct horses, with a supplied positive normalized law. Let

\[
 a_i=g_i^W+g_i^P+g_i^S,\quad b_i=g_i^P+g_i^S,\quad z_i=g_i^S.
\]

Then

\[
 W_{ijl}=c+a_i+b_j+z_l,\qquad
 c+\sum_i(q_i^Wg_i^W+q_i^Pg_i^P+q_i^Sg_i^S)=1.
\tag{WP1}
\]

The rank-one and low-rank probability models introduced below are **additional hypotheses**, not consequences of these payoffs. No finish independence is assumed in TK1/WP1. All of this section concerns **fixed dividends**. The nonlinear single-winner pool of §25 and literal self-influenced multi-winner pools are different models.

**Audit safeguard: top-k overround is not a positive-cash theorem.** The complete uniform book provides one unit of constant payoff at cost Q/k, where Q=sum_i q_i. Thus Q<k rules out positive cash at a full-menu increasing-utility optimum, because the complete book dominates cash. But Q>k does not imply positive optimal cash: having one unbet horse is not the same as having an all-unbet k-element outcome. Positive cash is forced if at least k horses are unbet under full outcome support; that hypothesis must be checked.

An exact strict-overround counterexample has n=4, k=2,

\[
 q_1=q_2=q_3=11/20,\quad q_4=1/2,\quad Q=43/20>2,
\]

\[
 p_{12}=p_{13}=p_{23}=10/33,\qquad
 p_{14}=p_{24}=p_{34}=1/33.
\]

The optimum is c=0, g_1=g_2=g_3=20/33, g_4=0, or dollar stakes 1/3 on the first three horses. Its shadow has mass 1/4 on each pair among the first three and 1/20 on each pair containing horse 4. Hence sum h=9/10<1, its first three degrees are 11/20, and its fourth degree is 3/20<1/2. Budget and every shadow condition hold exactly. This is a **new audit counterexample**, not a claimed reconstruction of a previous computation.

### 26.2 TK-1 — exact active-pattern coarsening and information bounds [A]

Fix a candidate horse set A, m=|A|, and set g_i=0 off A. The sufficient payoff statistic for this restricted market is

\[
 T_A(S)=S\cap A,\qquad
 \bar p_T=\Pr(S\cap A=T).
\]

Its feasible patterns satisfy

\[
 T\subseteq A,\quad \max(0,k-(n-m))\le |T|\le\min(k,m).
\]

Every restricted portfolio therefore has the exact value

\[
 G(c,g)=\sum_{T:\bar p_T>0}\bar p_T
       \log\left(c+\sum_{i\in T}g_i\right).
\tag{TK3}
\]

This holds at c=0 whenever all **occupied** cells have positive wealth. Never evaluate log(0) for an impossible zero-mass cell. There are at most

\[
 L_k(m):=\sum_{r=0}^{\min(k,m)}\binom mr
\]

cells: at most 1+m+binom(m,2) for place and one additional binom(m,3) term for show. For example, m=3 in a 20-horse place model gives seven cells instead of 190 states.

If d_T=(1,(1_{i in T})_{i in A}) denotes the ambient cash/increment row and w_T=c+sum_{i in T}g_i, then

\[
 \nabla G=\sum_T\frac{\bar p_Td_T}{w_T},\qquad
 \nabla^2G\,v=-\sum_T\frac{\bar p_Td_T(d_T\cdot v)}{w_T^2}.
\tag{TK4}
\]

Each row has at most k+1 nonzeros. Given the cell masses, an objective, gradient and Hessian-vector evaluation costs O(k L_k(m)+m), counting scalar log evaluation separately as a constant-cost numerical operation when appropriate. A dense Hessian need not be formed. Coarsening alone does not compute omitted-horse scores: additional inclusion information is needed.

**Regret and signal transfer.** Suppose the full-menu optima under P and Phat both admit implementations using only A, not necessarily identical positive sub-supports. Apply §6.1 to their common restricted/coarsened market:

\[
 0\le\mathcal R(P,\widehat P)
 \le D(P_{T_A}\Vert\widehat P_{T_A}).
\tag{TK5}
\]

Agreement on the active-pattern law then gives identical optimal wealth. Equality in TK5 is not automatic, because additive overlapping claims usually do not span every cell payoff. For a fixed-price signal Z, if the prior and every positive posterior have full-menu optimal implementations inside A, the same reduction gives

\[
 0\le\Delta\le I(T_A(S);Z).
\tag{TK6}
\]

These are specializations of existing model-regret/information bounds, not new abstract information inequalities. Changes in within-cell probabilities can invalidate the support hypothesis through an excluded horse's price constraint.

### 26.3 TK-2 — sparse-support oracles from inclusion marginals [A]

Let M_U=Pr(U subseteq S), including M_empty=1 and M_U=0 for |U|>k. For c>0 and a scalar f define

\[
 \delta_T f=\sum_{U\subseteq T}(-1)^{|T|-|U|}
                  f\left(c+\sum_{i\in U}g_i\right).
\]

Boolean inversion gives, on every realized S,

\[
 f\left(c+\sum_{i\in S\cap A}g_i\right)
   =\sum_{T\subseteq S\cap A}\delta_T f.
\]

Taking expectations and then multiplying by the indicator of an inactive v yields

\[
 G=\sum_{T\subseteq A,\ |T|\le k}M_T\,\delta_T\log,
\tag{TK7}
\]

\[
 d_v:=E_P\frac{1_{v\in S}}{W_S}
   =\sum_{T\subseteq A,\ |T|\le k-1}
       M_{T\cup\{v\}}\,\delta_T(1/t),\qquad v\notin A.
\tag{TK8}
\]

All dependence is retained in M. This is not an independence approximation.

For place,

\[
 d_v=\frac{M_v}{c}
   +\sum_{i\in A}p_{vi}\left(\frac1{c+g_i}-\frac1c\right).
\tag{TK9}
\]

For show,

\[
 \begin{aligned}
 d_v={}&\frac{M_v}{c}
 +\sum_{i\in A}M_{vi}\left(\frac1{c+g_i}-\frac1c\right)\\
 &+\sum_{\{i,j\}\subseteq A}p_{vij}
 \left(\frac1{c+g_i+g_j}-\frac1{c+g_i}-\frac1{c+g_j}+\frac1c\right).
 \end{aligned}
\tag{TK10}
\]

Here M_vi=sum_{l notin {v,i}}p_vil in show, whereas M_vi=p_vi in place. Do not confuse pair inclusion probabilities with ordered second-place probabilities.

**Building the restricted cells without a new full-state scan.** Inclusion marginals also give

\[
 \bar p_T=\sum_{V:\ T\subseteq V\subseteq A,\ |V|\le k}
             (-1)^{|V|-|T|}M_V.
\tag{TK11}
\]

Iterate over V and its subsets T to compute all cells in O(2^k L_k(m)) arithmetic. For omitted v, replace M_V by M_{V union {v}} and truncate |V|<=k-1; this gives the nonnegative joint cell masses Pr(v in S, S cap A=T). Summing their mass divided by w_T is an alternative to TK8. It remains valid at c=0 if impossible cells are omitted and every occupied denominator is positive.

**Exact input and numerical qualifications.** With an arbitrary explicitly listed dense law, constructing M through order k by visiting every subset of every state costs O(2^k binom(n,k)) arithmetic and requires dense marginal storage of order sum_{r<=k}binom(n,r). Merely reading the dense law costs Omega(binom(n,k)). The speedup concerns repeated evaluations after preprocessing or a supplied marginal oracle. It is not sublinear processing of an unread dense input. Moving A changes cell masses; TK11 or another update must account for this.

For fixed k, with O(1) marginal lookup, the resulting per-evaluation bounds are:

| Fixed-dividend model | Restricted value/gradient/Hessian-vector, after cell construction | Entire omitted-horse scan |
|---|---:|---:|
| Place, arbitrary law | O((m+1)^2) | O(n(m+1)) |
| Show, arbitrary law | O((m+1)^3) | O(n(m+1)^2) |
| General fixed k | O((m+1)^k) | O(n(m+1)^(k-1)) |

The hidden constants depend on k, including the finite-difference/subset factors. These are not bounds uniform in growing k. Signed inclusion-exclusion can be badly conditioned for tiny cash or nearly cancelling probabilities. **Prefer occupied-cell positive sums** for the repeated log/derivative evaluation; build the probabilities with adequate precision or exact arithmetic and validate nonnegativity. Do not replace c=0 by an arbitrary small number and claim to have solved the original problem. The reference code tests formal logarithm coefficients exactly rather than treating cancellation of rounded log values as a proof.

### 26.4 TK-3 — product-weight top-k laws and linear inactive pricing [A; polynomial machinery L]

Add the structural assumption

\[
 p_S=\frac{\pi_S}{Z},\qquad
 \pi_S=\prod_{i\in S}\pi_i,\quad \pi_i>0,\quad
 Z=e_k(\pi_1,\ldots,\pi_n).
\tag{TK12}
\]

For k=2 this is S10's rank-one pair model. For higher k it is a product-weight fixed-cardinality subset law, also obtainable by independent Bernoulli odds pi_i conditioned on exactly k successes. This is an established rejective/conditional-Poisson sampling model, not a new probability family [L-Yu12]. It is **not** the general successive-without-replacement finish model; both models can be dependent and their subset probabilities differ.

Let B=[n] minus A. Conditioning on the active membership pattern gives

\[
 \boxed{\bar p_T=\frac{\pi_T e_{k-|T|}(\pi_B)}{Z}.}
\tag{TK13}
\]

Use e_0=1 and e_j=0 for j<0 or j>|B|. All these masses are obtained after O(nk) elementary-symmetric preprocessing and O(k L_k(m)) subset work. No list of all original outcomes is needed **when TK12 is the supplied input representation**.

For c>0 define, for 0<=r<k,

\[
 F_r=\sum_{T\subseteq A,\ |T|=r}
          \frac{\pi_T}{c+\sum_{i\in T}g_i}.
\]

For every v in B,

\[
 \boxed{d_v=\frac{\pi_v}{Z}
         \sum_{r=0}^{k-1}F_r e_{k-1-r}(\pi_{B\setminus\{v\}}).}
\tag{TK14}
\]

**Proof.** On v in S, choose its r active companions T and its k-1-r other inactive companions. The wealth denominator depends only on T. Summing their product weights gives exactly TK14.

Write E_d=e_d(pi_B). For fixed v, all needed leave-one-out coefficients satisfy

\[
 E_0^{(-v)}=1,\qquad E_d^{(-v)}=E_d-\pi_v E_{d-1}^{(-v)}.
\tag{TK15}
\]

This follows by partitioning subsets according to whether they contain v. It computes each horse's coefficients in O(k), so the complete inactive scan costs O(nk) **after F_r and E_d are available**. Computing F_r has its own O(k L_{k-1}(m)) cost. A restricted value/derivative plus full pricing pass costs O(k L_k(m)+nk), or O((m+1)^k+n) for fixed k. Physical normalization Z and e(pi_B) are updated when needed; they are not recomputed by dense-state enumeration.

**Subtraction-free alternative, derived during this audit.** TK15 can lose precision when two large terms nearly cancel. Regard F as fixed and set

\[
 H(\pi_B)=\sum_{r=0}^{k-1}F_r e_{k-r}(\pi_B).
\]

Then d_v=pi_v (partial H/partial pi_v)/Z. Forward/reverse differentiation of the elementary-symmetric recurrence computes all these derivatives in O(nk) operations. Its forward values, terminal adjoints and reverse additions are nonnegative when pi,F>=0. This removes TK15's subtractive step without changing the arithmetic order; it is not a guarantee against overflow, underflow or input error. `rank_one_inactive_reverse` implements this alternative and is checked exactly against TK14 and direct enumeration.

At c=0, use the occupied-pattern version of TK14 and omit impossible terms **before** attempting division. In particular F_0=1/c is undefined; a zero symmetric coefficient does not justify multiplying it by zero. The full transform below is also available when actual minimum wealth is positive.

### 26.5 TK-4 — Laplace/elementary-symmetric oracle [A; numerical integration qualified]

Under TK12, with W_S>0 in every state,

\[
 \boxed{\mathcal L(t):=E_Pe^{-tW}
 =e^{-ct}\frac{e_k(\pi_i e^{-tg_i}:i\in[n])}{Z}.}
\tag{TK16}
\]

This is just the generating polynomial summed over k-subsets. It does not require independent finishing indicators. Finite-state integration gives

\[
 G=\int_0^\infty\frac{e^{-t}-\mathcal L(t)}t\,dt,\qquad
 d_0:=E(1/W)=\int_0^\infty\mathcal L(t)\,dt,
\tag{TK17}
\]

\[
 d_i=\int_0^\infty\frac{e^{-ct}}Z
        a_i(t)e_{k-1}(a_{-i}(t))\,dt,\qquad a_i(t)=\pi_i e^{-tg_i}.
\tag{TK18}
\]

With initial E_0=1 and E_j=0 for j>0, process each a_i using

\[
 E_j\leftarrow E_j+a_iE_{j-1},\qquad j=k,k-1,\ldots,1.
\]

Descending order prevents using one horse more than once. This takes O(nk) arithmetic operations. Reverse differentiation gives all partial derivatives of e_k in O(nk), and forward-over-reverse differentiation gives a Hessian-vector product in the same order. The reference implementation stores O(nk) intermediate values; a value-only pass uses O(k) memory. Ordinary elementary-symmetric recurrences and differentiated dynamic programming are established methods; the Kelly transform is the specialization.

**Budget derivative correction.** In TK18, d_i is the derivative holding cash fixed. Once c=1-sum_i q_i g_i is substituted, the gradient is

\[
 \boxed{\frac{\partial G}{\partial g_i}\bigg|_{\rm budget}=d_i-q_i d_0.}
\tag{TK19}
\]

For a feasible increment direction u, put u_c=-sum_i q_i u_i and dW=u_c+sum_{i in S}u_i. Then

\[
 -D^2G[u,u]=E[(dW)^2/W^2]
     =\int_0^\infty t E[(dW)^2e^{-tW}]\,dt.
\tag{TK20}
\]

Differentiating TK16 computes these directions without forming a dense Hessian. A shared K-node numerical quadrature therefore gives an O(Knk) **approximate** value/gradient/Hessian-vector oracle, counting exponentials as scalar numerical operations. The choice and certification of K, optimization iterations, precision and memory remain separate.

**Tail control added in this audit.** Cash itself need not be positive. Let

\[
 \delta=\min_S W_S=c+\text{sum of the k smallest }g_i>0.
\]

For any truncation T>0,

\[
 \int_T^\infty E[e^{-tW}]\,dt\le e^{-\delta T}/\delta,
\tag{TK21}
\]

which also bounds the tail of each raw indicator score. Unit-cost scores add their 1/q_i factor. The absolute log-objective tail is at most

\[
 \frac{e^{-T}}T+\frac{e^{-\delta T}}{\delta T}.
\tag{TK22}
\]

If |dW|<=B_u, the quadratic Hessian-direction tail is at most

\[
 B_u^2 e^{-\delta T}\left(\frac T\delta+\frac1{\delta^2}\right).
\tag{TK23}
\]

These follow by elementary exponential integration. They supply a tail enclosure, **not** a complete certified quadrature scheme: the finite interval, near-zero Frullani cancellation and floating recurrences still need error control. At t=0 the objective integrand has removable limit E(W)-1. Very small delta, not cash alone, controls the worst tail scale. The three 65-digit integration checks in §17.11 include a zero-cash positive-wealth example and remain numerical diagnostics.

**Cauchy acceleration is a separate lead.** For rank-one place probabilities, sums over j of pi_j/(c+g_i+g_j) are Cauchy-type products after diagonal exclusion. Polynomial/rational multipoint and approximate hierarchical methods are relevant [L-Pan15]. No such accelerator is implemented here, and the cited broad class does not by itself certify near-linear stable work for every Kelly parameter regime. For small m, direct coarsened sums can be preferable; comparative timing remains open.

### 26.6 WP-2 — low-rank WPS transforms, with a nonnegative recurrence [A under given structure]

Assume the supplied positive normalized probability array on **distinct** triples has an exact representation

\[
 p_{ijl}=\sum_{r=1}^R u_{ri}v_{rj}w_{rl},\qquad i,j,l\text{ distinct}.
\tag{WP2}
\]

For the preferred numerical formulation take nonnegative factors. Their total on distinct triples must equal one; normalizing on the full Cartesian cube is not sufficient. Alternatively divide an unnormalized positive tensor by its distinct-triple total Z, computed by the same kernel at t=0. An arbitrary dense array is not asserted to admit a small-R representation, and constructing or fitting the factors is not included in the oracle cost. An exact signed decomposition preserves the algebra but loses the nonnegative implementation benefits and can be badly conditioned.

For one component and fixed t, put U_i=u_i exp(-t a_i), V_i=v_i exp(-t b_i), T_i=w_i exp(-t z_i), and S_U=sum_i U_i, S_UV=sum_i U_iV_i, etc. Inclusion-exclusion of the three equality events gives

\[
 \begin{aligned}
 K(U,V,T)&=\sum_{i,j,l\ {
m distinct}}U_iV_jT_l\\
 &=S_US_VS_T-S_{UV}S_T-S_{UT}S_V-S_{VT}S_U+2S_{UVT}.
 \end{aligned}
\tag{WP3}
\]

The factor 2 is essential: all three pairwise intersections and their triple intersection are the same all-equal event. Thus

\[
 E e^{-tW}=e^{-ct}\sum_r K(U_r,V_r,T_r)
\tag{WP4}
\]

with division by Z when using unnormalized factors. Every component kernel costs O(n), so K quadrature nodes cost O(KRn).

**Nonnegative eight-mask implementation, added during the audit.** WP3 may subtract nearly equal large terms. An alternative computes the same kernel by assigning each horse to at most one of the three ranks. Let D_i(M) be the total weight of injective assignments of the rank subset M subseteq {1,2,3} using only the first i horses. Set D_0(empty)=1 and every other D_0(M)=0. For row weights t_i=(U_i,V_i,T_i), use

\[
 \boxed{D_i(M)=D_{i-1}(M)
      +\sum_{a\in M}t_{ia}D_{i-1}(M\setminus\{a\}).}
\tag{WP5}
\]

Every term uses the **old** row. The first term leaves horse i unused; the others use it at exactly one rank. Therefore D_n({1,2,3}) equals WP3. There are eight masks and at most three transitions per mask: O(n) operations per component, with nonnegative additions/multiplications. Reverse and differentiated reverse passes compute all factor gradients and Hessian-vector products in O(n) per component as well, using O(n) stored intermediate states. This is a small injective-assignment dynamic program, not a claim that a general permanent can be evaluated in linear time. For a growing number h of rank positions the analogous bound is O(n h 2^h), not near-linear uniformly in h.

**Ticket-level gradient mapping.** Let R_i^a,R_i^b,R_i^z be the integrated raw rank-1, rank-2, rank-3 scores E(1_{rank=i}/W). Then

\[
 d_i^W=R_i^a,\qquad d_i^P=R_i^a+R_i^b,\qquad
 d_i^S=R_i^a+R_i^b+R_i^z.
\tag{WP6}
\]

After eliminating cash, subtract q_i^T d_0 for the derivative in g_i^T. A derivative in the positional variables a,b,z is not automatically a derivative in the original nonnegative W/P/S increments. Those variables also satisfy a_i>=b_i>=z_i>=0.

The minimum occupied wealth, needed for tail bounds, is c+min_{distinct i,j,l}(a_i+b_j+z_l). It can be found by the same eight-mask recurrence with minimum and addition replacing sum and multiplication. With full positive state support this is the actual minimum; with a sparse probability support the unrestricted minimum is a conservative lower bound. TK21–TK23 then apply with the relevant direction bound. This does not bound finite-interval quadrature error or prove an optimizer convergence rate.

### 26.7 OC-1/WP-3 — certificates, exact support discovery and approximation bookkeeping [A/AC]

For any budget-feasible positive wealth in these affine menus,

\[
 L=\max\{d_0,\ \max_i d_i/q_i\}\quad\text{(top-k)},
\tag{OC1}
\]

and for WPS the maximum includes every W, P and S ticket and cash. GM-2 gives 0<=G*-G<=log L. An unnormalized candidate of cost C>0 is interpreted as (c,g)/C, so use

\[
 \boxed{L_{\rm unit}=C\max\{d_0,\ \text{all raw unit-ticket scores}\}.}
\tag{OC2}
\]

For exact rational probabilities, prices and a rational positive-wealth candidate, the score formulas can produce an exact rational L_unit. Since log L_unit<=L_unit-1, the rational number L_unit-1 is a rigorous, conservative growth-gap bound with no logarithm calculation. This is a specialization of the inherited certificate, not a new generic stopping theorem. With approximate integration use proven **upper enclosures** of every score. A maximum below one signals an inconsistency/error, not a negative true optimality gap. No tolerance-based clipping turns such an estimate into a proof.

**Repair of S10's support theorem.** At a restricted optimum W_A, an omitted unit-cost ticket a with E(a/W_A)>1 gives the feasible direction

\[
 W(\epsilon)=(1-\epsilon)W_A+\epsilon a.
\]

Its derivative is E(a/W_A)-1>0, whether or not cash is funded. The earlier argument transferring mass from cash was not valid at zero cash, and E(1/W_A)=1 cannot be assumed there. If every omitted score is at most one, the restricted shadow is globally feasible and certifies optimality. Exact restricted reoptimization plus entry of a violated ticket strictly increases the value. Pruning only coordinates that are zero at that optimum leaves its value unchanged. Since there are finitely many allowed support sets, no such set can recur after a strict increase, and the algorithm terminates finitely. Only the restricted **value and wealth** must be unique, not every allocation.

This is finite termination in the number of support changes with **exact inner solves**, not a polynomial support-count bound or finite-precision complexity result. Arbitrarily deleting tiny positive stakes or treating an approximately solved face as exact needs a new error argument. In practice keep pruning/re-entry available, use error-enclosed global pricing, and distinguish raw entry d_i-q_i from the relative score d_i/q_i-1: their positivity tests agree, but their rankings need not.

**Distribution approximation is a separate error source.** If exact P is replaced by a low-rank Phat, a certificate under Phat is not automatically a certificate under P. If the Phat optimizer is exact and both laws are positive in the same fixed market, ST-1 gives true regret <=D(P||Phat). If a computed candidate W is epsilon-optimal under Phat and both W and the true optimum W_P have all coordinates in [delta,M], then

\[
 \boxed{G_P^*-G_P(W)\le\epsilon
       +2\operatorname{TV}(P,\widehat P)\log(M/\delta),}
\tag{WP7}
\]

where TV is half the L1 distance. Indeed write the difference as the Phat comparison plus (P-Phat) dot (log W_P-log W), and bound its range by 2 log(M/delta). The common positive wealth range is substantive; a small tensor norm alone does not control log loss near zero wealth. Obtaining a certified TV/KL approximation error can require dense access and is not included in O(KRn). Do not add epsilon to the exact-optimizer KL bound without a justification for the change of measure.

**Solver architecture.** Use occupied-cell Newton/active-set solves for small supports, or shared-transform Newton–CG when a given structured probability model makes it cheaper. Supply line search, state-wealth positivity, the actual budget derivative, and pruning/re-entry. S10's exact nonnegative multiplier-coordinate ascent remains a valid globally convergent fallback in its stated finite model, with convergent wealth and possible allocation degeneracy. The convergence of that method or of correctly safeguarded constrained optimization is not a proof for the separately conjectured naive potential-balancing sweep.

```text
validate fixed-dividend model, positive probabilities/quotes, and probability representation
precompute inclusion marginals, or product-weight / low-rank normalizers as appropriate
initialize a positive-wealth budget-feasible portfolio, normally cash
repeat:
    solve/improve the restricted portfolio using occupied cells or a structured transform
    keep all moves feasible; allow a true zero-cash face when covered by risky payoffs
    price all omitted claims and cash, with error enclosures when needed
    if the complete certified growth gap is small enough: return
    enter a certified violated claim; reoptimize and prune only with justified error control
```

Implemented in this bundle are exact expectation/derivative kernels and audit checkers, not this complete production optimizer. No runtime benchmark establishes which route is faster for a racing-size field. Complete solver rates, robust quadrature, low-rank fit costs and precision near support ties remain research tasks.

### 26.8 TK-5 — correlated two-horse cubic [A]

Suppose two active indicators i,j have all four joint pattern probabilities p_00,p_10,p_01,p_11>0. In particular this holds for full-support top-k with n>=k+2. Suppose the proposed restricted optimum funds both tickets and cash. Then 0<q_i,q_j<1, and the coarsened shadow is

\[
 (h_{00},h_{10},h_{01},h_{11})
 =(1-q_i-q_j+\sigma,\ q_i-\sigma,\ q_j-\sigma,\ \sigma).
\]

Minimize D(p||h(sigma)) on max(0,q_i+q_j-1)<sigma<min(q_i,q_j). Strict convexity, and divergence at both ends, give a unique feasible minimizer. Its equation is

\[
 \boxed{\frac{p_{11}}\sigma+\frac{p_{00}}{1-q_i-q_j+\sigma}
       =\frac{p_{10}}{q_i-\sigma}+\frac{p_{01}}{q_j-\sigma}.}
\tag{TK24}
\]

Clearing denominators gives a cubic (its leading coefficient in the displayed left-minus-right numerator is sum p=1). The equation is also the additive wealth identity W_11+W_00=W_10+W_01 for W_ab=p_ab/h_ab. Recover

\[
 c=\frac{p_{00}}{1-q_i-q_j+\sigma},\quad
 g_i=\frac{p_{10}}{q_i-\sigma}-c,\quad
 g_j=\frac{p_{01}}{q_j-\sigma}-c.
\tag{TK25}
\]

If the increments are positive, shadow tightness and sum h W=1 give the budget. Check every omitted horse to certify full-market optimality. If an increment is nonpositive, the equal-marginal relaxation is not the asserted two-funded-ticket solution: solve the lower-support problem instead. Independence of the two indicators is unnecessary. This extends the existing independent-binary reduction; it does not provide a general rational formula or an all-support closed form.

**Exact regression.** In pair order (12,13,14,23,24,34), use

\[
 p=(150,33,33,50,50,84)/400,\qquad q=(2/5,1/2,3/5,3/5).
\]

Then sigma=1/4 gives c=3/5, g=(1/2,2/5,0,0). The shadow degrees are (2/5,1/2,11/20,11/20), and cash is tight. All assertions are checked rationally. The earlier rounded growth value is merely illustrative; it is not part of the certificate.

### 26.9 WP-1 — one-horse nested WPS cells [A]

Fix one horse and partition outcomes into win, exactly second, exactly third, and outside the top three, with positive probabilities (p_1,p_2,p_3,p_0). Suppose cash and all three of this horse's W/P/S tickets are positively funded, and no other tickets are funded. The nested shadow equalities give cell prices

\[
 \pi=(q^W,\ q^P-q^W,\ q^S-q^P,\ 1-q^S).
\tag{WP8}
\]

They are strictly positive, so 0<q^W<q^P<q^S<1. More generally, two nested simultaneously funded events with a positive-probability difference must have strictly increasing quotes. This is a necessary support condition, not a complete WPS support classification.

The candidate cell wealth is w_j=p_j/pi_j. It is implementable in this fully active chain precisely when

\[
 w_1>w_2>w_3>w_0>0,
\]

with

\[
 c=w_0,\qquad g^S=w_3-w_0,\qquad
 g^P=w_2-w_3,\qquad g^W=w_1-w_2.
\tag{WP9}
\]

The budget telescopes to sum pi_j w_j=1, and the value is D(p_rank||pi). To certify the original complete WPS menu, lift the cell shadow by h(omega)=pi_j P(omega|cell j) and check every omitted ticket. Cell probabilities alone cannot test claims that distinguish states inside a cell. If fewer chain tickets are funded, pool adjacent cells according to that funded chain and use the existing laminar algorithm; arbitrary pooling without implementability and omitted-price checks is not a theorem.

The active chain is laminar, even when other offered tickets cross. Therefore UN-3 yields, for every gamma>0,

\[
 W^{(\gamma)}=\frac{(W^*)^{1/\gamma}}
 {\sum_\omega h_\omega^*(W_\omega^*)^{1/\gamma}}.
\tag{WP10}
\]

The shadow is unchanged and the chain's level differences recover nonnegative stakes. The analogous inverse-marginal construction works for every utility in UN-1. This does not assert unique implementations in a redundant larger menu. Two laws remaining in the same fully active chain regime have regret exactly D(p_rank||phat_rank), and a prior/posterior family remaining there has signal value exactly I(rank cell;Z). These are the subalgebra-cell and active-laminar results already proved in §§6.7 and 12, specialized to WPS.

### 26.10 TK-6 — a four-point obstruction to common CRRA shadows [A]

Assume 1<k<n, n>=k+2, full positive top-k probabilities, and a log-optimal representation with two positive increments g_i,g_j and two zero increments g_a,g_b. Choose a disjoint (k-2)-set T. On states T union {a,b}, T union {i,b}, T union {a,j}, T union {i,j}, log-optimal wealth is

\[
 u,\quad u+g_i,\quad u+g_j,\quad u+g_i+g_j,
\]

where u>0 because the first state has positive probability. **Every** attainable top-k wealth satisfies the rectangle identity W_11+W_00=W_10+W_01 on these states, regardless of its own active support.

A common normalized CRRA/log shadow would force W_gamma=C(W*)^r, r=1/gamma. But the rectangle difference is

\[
 (u+g_i+g_j)^r+u^r-(u+g_i)^r-(u+g_j)^r
 =\int_0^{g_i}\int_0^{g_j}r(r-1)(u+s+t)^{r-2}\,dt\,ds,
\tag{TK26}
\]

which is nonzero for r>0, r!=1. Thus for every nonlogarithmic CRRA parameter the normalized shadow must differ. This is an attainable-payoff obstruction, not merely failure of one selected allocation to represent the transform. It does **not** imply that the set of funded horses necessarily changes with gamma; shadow invariance and support invariance are different assertions. Cash may be zero if positive state wealth remains possible.

### 26.11 TK-7 — the rank-one greedy no-pruning counterexample, now certified [A]

S10 conjectures that adding the largest positive **raw degree violation** d_i-q_i in place-only never requires pruning, including under rank-one pair probabilities. No strict-overround restriction appears in those displayed statements. The following fixture, proposed in the conversation, refutes those versions.

In pair order (12,13,14,23,24,34), let

\[
 p=(25,500,50,20,2,40)/637,
 \qquad \pi=(25,1,20,2),\quad p_{ij}=\pi_i\pi_j/637,
\]

\[
 q=(1100/4641,\ 814/10829,\ 53/100,\ 1594/10829).
\tag{TK27}
\]

All probabilities and prices are positive rationals, all prices are less than one, and Q=35321/35700<2. The market is underround in the top-two complete-book convention, not a realistic strict-take claim about all place markets.

| Restricted funded horses before entry | Greedy entrant | Its raw violation (rounded display) | Competing relevant violation |
|---|---:|---:|---:|
| none | 1 | 0.6656508757 | horse 3: 0.3491208791 |
| {1} | 3 | 0.4144722975 | horse 4: 0.3902717630 |
| {1,3} | 4 | 0.5291299827 | horse 2: 0.4814862638 |
| {1,3,4} | 2 | 0.1480903880 | no other omitted horse |

After the final entry, the exact global optimum is

\[
 \boxed{c^*=0,\qquad g^*=(15/4,\ 1/2,\ 0,\ 1/2).}
\tag{TK28}
\]

Its budget is one. For h_ij=p_ij/(g_i+g_j), the funded degrees equal q_1,q_2,q_4 exactly, while

\[
 d_3=760/1911<53/100,\qquad
 q_3-d_3=25283/191100,\qquad
 \sum_{i<j}h_{ij}=13922/32487<1.
\tag{TK29}
\]

Strict slack makes horse 3 unbet in every optimal implementation. It had positive stake after its greedy entry and before the final entry; therefore pruning is unavoidable in this exact support sequence. Its original marginal P(3 in S)=560/637 exceeds q_3. Thus a version protecting horses solely by positive initial expected value also fails. The term **marginal viability** in S10 is not defined precisely enough to identify every intended stronger variant; only the explicitly stated interpretation is refuted.

**New exact certification of the intermediate stages.** The older conversation supplied only reported residual/curvature claims. This revision replaces their evidentiary role with an executable rational proof:

* On {1}, the one-ticket formulas give c=3162/24787 and g_1=573495/155804, and every entry comparison is rational.
* On {1,3}, TK24 has p_00=2/637, p_10=75/637, p_01=60/637, p_11=500/637. Its decreasing left-minus-right expression has opposite exact signs at 0.204000146273 and 0.204000146274. Seventy further rational bisections give a positive-cash/positive-increment enclosure and strictly certify horse 4's larger violation. The strict convexity proof gives the unique root; no rounded root is treated as exact.
* On {1,3,4}, use the rational center z=(3.643522488868,0.153858440786,0.372799096160), zero cash, and radius 10^(-8). Let F be the three degree-minus-quote equations and C=F'(z)^(-1), computed exactly. Interval rational arithmetic on this cube gives ||I-CF'(y)||_infinity<2.9471221e-7 and ||CF(z)||_infinity<2.9e-13. Hence y -> y-CF(y) maps the cube strictly into itself and is a contraction. Banach gives an exact positive root. Euler's identity gives its exact budget; its cash score lies in (0.56873705,0.56873710), below one, and horse 2's violation lies in (0.14809037,0.14809041), above zero.

The script stores the actual rational bounds, not just these rounded displays. These certificates plus TK29 establish the counterexample without relying on an approximate optimizer or an unsupported residual-to-solution conversion. They are exact finite verification within this audit, not independent human peer review.

**Scope of the negative conclusion.** The fixture settles the two unqualified raw-greedy no-pruning conjectures as false. It does not settle a version requiring Q>2, positive cash throughout, a different definition of marginal viability, or greedy **relative** scores d_i/q_i-1. Raw and relative rules can select different horses. It also does not prove nonconvergence of a particular cyclic balancing map: a zero final stake need not mean a finite-time boundary hit for every update rule. Keep those dynamical questions distinct.

### 26.12 Existing-draft repairs and open algorithmic questions

**Local repairs to S10, not silent edits to its archived bytes.**

| S10 wording or proof step | Correct replacement |
|---|---|
| Cash is offered, therefore every feasible portfolio has positive wealth | Cash supplies a positive reference. Log-optimal wealth is positive; some feasible portfolios have zero coordinates. |
| The restricted allocation is unique by strict concavity | Unique wealth and shadow follow. Allocation uniqueness requires injectivity or a separate argument. |
| Transfer mass from cash when an omitted score is above one | Use (1-epsilon)W_A+epsilon a; it is feasible at zero cash and has derivative E(a/W_A)-1. |
| Place degree conditions alone are sufficient at every feasible candidate | Include the cash inequality and its funded equality; preserve the actual budget. |
| Increment variables lie in the same unweighted simplex as dollar stakes | Use TK1 or explicitly change variables x=q*g. |
| Removing a coordinate leaves a finite weighted-Burg reference automatically | Require corrected background wealth positive in every state. Otherwise retain the scalar coordinate optimization or justify an extended boundary limit; p/background can be undefined. |
| A scalar root solve costs O(n) for place | One derivative evaluation is O(n); the root evaluation count, tolerance and precision are additional. |
| Corrected multiplier point p/W is automatically fully dual-feasible | It is the associated shadow candidate. Global feasibility requires all ticket and cash scores <=1. |

The archived draft already proves the general dual and exact multiplier-coordinate ascent. Do not advertise these as v1.5 discoveries. Its ill-posed single-halfspace raw-KL observation and finite-reference Bregman obstruction are compatible with the master; the new kernels do not overturn those distinctions.

**Outstanding questions after the audit.** The immediately actionable targets are a safeguarded small-support solver using TK3/TK8/TK14, a shared-transform Newton–CG implementation using TK16/WP5, and a complete error-accounting layer using OC2. Compare full input/output costs against direct state enumeration, existing coordinate ascent and ordinary constrained optimization on identical fixtures. Runtime performance has not yet been measured here.

Strict-overround or positive-cash-only greedy support monotonicity remains open, as do the exactly specified naive cyclic-balancing dynamics, an informative general WPS support classification, and uniform global iteration/precision bounds. The two-horse cubic and nested-chain solution settle only restricted-solve subclasses. The full positive-cash independent-event support theorem does not apply to dependent top-k finishing indicators. Existing polymatroid/majorization classifications do not turn these crossing degree-cap problems into single-event water filling or justify a universal quadratic replacement.

For approximate rank/tensor models, quantify the statistical approximation and the cost of obtaining its certificate; do not report only arithmetic saved after the factors are magically available. For literal self-influenced place/show/WPS pools, Q13 and §25.10 still require a separate payout model. The new branch belongs in a focused fixed-dividend structured-algorithm note; the repairs-first policy for the five older papers is unchanged.
