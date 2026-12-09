# Pool equilibria, multi-winner impact, and support changes

## Field question 6. Large bettors and atoms in beliefs

In the two-outcome simultaneous risk-neutral model of Bayraktar and Munk, the two proposed changes have different answers. Under their strictly positive continuous density of diffuse beliefs, any finite number of strategic bettors with finite budgets preserves uniqueness. A mass of diffuse bettors sharing a belief can destroy uniqueness, even with one large bettor actively wagering her entire budget. Watanabe's earlier result for a continuum without the large bettor is discussed by the authors. The following arguments establish results in the specified model. Historical priority for the finite-player extension has not been determined. [Bayraktar and Munk, §§3–4](https://arxiv.org/pdf/1605.03653)

**Finite number of large bettors.** Let κ be the fraction paid out after takeout, with 0 < κ < 1. Each large bettor j has belief qⱼ for side 1 and budget wⱼ > 0. Each diffuse individual is a price taker, can abstain, and has unit wealth. Write P for the final fraction wagered on side 1 and Y for the total wagered. At a nonempty equilibrium both sides receive stakes. If only one side were funded, those wagering on it would lose in expectation and could abstain. The diffuse amounts, up to null-set ties, are

    D₁(P) = μ{p > P/κ},       D₂(P) = μ{p < 1 − (1−P)/κ}.

A large bettor cannot optimally wager on both sides. Removing a positive stake in the final pool proportions (P,1−P) preserves those proportions and saves the strictly positive takeout on the removed stake. For a wager b on side 1 against opponents' totals U,V > 0 on sides 1 and 2, profit is b[κq(1+V/(U+b))−1]. Its derivative at an equilibrium candidate with own stake b is κq[1/P − b(1−P)/(P²Y)]−1. Strict concavity when q>0 determines the best stake on that side, subject to the budget. A positive wager entails P<κq, including when the budget binds. The analogous condition for side 2 entails P>1−κ(1−q). Thus every equilibrium has 1−κ<P<κ. At the boundary a diffuse cutoff has zero mass, and a strategic bettor with a positive wager strictly moves her own odds against herself. If opponents have zero on the bettor's own side, that side's sole large bettor can cut her wager and retain the whole opposing payout while saving takeout; this also excludes such boundary exceptions. Hence no nonempty equilibrium exists if κ≤1/2. Within the open interval D₁,D₂ are strictly positive.

Define [v]₊ = max(v,0). The two clearing equations are

    1 = D₁(P)/(P Y) + Σⱼ min{wⱼ/(P Y), [1−P/(κqⱼ)]₊/(1−P)},
    1 = D₂(P)/((1−P) Y) + Σⱼ min{wⱼ/((1−P)Y), [1−(1−P)/(κ(1−qⱼ))]₊/P}.

The belief-dependent term is zero on a side assigned zero probability. Each minimum is that bettor's share of the final money on that side. The equations are sufficient as well as necessary. When the side-1 stake is positive, the price fraction before that bettor's own stake satisfies P⁰<P<κq. A side-2-only deviation then has negative initial marginal profit and cannot help by concavity. The symmetric argument covers side 2. An abstaining bettor has nonpositive initial derivatives on both sides. Any two-sided deviation can itself be improved to a one-sided deviation by the takeout argument, using the deviating final proportions.

At fixed P in the open interval each right side is continuous and strictly decreasing in Y, from infinity to zero. Write Y₁(P),Y₂(P) for their unique positive roots. At fixed Y the first right side strictly decreases with P and the second strictly increases. In the first equation, the derivative of the untruncated belief term has the sign of 1−1/(κqⱼ)<0 wherever it is positive. The diffuse ratio makes the inequality strict. Consequently Y₁ continuously decreases while Y₂ continuously increases. As P tends down to 1−κ, D₂ and every side-2 belief term vanish, so Y₂ tends to zero; Y₁ tends to a positive finite value. At κ the roles reverse. For κ>1/2 there is exactly one crossing. This determines the price, all strategic stakes, and all diffuse stakes except at null-set cutoffs.

