# Kelly research beyond the arXiv papers

The dedicated [information-theory research track](information-theory/README.md) consolidates the October shadow-measure and statistical-regret results, introduces a foundations working draft, indexes the five-paper program, and restores historical expository and model-evaluation manuscripts.

The [December conjecture register](2026-12-open-problems/pass-2/README.md) gives the current results and remaining questions across both passes.

The later [sharp Whitrow and restricted-parlay draft](2026-12-whitrow/README.md) adds an optimal exposure-only ratio-spread theorem, sharper finite harmonic bounds, and uniform restricted-menu loss certificates. It includes source, a compiled PDF, exact rational checks, and counterexamples delimiting the probability and price assumptions.

The [working reference](master-reference.md) organizes the research by problem, with assumptions, corrections, open questions and references. The [October 16 master v1.5](master-v1.5/kelly_master_research_2026-10-16_v1_5.md) preserves the dated mathematical record and its original status labels. The reference incorporates later clarifications on cheapest-baseline support and laminar computation. The October 22 and 24 results below postdate both documents. The singles note also includes a worked comparison from December 6.

| Research question | Where to read or reproduce it |
| --- | --- |
| How do overround prices change the shadow law, allocation regret and single-event support? | Working reference §§4–6. The [v1.2 package](checkpoints/kelly_master_research_2026-10-16_v1_2_update.zip) includes exact reference code, deterministic linear selection and C++ benchmark results. |
| When do utility-independent shadows exist? | Working reference §§11–12 and §§21–24. The [v1.3 package](checkpoints/kelly_research_2026-10-16_v1_3.zip) contains the majorization note, exact checks and priority qualifications. |
| How much do independent singles shrink? | [Exact contraction, ordering within each event and the parlay growth gap](independent-singles.md), including a boundary correction for the frozen preprint. [March benchmark drivers and recorded runs](benchmarks/simultaneous-singles/README.md) compare structured and full-space methods. |
| Can we certify a computed portfolio and bound convergence? | The [October 22 convergence audit](october-22/convergence/kelly_convergence_audit_and_strengthenings_2026-10-22.md) gives wealth floors, cash certificates and a global linear outer rate with a market-dependent condition number. It qualifies the three preceding notes on [oracles](october-22/convergence/kelly_information_projection_oracles.md), [support-sensitive rates](october-22/convergence/kelly_support_sensitive_convergence_2026-10-22.md) and [sparse support](october-22/convergence/kelly_global_linear_sparse_support_2026-10-22.md). The directory includes the code and recorded numerical checks. |
| Which quantile problems admit a finite candidate search? | The [finite-horizon reassessment](october-22/quantile-audit/reassessment.md) identifies a self-child defect in the v1 boundary recursion and develops critical-count candidates, binary and ternary cases and adaptive comparisons. The [optimizer correction note](october-22/quantile-correction/proof_note.md) studies the separate lattice and nonlattice regimes. Both are working derivations with numerical diagnostics. [One-period NP-completeness, a ternary counterexample and a tie derivative](quantile-targets.md) includes a rational certificate. |
| How does an existing position or market impact change the answer? | The [hedging draft](manuscripts/hedging_framework_manuscript_revised.pdf) ([LaTeX](manuscripts/hedging_framework_manuscript_revised.tex)) treats random endowments, convex execution costs and dynamic rehedging. See the [attainment counterexample and repair](manuscripts/README.md) for §2.3. Working reference §25 and the [v1.4 package](checkpoints/kelly_research_2026-10-16_v1_4_audited_update.zip) cover endogenous single-winner parimutuel dividends, including rational gap certificates. |
| What can go wrong in fixed-dividend place, show and win/place/show markets? | The [progress draft](manuscripts/place_show_wps_kelly_progress_updated.pdf) ([LaTeX](master-v1.5/sources/place_show_wps_kelly_progress_updated.tex)) precedes the [October 16 audit](master-v1.5/AUDIT_v1_5.md). The latter includes a [greedy-entry counterexample](master-v1.5/verification/greedy_counterexample_certificate.json) in an underround market and [structured kernels](master-v1.5/verification/structured_oracles.py). The counterexample uses raw degree minus quote for entry. |
| What volume identity survives overround pricing? | The [October 24 settlement-volume identity](overround-volume.md) expresses shadow-weighted absolute settlement in terms of hockey-stick divergence. |

## Provenance and verification

The [archive index](sources.json) records source filenames, SHA-256 digests and repository locations. The v1.5 directory preserves every member of the original bundle. Its five linked S1–S5 handoffs have also been restored from the [v1.1 archive](checkpoints/kelly_master_research_bundle_2026-10-15_v1_1-public.zip). The latter contains the v1.0 master, the v1.1 revision, the original tree and independent-singles code, and their recorded checks. Public packaging removes upload handles from two indexes and refreshes their checksums. The working reference has five relative links adjusted to the restored handoffs. Each checkpoint README describes the inputs available *at the time of that audit*.

The two progress PDFs were built from their linked TeX files with latexmk. The place/show source prints the build date. Its PDF uses the October 16 checkpoint date. The bylines and proof status in both source drafts are preserved. The new contraction, one-period complexity and settlement-volume notes reconstruct derivations from the dated working discussions. They have no separate publication or independent review recorded here.

From the repository root, run the following quick checks with Python 3 and the PDF build dependencies in the top-level README.

```sh
make research-check
make check
```

For the longer audits, copy the desired package to a scratch directory first. Several original programs write their output beside the script. Run the following commands from the relevant copy with NumPy, SciPy, SymPy and mpmath installed.

| Package | Command |
| --- | --- |
| October 16 master v1.5 | `python verification/v1_5_checks.py` |
| October 22 convergence | `python kelly_convergence_audit_checks.py` |
| October 22 finite-horizon quantiles | `python audit.py` |
| October 22 optimizer corrections | `python check_limits.py` (add `--large` for the extended diagnostics) |

The [status ledger](../docs/RESEARCH_STATUS.md) records the outstanding mathematical and computational questions. In particular, the fixed-dividend kernels still need an end-to-end certified optimizer, the general correlated parlay problem remains open, and the lattice optimizer note describes phase-dependent maximizers with possible nonuniqueness. The audit programs range from exact rational certificates to floating-point comparisons. Each package identifies which it supplies.

## Related public work

Earlier papers on information-theoretic verification and product-state projection are in the [betting article archive](https://github.com/octonion/betting/tree/master/articles). That repository also holds [applied Kelly tools](https://github.com/octonion/betting/tree/master/multikelly). A separate [futures-hedging notebook](https://github.com/octonion/notebooks/blob/master/hedging.ipynb) works through an applied example.
