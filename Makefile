.PHONY: install test step-1 step-2 step-3 step-4 steps

install:
	python -m pip install -e .[test]

test:
	pytest

step-1:
	git checkout -f step-1

step-2:
	git checkout -f step-2

step-3:
	git checkout -f step-3

step-4:
	git checkout -f step-4

steps:
	@echo "Available steps:"
	@echo "  step-1  Basic publish/subscribe"
	@echo "  step-2  Multiple subscribers and Subscription instance"
	@echo "  step-3  Wildcard subscriptions"
	@echo "  step-4  Handler isolation and publish result"