**Diffuse type atoms.** Take κ=4/5 and one strategic bettor with q=1, w=1/4. Let the diffuse type measure be one-half uniform on [0,1], plus masses 1/8 at each of 3/8 and 5/8 and 1/4 at 0. Individuals sharing an atomic type remain individually negligible. Strict types above 5/8 buy side 1 and those below 3/8 buy side 2. Both cutoff types buy a common fraction t of their wealth on their respective break-even side, for any 0≤t≤1. Other types abstain. The diffuse stakes are D₁=3/16+t/8 and D₂=D₁+w. The large bettor puts w on side 1, giving P=1/2 as required. Putting all of a unilateral deviation on side 2 loses the entire stake for this sure-side-1 believer. Any two-sided alternative is dominated by a one-sided alternative or abstention by the takeout argument above. The side-1 derivative at her budget cap is κ[1+D₁/(D₁+w)]−1 ≥ 1/7. These are distinct equilibria with unequal total turnover and the same final odds.

## Q13. An explicit multi-winner impact model

Consider one pool with public stakes H aᵢ, where H>0, each aᵢ>0 and the aᵢ sum to one. Bettor stakes xᵢ are fractions of initial bankroll, T=Σxᵢ≤1. A proportion D in (0,1) of the **gross** final pool is paid. In finish state S, predetermined shares λᵢ(S)≥0 sum to one and vanish off the winning set. Each winning subdivision is paid pro rata among the public and bettor tickets on that horse. Equal λ on the top two or three horses defines one precise place or show rule. Jurisdictions that first refund winning stakes and divide residual profit use a different payoff law.

With rᵢ=(H aᵢ+xᵢ)/(H+T), substitution gives

    Wₛ = 1−T + D(H+T) Σᵢ λᵢ(S)xᵢ/(H aᵢ+xᵢ)
       = 1+DH−(1−D)T−DH Σᵢ λᵢ(S)aᵢ/rᵢ.

The exact feasible image consists of Σrᵢ=1, rᵢ≥H aᵢ/(H+T), and 0≤T≤1. It is convex. Each Wₛ is concave and hence so is G=Σₛ pₛ log Wₛ on positive wealth. At any feasible positive-wealth point define

    gᵢ = (DH aᵢ/rᵢ²) Σₛ pₛ λᵢ(S)/Wₛ,      η = (1−D) Σₛ pₛ/Wₛ,
    m = maxᵢ gᵢ,             C = H Σᵢ aᵢ(m−gᵢ).

The exact global upper bound on the candidate's growth loss is the tangent-plane gap

    G*−G ≤ max_{0≤t≤1} [m−C/(H+t)−ηt] − Σᵢ gᵢrᵢ + ηT.

For fixed t a linear objective in r sends all surplus beyond the floors to a largest-gradient horse. The one-dimensional maximizer is clip(√(C/η)−H,0,1). Thus the archive's one-winner certificate extends to this settlement rule. The bound itself may exceed the actual regret. Rational data allow rational upper certification by rounding the interior square root downward in the maximized value m+ηH−2√(Cη). Known probabilities and winner splits give one gradient-and-gap evaluation in O(n+Σₛ |supp λ(S)|) arithmetic operations. The same concavity extends to several separately settled gross-split pools sharing a bankroll. Write one pair of variables $(r,T)$ per pool, impose the single linear constraint that their exposures sum to at most one, and add the net wealth increments to initial cash. Each increment is concave on its own convex set. Dividends that depend on stakes across pools and stochastic closing money are separate questions.

