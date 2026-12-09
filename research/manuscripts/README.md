# Working manuscripts and corrections

| Manuscript | Source and reading notes |
| --- | --- |
| [Hedging via Wealth Profiles and State Prices](hedging_framework_manuscript_revised.pdf) | [March 2026 revised source](hedging_framework_manuscript_revised.tex). The author field in the recovered draft reads “Anonymous draft for revision.” See the correction below before using the static existence proposition. |
| [Kelly Betting on Place, Show, and Win Place Show Markets](place_show_wps_kelly_progress_updated.pdf) | [Original progress source](../master-v1.5/sources/place_show_wps_kelly_progress_updated.tex) and [October audit](../master-v1.5/AUDIT_v1_5.md). The latter supersedes the broad greedy no-pruning conjecture. The title-page date uses the audit checkpoint because the source uses the LaTeX build date. |

## Positive wealth and attainment in the hedging draft

The December 9 recovery review identified a gap in §2.3. The draft assumes that for *some* positive floor the truncated feasible set is nonempty and compact. This proves attainment on that truncated set. A maximizing sequence for the original positive-wealth problem may leave it.

Consider two states with probabilities $1/4,3/4$, endowment $(1,1)$, and one hedge with payoff $(-1,2)$. Take $C(h)=0$ on $[0,1]$ and $+\infty$ elsewhere, with budget zero. Then $C$ is proper, convex and lower semicontinuous. Positive wealth allows $0\le h<1$, while the floor $1/2$ gives the compact nonempty interval $[0,1/2]$.

Even the strictly increasing, strictly concave utility $U(w)=\log(1+w)$ fails to yield attainment in the original problem. The objective is $F(h)=\log(2-h)/4+3\log(2+2h)/4$ and

$$
F'(h)=\frac{5-4h}{4(2-h)(1+h)}>0 \qquad (0\le h<1).
$$

The supremum is approached as the first state's wealth tends to zero. One sufficient repair is to require a maximizing sequence contained in a common compact subset of the positive-wealth feasible set. Continuity then gives attainment. Alternatively, an explicit positive floor as a model constraint makes the compact-set proof apply directly to that model.

## Compiling the drafts

With the TeX dependencies in the repository README, run the following from the repository root. Build products go to scratch directories.

```sh
latexmk -pdf -halt-on-error -no-shell-escape -outdir=.build/hedging research/manuscripts/hedging_framework_manuscript_revised.tex
SOURCE_DATE_EPOCH=1792108800 FORCE_SOURCE_DATE=1 TZ=UTC latexmk -pdf -halt-on-error -no-shell-escape -outdir=.build/wps research/master-v1.5/sources/place_show_wps_kelly_progress_updated.tex
```
