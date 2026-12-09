# Weighted proportional fairness, unshifted majorization, and universal shadows

**Research program:** Christopher D. Long — Kelly, shadow information geometry, and resource allocation  
**Date:** 16 October 2026  
**Status:** Research derivations with complete finite-dimensional proofs below; not independent peer review. Publication priority of the proposed refinements is unresolved.  
**Source baseline:** `kelly_master_research_2026-10-15_v1_1.md`, especially §§5, 12, 18–19. That master has not been modified.

## Executive findings

The broader literature changes the novelty assessment. Information-theoretic proportional fairness, least-majorized resource allocation, and utility-independent dual optimizers all have important antecedents. The general ideas should not be advertised as newly discovered.

The most concrete new development in this investigation is a characterization for **unshifted weighted convex objectives on nonnegative compact convex sets**. It addresses a restricted but complete case of the explicitly stated `b=0` question in Schoot Uiterkamp [SU], §7, future direction 1. The theorem is not a solution of that question on arbitrary signed sets.

The characterization has three consequences for our research:

1. A compact convex downward-comprehensive opportunity set has utility-independent normalized shadows for **every positive weight vector** precisely when its positive polar is a polymatroid.
2. For finite event menus, fixed-price universality is characterized by submodularity of the effective subset-price function. Universality for **every positive quote vector** is equivalent to laminarity, after ignoring duplicate events.
3. A computable upper-level dilation factor transfers one proportional-fair solve into certified allocations for every CRRA parameter. This is not a new complexity bound for solving arbitrary proportional-fair problems.

The accompanying script checks exact small examples and counterexamples. It does not prove the universal theorems by numerical experimentation.

---

## 1. Literature position and exact target

Schoot Uiterkamp [SU] studies simultaneous minimizers of

\[
\sum_i a_i\phi((x_i+b_i)/a_i),\qquad a_i>0,
\]

for classes of convex functions. The paper characterizes universal existence when both scales and shifts vary, and explicitly asks about the restriction `b=0`. Our contribution below concerns compact convex sets contained in the nonnegative orthant and all positive scales.

Related background must remain distinct:

- Veinott [V] and Tamir [T] are antecedents for weighted majorization and least-majorized network/polyhedral allocations.
- Uchida–Kurose [UK] explicitly study information-theoretic weighted proportional fairness.
- Criado–Martínez-Rubio–Pokutta [CMP] study the normalized packing dual and accelerated width-independent algorithms. A normalized dual and residual certificate are not new algorithmic inventions.
- Schachermayer–Sîrbu–Taflin [SST], Theorem 3.5 and Remark 4.1, connect weak completeness, stochastic order, and a common dual optimizer for different utilities under their financial-market hypotheses. Our constrained finite upper-digital criterion is a related specialization/variant, not the first connection between these ideas.
- Larsson–Ramdas–Ruf [LRR] cover numeraire/reverse-information duality, including subprobabilities and power-utility analogues.

Only the exact refinements proved below are candidates for distinct contributions. No failed search establishes priority.

---

## 2. Notation

Let \(N=\{1,\ldots,n\}\), and write \(x(A)=\sum_{i\in A}x_i\).

A normalized, nondecreasing, submodular function \(r:2^N\to\mathbb R_+\) satisfies

\[
r(\varnothing)=0,\quad A\subseteq B\Rightarrow r(A)\le r(B),
\]

\[
r(A)+r(B)\ge r(A\cup B)+r(A\cap B).
\]

Its nonnegative polymatroid and base are

\[
P_+(r)=\{x\ge0:x(A)\le r(A)\text{ for every }A\subseteq N\},
\]

\[
B(r)=\{x\in P_+(r):x(N)=r(N)\}.
\]

For a nonempty compact set \(K\subseteq\mathbb R_+^n\), define its effective subset bound by

\[
r_K(A)=\max_{x\in K}x(A).
\]

This bound is always normalized and nondecreasing. It need not be submodular, and an arbitrary convex set need not equal the polytope given by all its subset bounds.

For \(a>0\) and a scalar function \(\phi\), write

\[
F_{a,\phi}(x)=\sum_i a_i\phi(x_i/a_i).
\]

A common minimizer means the **same vector** minimizes this expression for every function in the specified class, with \(a\) held fixed.

