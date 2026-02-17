.PHONY: validate export test clean

validate:
	@echo "Validating data files..."
	python -m src.tools.validate

export:
	@echo "Exporting game data..."
	python -m src.tools.export

test:
	@echo "Running tests..."
	pytest

clean:
	rm -rf build/ dist/ *.egg-info
