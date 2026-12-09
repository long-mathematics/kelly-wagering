# Internal review and evidence record

Date: 9 December 2026. Base repository commit: `2ed0e803a9b8697a9e8aa3ddcbb6822ba30c72f7`.

## Mathematical review

Two separate internal reviews checked the assembled manuscript against the proof notes. They checked the support and cash arguments, the exact-cash calibration of the six-state family, harmonic identities and extremizers, the directions and constants of both parlay bounds, nonnegative replication of the centered projection, the uniformity claim, large-edge sharpness, and all ticket KKT inequalities in the two assumption counterexamples.

The reviews required three boundary clarifications, incorporated in the manuscript:

- Define the spread and maximum approximation error to be zero in an entirely all-cash market.
- Use `O(m(r+1))` for cap-bound evaluation when `r=0` is included.
- Specify **within-event** for the earlier cubic weak-payoff ratio-spread result; across different events the leading ratio spread can be quadratic. Specify `r>=1` when replicating parity blocks with zero isolated opportunity.

The reviews found no remaining substantive proof error. This is internal review by collaborating assistants, not independent human refereeing, formal proof verification, or evidence of historical priority.

## Finite certificates

The standard-library scripts check algebraic identities with exact rational arithmetic. In particular:

- `verify_finite_spread.py` certifies strict overround, cash, budgets, active and inactive KKT conditions, isolated support, exact retention formulas, and the cash-prescribed six-state construction.
- `verify_dependence.py` checks every ticket score in parity markets with two, three and four bits and in the independent nonproduct-price market.
- `verify_restricted_bounds.py` checks nine finite fixtures, including all quoted allowed tickets, inactive legs, arbitrary downward-closed menus, no-trade events, and zero gaps. Decimal logarithms use 80 digits for diagnostic comparisons, independently of the rational algebraic certificates.

`verification.txt` records the commands and successful exits. The standard repository catalogue and PDF checks also pass, confirming the original arXiv sources and their PDF manifest are unchanged. Numerical evaluations and compilation are not offered as proofs of the theorems.

## Scope of the resolution

The exposure-only near-proportionality question has a best-possible universal bound, and the restricted-parlay question has explicit finite certificates, an exact zero-gap criterion, and a uniform sharp leading coefficient in the independent, multiplicatively priced model. Moment-based envelopes are labeled with the precise information for which they are sharp. The all-edge upper bound is attained asymptotically in the stated large-edge binary family.

The manuscript does not claim an exact optimal ticket formula for every heterogeneous restricted menu. Nor does it classify general dependence or arbitrary quote distortions. It gives exact counterexamples to an extension based only on isolated opportunities. These qualifications are material; the repository status entry should retain them.

The source search verified Whitrow's original observation, the complete-parlay antecedent of Grant, Johnstone and Kwon, and the restricted combinatorial optimization work of Decary, Bergman and Zou. It was not an exhaustive novelty search.
