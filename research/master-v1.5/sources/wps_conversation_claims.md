# C-WPS: conversation claim inventory for the v1.5 integration

This is a newly prepared inventory, not a verbatim transcript or an original supplied research note. It covers only this context's place/show/WPS additions that were absent from the uploaded v1.4 master. The original v1.4 and recovered S10 LaTeX are archived unchanged. Earlier conversational citations and claimed computations are not independent verification; this revision supplies new proofs/checks where stated.

## Response 1: information-theoretic extensions

The response observed that the older WPS progress draft already contained finite-menu raw-KL duality, graph/hypergraph caps, cumulative WPS caps, column generation and multiplier-coordinate ascent. It proposed exact active-pattern coarsening; coarsened regret/signal bounds; a correlated two-active-horse cubic; one-horse nested WPS cell prices and closed-form increments; active-laminar utility transfer; a four-point CRRA obstruction; security-wise dual loss and price sensitivity; and local manuscript repairs.

**Disposition:** the general dual, certificates, price sensitivity, security-wise decomposition and abstract laminar/regret results already occur in v1.4, so they are cross-referenced rather than re-claimed. New specializations are TK-1/TK-5/TK-6/WP-1. The four-horse rational two-active example is newly checked. The first response's unchecked floating growth decimal is not used as proof. Full-menu omitted-ticket checks, cash constraints, positive cells, and allocation-versus-wealth uniqueness remain explicit.

## Response 2: conjecture resolutions

The response proposed a rank-one place counterexample with parameters pi=(25,1,20,2), pair probabilities (25,500,50,20,2,40)/637, prices (1100/4641,814/10829,53/100,1594/10829), greedy raw-degree sequence 1,3,4,2, and final zero-cash increments (15/4,1/2,0,1/2). It claimed exact final optimality and intermediate certificates, refuting unqualified greedy and rank-one no-pruning. It qualified the example as underround, and discussed positive marginal viability, support dynamics, cyclic balancing, WPS support patterns and solvable subclasses.

**Disposition:** final optimality and every intermediate greedy choice are now checked in `verification/counterexample.py`. The previously claimed residual/curvature certificate is not accepted on its reported history. Instead a new rational scalar bracket and rational Banach/contraction box certify the two nontrivial intermediate optima. The negative theorem is restricted to the original raw-degree greedy rule and the unrestricted price regime. The note's undefined 'marginal viability' is refuted only when it means initial P(i in S)>q_i. No conclusion about relative-score greedy, strict-overround-only cases or convergence/finite-time boundary hits of an unspecified dynamical sweep is retained.

## Response 3: fast algorithms

The response proposed Boolean finite-difference formulas using inclusion marginals; sparse-support O(m^2+nm) place and O(m^3+nm^2) show evaluation; product-weight top-k coarsening and an O(nk) inactive scan after F_r preprocessing; the elementary-symmetric Laplace transform with O(Knk) value/derivative work; an O(KRn) low-rank WPS transform with distinct-index inclusion-exclusion; Cauchy acceleration; and a support-pricing/certification solver architecture.

**Disposition:** TK-2–TK-4/WP-2 record the algebra with full input and positivity hypotheses. Fresh exact checks compare all kernels with direct enumeration. The costs are per-oracle arithmetic costs for fixed k, with preprocessing, model fitting, scalar roots, quadrature and optimizer iterations excluded unless separately stated. No production fast solver or runtime comparison has been completed. Direct finite differences require c>0; occupied-cell and full-transform versions can handle c=0 when actual minimum wealth is positive. The gradient after eliminating cash is d_i-q_i*d_0. Exact factorization must be supplied and normalized on distinct triples; approximate factorization has a separate model-error obligation. Cauchy work is a verified literature lead, not an implemented speedup.

## Local safeguards derived during this audit

1. A rational four-horse strict-overround zero-cash optimum shows Q>k cannot justify positive-cash formulas by itself.
2. Inclusion marginals recover all restricted cells by finite inversion, with an explicit O(2^k L_k(m)) construction cost.
3. A reverse elementary-symmetric pass computes inactive product-weight scores without the subtractive leave-one-out recurrence.
4. An eight-mask nonnegative injective-assignment recurrence replaces WPS's subtractive inclusion-exclusion at the same fixed-three-rank arithmetic order.
5. Minimum-wealth exponential tail bounds clarify zero cash versus small actual wealth. They do not complete quadrature certification.
6. Exact rational complete scores give the inherited conservative growth bound L_unit-1. Approximate probability tensors require separate KL or bounded-wealth TV reasoning.

These are audit-derived additions supporting the requested integration, not recovered results from a missing source package. They are labeled in the master and in `AUDIT_v1_5.md`.
