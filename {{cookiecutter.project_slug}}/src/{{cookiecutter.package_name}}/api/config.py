"""Application configuration settings."""

from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables."""

    app_name: str = "{{ cookiecutter.project_name }}"
    version: str = "0.1.0"
    environment: str = "development"

    model_config = SettingsConfigDict(
        env_prefix="{{ cookiecutter.package_name.upper() }}_",
        env_file=".env",
        extra="ignore",
    )


def get_settings() -> Settings:
    """Return application settings instance."""
    return Settings()
