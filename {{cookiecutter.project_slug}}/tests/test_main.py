"""Tests for the main entrypoint."""

from __future__ import annotations

from {{ cookiecutter.package_name }}.main import greet, main


def test_greet_default() -> None:
    assert greet() == "Hello from {{ cookiecutter.project_slug }}!"


def test_greet_custom() -> None:
    assert greet("world") == "Hello from world!"


def test_main_prints_greeting(capsys) -> None:
    main()
    captured = capsys.readouterr()
    assert "Hello from {{ cookiecutter.project_slug }}!" in captured.out
