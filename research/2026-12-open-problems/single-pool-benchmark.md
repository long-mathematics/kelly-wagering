# Q12. Certified comparison in a self-influenced single-winner pool

This experiment compares the archive's two-scalar solver with a general SLSQP solver at the same target of 10⁻⁸ nats in expected log-growth loss. Every final allocation passed the exact rational PM13 upper-bound test. The general solver's first answers missed the target in two of five cases, although SLSQP reported convergence.

## Model and methods

Public pool shares a, physical probabilities p, distributable gross-pool fraction D and the public-pool/bankroll ratio H are supplied as rational numbers. Betting x_i with total T results in wealth W_i = 1−T + D(H+T)x_i/(Ha_i+x_i). Cash retains 1−T. Public money is fixed and one category wins. The [master, §25.1 and §§25.5–25.6](https://github.com/long-mathematics/kelly-wagering/blob/main/research/master-reference.md#sec-parimutuel) supplies the model, the strictly concave final-pool-share formulation, the two-scalar solve and the global tangent-plane certificate.

The [benchmark](benchmark_single_pool.py) loads the original `verification/parimutuel.py` from the repository's [v1.4 checkpoint](../checkpoints/kelly_research_2026-10-16_v1_4_audited_update.zip), including its PM13 routine. The member SHA-256 digest is recorded with the results. For each proposed total exposure, the scalar solver finds the price multiplier by Brent's method, evaluates all stakes from the quadratic root, then uses the envelope derivative for the outer Brent solve. The generic comparison gives SLSQP the original stake variables, the simplex constraint, the exact analytic gradient and an all-cash start. A differentiable linear continuation of log below 10⁻¹⁰ permits line-search trials at zero wealth. The PM13 certificate at the submitted point uses the actual model even when an intermediate iterate uses that continuation. One restart at a tighter stopping tolerance is permitted if certification misses the target.

For both methods, the runner clips any negative roundoff, scales down excess total exposure if needed, then rounds each output stake *downwards* to a 10⁻¹⁵ bankroll grid. It certifies that specific portfolio against the original rational inputs. The interior scalar square root is bounded from below on a 10⁻⁴⁰ grid as in PM13. Consequently the global growth-gap test uses rational arithmetic even though the proposals and any reported objective evaluations use floating point.

## Inputs and results

The known fixture is the archive's three-category support-change example, with exact optimum (1/10,0,0). For the near-entry and near-exit cases, fix p₁=1345/1984, a=(2/5,3/10,3/10), D=4/5, H=1. Set p₂=135/496 ± 10⁻⁷ and p₃=1−p₁−p₂. At (1/10,0,0) the derivative in the second stake vanishes at p₂=135/496. The first-stake derivative stays zero as p₂ varies, since wealth in states 2 and 3 is identical there. Thus the sign perturbation tests a genuine entry boundary. The small-cash case uses p=(999/1000,3/5000,1/2500), a=(1/4,2/5,7/20), D=9/10 and H=1000. The 32-category case uses uniform a, probabilities proportional to the integers from 1 through 32, D=91/100 and H=50.

| Input | Cash, scalar candidate | Fixed-exposure solves / stake-vector evaluations | SLSQP iterations / objective-gradient calls, including restarts | Certified gap, scalar / SLSQP (nats, rounded upwards) | Median total ms, scalar / SLSQP |
| --- | ---: | ---: | ---: | ---: | ---: |
| Known optimum | 0.9000000 | 15 / 128 | 6 / 7 | 8.86×10⁻³⁰ / 1.74×10⁻¹⁴ | 3.826 / 1.403 |
| Near entry | 0.8999998 | 15 / 159 | 10 / 13 | 5.12×10⁻¹⁶ / 9.81×10⁻¹¹ | 4.378 / 2.455 |
| Near exit | 0.9000000 | 19 / 171 | 7 / 8 | 1.55×10⁻⁴⁰ / 1.06×10⁻¹⁴ | 4.662 / 1.421 |
| Small cash | 0.0013920 | 12 / 75 | 18 / 28 | 4.05×10⁻¹⁸ / 6.32×10⁻¹² | 2.392 / 3.103 |
| 32 outcomes | 0.3910381 | 11 / 147 | 39 / 83 | 1.56×10⁻¹⁴ / 9.91×10⁻⁹ | 6.011 / 16.611 |

The first SLSQP growth-gap bounds in the near-entry and 32-outcome cases were 1.5×10⁻⁸ and 1.5×10⁻⁷ nats to two significant figures. The generic method was faster on the three small fixtures near 90% cash. The scalar solver was faster on the small-cash and 32-outcome fixtures in this run. A small objective gap alone does not certify a chosen support near an entry boundary.

The elapsed times are medians over seven runs with single-thread BLAS. They include proposal, stake rationalization, certification and any restart. They exclude interpreter and library startup, loading the shared archived Python member and building the common input arrays. The independent [saved-result verification](pool_benchmark.json) uses the stored stake-grid integers, model inputs specified in the script, and the archived certificate. Recorded Python, NumPy and SciPy versions are 3.14.4, 2.3.5 and 1.16.3. Wall times are machine-specific. Counts of stake-vector calls and SLSQP objective-gradient calls measure different per-call work. The exact gap denominators ranged from 134 to 2,825 bits in these fixtures. Five inputs do not give a general iteration or bit-complexity bound, bracket enclosures for all intermediate floating decisions, or a comparison with historical race-specific optimizers.

Run these commands from the directory containing this note. The optional `--archive` flag selects the checkpoint explicitly when running outside the repository.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 benchmark_single_pool.py > rerun.json
python3 benchmark_single_pool.py --verify pool_benchmark.json
```
