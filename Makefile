.PHONY: help tools check my-check catch-up ready readability gates

help:
	@echo "make tools        - verify required tools (bash setup/doctor.sh)"
	@echo "make check        - run all module checks offline in a throwaway check"
	@echo "make my-check     - score your own work in practice/"
	@echo "make catch-up     - copy starter output for a module (MODULE=01)"
	@echo "make ready        - verify readiness for DevOps for AI/ML Systems"
	@echo "make readability  - check prose readability and sentence length"
	@echo "make gates        - run Golden Course Prompt v6 repo gates"

tools:
	bash setup/doctor.sh

check:
	python3 data/make_pets.py
	python3 data/make_data.py
	python3 module-00/tests/e2e.py
	python3 module-01/tests/e2e.py
	python3 module-02/tests/e2e.py
	python3 module-03/tests/e2e.py
	python3 -m unittest discover -s tests -v

my-check:
	python3 module-00/practice/check.py
	python3 module-01/practice/check.py
	python3 module-02/practice/check.py
	python3 module-03/practice/check.py

catch-up:
	@echo "Copying clean checkpoint for module $(MODULE) into .catch-up/$(MODULE)..."
	@mkdir -p .catch-up/$(MODULE)
	@cp -r solutions/module-$(MODULE)* .catch-up/$(MODULE)/ 2>/dev/null || echo "Run with MODULE=00..03"

ready:
	bash setup/ready.sh

readability:
	python3 tools/readability.py

gates:
	python3 tools/gates.py