---

## 3. The nonnegative unshifted characterization

### Theorem 1 — decreasing-convex version

Let \(K\subseteq\mathbb R_+^n\) be nonempty, compact, and convex. The following are equivalent:

**(i)** For every \(a>0\), there exists \(x^a\in K\) simultaneously minimizing \(F_{a,\phi}\) for every continuous convex nonincreasing \(\phi:[0,\infty)\to\mathbb R\).

**(ii)** The function \(r=r_K\) is submodular and

\[
\boxed{B(r)\subseteq K\subseteq P_+(r).}
\]

The optimizer may depend on \(a\). Only its independence of \(\phi\) is asserted.

### Proof of necessity

Fix a permutation \(\pi\), and put \(A_k=\{\pi(1),\ldots,\pi(k)\}\). For \(0<\varepsilon<1\), choose scales

\[
a^\varepsilon_{\pi(i)}=\varepsilon^{i-1}.
\]

By (i), one vector \(x^\varepsilon\in K\) minimizes every allowed objective at these scales. For each prefix length \(k\), take

\[
t_{k,\varepsilon}=\varepsilon^{-k+1/2},\qquad
\phi_{k,\varepsilon}(u)=-\min(u,t_{k,\varepsilon}).
\]

These functions are continuous, convex, and nonincreasing. Thus the same \(x^\varepsilon\) maximizes, for every \(k\),

\[
H_{k,\varepsilon}(x)=\sum_i\min(x_i,a_i^\varepsilon t_{k,\varepsilon}).
\]

For \(i\le k\), the cap \(a^\varepsilon_{\pi(i)}t_{k,\varepsilon}\) tends to infinity. For \(i>k\), it tends to zero. Compactness bounds all coordinates of \(K\), and nonnegativity bounds the latter terms between zero and their caps. Consequently

\[
H_{k,\varepsilon}(x)\longrightarrow x(A_k)
\]

uniformly on \(K\), simultaneously for the finite list of prefixes. Any cluster point \(x^\pi\) of \(x^\varepsilon\) therefore satisfies

\[
\boxed{x^\pi(A_k)=r(A_k)\quad(k=1,\ldots,n).}
\]

In particular,

\[
x^\pi_{\pi(k)}=r(A_k)-r(A_{k-1}).
\]

To establish submodularity, fix \(A\subseteq N\) and distinct \(i,j\notin A\). Choose a permutation listing \(A\), then \(i\), then \(j\). Its common prefix maximizer satisfies

\[
x^\pi(A\cup\{j\})
=r(A)+r(A\cup\{i,j\})-r(A\cup\{i\})
\le r(A\cup\{j\}).
\]

Thus

\[
r(A\cup\{i\})+r(A\cup\{j\})
\ge r(A)+r(A\cup\{i,j\}),
\]

which yields submodularity by telescoping the marginal inequalities.

The inclusion \(K\subseteq P_+(r)\) follows from the definition of \(r\). Every constructed greedy point \(x^\pi\) belongs to \(K\) and to \(B(r)\). These points generate \(B(r)\): for any real vector \(v\), order it decreasingly by \(\pi\). Every \(z\in B(r)\) satisfies

\[
v\cdot z=v_{\pi(n)}r(N)
+\sum_{k<n}(v_{\pi(k)}-v_{\pi(k+1)})z(A_k)
\le v\cdot x^\pi.
\]

Separation therefore gives \(B(r)=\operatorname{conv}\{x^\pi\}\). Since \(K\) is convex, \(B(r)\subseteq K\).

### Proof of sufficiency

Coordinates with \(r(\{i\})=0\) are identically zero and can be removed. Their contributions to every objective are constant. If no coordinates remain, the result is trivial.

On the remaining coordinates there is a strictly positive point of \(B(r)\), obtained by averaging greedy bases which assign each coordinate its positive singleton bound. For fixed \(a>0\), maximize

\[
\sum_i a_i\log x_i
\]

over \(P_+(r)\), and let \(x^*>0\) be the unique optimum. Define \(v_i=a_i/x_i^*>0\). First-order optimality makes \(x^*\) a maximizer of \(v\cdot x\).

