"""Tests for the LangGraph starter agent."""

from __future__ import annotations

from {{ cookiecutter.package_name }}.agent.graph import run_agent


def test_run_agent() -> None:
    result = run_agent("hello")
    assert result == "Processed: hello"
