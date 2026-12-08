# Agent Guide (`AGENTS.md`)

This repository was scaffolded with `harness_cookiecat` as a minimal, high-signal engineering harness. Read this file first before making changes.

## Project Context

- **Project**: `{{ cookiecutter.project_slug }}` (`src/{{ cookiecutter.package_name }}`)
- **Python**: `{{ cookiecutter.python_version }}` (managed via `uv`)
- **Stack Reference**: See [docs/STACK.md](docs/STACK.md)
- **Roadmap**: See [docs/ROADMAP.md](docs/ROADMAP.md)

## Available Skills

Before designing new modules, refactoring large classes/functions, or introducing abstractions, read and apply:

- **Python Design Patterns**: [`.agents/skills/python-design-patterns/SKILL.md`](.agents/skills/python-design-patterns/SKILL.md) (sourced from `wshobson/agents`; refresh anytime with `npx skills add wshobson/agents --skill python-design-patterns`).

## Repository Layout

```text
src/{{ cookiecutter.package_name }}/
├── __init__.py
├── main.py              # Script / CLI entrypoint
{%- if cookiecutter.include_fastapi == "y" %}
├── api/                 # FastAPI app factory, settings, and routes
{%- endif %}
{%- if cookiecutter.include_agent_stack == "y" %}
├── agent/               # LangChain / LangGraph agent workflows
{%- endif %}
tests/                   # Pytest unit & integration tests
docs/                    # STACK.md and ROADMAP.md
{%- if cookiecutter.include_data_science == "y" %}
notebooks/               # Exploratory Data Analysis (Jupyter)
data/                    # Local datasets (keep large files untracked)
{%- endif %}
```

## Engineering Commands

Always run commands through `uv` (or `make`):

- **Install env & hooks**: `make install`
- **Format**: `uv run ruff format .`
- **Lint (style, security, complexity)**: `uv run ruff check .`
- **Dead-code static analysis**: `uv run vulture`
- **Type check**: `uv run ty check`
- **Run tests with coverage**: `uv run python -m pytest --cov`
- **Full quality gate**: `make check && make test`
{%- if cookiecutter.include_docker == "y" %}
- **Docker build & run**: `make docker-build` / `make docker-run`
{%- endif %}

## Working Rules

1. **Follow `python-design-patterns`**: prefer KISS, Single Responsibility, composition over inheritance, and the Rule of Three before introducing abstractions.
2. **Keep changes green**: every change must pass `ruff check`, `ruff format --check`, `vulture`, `ty check`, and `pytest`.
3. **Update docs as the system evolves**: keep `docs/STACK.md` and `docs/ROADMAP.md` in sync with architectural or milestone changes.
4. **Never commit secrets**: use environment variables (`.env` is gitignored).
