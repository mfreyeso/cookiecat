.PHONY: install check lint format typecheck static-analysis test build clean-build help
{%- if cookiecutter.include_docker == "y" %}
.PHONY: docker-build docker-run
{%- endif %}

install: ## Install virtual environment, dependencies, and pre-commit hooks
	@echo "🚀 Syncing environment with uv"
	@uv sync
	@uv run pre-commit install

format: ## Format code with ruff
	@uv run ruff format .

lint: ## Lint code with ruff
	@uv run ruff check .

typecheck: ## Run ty type checker
	@uv run ty check

static-analysis: ## Run vulture dead-code analysis
	@uv run vulture

check: ## Run all code quality gates
	@echo "🚀 Checking lock file consistency"
	@uv lock --locked
	@echo "🚀 Running ruff lint & format check"
	@uv run ruff check .
	@uv run ruff format --check .
	@echo "🚀 Running static analysis (vulture)"
	@uv run vulture
	@echo "🚀 Running type check (ty)"
	@uv run ty check

test: ## Run test suite with coverage
	@echo "🚀 Running pytest"
	@uv run python -m pytest --cov --cov-config=pyproject.toml --cov-report=term-missing

build: clean-build ## Build wheel and sdist
	@echo "🚀 Building package"
	@uv build

clean-build: ## Remove build artifacts
	@uv run python -c "import shutil; from pathlib import Path; shutil.rmtree('dist', ignore_errors=True)"
{%- if cookiecutter.include_docker == "y" %}

docker-build: ## Build Docker image
	@docker build -t {{ cookiecutter.project_slug }}:latest .

docker-run: ## Run Docker container
{%- if cookiecutter.include_fastapi == "y" %}
	@docker run --rm -p 8000:8000 {{ cookiecutter.project_slug }}:latest
{%- else %}
	@docker run --rm {{ cookiecutter.project_slug }}:latest
{%- endif %}
{%- endif %}

help: ## Show available make targets
	@uv run python -c "import re; \
	[[print(f'\033[36m{m[0]:<20}\033[0m {m[1]}') for m in re.findall(r'^([a-zA-Z_-]+):.*?## (.*)$$', open(makefile).read(), re.M)] for makefile in ('$(MAKEFILE_LIST)').strip().split()]"

.DEFAULT_GOAL := help
