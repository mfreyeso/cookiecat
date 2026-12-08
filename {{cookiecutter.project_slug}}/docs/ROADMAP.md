# Roadmap

Use this document to track the evolution of `{{ cookiecutter.project_slug }}` from its initial baseline into a production-ready repository.

## Phase 1: Baseline Harness (Done)

- [x] Initialize `uv` project with `src/{{ cookiecutter.package_name }}` layout
- [x] Configure quality gates (`ruff`, `vulture`, `ty`, `pytest`)
- [x] Configure `pre-commit` hooks and GitHub Actions CI
- [x] Set up `AGENTS.md`, `docs/STACK.md`, and `.agents/skills/python-design-patterns`

## Phase 2: Core Domain Implementation

- [ ] Define core domain models and service boundaries
- [ ] Replace starter entrypoint (`src/{{ cookiecutter.package_name }}/main.py`) with core workflow
{%- if cookiecutter.include_data_science == "y" %}
- [ ] Complete initial EDA in `notebooks/01_eda.ipynb` and document findings
{%- endif %}
{%- if cookiecutter.include_fastapi == "y" %}
- [ ] Implement domain API endpoints under `src/{{ cookiecutter.package_name }}/api/routes/`
{%- endif %}
{%- if cookiecutter.include_agent_stack == "y" %}
- [ ] Design and test LangGraph agent state, nodes, and tool bindings in `src/{{ cookiecutter.package_name }}/agent/`
{%- endif %}
- [ ] Add comprehensive unit and integration tests in `tests/`

## Phase 3: Hardening & Delivery

- [ ] Verify end-to-end tests and coverage thresholds
{%- if cookiecutter.include_docker == "y" %}
- [ ] Validate production Docker image build and runtime configuration
{%- endif %}
- [ ] Tag and publish initial release (`v0.1.0`)
