# A support-sensitive convergence theorem for finite Kelly information projections

**Research note — 22 October 2026**

## Scope and positioning

This note treats a finite, fixed-dividend Kelly market with nonnegative unit-cost payoffs and an available cash security. It proves a quantitative off-support capital bound, a rigorous gap-based screening criterion, and conditional finite-face identification followed by quadratic local Newton convergence. The results combine the Kelly reverse-information-projection identity with standard strong-convexity and Newton estimates. They are not claimed to establish historical originality: reduced-cost error bounds, safe screening, active-face identification and away-step Frank–Wolfe convergence have substantial prior literature. No end-to-end bit-complexity result for implicit exponential security families is claimed.

## Setting

Let `Omega` be finite, `p_i>0`, `sum p_i=1`. Each unit-cost security `a_j(i)` is in `[0,B]`, with `B>=1`; include cash `a_0=1`. A portfolio belongs to the simplex `Delta_M`, yielding `W_x(i)=sum_j x_j a_j(i)` and `G(x)=sum_i p_i log W_x(i)`. The unique optimal positive wealth vector is `W*`, although the optimal allocation need not be unique. Put `s*_i=p_i/W*_i`, `beta_j=sum_i s*_i a_j(i) <= 1`, and `A={j:beta_j=1}`. Write `L(x)=max_j sum_i p_i a_j(i)/W_x(i)`, and `d(x)=log L(x)`, when `W_x>0`. The global certificate is `0 <= G*-G(x) <= d(x)`.

Since cash is offered, `sum_i s*_i<=1`, so `W*_i >= p_i` for each state. Also all feasible wealth coordinates are at most `B`.

## Theorem A: quantitative mass leakage

Assume there is an inactive/tight margin `Delta>0`: `beta_j<=1-Delta` for every `j` outside `A` (vacuous when `A` is the entire menu). Then, for every portfolio with positive wealth,

`sum_{j notin A} x_j <= [G*-G(x)]/Delta <= d(x)/Delta`.

**Proof.** Set `Z=sum_i s*_i W_x(i)=sum_j x_j beta_j <= 1-Delta b`, where `b=sum_{j notin A}x_j`. The probability vector `Q_x(i)=s*_i W_x(i)/Z` satisfies

`G*-G(x)=D_KL(P||Q_x)-log Z >= -log Z >=1-Z >=Delta b`.

This is the exact Kelly-relative-entropy proof of a reduced-cost error bound.

## Theorem B: rigorous dual-gap screening

For a positive-wealth feasible portfolio, define `hat s_i=p_i/[L(x) W_x(i)]`, `d=log L(x)` and `R_j^2=sum_i a_j(i)^2/p_i`. For every security,

`beta_j <= sum_i hat s_i a_j(i)+R_j sqrt(2d)`.

Consequently, whenever the right side is **strictly less than 1**, security `j` has zero allocation in *every* optimum.

**Proof.** Both `hat s` and `s*` lie in the shadow polar and, because of cash, each coordinate is at most 1. For `F(s)=sum_i p_i log(p_i/s_i)`, the Hessian on the positive feasible segment satisfies `nabla^2 F >= diag(p_i)`. Convex optimality at `s*` gives

`(1/2)sum_i p_i(hat s_i-s*_i)^2 <= F(hat s)-F(s*) <= d`.

Cauchy–Schwarz bounds `|sum_i a_j(i)(hat s_i-s*_i)| <= R_j sqrt(2d)`. Strict dual slack forces a zero primal coefficient by complementary slackness.

If `Delta>0` and `R=max_j R_j`, then `d<Delta^2/(8R^2)` screens every security outside `A`, while none in `A` can be screened. This is a sufficient, conservative threshold; per-coordinate relative-Bregman intervals may be sharper.

For implicitly specified exponentially large menus, enumerating this rule for every security is *not* free. One needs a suitable familywise screening/separation oracle. The theorem for explicit finite menus requires only finite enumeration.

## Theorem C: quantitative closeness to the optimal face

For any feasible positive-wealth `x` with primal regret at most `d`,

`||W_x-W*||_{L^2(P)} <= B sqrt(2d)`.

**Proof.** The function `-sum p_i log W_i` is `1/B^2`-strongly convex in the probability-weighted Euclidean norm over the attainable positive-wealth region, since its Hessian in wealth coordinates is `diag(p_i/W_i^2)` and `W_i<=B`. The first-order optimality term at `W*` is nonnegative in any feasible direction.

Under Theorem A, write `b=sum_{j notin A}x_j`. Provided `b<1`, let `z_j=x_j/(1-b)` for `j in A`, with other allocations zero. Then `W_x=(1-b)W_z+bW_u` for some feasible `u` concentrated outside `A`. Hence

`||W_z-W*||_{L^2(P)} <= B[sqrt(2d)+d/Delta]`.

Now strengthen the nondegeneracy assumptions: (i) every `j in A` has strictly positive weight in the optimal allocation, (ii) this representation is unique, and (iii) the active difference columns `b_j=a_j-a_{j0}` (`j in A\{j0}`) are linearly independent in `L^2(P)`.

Set `k=|A|`, `h=k-1`, and let `sigma^2` be the least eigenvalue of `E_P[ b b^T ]`, where `b(i)=(b_j(i))_{j != j0}`. In the natural `h`-dimensional active-face coordinates `y`, the renormalized candidate satisfies

`||y(z)-y*||_2 <= (B/sigma)[sqrt(2d)+d/Delta]`.

This is a quantitative estimate on *stake coordinates*, and depends on active-face conditioning rather than total menu size.

