"""Post-generation hook to prune disabled optional modules and files."""

from __future__ import annotations

import shutil
from pathlib import Path

PROJECT_ROOT = Path.cwd()
PACKAGE_DIR = PROJECT_ROOT / "src" / "{{ cookiecutter.package_name }}"
TESTS_DIR = PROJECT_ROOT / "tests"


def remove_path(path: Path) -> None:
    if path.is_dir():
        shutil.rmtree(path)
    elif path.exists():
        path.unlink()


def main() -> None:
    if "{{ cookiecutter.include_docker }}" != "y":
        remove_path(PROJECT_ROOT / "Dockerfile")
        remove_path(PROJECT_ROOT / ".dockerignore")

    if "{{ cookiecutter.include_data_science }}" != "y":
        remove_path(PROJECT_ROOT / "notebooks")
        remove_path(PROJECT_ROOT / "data")

    if "{{ cookiecutter.include_fastapi }}" != "y":
        remove_path(PACKAGE_DIR / "api")
        remove_path(TESTS_DIR / "test_api.py")

    if "{{ cookiecutter.include_agent_stack }}" != "y":
        remove_path(PACKAGE_DIR / "agent")
        remove_path(TESTS_DIR / "test_agent.py")

    if "{{ cookiecutter.open_source_license }}" == "Not open source":
        remove_path(PROJECT_ROOT / "LICENSE")

    print("\nProject '{{ cookiecutter.project_slug }}' generated with harness_cookiecat!")
    print("Next steps:")
    print("  cd {{ cookiecutter.project_slug }}")
    print("  git init")
    print("  make install")
    print("  make check && make test\n")


if __name__ == "__main__":
    main()
