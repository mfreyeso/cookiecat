# {{ cookiecutter.project_name }}

{{ cookiecutter.project_description }}

## Quickstart

```bash
make install
make check
make test
```

Run the main entrypoint:

```bash
uv run python -m {{ cookiecutter.package_name }}.main
```
{%- if cookiecutter.include_fastapi == "y" %}

Run the FastAPI server locally:

```bash
uv run uvicorn {{ cookiecutter.package_name }}.api.app:app --reload
```
{%- endif %}
{%- if cookiecutter.include_data_science == "y" %}

Launch Jupyter for EDA:

```bash
uv run jupyter lab notebooks/01_eda.ipynb
```
{%- endif %}
{%- if cookiecutter.include_docker == "y" %}

Build and run with Docker:

```bash
make docker-build
make docker-run
```
{%- endif %}

## Guides & Documentation

- [AGENTS.md](AGENTS.md) — Coding assistant harness instructions and skills
- [docs/STACK.md](docs/STACK.md) — Technology stack and quality gates
- [docs/ROADMAP.md](docs/ROADMAP.md) — Project roadmap and milestones