## Theorem D: quadratic Newton convergence after certified identification

Assume Theorem C's nondegeneracy hypotheses and `k>=2`. Let `mu=min_{j in A}x*_j>0`, `pmin=min_i p_i`, `D=max_i ||b(i)||_2>0`, `w=pmin/2`, and

`q = D^3 B^2/(sigma^2 w^3)`.

Take the local radius

`rho=min{mu/(2 max(1,sqrt(h))), pmin/(2D), 1/(2q)}`.

On the active face the objective is `f(y)=-sum_i p_i log(a_{j0}(i)+b(i) dot y)`. In the ball `||y-y*||_2<=rho`, all active stakes and all state-wealth coordinates are strictly positive; its Hessian obeys

`nabla^2 f(y) >= (sigma^2/B^2) I`,  `||nabla^2 f(y)-nabla^2 f(z)|| <= (2D^3/w^3)||y-z||`.

Thus exact full Newton steps are feasible and satisfy

`||y_{r+1}-y*||_2 <= q ||y_r-y*||_2^2`.

In particular, with `q||y_0-y*||<=1/2`,

`||y_r-y*|| <= q^{-1} 2^{-2^r}`.

All full-menu scores also satisfy

`L(y_r)-1 <= (BD/w^2)||y_r-y*||_2`;

therefore the globally certified error decreases doubly exponentially in the number of local exact-real-arithmetic Newton iterations.

**Proof of Newton bounds.** The restricted Hessian is `E_P[b b^T/W(y)^2]`. Its smallest eigenvalue is at least `sigma^2/B^2`. Along the above ball, `W(y)>=w`, and differentiation yields Hessian Lipschitz constant at most `2D^3/w^3`. The standard integral Newton error formula gives `L_H/(2m)||e||^2=q||e||^2`. The chosen radius keeps the Newton image in the ball and the simplex interior. The score bound follows from `|1/W(y)-1/W*| <= |W(y)-W*|/w^2`, `a_j<=B`, and `|W(y)-W*|<=D||e||`.

For `k=1`, after support identification the optimum is the unique funded security and no Newton stage is required.

## Two-phase certified algorithm and complexity

Pick a fixed pre-identification accuracy `theta>0` small enough that

- `theta < Delta`,
- `theta < Delta^2/(8R^2)`, and
- `(B/sigma)[sqrt(2theta)+theta/Delta] < rho`.

Run any globally certified optimization until `d(x)=log L(x)<=theta`. Apply Theorem B to discard **all** inactive claims; by strict complementarity the survivors are exactly `A`. Renormalize the current weights on `A` to obtain `z`. Theorem C places `z` in Theorem D's Newton basin. Run Newton on `A`, and certify the final portfolio by a global score-oracle evaluation.

For an explicit global bound, use the previously established cash-floored conditional-gradient algorithm with floor `zeta=theta/4` and stop when its floored Frank–Wolfe gap `g<=theta/2` (`theta<=1`). The identity

`g=(1-zeta)L(x)-1+zeta v_0(x)`

implies `log L(x) <= log(1+g)-log(1-zeta) <theta`. With exact full-score oracles, the crude generic global iteration bound is at most

`ceil(128 B^2 log(B)/theta^4)`

(up to the harmless initial/final checking call). This count depends on the market margin and conditioning through the **fixed** threshold `theta`, but does **not** grow as the requested final accuracy `epsilon` tends to zero.

After identification, the number of local exact Newton iterations needed to certify a growth error at most `epsilon` is `O(log log(1/epsilon))`. This is an *oracle/real-arithmetic* asymptotic statement. A rigorous finite-precision implementation must increase arithmetic precision and control inexact Newton residuals; a double-logarithmic **bit-time** bound is not established.

## Limitations, degenerate cases, and priority

- Without strict complementarity, there need be no finite accuracy threshold that identifies the actual funded subset. Information geometry still controls optimal *wealth*, but representations can be nonunique.
- Without active-face rank, the reduced Hessian is singular in the given stake coordinates. Work in the span of distinct attainable wealth directions or use pseudoinverse/regularization; do not assert quadratic convergence for the raw allocations.
- Near-tied constraints make `Delta` small, while near-dependent active payoffs make `sigma` small. Any uniform practical iteration claim must reflect those condition numbers.
- The screening theorem is simplest for an explicitly listed finite menu. For exponentially many implicit claims, a max-score oracle does not automatically list or screen every nonoptimal claim; a structured complement-pricing or familywise screening oracle is a separate requirement.
- The screening bound `R_j=sqrt(sum a_j^2/p_i)` is conservative. The relative Bregman intervals and local shadow caps of the October master record yield potentially sharper, still certifiable bounds.
- Precedents: Lacoste-Julien & Jaggi (2015), global linear convergence of away-step/fully corrective Frank–Wolfe; Bomze–Rinaldi–Zeffiro (2020), active-set identification; Dantas–Soubies–Févotte (2021), gap-safe screening for KL-type divergences; Zhao (2023/2025), away-step Frank–Wolfe for log-homogeneous barrier objectives. The above is a Kelly-specific theorem package, not a verified priority claim about its individual ideas.

## Next substantive research target

Replace the conservative `theta^{-4}` pre-identification bound with a **support- and margin-dependent global linear estimate** for a particular away-step/fully corrective implementation, explicitly accounting for the market separation oracle and for a possibly zero optimal cash stake. Then combine this with local Newton and certified arithmetic to obtain practical bit-complexity results for place, show, WPS and bounded-treewidth markets.
