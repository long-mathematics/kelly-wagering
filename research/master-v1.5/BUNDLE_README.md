# Kelly research v1.5 — incremental fixed-dividend WPS audit bundle

Start with **`kelly_master_research_2026-10-16_v1_5.md`**. It is the only current master.

This bundle updates the supplied v1.4 checkpoint with missing discoveries from the present place/show/WPS context. It does not recreate all earlier source and verification packages.

## Contents

| Path | Purpose |
|---|---|
| `kelly_master_research_2026-10-16_v1_5.md` | Updated master; new material principally in §26. |
| `AUDIT_v1_5.md` | Claim dispositions, proof/evidence scope and corrections. |
| `CHANGELOG_v1_5.md` | Incremental change summary. |
| `changes_v1_4_to_v1_5.diff` | Exact text diff against the frozen v1.4 parent. |
| `previous/` | Byte-identical v1.4 and available v1.1 checkpoints. |
| `sources/place_show_wps_kelly_progress_updated.tex` | Recovered earlier user-owned WPS progress draft, unchanged. |
| `sources/wps_conversation_claims.md` | New conversation inventory; not a verbatim transcript. |
| `verification/structured_oracles.py` | Reference exact/numeric expectation and differentiated DP kernels. |
| `verification/counterexample.py` | Exact rational greedy-path checker with scalar/contraction enclosures. |
| `verification/v1_5_checks.py` | New regression suite, seed 2026101605. |
| `verification/v1_5_results.json` | Recorded exact-test counts and numerical diagnostics. |
| `verification/greedy_counterexample_certificate.json` | Actual rational enclosures and counterexample data. |
| `verification/validate_bundle.py` | File/Markdown structure checks, not proof checking. |
| `verification/structural_validation.json` | Recorded validation results. |
| `revision_manifest_v1_5.json` | File hashes, source roles and availability statement. |
| `assemble_v1_5.py`, `section26.md` | Reproducible assembly ingredients. The section-only file is not another master or independent research source. |

## Reproduce the new checks

Requires Python with SymPy and mpmath. The recorded environment is in the JSON. No internet access or external accounts are needed for these computations.

```bash
OPENBLAS_NUM_THREADS=1 python verification/v1_5_checks.py
python verification/counterexample.py
python verification/validate_bundle.py
```

To regenerate the master and text diff from the frozen parent and explicit insertions:

```bash
python assemble_v1_5.py
```

The code contains expectation/derivative kernels and checkers, **not** a finished fast Kelly optimizer, benchmark harness, or certified adaptive quadrature package. The high-precision integrations are diagnostics; only the separately described rational assertions/enclosures are exact certificates.

## Archive boundary

The v1.0/v1.2/v1.3 masters, S1–S9 original packages, earlier implementation archives, and older verification environments are not included. Relative references to those packages inside inherited master sections retain their historical meaning; they are not claims that those files are newly present. S10 and the two preserved master files are the only recovered/attached originals included here. No third-party PDFs, fonts or software implementations are redistributed.

No external Library file, Git repository, or publication manuscript was modified. The task created a new versioned local artifact.
