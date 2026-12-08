"""Main entrypoint for {{ cookiecutter.project_slug }}."""

from __future__ import annotations


def greet(name: str = "{{ cookiecutter.project_slug }}") -> str:
    """Return a greeting message."""
    return f"Hello from {name}!"


def main() -> None:
    """Run the default CLI entrypoint."""
    print(greet())


if __name__ == "__main__":
    main()
