PYTHON ?= python3
PYTHONPATH := src

.PHONY: test validate verify summary build pipeline clean

test:
	PYTHONPATH=$(PYTHONPATH) $(PYTHON) -m unittest discover -s tests -v

validate:
	PYTHONPATH=$(PYTHONPATH) $(PYTHON) -m student_analytics.cli validate

verify:
	PYTHONPATH=$(PYTHONPATH) $(PYTHON) -m student_analytics.cli verify

summary:
	PYTHONPATH=$(PYTHONPATH) $(PYTHON) -m student_analytics.cli summary

pipeline:
	PYTHONPATH=$(PYTHONPATH) $(PYTHON) -m student_analytics.cli pipeline

build:
	PYTHONPATH=$(PYTHONPATH) $(PYTHON) -m student_analytics.cli build

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name '*.pyc' -delete
