"""Tests of the package version: the library import and the ``python -m cptnhk`` command line.

Run from ``src/``: ``python -m pytest test``. ``python -m`` puts ``src/`` on the import path, so
``cptnhk`` imports from the source tree when it is not installed.
"""

import subprocess
import sys
import tomllib
from importlib import metadata
from pathlib import Path

import pytest

import cptnhk
from cptnhk.__main__ import main

SRC_DIR = Path(__file__).resolve().parent.parent
PYPROJECT = SRC_DIR / "pyproject.toml"
VERSION_FLAGS = ["-V", "--version"]


def _pyproject_version() -> str:
    """Return ``[project] version`` of ``src/pyproject.toml``."""
    with PYPROJECT.open("rb") as file:
        return str(tomllib.load(file)["project"]["version"])


def _no_metadata(_name: str) -> str:
    """Stand in for ``metadata.version`` when the package is not installed."""
    raise metadata.PackageNotFoundError(_name)


def test_version_matches_pyproject() -> None:
    """The imported ``__version__`` is the version in ``pyproject.toml``."""
    assert cptnhk.__version__ == _pyproject_version()


def test_all_names_version() -> None:
    """``__all__`` lists ``__version__`` as the public name."""
    assert cptnhk.__all__ == ["__version__"]


def test_fallback_reads_pyproject(monkeypatch: pytest.MonkeyPatch) -> None:
    """With no installed metadata, the version comes from ``pyproject.toml``."""
    monkeypatch.setattr(metadata, "version", _no_metadata)
    assert cptnhk._read_version() == _pyproject_version()


def test_fallback_dev_version(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """With no installed metadata and no ``pyproject.toml``, the version is ``0.0.0-dev``."""
    monkeypatch.setattr(metadata, "version", _no_metadata)
    monkeypatch.setattr(cptnhk, "PYPROJECT", tmp_path / "pyproject.toml")
    assert cptnhk._read_version() == cptnhk.DEV_VERSION


@pytest.mark.parametrize("flag", VERSION_FLAGS)
def test_cli_main_prints_version(flag: str, capsys: pytest.CaptureFixture[str]) -> None:
    """``main([flag])`` prints the version and exits with 0."""
    with pytest.raises(SystemExit) as exit_info:
        main([flag])
    assert exit_info.value.code == 0
    assert capsys.readouterr().out.strip() == cptnhk.__version__


@pytest.mark.parametrize("flag", VERSION_FLAGS)
def test_cli_module_prints_version(flag: str) -> None:
    """``python -m cptnhk <flag>`` prints the version and exits with 0."""
    result = subprocess.run(
        [sys.executable, "-m", "cptnhk", flag],
        cwd=SRC_DIR,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0
    assert result.stdout.strip() == cptnhk.__version__