For completeness, the greedy increments of a nondecreasing submodular rank form a feasible base: on any subset, their sum is at most the sum of the increments obtained by inserting only that subset, by diminishing marginal returns. The latter sum is its rank. The total greedy sum is the whole-set rank. Thus the greedy upper bound is attained.

The greedy upper bound for this positive linear objective shows that every upper level set \(H\) of \(v\), including \(N\), is tight:

\[
x^*(H)=r(H).
\]

Indeed the objective can be written as a positive linear combination of these subset sums, and a greedy base attains their simultaneous upper bounds. In particular \(x^*\in B(r)\subseteq K\).

For a continuous convex nonincreasing \(\phi\), choose subgradients \(g_i\in\partial\phi(x_i^*/a_i)\), consistently on equal ratios. Then \(-g_i\ge0\) is increasing as a function of \(v_i=a_i/x_i^*\). Hence \(-g\) is a nonnegative linear combination of the indicators of the tight upper level sets. It follows that

\[
-g\cdot(z-x^*)\le0\quad(z\in P_+(r)).
\]

The subgradient inequality gives

\[
F_{a,\phi}(z)-F_{a,\phi}(x^*)\ge g\cdot(z-x^*)\ge0.
\]

Thus \(x^*\) is a common minimizer over \(P_+(r)\), and hence over \(K\). This proves Theorem 1.

### Corollary 1 — all convex functions

A nonempty compact convex \(K\subseteq\mathbb R_+^n\) has a common minimizer for every positive \(a\) and every continuous convex \(\phi\), without a monotonicity restriction, **if and only if**

\[
\boxed{K=B(r)}
\]

for a normalized nondecreasing submodular \(r\).

**Proof.** The functions \(\phi(u)=u\) and \(\phi(u)=-u\) force \(x(N)\) to be constant on \(K\). Theorem 1 then makes the sandwich collapse to \(B(r)\). Conversely, on the base, the preceding subgradient proof applies to any convex \(\phi\): add a sufficiently large constant to \(-g\) to make it nonnegative; this does not alter its linear comparison because all base points have the same total mass.

### Corollary 2 — downward-comprehensive sets

If \(K\) is also downward-comprehensive, the decreasing-convex property is equivalent to

\[
\boxed{K=P_+(r).}
\]

Every point of \(P_+(r)\) is dominated by a base point. One proof is to maximize total mass among points dominating the given point. If a maximal point had total mass below \(r(N)\), each blocked coordinate would belong to a tight set; tight sets are closed under union by submodularity, giving a tight whole ground set, a contradiction. Thus downward closure of the base is the entire polymatroid.

### Scope relative to the published open question

Corollary 1 gives a complete characterization for the `b=0`, all-positive-scales question **within nonnegative compact convex sets**. Theorem 1 and Corollary 2 supply the versions needed for shadow-price sets.

This is not a characterization for arbitrary signed compact convex sets. The following counterexample explains why that extension cannot simply retain the same answer.

### Counterexample outside the nonnegative orthant

For \(n\ge3\), let

\[
K=\left\{x:\sum_i x_i=1,\ \left\|x-\frac1n\mathbf1\right\|_2
\le\sqrt{\frac{n-1}{n}}\right\}.
\]

This compact convex nonpolyhedral set contains the probability simplex and also signed vectors. For every \(a>0\), put \(A=\sum_i a_i\) and \(x^a=a/A\). Weighted Jensen gives, for every convex \(\phi:\mathbb R\to\mathbb R\),

\[
\sum_i a_i\phi(x_i/a_i)\ge A\phi(1/A),
\]

with equality at \(x^a\in K\). Thus a common minimizer exists for every scale vector, although \(K\) is not a base polytope. Nonnegativity in Theorem 1 is substantive, not a technical omission.

---

## 4. From majorization to universal utility shadows

Let \(\mathcal W\subseteq\mathbb R_+^n\) be compact, convex, downward-comprehensive, and contain a strictly positive point. Its positive polar, also called its anti-blocker, is

\[
\mathcal S=\{s\ge0:\langle s,w\rangle\le1\text{ for every }w\in\mathcal W\}.
\]

Both sets contain strictly positive points; \(\mathcal S\) is compact. The positive bipolar identity recovers \(\mathcal W\) from \(\mathcal S\).

