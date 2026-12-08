"""Pre-generation hook to validate Cookiecutter inputs."""

from __future__ import annotations

import re
import sys

PACKAGE_REGEX = r"^[_a-zA-Z][_a-zA-Z0-9]+$"
SLUG_REGEX = r"^[a-zA-Z0-9][a-zA-Z0-9_-]*$"

package_name = "{{ cookiecutter.package_name }}"
project_slug = "{{ cookiecutter.project_slug }}"
python_version = "{{ cookiecutter.python_version }}"

if not re.match(SLUG_REGEX, project_slug):
    print(f"ERROR: '{project_slug}' is not a valid project slug (letters, digits, hyphens, underscores).")
    sys.exit(1)

if not re.match(PACKAGE_REGEX, package_name):
    print(f"ERROR: '{package_name}' is not a valid Python package identifier.")
    sys.exit(1)

if python_version not in {"3.12", "3.13", "3.14"}:
    print(f"ERROR: Unsupported Python version '{python_version}'. Choose 3.12, 3.13, or 3.14.")
    sys.exit(1)
