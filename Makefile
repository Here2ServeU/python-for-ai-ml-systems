# Shortcuts. The real commands are beside each one, and they work on Windows too.
PY := $(shell command -v python || command -v python3)
.PHONY: help tools check my-check ready catch-up readability gates
help:
	@echo "make tools               is this computer set up?      python setup/doctor.py"
	@echo "make check               does the course work here?    python course.py check"
	@echo "make my-check            score your own work          python course.py my-check"
	@echo "make my-check LESSON=1.2 score one lesson             python course.py my-check 1.2"
	@echo "make ready               ready for the next course?   python course.py ready"
	@echo "make catch-up LESSON=2.2 copy the finished earlier work into a new folder"
tools:
	@"$(PY)" setup/doctor.py
check:
	@"$(PY)" course.py check
my-check:
	@"$(PY)" course.py my-check $(LESSON)
ready:
	@"$(PY)" course.py ready
catch-up:
	@"$(PY)" course.py catch-up $(LESSON)
# For course authors
readability:
	@"$(PY)" tools/readability.py
gates:
	@"$(PY)" tools/gates.py
