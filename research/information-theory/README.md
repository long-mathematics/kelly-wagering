# Information geometry of constrained Kelly wagering

A first-class research track in market-dependent information. The central question is not merely how much to wager, but which statistical distinctions the available market permits a bettor to turn into logarithmic growth.

## The two foundational pictures

![Implicit cash, explicit stakes, and capped shadow prices in a four-outcome market](figures/implicit-cash.svg)

Cash pays in every state. At the bookmaker's quoted prices, its implicit positions plus the explicit stakes need not form a probability distribution. The optimal shadow measure makes them sum to the true probability vector. This separates the classical stake formula from the information-theoretic certificate.

![Optimal log growth for a binary overround market, with a no-trade interval and two informative posterior beliefs](figures/information-value.svg)

For quoted prices (0.6, 0.6), all beliefs between 0.4 and 0.6 produce the same optimal all-cash strategy. Information may change a belief without changing its economically attainable growth. The displayed signal example has prior 0.5 and equally likely posteriors 0.3 and 0.7.

## Start here

- [Foundations manuscript (LaTeX)](foundations.tex): self-contained working draft of the finite-market duality, explicit capped shadow, exact regret, coarsening and signal-value identities, including all three price regimes.
- [Theorem and evidence ledger](THEOREMS.md): definitions, proved claims, qualifications, cross-links and open problems.
- [Five-paper research and publication plan](ROADMAP.md): scope, dependencies, novelty checks and priorities.
- [Recovered historical manuscripts](archive/README.md): June expository article and April state-price/model-evaluation research.
- [Verification script](verify.py): exact rational checks of wealth, shadow constraints, threshold ties and payoff factorization; numerical checks of log identities and information loss.

## Mathematical core

For a fixed compact convex attainable wealth set containing the all-cash payoff, and a strictly positive physical law, maximum expected log growth equals the minimum raw relative entropy over its positive polar (shadow subprobabilities).

In a single overround event the shadow law is a capped probability distribution. The normalization equation determines cash, and the optimal payoff is the physical-to-shadow likelihood ratio. At fair prices ordinary KL is recovered; underround prices require the raw relative entropy of a probability against a subprobability, rather than silently renormalizing the latter.

On the interior of the belief simplex, market growth is a differentiable convex functional. Its Bregman divergence is model-based Kelly regret, a proper but generally not strictly proper scoring rule. The difference between statistical KL regret and market regret is a nonnegative dual projection gap. Conditional expectation of that identity gives the economic value of a signal, bounded by mutual information.

The abstract log-utility/reverse-information-projection and proper-score frameworks are classical or established in prior literature. Our research focuses on the explicit constrained market constructions, sharp remainder identities, classification and computation, and their consequences. No priority claim is made from an internal audit alone.

## Relationship to the existing research

The dated October notes and December results are preserved unchanged. This track is a navigational and manuscript layer over the [master reference](../master-reference.md), not a replacement for its detailed proofs, historical labels or later corrections. The [publication ledger](../../docs/RESEARCH_STATUS.md) distinguishes working drafts from external publications.

Run the regression checks from the repository root:

```sh
make information-check
make information-pdf  # optional LaTeX build, not an arXiv submission
```