**Returning the winning stakes before splitting profit changes the geometry.** For a separate unrounded two-winner rule, return each winning stake and give each winning horse half the remaining net pool, in proportion to the stake on that horse. This is the profit-split distinction made in racing settlement rules. The example is an algebraic model with one takeout rate, without breakage or minimum dividends. [Oregon Racing Commission, calculation of place prices](https://secure.sos.state.or.us/oard/viewCompDocument.action?compDocRsn=820#page=100)

Write s=Σ_{i∈S}rᵢ, z=Σ_{i∈S} aᵢ/rᵢ for the two finishers. In the region s<D the net pool has strictly positive residual profit. The bettor's terminal wealth is

    Wₛ=1−T+Σ_{i∈S}xᵢ+(D−s)Σ_{i∈S}xᵢ/(2rᵢ)
      =1+DH−(1−D)T−HΣ_{i∈S}aᵢ+(H/2)(s−D)z.

The last product can invalidate concavity in final pool shares. Take H=1/100, D=9/10, T=1/2, a=(4/5,1/200,39/200), r=(1/4,1/4,1/2), and probabilities (998,1,1)/1000 on pairs (12,13,23). Every floor rᵢ>H aᵢ/(H+T) is strict and each pair mass is below D. For a fixed-T feasible direction v=(1,−3,2), elementary differentiation gives

    d²G(r+uv,T)/du² at u=0 = 94244906786598070754731413904204 / 2600014589237317464666711849871125 > 0.

In particular the gross-split tangent upper bound cannot be justified by concavity for this payout rule. This curvature witness leaves open other coordinate changes and other global certificates.

## Q14. Pruning with strict overround, positive cash, and either entry score

The same six-horse market disproves both the raw-violation and relative-violation no-pruning rules. All 15 finish pairs have positive rational probability. In lexicographic pair order, set

    p = (6,192,4,36,4,11,3,48,3,9,9,9,1,29,1)/365,
    q = (28/81,20/81,20/81,99/100,28/81+1/1000,99/100).

Each quote is the price of a unit place payout. For cash c and nonnegative payout increments gᵢ, the budget is c+Σqᵢgᵢ=1 and pair wealth is c+gᵢ+gⱼ. Let dᵢ=Σ_{S containing i} pₛ/Wₛ. Raw violations are dᵢ−qᵢ, relative violations dᵢ/qᵢ−1. Strict overround holds since Σqᵢ=85487/27000>2.

Both rules choose horse 3 first. Its isolated solution has c=2187/4453 and g₃=91773/44530. Both next choose horse 5. The raw scores of horses 5 and 1 are approximately 0.142727 and 0.139361. The relative score of horse 5 is 0.411697 with the runner-up, horse 2, at 0.403382. The supplied rational checker verifies every strict comparison. Entering a positive-violation ticket strictly improves the optimum, as mixing it into the old budget has positive directional derivative. Therefore horse 5 is funded immediately after its entry.

The full optimal wealth is Wₛ=(1+3I₁+2I₂+8I₃)/(365/81), where Iᵢ indicates a place finish. The shadow hₛ=pₛ/Wₛ has lexicographic numerators (1,16,1,9,1,1,1,16,1,1,1,1,1,29,1) over 81. These sum to one. The shadow place degrees of horses 1,2,3 equal their quotes. The remaining degrees lie strictly below their quotes, including horse 5 by exactly 1/1000. These are global optimality certificates by the log tangent inequality. Horse 5 has zero stake in every global optimum.

Cash stays positive along the whole path. Whenever horses 4 and 6 have not entered, the pair {4,6} receives only cash, so finite log growth forces c>0. Its cash score then gives Σhₛ=1. Every feasible Wₛ≤1/min(q) because it is a convex combination of gross returns. Thus for j=4,6, dⱼ≤1−min(q)Pr(j absent)=1−1276/5913<99/100. By induction neither horse ever enters. Exact restricted reoptimization with a positive violation strictly increases value. It cannot revisit a previously optimal support and must terminate by finiteness. Horse 5 consequently drops at some step despite positive cash throughout. This construction uses a correlated pair law. The conjunction of rank-one pair probabilities with positive cash is a further restriction.

**An initial-edge theorem under rank-one place probabilities.** Suppose pᵢⱼ is proportional to πᵢπⱼ for positive weights, and the restricted optimum has positive cash. Every offered horse i with Pr(i places)>qᵢ must be funded at that optimum. Thus an initially positive-edge horse, including the first greedy entrant, is protected throughout any positive-cash path in this narrower model.

For an unfunded horse i write G for the sum of the other horses' nonnegative payout increments. Conditional on i placing, one other horse is drawn with probability proportional to its weight. Conditional on i missing, two other horses are drawn with pair probability proportional to the product of weights. The latter sum stochastically dominates the former. Indeed, let B be all other horses and L={j∈B:gⱼ≤t}. The probability the pair sum is at most t is bounded by the probability both horses lie in L, namely e₂(L)/e₂(B), where e₂ is the sum of products over distinct unordered pairs. This is at most π(L)/π(B), the probability the singleton increment is at most t. For nonempty L the inequality follows because e₂(L)/π(L) increases on adding a positive weight b: writing e=e₂(L) and a=π(L), the increase equals b(a²−e)/[a(a+b)]≥0. Empty L is immediate. It follows that E[1/W | i places]≥E[1/W]=1 by positive cash. Consequently dᵢ≥Pr(i places)>qᵢ, contradicting the optimality condition for an unfunded offered ticket. A later entrant can have a nonpositive initial edge, so the combined rank-one, positive-cash no-pruning question for such entrants remains open.

**An exchangeable case with no pruning.** For the uniform physical law on all k-finisher subsets, 1≤k<n, both greedy rules retain every funded horse at every step, even when optimal cash vanishes. At a restricted optimum all omitted horses have equal degrees by exchangeability, so the next entrant has the smallest remaining quote. For available i,j with qᵢ<qⱼ, any reversal gᵢ<gⱼ could be swapped: exchangeability preserves the wealth distribution at unchanged cash and the swap frees (qⱼ−qᵢ)(gⱼ−gᵢ)>0 to add to cash. At equal prices a swap followed by averaging strictly improves expected log growth if the increments differ, since some positive-probability states distinguish the two horses. Thus gᵢ≥gⱼ whenever qᵢ≤qⱼ. Strict violation ensures the new ticket has positive increment upon reoptimization, hence all earlier, weakly cheaper tickets remain positive. The exchangeability assumption allows unequal ticket prices.

## Q16. Support structure and a failing cyclic update

**Realizable supports when the physical law may vary.** Suppose there are n>3 horses, every ordered podium is possible, tickets pay unit amounts, and quotes are fixed. For a proposed support A (including cash if funded), require its tickets together to cover every finish state, counting funded cash as covering all states. Introduce a scalar 0<m≤1 and a 3×n matrix B of exact-rank shadow masses. Require positive entries, every row sum equal to m, and every column sum strictly less than m. For each horse and ticket paying through rank k, the sum of its first k entries is at most the quoted price, with equality for tickets in A. If cash is in A, m=1.

When cash is absent, coverage itself admits a matching test. Join a rank to a horse if assigning that horse to that rank pays none of the proposed tickets on that horse. An uncovered podium exists exactly when this bipartite graph has a matching of all three ranks to distinct horses.

These linear conditions and coverage are necessary and sufficient for some strictly positive physical law to have an optimal portfolio with exactly that funded support. Necessity follows from hₛ=pₛ/Wₛ and taking its three rank marginals. For sufficiency normalize B by m and fill out n−3 additional rows with the remaining column mass divided equally among the added rows. The resulting positive doubly stochastic matrix can be expressed as a mixture giving positive mass to every permutation: subtract a sufficiently small uniform component first, then apply the Birkhoff–von Neumann decomposition to the normalized remainder. Scale back by m to get positive finish masses h. Give each ticket in A positive dollar weight, totaling one. Coverage gives W>0, and pₛ=hₛWₛ sums to one since every funded gross return has shadow expectation one. The log tangent inequality proves optimality. Strict inequalities for all omitted claims and for omitted cash give the corresponding strict-slack version. This is a price-and-support feasibility test in 3n+1 variables; for a prescribed p it supplies a necessary filter. A characterization predicting supports for a given physical law remains open.

**A specified cyclic primal sweep can stall.** Four horses have uniformly distributed unordered finish pairs, with quotes (2/5,9/10,9/10,9/10). Use the archived proper face A={1,2}, augment with α=c/2 and φᵢ=α+gᵢ. Cycle through φ₁,φ₂,α, maximizing the face potential of the original draft on each feasible coordinate interval, retaining zero increments on the face and using the closed constraints φᵢ≥α. Begin with normalized c=4/5, g₁=1/2, g₂=0. Updating φ₁ sets g₁=9/20 because the derivative is (1/2)/(c+g₁)−2/5. For every other horse the degree at that point is (1/6)/(5/4)+(1/3)/(4/5)=11/20<9/10. Thus φ₂ stays at α. The cash score is (1/2)/(5/4)+(1/2)/(4/5)=41/40>1. The derivative at fixed φ of the α coordinate is 2(41/40−1)−Σ_{i∈A}(dᵢ−qᵢ)>0, and α is capped by φ₂. The point is a fixed point of the sweep. Its budget cost is 49/50. Even renormalizing its final wealth leaves the ratio of winning to losing wealth equal to 25/16. The true optimum has c=5/6 and winning wealth 5/4, giving ratio 3/2. The inactive scores there are 8/15<9/10, verifying full optimality. A rule that drops the bound coordinate immediately, changes its update direction, or renormalizes after every update defines a different algorithm. The separate dual multiplier coordinate solver is unaffected.
