# Sharp Whitrow bounds and restricted-parlay losses

Working research draft, 9 December 2026. Author: Christopher D. Long. Prepared with Codex; proofs received internal cross-checks and the finite certificates use exact rational arithmetic. This is not a submitted or independently refereed manuscript.

**[Complete PDF](../../output/pdf/whitrow-restricted-parlays-2026-12.pdf) · [LaTeX source](whitrow-restricted-parlays.tex)**

## What this resolves

For finite independent events with positive probabilities, positive prices, strict overround, cash, nonnegative stakes, and expected log utility:

1. **Whitrow's low-exposure near-proportionality observation has a sharp universal bound.** Every funded simultaneous stake retains at least the simultaneous cash fraction of its isolated stake. The spread of the ratios is at most total dollars wagered. This bound is optimal, even within one event of a six-state market and with the cash fraction exactly prescribed.
2. **Finite-edge bounds remain valid at funding thresholds.** A second harmonic representation improves the finite spread coefficient and gives the optimal pointwise envelope from a background range and harmonic mean. No minimum positive stake is required.
3. **Restricted product-priced parlays have explicit finite loss bounds and a uniform sharp hierarchy.** For any downward-closed menu, missing centered interactions give a lower certificate and a normalized truncation of the full product book gives an upper certificate. The upper bound is asymptotically attained at large edges. The small-risk coefficient is one half of the missing interaction energy, uniformly through support changes and without minimum joint atom masses.
4. **The assumptions have exact counterexamples.** Dependence or a single nonproduct quote can create a full-parlay opportunity when every isolated stake is zero. A universal extension based only on isolated opportunities is false.

The bounds do not give the exact optimal ticket book for every heterogeneous restricted market. The sharpness statements specify their information and model: exposure alone, background moment/range data, the truncated portfolio's omitted-wealth mean/range, or a stated asymptotic family. General correlated-market optimization and arbitrary-price structural classifications remain separate problems.

## Main statements

Write `c` for optimal simultaneous cash, `theta_j` for isolated cash, and `R_ji=s_ji/s^0_ji` for positive isolated stakes. Then

$$
\frac{c}{\theta_j}\le R_{ji}\le1,\qquad
\max R-\min R\le1-c.
$$

For every prescribed `gamma` in `(0,1)`, the supremum of the **within-event** spread over admissible books with cash exactly `gamma` is `1-gamma`. A rational six-state calibration proves the lower limit and exact KKT conditions. If `T_0=sum_j(1-theta_j)<1`, a bound known before simultaneous optimization is `spread<=T_0`.

For the parlay results let `Q` be the product isolated shadow, `F=product_j F_j=P/Q`, `u_j=F_j-1`, `v_j=E_Qj u_j^2`, and let `D` be the downward-closed allowed subset family. Define

$$
E_D=\sum_{S\notin D}\prod_{j\in S}v_j,\qquad
a_j=\max_i|u_j(i)|,\qquad
Z=\prod_j(1+a_j),\qquad
M=\prod_j\max_i F_j(i),\qquad
\overline R_D=\sum_{S\notin D}\prod_{j\in S}a_j.
$$

The all-edge lower bound and the sharper small-risk sandwich are

$$
\Delta_D\ge\frac{E_D}{2(M+\overline R_D)},\qquad
Z<2\ \Longrightarrow
\Delta_D\le\frac{E_D}{2(2-Z)}.
$$

Hence `Delta_D=(1/2+O(sum_j a_j)) E_D` with absolute constants and without a fixed support or event count. For a regular fixed-event family with `v_j=tau_j epsilon^2+O(epsilon^3)`, a cap of `r` legs has

$$
\Delta_r=\frac{\varepsilon^{2r+2}}2
\sum_{|S|=r+1}\prod_{j\in S}\tau_j+O(\varepsilon^{2r+3}).
$$

For the all-edge upper bound let `A` be the cost of the forbidden tickets in the full product book, and let `eta` be their maximum statewise fraction of full wealth. Both are explicit Bernoulli tails from isolated inputs. Then

$$
\Delta_D\le\log(1-A)-\frac A\eta\log(1-\eta)
\le\frac{A(\eta-A)}{2(1-\eta)^2}.
$$

The zero convention applies when `eta=0`. For a maximum-length cap the displayed simple bounds take `O(m(r+1))` arithmetic work after the isolated solutions, without enumerating joint states. This is a bound-evaluation claim, not an end-to-end optimizer complexity claim.

## Relation to earlier work

| Result | Provenance |
| --- | --- |
| Complete product-parlay/sequential equivalence | Grant, Johnstone and Kwon (2008); also treated in the frozen parlay preprint. |
| Exact singles support, contraction, ratio ordering, scalar background map | Earlier project sources, especially [independent-singles.md](../independent-singles.md) and the [October audit](../2026-10/whitrow_audit_checks/whitrow_audit_and_extensions.md). |
| Fixed-market quartic/sixth/eighth-order loss and uniform-sign special exact formula | Earlier October and December notes, including [pass 2](../2026-12-open-problems/pass-2/singles.md). |
| Sharp total-exposure bound and exact-cash six-state sharpness; second harmonic representation and sharp moment envelope | New derivations in this draft. |
| Normalized-retention upper bound, interaction dual lower bound, dimension-uniform support-threshold hierarchy | New derivations in this draft. |
| Parity and nonproduct-price KKT examples | New exact fixtures in this draft. |

Whitrow posed the near-proportionality observation, not a restricted-parlay conjecture. Restricted length is this project's related extension. Decary, Bergman and Zou's [2025 preprint](https://jeffdecary.github.io/files/Decary2025_JMP.pdf) already treats parlay length and other combinatorial constraints algorithmically. The manuscript cites both antecedents. No exhaustive novelty claim is made.

## Proof notes and exact checks

- [Finite spread and sharpness](finite-spread.md) · [rational verifier](verify_finite_spread.py).
- [Independent exposure proof and two-event sharpness](exposure-sharpness.md).
- [Restricted-menu proofs](restricted-parlays.md) · [rational and high-precision verifier](verify_restricted_bounds.py).
- [Dependence and price assumptions](dependence.md) · [rational KKT verifier](verify_dependence.py).
- [Recorded verification](verification.txt).

Run from the repository root:

```sh
make whitrow-check
make whitrow-pdf
```

The three Python verifiers need only the standard library. Fractions certify algebraic identities, budgets, support, and every ticket optimality inequality in the constructed examples. Decimal logarithms use 80 digits for diagnostic bound comparisons. The LaTeX build needs the same packages as the main repository manuscripts. The original five arXiv source packages are unchanged.
