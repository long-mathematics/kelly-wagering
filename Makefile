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
