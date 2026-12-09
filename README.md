# Kelly Wagering

## Research and conjecture status

Mathematical research on optimal Kelly wagering in finite markets, including simultaneous bets, parlays, information geometry, risk constraints, and parimutuel pricing. A **funded** ticket has a positive stake. A ticket's **state price** is the price of a unit payout if its event occurs.

[Papers](#arxiv-preprints) · [Research results](research/README.md) · [Open problems](docs/OPEN_PROBLEMS.md) · [Conjecture status](docs/RESEARCH_STATUS.md)

### Information-theoretic research program

The [information geometry of constrained Kelly wagering](research/information-theory/README.md) studies which statistical information a market converts into logarithmic growth. It unifies implicit cash, capped shadow laws, exact growth and model regret, lossless coarsening, restricted parlays and generalized entropy. [Foundations manuscript](research/information-theory/foundations.tex) · [Theorem statements and status](research/information-theory/THEOREMS.md)

![Reverse-KL projection of a true law onto the feasible shadow simplex](research/information-theory/figures/shadow-projection.svg)

A shadow law prices every feasible terminal wealth profile at no more than one unit of initial wealth. The closest feasible shadow to the physical law in reverse KL divergence gives the exact optimal growth. The [shadow-budget certificate](research/information-theory/figures/shadow-budget.svg) explains this bound, and the [economic-equivalence diagram](research/information-theory/figures/economic-equivalence.svg) shows how distinct beliefs can imply identical optimal wealth.

![Implicit cash and explicit wagers under quoted and optimal shadow prices](research/information-theory/figures/implicit-cash.svg)

The example shows why the quoted implicit positions need not be normalized, and how the optimal shadow law restores the probability interpretation. The [signal-value illustration](research/information-theory/figures/information-value.svg) shows a second consequence: an overround creates a no-trade interval in which different beliefs have the same optimal payoff.

### Questions previously answered by others

| Question | Earlier result and attribution |
| --- | --- |
| Why maximize expected log wealth? | **John L. Kelly Jr.** connected the exponential growth rate of capital in repeated betting to information. **Grant, Johnstone and Kwon** analyzed simultaneous games with multibets and identified conditions under which a bettor can reproduce sequential betting opportunities. These are starting points for our cash, support and restricted-menu work. [Kelly (1956)](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x) · [Grant, Johnstone and Kwon (2008)](https://doi.org/10.1287/deca.1080.0106) |
| Does betting Kelly below a threshold minimize the expected time to a wealth target? | **Thomas P. Hayes** refuted **Leo Breiman’s** proposed threshold rule. From 7/18 of the target, Hayes exhibited a first wager of 5/36 with expected time at most 13/3 rounds. Our matching lower bound below proves this wager optimal. [Hayes’s paper](https://arxiv.org/abs/1112.0829) |
| How can a bettor guarantee a bound on the probability of ever falling below a bankroll floor? | **Enzo Busseti, Ernest Ryu and Stephen Boyd** gave a sufficient negative-moment constraint with a convex optimization formulation. **Qingyun Sun and Stephen Boyd** treated a separate problem, maximizing worst-case log growth over a specified set of laws. These results underlie two different entries in our risk register. [Drawdown constraint](https://web.stanford.edu/~boyd/papers/kelly.html) · [Distributionally robust Kelly](https://web.stanford.edu/~boyd/papers/robust_kelly.html) |
| Can a single large bettor determine equilibrium in a parimutuel game? | **Erhan Bayraktar and Alexander Munk** proved existence and uniqueness for their two-outcome, risk-neutral model with one large bettor and a positive continuous density of small-bettor beliefs. **Takahiro Watanabe** studied equilibrium in the continuum model, including multiplicity with belief atoms. [Bayraktar and Munk, Theorem 4.3 and §3](https://arxiv.org/pdf/1605.03653) · [Watanabe (1997)](https://doi.org/10.1016/S0304-4068(96)00792-6) |
| Which related optimization conjectures have already been settled? | **Zimmert, Agarwal and Kale** refuted the proposed worst-case regret bound for plain log-barrier follow-the-regularized-leader. **Jézéquel, Ostrovskii and Gaillard** obtained near-optimal regret using a different barrier. In nonclairvoyant scheduling, **Jäger, Lindermayr and Zondervan** proved 2-competitiveness of proportional fairness on unrelated machines for weighted completion time with uniform release dates, settling the question for that release-date model. [Log-barrier lower bound](https://proceedings.mlr.press/v178/zimmert22a.html) · [Portfolio algorithm](https://doi.org/10.1287/moor.2023.0175) · [Scheduling theorem](https://arxiv.org/abs/2610.32545) |

### Questions answered in our papers and working drafts

| Question | Answer and scope |
| --- | --- |
| How nearly proportional are simultaneous singles, and what does restricting parlays cost? | **Sharp quantitative answer in the independent model.** Under strict overround, every funded simultaneous-to-isolated stake ratio lies between simultaneous cash and one. Their spread is at most total dollars wagered, and a rational six-state family approaches the supremum even within one event at exactly prescribed cash. At product prices, arbitrary downward-closed menus have explicit finite growth-loss bounds and a sharp small-risk interaction hierarchy uniform through support changes. Dependence and nonproduct-price examples refute an extension based only on isolated opportunities. General optimal ticket formulas remain separate. [Working draft and exact checks](research/2026-12-whitrow/README.md) · [PDF](output/pdf/whitrow-restricted-parlays-2026-12.pdf) |
| Which bets are funded across independent events? | The independent-singles paper derives a utility-invariant eventwise support under its positive-cash assumptions. The risk paper gives a prefix support rule for its moment-constrained CRRA model under strict overround and the stated uniqueness conditions. [Singles paper](https://arxiv.org/abs/2603.24064) · [Risk paper](https://arxiv.org/abs/2604.11577) · [Status ledger](docs/RESEARCH_STATUS.md) |
| When do common shadow prices work across utilities? | For finite indicator bets with cash at fixed positive prices, the all-beliefs criterion is submodularity of the effective subset-price function. Requiring it at every positive quote vector gives the nested-or-disjoint (laminar) families, after identifying duplicates. [Classification, §22.4](research/master-reference.md#sec-majorization) |
| Does increasing the price of a funded bet always raise stakes on bets in other independent events (Q9)? | **No.** There is a strict-overround, positive-cash counterexample on three events with 3, 2 and 2 outcomes. With binary events and one funded outcome apiece, the sign holds through three events and fails at four. [Counterexample](research/2026-12-open-problems/singles.md) · [Four-event rational certificate](research/2026-12-open-problems/pass-2/singles.md) |
| Can a greedily added place bet always be retained (Q14)? | **The finish law determines the answer.** A six-horse correlated market forces a funded ticket out even with strict overround and positive cash. With positive rank-one pair probabilities, every entrant survives subsequent admissions whenever the new optimum retains cash or the complete place quotes sum to at least two. This includes horses with nonpositive initial edge. [Correlated counterexample](research/2026-12-open-problems/pools.md) · [Rank-one theorem](research/2026-12-open-problems/pass-2/pools.md) |
| Does moment-constrained funded support carry over to actual floor risk? | **No, at both finite and infinite horizons.** In the infinite-horizon three-outcome example the exact optimizer keeps half its bankroll in cash and half in ticket 1. Its chance of ever crossing strictly below one half of initial wealth is exactly 1/16. Ordinary and moment-constrained Kelly both add ticket 2. [Exact optimizer and certificate](research/2026-12-open-problems/pass-2/quantile.md) · [Finite-horizon example](research/2026-12-open-problems/quantile.md) |
| Does a finite exact quantile search exist for simultaneous bets with optional cash (Q8)? | **Yes**, for a fixed portfolio repeated over a finite outcome space. If the attainable wealth polytope has affine dimension $d$, some optimum is determined by at most $d+1$ count constraints with a specified tie-break. Enumerating those candidates and evaluating their actual quantiles handles ties and zero wealth. [Finite catalogue and proof](research/2026-12-open-problems/quantile.md) |
| When does one allocation minimize every scaled convex objective even with signed coordinates (Q10)? | **The working proof characterizes the compact convex case with positive scales and zero shifts.** On the minimum-absolute-sum subset, the positive and reflected-negative coordinates must form a product of two polymatroid bases. A coordinatewise bound describes exactly which other feasible points can be added. [Signed characterization](research/2026-12-open-problems/geometry.md) · [Schoot Uiterkamp's question, §7](https://arxiv.org/abs/2201.06596) |
| Do additional large bettors or concentrations of identical beliefs destroy uniqueness? | In the simultaneous, risk-neutral two-outcome model, finitely many large bettors preserve uniqueness with a positive continuous diffuse belief density. With belief atoms the **clearing price** of any nonempty equilibrium remains unique, but turnover can vary over an interval. Full support of diffuse beliefs suffices for existence. [Continuous-density proof and multiplicity example](research/2026-12-open-problems/pools.md) · [Price and turnover with atoms](research/2026-12-open-problems/pass-2/pools.md) |
| Is Hayes’s policy from 7/18 optimal? | **Yes.** A stopped likelihood-ratio bound matches his 13/3 upper bound. Its equality conditions determine the unique policy from this fortune. The threshold policy in his comparison takes 14/3 rounds, exactly 14/13 times optimal. Across all starting fortunes the specific policy with threshold one half has worst-start ratio 3/2. [Proof and attribution](research/2026-12-open-problems/pass-2/quantile.md) |
| Which utilities give factorization, and how difficult is a crossing menu algebraically (Q7, Q4)? | Additive optimum-only factorization forces constant absolute risk aversion in a specified class of two-binary-event markets with variable prices and beliefs. Rank-one complete-product optimum wealth forces constant relative risk aversion in the stated class. For a specified nondegenerate active face with unrestricted generic probabilities, the classical hyperplane-arrangement degree theorem computes the joint algebraic degree. Two crossing binary claims generically give degree three. [Utility proofs](research/2026-12-open-problems/singles.md) · [Degree calculation and attribution](research/2026-12-open-problems/geometry.md) |

### Partial resolutions and their limits

| Problem | What we can prove, and what remains |
| --- | --- |
| **Fast allocation for many events and overlapping tickets** | On each fixed coarsened book satisfying the support assumptions, normalized cyclic updates converge geometrically in growth at any edge size. A three-event example rules out a global contraction in any fixed norm. For crossing tickets whose prices are weighted coverage functions, a sequence of minimum cuts gives the allocation and its power-utility implementation. [Solver rate and counterexample](research/2026-12-open-problems/pass-2/singles.md) · [Crossing-menu algorithm](research/2026-12-open-problems/pass-2/geometry.md) |
| **Quantile corrections and finite search** | A branching algorithm finds an exact finite-horizon optimizer by dropping a member of a small infeasible set at each branch. The transverse radius is unique at every lattice span for interior phases. At phase tending to zero, one fixed market and one confidence yield distinct subsequence behaviors. Direction selection and a sharp search-cost bound remain open. [Proofs and checks](research/2026-12-open-problems/pass-2/quantile.md) |
| **Racing pools and win/place/show** | Certified benchmarks compare two solvers on five single-winner pools and four win/place/show markets. Explicit tolerance bounds, a global certificate for finite-scenario late money in a gross-split pool, and convergence of cyclic re-entry for fixed dividends are available. [Benchmarks](research/2026-12-open-problems/README.md) · [Tolerance and convergence proofs](research/2026-12-open-problems/pass-2/pools.md) |
| **Hedging a book as odds move** | In the finite-tree model, binding floor constraints yield positive supporting supermartingales. Nodewise spread inequalities determine when holding throughout is optimal. In the stated smooth class, preserving every entry decision under symmetric independent background risk characterizes CARA utility. Branching laminar finish claims admit a threshold recursion. [Four results and hypotheses](research/2026-12-open-problems/pass-2/hedging.md) |

### Open questions with no resolution located

The following questions remain open.

- **Learning with a changing edge.** A permanent cash reserve competes against an informed bettor subject to actual floor risk. With stationary fair binary odds the minimax regret is one half log horizon up to an additive constant. The sharp dependence on drift and partial feedback remains open. [Bounds and assumptions](research/2026-12-open-problems/pass-2/learning.md)
- **Learning bookmaker prices and universal portfolios.** A continuous-price bound uses observable stakes and a known bookmaker outcome law. A hierarchical set of simultaneous winners permits exact, fast universal-portfolio updates. The unknown-law pricing problem and optimal fast learning on arbitrary returns remain open. [Models and proofs](research/2026-12-open-problems/pass-2/learning.md)
- **General proportional-fair networks.** Does heavy-traffic insensitivity extend to general service laws in an interacting network? The classical reduction covers multiple job classes at one effective bottleneck. [Authors’ question](https://doi.org/10.1007/s11134-026-09978-1) · [Multiclass calculation](research/2026-12-open-problems/pass-2/learning.md)
- **Efficient price recognition and lattice direction selection.** Fixed rational prices admit an exact test for utility universality over product beliefs, using real polynomial feasibility. An efficient combinatorial criterion remains open. The lattice radius is characterized, but selecting among directions with the same radius in a nonsymmetric market remains open. [Crossing menus](research/2026-12-open-problems/pass-2/geometry.md) · [Lattice results](research/2026-12-open-problems/pass-2/quantile.md)
- **Optimal policies and supports beyond the certified cases.** These include the best threshold across all initial fortunes in Hayes’s game, support predictions for arbitrary fixed finish laws, general overlapping hedge claims, and a useful two-sided stopping criterion at a binding exact floor budget. [Remaining cases for all 30 entries](research/2026-12-open-problems/pass-2/README.md)

## arXiv preprints

Each entry links the PDF, original arXiv v1 LaTeX source, and public preprint.

- **Single-Event Multinomial Full Kelly via Implicit State Positions** — [PDF](output/pdf/2603.13581-implicit-cash.pdf) · [LaTeX](papers/2603.13581-implicit-cash/arxiv-v1/single_event_multinomial_kelly.tex) · [arXiv:2603.13581](https://arxiv.org/abs/2603.13581)
- **Utility-Invariant Support Selection and Eventwise Decoupling for Simultaneous Independent Multi-Outcome Bets** — [PDF](output/pdf/2603.24064-utility-invariant-support.pdf) · [LaTeX](papers/2603.24064-utility-invariant-support/arxiv-v1/utility_invariant_support_decoupling_revised.tex) · [arXiv:2603.24064](https://arxiv.org/abs/2603.24064)
- **Optimal Parlay Wagering and Whitrow Asymptotics** — [PDF](output/pdf/2603.26620-parlays-whitrow.pdf) · [LaTeX](papers/2603.26620-parlays-whitrow/arxiv-v1/optimal_parlay_whitrow_revised.tex) · [arXiv:2603.26620](https://arxiv.org/abs/2603.26620)
- **Risk-Constrained Kelly for Mutually Exclusive Outcomes** — [PDF](output/pdf/2604.11577-risk-constrained.pdf) · [LaTeX](papers/2604.11577-risk-constrained/arxiv-v1/risk_constrained_kelly_prearxiv_final_v2.tex) · [arXiv:2604.11577](https://arxiv.org/abs/2604.11577)
- **Exact Finite-Horizon Quantile Kelly for Repeated Multi-Outcome Events** — [PDF](output/pdf/2604.17577-quantile-kelly.pdf) · [LaTeX](papers/2604.17577-quantile-kelly/arxiv-v1/finite_horizon_quantile_kelly_arxiv_proofread_v4.tex) · [arXiv:2604.17577](https://arxiv.org/abs/2604.17577)

## Paper summaries

### Single-Event Multinomial Full Kelly via Implicit State Positions

[PDF](output/pdf/2603.13581-implicit-cash.pdf) · [LaTeX](papers/2603.13581-implicit-cash/arxiv-v1/single_event_multinomial_kelly.tex) · [arXiv](https://arxiv.org/abs/2603.13581)

For a single event with mutually exclusive outcomes, probabilities $p_i$, and state prices $q_i$, the cash fraction $c$ is a baseline claim on every state. On a positive-cash optimum, a bet is funded only if the probability-to-price ratio exceeds that cash floor; the explicit stake and terminal wealth are

$$
x_i^{\ast}=(p_i-c^{\ast}q_i)_{+},\qquad W_i^{\ast}=\max(c^{\ast},p_i/q_i).
$$

The argument leads directly to a sorted likelihood-ratio support algorithm and a compact state-price derivation of the optimal portfolio. The **optimal-stake formula is classical**; the contribution is the implicit-position interpretation and streamlined proof. [Linear-time selection and capped-shadow refinements](research/master-reference.md) extend this formulation.

### Utility-Invariant Support Selection and Eventwise Decoupling

[PDF](output/pdf/2603.24064-utility-invariant-support.pdf) · [LaTeX](papers/2603.24064-utility-invariant-support/arxiv-v1/utility_invariant_support_decoupling_revised.tex) · [arXiv](https://arxiv.org/abs/2603.24064)

For several independent, finite-outcome events with simultaneous singles-only wagers, this paper isolates the funded-outcome question from the remaining nonlinear allocation problem. Summing active first-order conditions and comparing them with cash stationarity yields a continuation-factor identity that reduces active-support selection to separate single-event likelihood-ratio tests.

Under the specified positive-cash and strictly increasing, strictly concave utility hypotheses, the active support in each event is the same as in that event's isolated optimizer: **support selection is utility-invariant and eventwise**, even though the optimal stake sizes remain coupled. The paper explains the relation to earlier single-event utility-invariance results and does not claim that arbitrary correlated or zero-cash markets decouple.

### Optimal Parlay Wagering and Whitrow Asymptotics

[PDF](output/pdf/2603.26620-parlays-whitrow.pdf) · [LaTeX](papers/2603.26620-parlays-whitrow/arxiv-v1/optimal_parlay_whitrow_revised.tex) · [arXiv](https://arxiv.org/abs/2603.26620)

When all singles, doubles, and higher parlays are available at multiplicative prices for independent events, the complete optimal portfolio is the **outer product of the isolated eventwise Kelly strategies**. Consequently, optimal terminal wealth factorizes and a parlay is funded exactly when each of its constituent legs is funded. This gives a short implicit-cash proof of an equivalence previously established by Grant, Johnstone, and Kwon.

Forbidding parlays restricts wealth to an additive profile. On a fixed active support and for small edges $\varepsilon$, a perturbative analysis shows that the simultaneous singles-only optimizer and isolated eventwise optimizer agree through second order, with an event-dependent cubic shrinkage and an $O(\varepsilon^4)$ growth-value penalty compared with the complete parlay menu. It gives a precise asymptotic explanation of the empirical phenomenon posed by Whitrow, with **no universal exact proportionality claim**.

### Risk-Constrained Kelly for Mutually Exclusive Outcomes

[PDF](output/pdf/2604.11577-risk-constrained.pdf) · [LaTeX](papers/2604.11577-risk-constrained/arxiv-v1/risk_constrained_kelly_prearxiv_final_v2.tex) · [arXiv](https://arxiv.org/abs/2604.11577)

In a single finite-outcome market, this paper optimizes CRRA utility subject to a drawdown-surrogate restriction on terminal wealth:

$$
\sum_i p_i W_i^{-\lambda}\le 1,\qquad \lambda>0.
$$

Under strict overround and the stated unique likelihood-ratio prefix assumption, imposing this restriction changes the funded wealth amounts but **does not change the active set** relative to the unconstrained solution. For logarithmic utility, the optimizer is obtained through a one-dimensional outer calibration and separate monotone scalar inner solves, with existence and uniqueness proved in the paper.

The exact prefix theorem is not asserted unchanged in fair or subfair markets, where full-support behavior can occur. This distinction is important when transferring support statements to other market models.

### Exact Finite-Horizon Quantile Kelly for Repeated Multi-Outcome Events

[PDF](output/pdf/2604.17577-quantile-kelly.pdf) · [LaTeX](papers/2604.17577-quantile-kelly/arxiv-v1/finite_horizon_quantile_kelly_arxiv_proofread_v4.tex) · [arXiv](https://arxiv.org/abs/2604.17577)

For a fixed multi-outcome event repeated independently over a finite horizon, terminal wealth is a monomial in the one-period Arrow–Debreu wealth coordinates, indexed by the multinomial count vector. Its upper quantile is **piecewise monomial on the wealth simplex**, and on each positive-interior count-arrangement chamber, maximizing that quantile is equivalent to solving a Kelly problem for a count-based shadow law.

The manuscript extends the chamber description to faces of the closed simplex, proposes a recursive boundary algorithm and proves first-order convergence of the optimal scaled log-quantile and its maximizing wealth profiles to ordinary Kelly. Binary and ternary examples illustrate the decomposition. The v1 boundary recursion can make a curved stratum its own child, invalidating the strict-descent argument; the chamber description remains valid. A replacement uses [finite candidate searches](research/october-22/quantile-audit/reassessment.md) and [lattice and nonlattice corrections](research/october-22/quantile-correction/proof_note.md).

## Manuscripts and research status

- [Sharp Exposure Bounds for Whitrow’s Near-Proportionality and Uniform Loss Bounds for Restricted Parlays](output/pdf/whitrow-restricted-parlays-2026-12.pdf) — [LaTeX](research/2026-12-whitrow/whitrow-restricted-parlays.tex) · working manuscript.
- [Research status](docs/RESEARCH_STATUS.md) distinguishes preprints, working results, conditional claims, and open problems.
- [PDF collection](output/pdf/) · [PDF manifest](output/pdf/manifest.json) · [Research archive](research/README.md).

## Build and checks

On Debian/Ubuntu, install latexmk, texlive-latex-extra, texlive-fonts-recommended, texlive-science, lmodern, and poppler-utils.

```sh
make test       # Check catalog, frozen source blobs, links, and README math
make pdf        # Rebuild the five PDFs and write the SHA-256 manifest
make check      # Check the committed PDFs against catalog and manifest
make research-check  # Verify research files and exact examples
```

The [PDF build workflow](.github/workflows/build-pdfs.yml) compiles the frozen sources and commits PDFs and a manifest. Compilation alone does not verify mathematical correctness.

The [validator](scripts/validate.py) checks source integrity, links, and Markdown mathematics.

[Paper catalog](papers.json) · [Research status](docs/RESEARCH_STATUS.md) · [PDF builds](output/pdf/) · [LaTeX sources](papers/)
