# Simultaneous independent multinomial Kelly benchmarks

These three Python drivers and their [recorded CSV and JSON files](recorded/) were recovered from a March 10, 2026 working directory. The archive preserves their original bytes. The problems use generated probabilities and prices. Large-market runs optimize the same Monte Carlo sample for both methods and evaluate on a separate holdout sample.

| Recorded case | What the saved output shows |
| --- | --- |
| [Five events with 62,208 joint states](recorded/simultaneous_kelly_optimized_benchmark.csv) | Across seeds 12345–12347, structured and full SLSQP attained objectives within 1e-12 of each other. Full SLSQP ran faster in all three trials. |
| [100 markets with 10 outcomes each](recorded/large_scale_simultaneous_kelly_benchmark.csv) | In the initial sampled driver the structured method took 117.0 seconds and the full solver took 9.6. The holdout objective gap was about 0.0317. |
| [200 markets with 5 outcomes each](recorded/simultaneous_kelly_large_scale_optimized.csv) | In the optimized driver the structured solve took 5.7 seconds and the full solve 258.0. Their training objectives differed by about 4.2e-9 and holdout objectives by about 9.7e-7. |

The two sampled runs use different markets and settings. Their timings describe individual runs. The observed gap between two solvers is separate from a certified bound on distance to the true population optimum.

Run these commands from this directory with Python, NumPy and SciPy. Each writes output to the current directory. Archived outputs are under `recorded/`. The optimized sampled record stores the realized seed and sample sizes but does not store every solver flag. The command below specifies aggressive expansion for a comparison run.

```sh
python simultaneous_kelly_optimized_benchmark.py --cases 12x12x12x12x3 \
  --trials 3 --seed 12345 --aggressive --solvers structured-slsqp full-slsqp
python simultaneous_kelly_large_scale_benchmark.py --cases 100x10 --trials 1 --seed 12345
python simultaneous_kelly_large_scale_optimized.py --cases 200x5 --trials 1 --seed 12345 \
  --aggressive --methods structured-slsqp full-slsqp
```


All three drivers were run again on December 9 with the commands above, NumPy 2.3.5, SciPy 1.16.3 and one OpenBLAS thread. Across corresponding records, the largest absolute change in objective was below 9e-15 for exact enumeration and below 3e-16 for the initial sampled driver. For the optimized sampled driver it was below 2e-9 on the training sample and 1e-6 on the holdout. The CSV and JSON files in `recorded/` retain the March outputs.
