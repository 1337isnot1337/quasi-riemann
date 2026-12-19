PYTHON ?= python3
LEAN ?= lean

.PHONY: verify verify-lean sources diagnostics
verify:
	$(PYTHON) scripts/verify_all.py

sources:
	$(PYTHON) scripts/check_sources.py

verify-lean:
	$(LEAN) lean/CubicCompensation.lean

diagnostics:
	$(PYTHON) scripts/check_binary_fourier.py
	$(PYTHON) scripts/check_coupled_fourier.py
