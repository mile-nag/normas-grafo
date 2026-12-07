BIN := $(if $(wildcard .venv/bin),.venv/bin/,)

.PHONY: check lint format test

check: lint test

lint:
	$(BIN)ruff check .
	$(BIN)ruff format --check .

format:
	$(BIN)ruff format .
	$(BIN)ruff check --fix .

test:
	$(BIN)pytest