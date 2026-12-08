# `Cookie-Cat`

> Perhaps the cat will smell the cookie, but its sharp, deep scent goes beyond your soul.
>
> — Mario R Ojeda.

This is a personal and minimal, opinionated Cookiecutter template for bootstrapping Python repositories with an AI-ready engineering harness: guides, skills, strict local quality gates, and CI/CD out of the box.

## Included Toolset

- **Package & env management**: [`uv`](https://docs.astral.sh/uv/)
- **Linting & formatting**: [`ruff`](https://docs.astral.sh/ruff/) (style, security `S`, complexity `C90`, pylint warnings/errors)
- **Dead-code static analysis**: [`vulture`](https://github.com/jendrikseipp/vulture)
- **Type checking**: [`ty`](https://docs.astral.sh/ty/)
- **Testing**: [`pytest`](https://docs.pytest.org/) + `pytest-cov`
- **Git hooks**: `pre-commit` running Ruff, `ty`, `vulture`, and `pytest` before every commit
- **CI/CD**: GitHub Actions workflow running all quality gates (+ optional Docker image build)
- **Agent harness**:
  - `AGENTS.md` (cross-agent root instructions)
  - `docs/STACK.md` & `docs/ROADMAP.md`
  - `.agents/skills/python-design-patterns/` (vendored from [`wshobson/agents`](https://github.com/wshobson/agents))

## Template Options

| Option | Choices | Description |
| :--- | :--- | :--- |
| `python_version` | `3.12`, `3.13`, `3.14` | Target Python version |
| `include_docker` | `y`, `n` | Multi-stage `uv` `Dockerfile` (runs `uvicorn` if FastAPI is enabled, otherwise `main.py`) |
| `include_data_science` | `n`, `y` | Adds `jupyter`, `pandas`, `numpy`, `scikit-learn`, `notebooks/01_eda.ipynb`, and `data/` |
| `include_fastapi` | `n`, `y` | Adds `fastapi`, `uvicorn`, `pydantic-settings`, `httpx`, `api/` layout, and API tests |
| `include_agent_stack` | `n`, `y` | Adds `langchain`, `langgraph`, `agent/graph.py` starter, and agent tests |

## Usage

Using `uvx` (no global `cookiecutter` install needed):

```bash
uvx cookiecutter /path/to/harness_cookiecat
```

Or non-interactively:

```bash
uvx cookiecutter /path/to/harness_cookiecat --no-input \
  project_name="my-service" \
  python_version="3.13" \
  include_docker="y" \
  include_fastapi="y"
```

Then inside the generated repository:

```bash
cd my-service
git init
make install
make check && make test
```
