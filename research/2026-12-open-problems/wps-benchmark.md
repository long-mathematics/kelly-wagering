# Q15. A certified fixed-dividend win/place/show benchmark

For each race the bettor can buy all win, place and show tickets or retain cash. A ticket costs its quoted price for a unit payout. A state is an ordered triple of distinct finishers. The benchmark starts in cash, selects tickets by their largest positive unit-dollar marginal score, reoptimizes all admitted dollar stakes, and checks every offered ticket before accepting a candidate. SLSQP permits an admitted ticket to return to zero or become positive in a later correction. Its stopping rule guides the search. A separate rational-arithmetic calculation certifies the final allocation for the entire menu.

## Inputs and computation

The first three markets have 12, 24 and 36 horses. The exact probability of an ordered finish $(i,j,k)$ is proportional to $(1+i\bmod 3)(1+j\bmod 4)(1+k\bmod 5)$ with zero-based labels, where each parenthesized factor means one plus the residue. Quotes are $1.3$ times each ticket's physical payoff probability, except for win on horse 0, place on horse 1, and show on horse 2, which cost respectively $0.65$, $0.70$ and $0.75$ times their probabilities. The solver receives all tickets and computes their scores. The fourth market embeds the six-horse pair-law counterexample from the accompanying Q14 analysis. For each winning pair, distribute mass equally between its two orders and all four possible third finishers. Unit quotes for win and show make those tickets weakly dominated by cash. The original place quotes are retained.

Both backends use the same restricted optimizer. The **direct backend** evaluates wealth on every ordered finish for each objective/gradient call and prices all tickets from the six winning indicators in each state. The **occupied-pattern backend** partitions those outcomes by the subset of currently admitted tickets that pay, using the active-pattern identity in §26.2 of the [working master](https://github.com/long-mathematics/kelly-wagering/blob/6cf3a6072d1e6ca5be2863d297e223f3480d50f8/research/master-reference.md#sec-wps-algorithms). For each occupied pattern it sums the integer state weights, and for each ticket it sums the weights inside that pattern where the ticket pays. Within a pattern the candidate wealth is constant. These two tables suffice for all restricted derivatives and full-menu pricing. They are rebuilt whenever a column enters. This experiment supplies the full outcome law and rebuilds from that law. It does not assume a free, precomputed marginal oracle.

On exit the program rounds risky dollar fractions to a $10^{-12}$ grid and assigns the residual budget to cash. Using Python integers and fractions, a separate loop visits every ordered finish to form exact cell masses and paying-ticket totals. For candidate wealth $W>0$ let $L$ be the largest of the cash score $E[1/W]$ and every ticket score $E[\mathbf1_t/(q_t W)]$. Each feasible portfolio is a convex combination of these unit-cost payoffs, so Jensen gives the certified expected-log gap $G^*-E\log W\le\log L\le L-1$. The exact fractions underlying the reported bounds are saved in the output. Reported log-growth values are floating-point summaries. A small positive cash floor in the numerical search keeps trial portfolios well-conditioned; the final tangent certificate compares against the full original simplex, including zero cash.

## Measured results

Both backends passed the target of $10^{-6}$ nats per race, with identical rounded dollar portfolios in each market. Restricted solver iterations and pricing passes below apply to each backend. A row visit counts one state or occupied pattern per joint objective/gradient evaluation or pricing pass. Table rebuilding, probability generation and the independent certificate have separate wall-clock costs.

| Horses | Ordered states | Tickets | Restricted iterations | Pricing passes | Direct / pattern row visits | Rational gap upper bound, rounded up |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | 1,320 | 36 | 24 | 4 | 47,520 / 173 | $1.37\times10^{-10}$ |
| 24 | 12,144 | 72 | 24 | 4 | 461,472 / 185 | $2.49\times10^{-9}$ |
| 36 | 42,840 | 108 | 24 | 4 | 1,756,440 / 199 | $3.13\times10^{-11}$ |
| 6, pruning fixture | 120 | 18 | 35 | 5 | 5,760 / 306 | $6.82\times10^{-10}$ |

| Horses | Shared input build, ms | Solve including backend table builds, direct / pattern, ms | Independent certificate, direct / pattern, ms |
| ---: | ---: | ---: | ---: |
| 12 | 0.37 | 2.51 / 2.65 | 1.58 / 1.59 |
| 24 | 2.73 | 6.13 / 6.31 | 9.00 / 9.08 |
| 36 | 9.38 | 15.87 / 16.11 | 28.64 / 28.60 |
| 6, pruning fixture | 0.13 | 2.76 / 2.92 | 0.59 / 0.59 |

There were respectively 32, 34, 37 and 43 joint objective/gradient calls per backend. The final working set produced eight occupied patterns in the three mixed-ticket markets and eleven in the six-horse fixture. In the pruning fixture, place on horse 5 (one-based) received 0.1293 of the bankroll after its entry and zero in the final certified portfolio. Keeping admitted tickets in the working set allowed the correction to remove its stake. The experiment exercises removal; re-entry after removal would need a separate witness.

On the 36-horse fixture the construction, solve and independent final certificate together took about 54 ms per backend. Compression greatly reduced repeated row visits, while the need to construct exact pattern-by-ticket tables and validate the portfolio consumed the savings on these small-support instances. The timings are medians of five runs with backend order alternating, on x86-64 with Python 3.14.4, NumPy 2.3.5, SciPy 1.16.3 and one OpenBLAS thread.

Run `OPENBLAS_NUM_THREADS=1 python3 benchmark_wps.py --horses 12 24 36`. The six-horse pruning fixture runs automatically. See the [script](benchmark_wps.py) and [recorded output](recorded.jsonl) for every intermediate working set, rational final allocation and rational gap. Each fixture has known exact input probabilities and needs no quadrature. Error from fitting a law, certified quadrature for implicit low-rank laws, sharp iteration bounds, and performance with large changing supports remain open parts of Q15.
