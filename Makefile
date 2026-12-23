# Shortcuts, for people who like `make`. Every lesson shows the python command, which works on every computer.
PY := $(shell command -v python || command -v python3)
.PHONY: help tools demo check my-check ready catch-up readability gates
help:
	@"$(PY)" course.py help || true
tools:
	@"$(PY)" course.py doctor
demo:
	@"$(PY)" course.py demo
check:
	@"$(PY)" course.py check
my-check:
	@"$(PY)" course.py my-check $(STEP)
ready:
	@"$(PY)" course.py ready
catch-up:
	@"$(PY)" course.py catch-up $(STEP)
# For course authors
readability:
	@"$(PY)" tools/readability.py
gates:
	@"$(PY)" tools/gates.py
