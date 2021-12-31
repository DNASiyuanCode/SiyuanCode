.PHONY = test pre-push


pre-push:
	flake8 --max-line-length=120 .
	pytest

test:
	pytest
