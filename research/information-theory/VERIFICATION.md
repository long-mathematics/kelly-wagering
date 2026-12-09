# Information-theory verification record

Date: 2026-12-09. The candidate regression script was executed in a local Python 3 environment. The executed file's Git blob hash was checked against the prospective repository tree.

- Script Git blob SHA-1: 178e816cec60d2f30c5c03af41d51b4d8fce8a09
- Script SHA-256: 786576a9047e49377b4f26a73c13cf14a610edd8669cdb170f3ba332993f176e
- Exact rational arithmetic checks: budget, nonnegativity, shadow caps, normalization, primal/dual complementarity, explicit threshold ties, three pricing regimes and tensorization.
- Floating-point checks: log/entropy identities and regret inequalities, using explicit tolerances.
- All newly authored relative Markdown links were checked against the prospective repository tree.
- The frozen arXiv source blobs and all historical research files were compared with the previous main tree; none was deleted or modified except the research index and status/navigation files listed in the commit.

```text
Figure example: information 0.08228, growth 0.02160, loss 0.06068 nats
Information-theory regression checks passed (400 rational markets and exact examples).
```

This is regression evidence, not an independent proof review. The complete existing repository CI suite and the new LaTeX build were not executed locally in this session.
