"""Harness hook management package."""

import tomllib
from importlib import metadata
from pathlib import Path

__all__ = ["__version__"]

DIST_NAME = "cptnhk"
PYPROJECT = Path(__file__).resolve().parent.parent / "pyproject.toml"
DEV_VERSION = "0.0.0-dev"


def _read_version() -> str:
    """Return the version from the installed metadata, else ``pyproject.toml``, else dev.

    The build copies ``[project] version`` of ``pyproject.toml`` into the package metadata, so
    both give the same number. The file is read only when the package runs from the source
    tree without an install; with no file, the version is ``0.0.0-dev``.
    """
    try:
        return metadata.version(DIST_NAME)
    except metadata.PackageNotFoundError:
        if PYPROJECT.is_file():
            with PYPROJECT.open("rb") as file:
                return str(tomllib.load(file)["project"]["version"])
        return DEV_VERSION


__version__ = _read_version()
