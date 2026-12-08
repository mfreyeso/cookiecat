"""FastAPI application factory."""

from __future__ import annotations

from fastapi import FastAPI

from {{ cookiecutter.package_name }}.api.config import Settings, get_settings
from {{ cookiecutter.package_name }}.api.routes.health import router as health_router


def create_app(settings: Settings | None = None) -> FastAPI:
    """Create and configure the FastAPI application."""
    resolved = settings or get_settings()
    application = FastAPI(title=resolved.app_name, version=resolved.version)
    application.include_router(health_router)
    return application


app = create_app()