For normalized \(p>0\), let \(w^p\) maximize \(\sum p_i\log w_i\), and put \(s^p=p/w^p\). Then \(s^p\in\mathcal S\), \(s^p\cdot w^p=1\), and \(s^p\) minimizes \(\sum p_i\log(p_i/s_i)\) over \(\mathcal S\).

For a common strictly increasing, strictly concave \(C^1\) utility with continuous strictly decreasing marginal utility and endpoints

\[
U'(0+)=\infty,\qquad U'(\infty)=0,
\]

define its normalized shadow by

\[
s_i^U=\frac{p_iU'(w_i^U)}{\sum_jp_jw_j^U U'(w_j^U)}.
\]

### Lemma — pointwise digital/projection equivalence

For fixed \(p\), let \(H_1,\ldots,H_d\) be the upper level sets of \(w^p\). The following are equivalent:

1. \(s^U=s^p\) for every utility in the displayed class.
2. Every normalized digital \(\mathbf1_{H_j}/s^p(H_j)\) belongs to \(\mathcal W\).
3. \(s^p\) simultaneously minimizes \(\sum_i p_i\phi(s_i/p_i)\) for every continuous convex nonincreasing \(\phi\).

**Proof.** A common shadow forces

\[
w_i^U=(U')^{-1}(\lambda s_i^p/p_i)
=(U')^{-1}(\lambda/w_i^p),\qquad s^p\cdot w^U=1.
\]

This is a positive increasing transform of \(w^p\). Every normalized such transform is a convex combination of the normalized upper digitals. Thus 2 implies 1. Conversely, prescribe decreasing marginal-utility values on any strictly increasing finite list of desired benefit levels, then extend continuously to the Inada endpoints. Normalized transforms can thereby approach each digital. Closedness proves 1 implies 2.

By positive polarity, digital feasibility is equivalent to \(s(H_j)\le s^p(H_j)\) for every \(s\in\mathcal S\). These inequalities imply 3 using the subgradient/upper-level decomposition in Theorem 1. Conversely, for each level choose a threshold strictly between adjacent values of \(s_i^p/p_i=1/w_i^p\), and use \(\phi(u)=-\min(u,t)\). Its first-order condition at the positive point \(s^p\) gives the required subset inequality. A linear decreasing function treats the whole set. This proves the equivalence.

This lemma is the general convex-set counterpart of master §12's finite tight-cone theorem. It is related to, but not identical in hypotheses or stochastic-order convention to, the weak-completeness results of [SST].

### Theorem 2 — all-beliefs classification

Under the assumptions above,

\[
\boxed{
\begin{gathered}
\text{For every positive }p,\text{ all admissible common utilities}\
\text{have the same normalized optimal shadow}\
\Longleftrightarrow\
\mathcal S=P_+(r)\text{ for a normalized nondecreasing submodular }r.
\end{gathered}}
\]

**Proof.** Apply the lemma for every normalized \(p\), then Theorem 1 and Corollary 2 to the downward-comprehensive set \(\mathcal S\). Arbitrary positive scales and normalized weights are equivalent here by absorbing their common scale into the scalar function \(\phi\).

The assertion is independence of utility at each fixed \(p\). The shadow normally changes when \(p\) changes. It does not concern arbitrary coordinate-specific utilities \(U_i\).

### Computation and classical weighted minimum-norm bases

On the base \(B(r)\), all convex generators share the optimizer. Thus the common shadow may also be obtained by

\[
\min_{s\in B(r)}\sum_i\frac{s_i^2}{p_i}.
\]

This identifies it as a weighted least-majorized/minimum-norm base, linking it to established polymatroid methods, not inventing those methods.

For a threshold \(t\), let \(A_t=\{i:s_i^p/p_i<t\}\). Such strict lower ratio sets are tight and minimize

\[
r(A)-t\,p(A).
\]

Indeed \(r(A)\ge s^p(A)\) for every \(A\), and the sum of \(s_i^p-tp_i\) is minimized by selecting its negative terms; tightness gives equality for \(A_t\). This supplies a parametric submodular-minimization description of the level sets.

A classification is not an oracle-complexity bound. Finding the effective rank, evaluating it, or minimizing a supplied submodular function can still be expensive. The laminar algorithm in the master retains its separate, explicit near-linear arithmetic guarantee.

---

## 5. Event menus, effective prices, and the all-quote classification

For a finite indicator menu with cash, the shadow set is

\[
\mathcal S_q=\{s\ge0:s(N)\le1,\ s(E)\le q_E\ (E\in\mathcal E)\}.
\]

Set

\[
r_q(A)=\max_{s\in\mathcal S_q}s(A).
\]

Here \(\mathcal S_q=P_+(r_q)\) automatically: each original cap is among the subset bounds, and \(r_q(E)\le q_E\). Consequently Theorem 2 becomes

\[
\boxed{\text{Fixed-quote, all-beliefs utility universality}\iff r_q\text{ is submodular}.}
\]

The effective rank, not the unprocessed quoted numbers, is the object to test.

There is also a cost interpretation. Treat cash as event \(N\) with quote one. Finite-dimensional linear programming gives

\[
r_q(A)=\min\left\{\sum_E q_Eg_E:
 g_E\ge0,\quad\sum_Eg_E\mathbf1_E\ge\mathbf1_A\right\}.
\]

Thus \(r_q(A)\) is the cheapest cost of covering the digital payoff on \(A\), with free disposal. Fixed-quote universality is exactly submodularity of this effective covering-cost function.

### A nonlaminar universal fixed-price example

Take three states, cash, every singleton at price \(2/5\), and every pair at price \(7/10\). Then

\[
r(A)=\begin{cases}
0,&|A|=0,\\
2/5,&|A|=1,\\
7/10,&|A|=2,\\
1,&|A|=3.
\end{cases}
\]

The successive increments \(2/5,3/10,3/10\) are nonincreasing, so this cardinality function is submodular. The menu has crossing events but is universal for every positive belief and every admissible common utility at these fixed quotes.

For \(p=(3/5,1/4,3/20)\), the log shadow and wealth are

\[
s=(2/5,3/10,3/10),\qquad w=(3/2,5/6,1/2).
\]

One exact implementation uses baseline \(1/2\), a \(2/3\) payoff increment on state 1, and a \(1/3\) increment on \(\{1,2\}\). Its cost is one. The accompanying script checks all subset ranks and this certificate exactly.

### Theorem 3 — universality for every quote vector

For a finite family of nonempty event indicators, with cash available and duplicate events ignored, the following are equivalent:

- The normalized shadow is utility-independent for every positive belief vector, every admissible common utility, and every positive event-quote vector.
- The event family is laminar.

**Proof.** Laminar sufficiency is master §12.3. For necessity, suppose \(E,F\) cross: \(E\setminus F\), \(F\setminus E\), and \(E\cap F\) are nonempty. Choose a strictly positive probability vector \(s\). Quote \(E,F\) at \(s(E),s(F)\); set every other noncash quote strictly above its corresponding \(s\)-mass. Choose \(t>0\) small and set

\[
c=1-t[s(E)+s(F)]>0,\quad
w=c\mathbf1+t\mathbf1_E+t\mathbf1_F,\quad p_i=s_iw_i.
\]

These weights are positive and sum to one. The displayed wealth is feasible and its shadow \(p/w=s\) certifies log optimality. Its only tight activity types are cash, \(E\), and \(F\). The highest wealth-level set is \(E\cap F\), whose indicator cannot be generated nonnegatively by \(\mathbf1,\mathbf1_E,\mathbf1_F\): zeros on the two set differences force every coefficient to vanish. The pointwise digital criterion therefore fails.

This closes the all-positive-quote version of master Q3 for finite indicator menus. It does not say a crossing menu fails at every quote vector, as the preceding example demonstrates.

### Exact nonuniversal crossing example

With three states, only cash and events \(\{1,2\},\{2,3\}\) at prices \(3/4\),

\[
r(\{1,2\})+r(\{2,3\})=3/2
<7/4=r(N)+r(\{2\}).
\]

For \(p=(1/5,3/5,1/5)\), the log optimizer has cash \(2/5\), dollar stakes \(3/10\) on each event, wealth \((4/5,6/5,4/5)\), and shadow \((1/4,1/2,1/4)\).

At CRRA parameter \(\gamma=1/2\), the proposed common-shadow transformed wealth would be \((8/13,18/13,8/13)\). Its unique cash coefficient is \(-2/13\), so it is infeasible. This is an exact failure, not a numerical suspicion.

---

## 6. Approximate utility transfer for packing

Let

\[
\mathcal W=\{x\ge0:Cx\le\mathbf1\}
\]

be bounded with a positive feasible point. Let \(x^*>0\) solve weighted proportional fairness, \(p>0\), \(\sum p_i=1\), and put \(s=p/x^*\). There is a normalized resource-price certificate \(y\ge0\), \(\sum_k y_k=1\), with \(s=C^Ty\). Resource multipliers can be nonunique even though \(s\) is unique.

For the distinct upper level sets \(H_j\) of \(x^*\), define

\[
\ell_k(H)=\sum_{i\in H}C_{ki},\qquad
\boxed{\beta=\max_{j,k}\frac{\ell_k(H_j)}{s(H_j)}\ge1.}
\]

The inequality follows because \(s(H)=\sum_k y_k\ell_k(H)\) is a convex average of the row loads.

### Theorem 4 — uniform feasible dilation

For every positive increasing transform \(z=f(x^*)\) normalized by \(s\cdot z=1\),

\[
\boxed{z/\beta\in\mathcal W.}
\]

Moreover, \(\beta\) is the smallest factor that works for **all** such transforms, permitting limits of strictly increasing transforms.

**Proof.** The normalized transforms are convex combinations of the normalized upper digitals \(d^j=\mathbf1_{H_j}/s(H_j)\). Each satisfies \(Cd^j\le\beta\mathbf1\). Convexity gives the result. Conversely, the digitals can be approached by normalized positive strictly increasing transforms. If a smaller factor were sufficient, closedness would make every scaled digital feasible, contradicting the definition of \(\beta\).

Thus \(\beta=1\) is exactly the previous cumulative-load universality criterion. This sharpness statement is about feasible dilation; it does not assert that the following welfare approximation ratio is always attained.

### CRRA consequence

For \(\gamma>0\), define

\[
\mathrm{CE}_\gamma(x)=
\begin{cases}
(\sum_i p_ix_i^{1-\gamma})^{1/(1-\gamma)},&\gamma\ne1,\\
\exp(\sum_i p_i\log x_i),&\gamma=1.
\end{cases}
\]

Set

\[
z_i=\frac{(x_i^*)^{1/\gamma}}
{\sum_j s_j(x_j^*)^{1/\gamma}}.
\]

This is the optimum of the CRRA problem on the relaxed shadow budget \(s\cdot x\le1\), which contains \(\mathcal W\). Homogeneity and Theorem 4 yield

\[
\boxed{
\mathrm{CE}_\gamma(z/\beta)
\ge\frac1\beta\max_{x\in\mathcal W}\mathrm{CE}_\gamma(x).
}
\]

A particular utility can use the tighter factor \(L_U=\max_k(Cz)_k\le\beta\). The log case already has \(z=x^*\) and \(L_U=1\).

Given exact/certified optimal levels and shadow, \(\beta\) can be computed in \(O(\operatorname{nnz}(C)+n\log n+m)\) arithmetic operations: insert users in descending level groups, update nonnegative row loads and their running maximum, and evaluate the ratio at group boundaries. This excludes the cost of obtaining or certifying the original optimum. Approximate ties cannot silently be treated as exact ties.

The output allocation varies with \(\gamma\). This does **not** solve the separate approximate-majorization problem of finding one allocation that approximately minimizes every objective simultaneously.

---

## 7. Published conjectures and open directions checked

### Directly addressed here

- **Unshifted (`b=0`) simultaneous optimization** in [SU], §7: Theorem 1 and Corollary 1 give a complete characterization in the nonnegative compact-convex setting. The arbitrary signed setting is not resolved.
- **Our master Q3:** fixed-price all-beliefs universality is characterized by Theorem 2, and the all-positive-quote indicator-menu case by Theorem 3.

### Not resolved by these arguments

- **The 2-competitiveness conjecture for proportional-fair unrelated-machine scheduling**, in the concluding discussion of [JLM]. Static polar certificates do not by themselves bound time-dependent weighted completion costs. The cited discussion includes release-time qualifications; no unrestricted scheduling theorem is claimed here.
- **Broad heavy-traffic insensitivity for general job-size distributions.** The 2026 publication [VZZ] establishes its result for phase-type distributions in the stated heavy-traffic setting. General service-law extensions require additional stochastic-limit arguments; density of phase-type laws alone is not a proof.
- **General approximate simultaneous minimization**, [SU], §7. Theorem 4 is a related but different utility-dependent transfer guarantee.
- **General PF price-of-fairness extremal problems.** Cao–Ding–Granot [CDG] already obtain tight bounds in their stated settings. Log-welfare regret and utilitarian price of fairness are different objective comparisons.
- **Ordinal Nash-welfare distortion or persuasion problems.** Full knowledge of the opportunity set and welfare weights is substantive. The present theorem does not overcome missing-cardinal-information or incentive constraints.

### Do not re-claim an already answered conjecture

Jonckheere–López [JL] identify their large-deviation result as proving the Massoulié conjecture for their stated Markovian class, with further results under additional assumptions. This is prior work, not an open result newly settled by the current shadow identities.

---

## 8. Novelty and proof ledger

| Item | Proof status in this note | Priority assessment |
|---|---|---|
| PF/shadow first-order equivalence, polar log dual | Background | Classical |
| Information-theoretic PF interpretation | Background | Explicit prior literature [UK] |
| Packing dual, multiplicative update, residual certificates | Background | Strong prior art [CMP] and Cover |
| Utility-independent dual, replication, stochastic order | Related background | Important antecedent [SST] |
| Least-majorized points on submodular bases | Used/reproved in the needed form | Classical sufficiency [V,T] |
| Nonnegative unshifted necessity and sandwich characterization | Full proof, Theorem 1 | Candidate refinement responding to [SU]; exact precedence unverified |
| All-beliefs shadow iff positive polar is polymatroid | Full deduction, Theorem 2 | Candidate structural synthesis; independent audit needed |
| Fixed-price effective-rank and all-price laminar classification | Full deductions, Theorem 3 | Resolves stated internal finite-menu questions; external priority unverified |
| Upper-level feasible-dilation factor and CRRA transfer | Full proof, Theorem 4 | Candidate quantitative specialization; not a new general PF solver rate |

The most promising contribution is a structural classification and its quantitative consequences, not a claim to have introduced information theory into fairness. No theorem is asserted to be independently peer-reviewed.

---

## 9. Reproducibility

Run:

```bash
python pf_majorization_exact_checks.py
```

The script requires SymPy and writes `pf_majorization_exact_checks.json`. The recorded run used SymPy 1.14.0. It enumerates rational vertices and subset ranks, checks submodularity/greedy feasibility in the universal crossing example, verifies an explicit rank violation and negative-cash power transform in the nonuniversal crossing example, and checks a rational packing fixture for the factor calculation. All assertions passed with exact rational arithmetic.

No interval or floating-point certification is represented as an exact proof. The general characterization proofs are analytic and do not depend on the tests.

---

## 10. Source ledger

The search included arXiv, SSRN, RePEc/IDEAS and EconPapers, HAL, Zenodo and MPRA queries, with primary papers or author/publisher copies used for substantive comparisons. Some SSRN/HAL pages were inaccessible; accessible primary counterparts were used where found. This was a targeted cross-repository audit, not an exhaustive search of every preprint.

### Principal sources

**[SU]** Martijn H. H. Schoot Uiterkamp, *A Characterization of Simultaneous Optimization, Majorization, and (Bi-)Submodular Polyhedra*. Mathematics of Operations Research 50(1), 252–276 (2025); online 20 February 2024. arXiv:2201.06596v2 (27 February 2023). DOI `10.1287/moor.2023.0054`. Checked full text, especially §7 future direction 1. The rendered arXiv HTML date is not the submission/publication date.  
Primary text: `https://arxiv.org/html/2201.06596v2`

**[V]** Arthur F. Veinott Jr., *Least d-Majorized Network Flows with Inventory and Statistical Applications*. Management Science 17(9), 547–567 (1971). DOI `10.1287/mnsc.17.9.547`. Publisher metadata and abstract checked.  
`https://pubsonline.informs.org/doi/10.1287/mnsc.17.9.547`

**[T]** Arie Tamir, *Least Majorized Elements and Generalized Polymatroids*. Mathematics of Operations Research 20(3), 583–589 (1995). Author PDF page images examined for relevant majorization definitions and antecedents.  
`https://www.math.tau.ac.il/~atamir/least_95.pdf`

**[UK]** Masato Uchida and Jim Kurose, *An Information-Theoretic Characterization of Weighted α-Proportional Fairness*. IEEE INFOCOM 2009, 1053–1061. DOI `10.1109/INFCOM.2009.5062017`. Extended journal title: *An Information-Theoretic Characterization of Weighted α-Proportional Fairness in Network Resource Allocation*, Information Sciences 181(18), 4009–4023 (2011), DOI `10.1016/j.ins.2011.05.001`. Author publication record and primary metadata checked; not a complete theorem-by-theorem audit of the inaccessible full journal text.  
`https://uchida-lab.jp/publication_international.html`

**[CMP]** Francisco Criado, David Martínez-Rubio, Sebastian Pokutta, *Fast Algorithms for Packing Proportional Fairness and its Dual*. NeurIPS 2022; arXiv:2109.03678. Primary conference paper examined, including its dual and algorithm comparison table.  
`https://proceedings.neurips.cc/paper_files/paper/2022/file/a548ef984f30bca3abdc09f43743827f-Paper-Conference.pdf`

**[SST]** Walter Schachermayer, Mihai Sîrbu, Erik Taflin, *In which Financial Markets do Mutual Fund Theorems hold true?* arXiv:0710.1909; Finance and Stochastics (2009). Checked Theorem 3.5, the surrounding weak-completeness discussion, and Remark 4.1.  
`https://arxiv.org/html/0710.1909v1`

**[LRR]** Martin Larsson, Aaditya Ramdas, Johannes Ruf, *The numeraire e-variable and reverse information projection*. arXiv:2402.18810; Annals of Statistics 53(3), 1015–1043 (2025). Primary abstract and publication record checked.  
`https://arxiv.org/abs/2402.18810`

### Open-problem/status comparisons

**[JLM]** Sven Jäger, Alexander Lindermayr, Nicole Megow, *The Power of Proportional Fairness for Non-Clairvoyant Scheduling under Polyhedral Constraints*. arXiv:2408.14310; SODA 2025. Journal development: *The Power of Proportional Fairness for Nonclairvoyant Polytope Scheduling*, SIAM Journal on Computing (2026), DOI `10.1137/25M1763974`. Checked the concluding conjecture discussion in the accessible preprint and current journal metadata.  
`https://arxiv.org/html/2408.14310`

**[VZZ]** Maria Vlasiou, Jiheng Zhang, Bert Zwart, *Insensitivity of proportional fairness in critically loaded bandwidth sharing networks*. Queueing Systems 110, article 18 (2026), DOI `10.1007/s11134-026-09978-1`; arXiv:1411.4841. Checked the current journal text, including the phase-type hypothesis.  
`https://link.springer.com/article/10.1007/s11134-026-09978-1`

**[JL]** Matthieu Jonckheere and Sergio López, *Large deviations of the stationary measure of networks under proportional fair allocations*. arXiv:1207.5908; Mathematics of Operations Research, DOI `10.1287/moor.2013.0605`. Checked the explicit relationship to the Massoulié conjecture and model scope.  
`https://arxiv.org/abs/1207.5908`

**[CDG]** Yifeng Cao, Yichuan Ding, Daniel Granot, *Tight Bounds for The Price of Fairness*. arXiv:2311.18339; SSRN abstract 4639109. Primary arXiv record checked; SSRN full access was limited.  
`https://arxiv.org/abs/2311.18339`

### Additional relevant preprints surveyed

Bo-Yu Yang and Michael Gastpar, *Single-Period Portfolio Selection via Information Projection*, arXiv:2605.03184.  
`https://arxiv.org/html/2605.03184v1`

Jan Vecer, *Numeraire Invariance of Entropy-Projected Martingale Measures*, arXiv:2609.08605.  
`https://arxiv.org/html/2609.08605v1`

Siddhartha Banerjee, Kamesh Munagala, Yiheng Shen, Kangning Wang, *Majorized Bayesian Persuasion and Fair Selection*, arXiv:2410.11798; SODA 2025. Surveyed as an economics/majorization connection, not a problem solved by the present full-information theorem.  
`https://arxiv.org/html/2410.11798v1`

These references provide context and comparison, not an exhaustive priority determination.
