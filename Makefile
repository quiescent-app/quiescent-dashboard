# Shows the weekly totals that quiescent-dbt publishes.

.PHONY: help setup hooks demo page dashboard test lint format

SAMPLE := metrics

help:
	@echo 'make demo        open the dashboard on made-up figures'
	@echo 'make demo SAMPLE=first-weeks   the same, as it looks in the first weeks after launch'
	@echo 'make page        put the page and the made-up figures in one file, dashboard-demo.html'
	@echo 'make dashboard   open it on the real ones (needs .env)'
	@echo 'make setup       install dependencies, lint and test groups included'
	@echo 'make hooks       install the pre-commit hook (black on commit)'
	@echo 'make test        run the tests'
	@echo 'make lint        black --check'
	@echo 'make format      black in place'

demo:
	QUIESCENT_METRICS=sample/$(SAMPLE).json uv run python -m quiescent_dashboard.app $(ARGS)

page:
	uv run python -m quiescent_dashboard.demo_page

dashboard:
	uv run $(if $(wildcard .env),--env-file .env) python -m quiescent_dashboard.app $(ARGS)

setup:
	uv sync --group lint --group test

hooks:
	uv run --group lint pre-commit install

test:
	uv run --group test pytest $(ARGS)

lint:
	uv run --group lint black --check --diff .

format:
	uv run --group lint black .
