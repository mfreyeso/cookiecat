# Technology Stack

This document tracks the core runtime, tooling, and optional domain stacks enabled for `{{ cookiecutter.project_slug }}`.

## Runtime & Packaging

- **Python**: `{{ cookiecutter.python_version }}`
- **Package Manager**: `uv`
- **Build Backend**: `hatchling` (`src/{{ cookiecutter.package_name }}` layout)

## Code Quality & Verification

| Concern | Tool | Command |
| :--- | :--- | :--- |
| Formatting | `ruff format` | `uv run ruff format .` |
| Linting, Security & Complexity | `ruff check` (`S`, `C90`, `B`, `SIM`, `PLE`, `PLW`, ...) | `uv run ruff check .` |
| Dead-Code Static Analysis | `vulture` | `uv run vulture` |
| Static Type Checking | `ty` | `uv run ty check` |
| Testing & Coverage | `pytest` + `pytest-cov` | `uv run python -m pytest --cov` |
| Git Hooks | `pre-commit` | Runs all gates before every commit |
| CI/CD | GitHub Actions | `.github/workflows/ci.yml` |

## Enabled Domain Modules
{%- if cookiecutter.include_docker == "y" %}

### Containerization (Docker)
- Multi-stage `Dockerfile` built on `ghcr.io/astral-sh/uv:python{{ cookiecutter.python_version }}-bookworm-slim`.
{%- if cookiecutter.include_fastapi == "y" %}
- Container entrypoint serves the FastAPI app via `uvicorn` on port `8000`.
{%- else %}
- Container entrypoint executes `python -m {{ cookiecutter.package_name }}.main`.
{%- endif %}
{%- endif %}
{%- if cookiecutter.include_data_science == "y" %}

### Data Science & EDA
- Libraries: `jupyter`, `pandas`, `numpy`, `scikit-learn`.
- Starter notebook: `notebooks/01_eda.ipynb`.
- Data directory: `data/` (keep large raw datasets out of git).
{%- endif %}
{%- if cookiecutter.include_fastapi == "y" %}

### API Layer (FastAPI)
- Libraries: `fastapi`, `uvicorn[standard]`, `pydantic-settings`, `httpx` (dev tests).
- Layout: `src/{{ cookiecutter.package_name }}/api/` (`app.py`, `config.py`, `routes/health.py`).
- Run locally: `uv run uvicorn {{ cookiecutter.package_name }}.api.app:app --reload`.
{%- endif %}
{%- if cookiecutter.include_agent_stack == "y" %}

### Agent Stack (LangChain + LangGraph)
- Libraries: `langchain`, `langgraph`.
- Starter workflow: `src/{{ cookiecutter.package_name }}/agent/graph.py`.
{%- endif %}
{%- if cookiecutter.include_docker != "y" and cookiecutter.include_data_science != "y" and cookiecutter.include_fastapi != "y" and cookiecutter.include_agent_stack != "y" %}

- Minimal core Python library/CLI baseline (no optional stacks enabled).
{%- endif %}
