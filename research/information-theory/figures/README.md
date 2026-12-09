# Reading the shadow-measure figures

These original SVG figures share one exact three-outcome example. Coordinates are barycentric and the KL contours were obtained by monotone bisection along rays from the physical law; they are not Euclidean circles. The earlier implicit-cash and binary information-value graphics use separate examples.

## Projection and certificate

Quote vector q = (1/2, 9/20, 7/20), physical law P = (13/20, 1/4, 1/10).

- Overround = 3/10. The probability shadow region is the triangle with vertices (1/5, 9/20, 7/20), (1/2, 3/20, 7/20), (1/2, 9/20, 1/20).
- Unique optimal shadow S = (1/2, 5/14, 1/7), retained cash 7/10, explicit stakes (3/10, 0, 0), and wealth W = (13/10, 7/10, 7/10).
- For unit-cost cash and individual wagers, expected shadow payouts are 1, 1, 50/63, and 20/49. Their maximum is 1, so the shadow certifies every feasible convex combination. Equality occurs at cash and the funded outcome. The identity P = S multiplied componentwise by W proves optimality by the log-sum inequality.
- D(P || S) = 0.0457005415 nats. Normalized quote q / 1.30 is feasible but gives the strictly larger divergence 0.1606780733. Hence it is a looser upper bound, not the optimizer.
- The plotted contours have levels 0.015, D(P || S), and 0.11 nats. Bisection checked 361 points per contour to residual below 1e-9 nats.

## Economic equivalence

For the same quotes, take H = (13/20, 3/20, 1/5). Its shadow T = (1/2, 3/14, 2/7). Both P and H have the same active set {1}, same cash, same explicit stake and same optimal terminal wealth W. Thus D(P || H) = 0.0583916879 nats but the market regret is exactly zero. The inactive aggregate has probability 7/20 under both laws, and wealth is constant there.

All calculations concern a finite single-event market with positive probabilities, cash and nonnegative wagers. The shadow law is a dual price certificate, not a revised forecast. A probability shadow law is used here because this is a strict-overround market; general markets may require a subprobability shadow.

[Return to the research track](../README.md). For full proofs, see the [foundations draft](../foundations.tex).
