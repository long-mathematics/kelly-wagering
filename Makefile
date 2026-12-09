.PHONY: test pdf check research-check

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
