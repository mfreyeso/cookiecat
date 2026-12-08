# syntax=docker/dockerfile:1

FROM ghcr.io/astral-sh/uv:python{{ cookiecutter.python_version }}-bookworm-slim AS builder

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy

WORKDIR /app

# Install dependencies first for layer caching
COPY pyproject.toml uv.lock* ./
RUN uv sync --no-install-project --no-dev

# Copy application source and install the project
COPY README.md ./
COPY src ./src
RUN uv sync --no-dev

FROM python:{{ cookiecutter.python_version }}-slim-bookworm AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/app/.venv/bin:$PATH"

WORKDIR /app

COPY --from=builder /app/.venv /app/.venv
COPY --from=builder /app/src /app/src
{%- if cookiecutter.include_fastapi == "y" %}

EXPOSE 8000

ENTRYPOINT ["uvicorn", "{{ cookiecutter.package_name }}.api.app:app", "--host", "0.0.0.0", "--port", "8000"]
{%- else %}

ENTRYPOINT ["python", "-m", "{{ cookiecutter.package_name }}.main"]
{%- endif %}
