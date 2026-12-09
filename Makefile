.PHONY: test pdf check research-check whitrow-check whitrow-pdf information-check information-pdf

test:
	python3 scripts/validate.py

pdf: test
	python3 scripts/build_pdfs.py

check: test
	python3 scripts/build_pdfs.py --check

research-check:
	cd research && sha256sum --quiet -c SHA256SUMS
	python3 research/verify_examples.py
	python3 research/2026-12-open-problems/verify_singles.py
	python3 research/2026-12-open-problems/verify_pools.py
	python3 research/2026-12-open-problems/verify_quantile_risk.py
	python3 research/2026-12-open-problems/verify_geometry.py
	python3 research/2026-12-open-problems/pass-2/verify_geometry_learning.py
	python3 research/2026-12-open-problems/pass-2/verify_second_singles.py
	python3 research/2026-12-open-problems/pass-2/verify_sweep.py
	python3 research/2026-12-open-problems/pass-2/check_second_quantile.py
	python3 research/2026-12-open-problems/pass-2/verify_racing.py
	$(MAKE) whitrow-check
	$(MAKE) information-check

whitrow-check:
	python3 research/2026-12-whitrow/verify_finite_spread.py
	python3 research/2026-12-whitrow/verify_dependence.py
	python3 research/2026-12-whitrow/verify_restricted_bounds.py

whitrow-pdf:
	mkdir -p .build/whitrow
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=.build/whitrow research/2026-12-whitrow/whitrow-restricted-parlays.tex
	cp .build/whitrow/whitrow-restricted-parlays.pdf output/pdf/whitrow-restricted-parlays-2026-12.pdf

information-check:
	python3 research/information-theory/verify.py

information-pdf:
	mkdir -p .build/information-theory
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=.build/information-theory research/information-theory/foundations.tex
