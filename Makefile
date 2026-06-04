.PHONY: venv install test step-1 step-2 step-3 step-4 steps

PYTHON ?= python3
VENV ?= .venv
VENV_PYTHON := $(VENV)/bin/python
TOOLING_FILES := .gitignore Makefile README.md

define checkout_step
	@tmp_dir=$$(mktemp -d) && \
	cp $(TOOLING_FILES) "$$tmp_dir"/ && \
	git checkout -f $(1) && \
	cp "$$tmp_dir"/.gitignore "$$tmp_dir"/Makefile "$$tmp_dir"/README.md . && \
	rm -rf "$$tmp_dir"
endef

venv:
	test -x $(VENV_PYTHON) || $(PYTHON) -m venv $(VENV)

install: venv
	$(VENV_PYTHON) -m pip install -e ".[test]"

test:
	$(VENV_PYTHON) -m pytest

step-1:
	$(call checkout_step,step-1)

step-2:
	$(call checkout_step,step-2)

step-3:
	$(call checkout_step,step-3)

step-4:
	$(call checkout_step,step-4)

steps:
	@echo "Available steps:"
	@echo "  step-1  Basic publish/subscribe"
	@echo "  step-2  Multiple subscribers and Subscription instance"
	@echo "  step-3  Wildcard subscriptions"
	@echo "  step-4  Handler isolation and publish result"
