import pathlib
import tomllib

import minimum_qt_for_python_desktop_application_demo as sdk

PYPROJECT: pathlib.Path = pathlib.Path(__file__).resolve().parent.parent / "pyproject.toml"


def test_version_matches_pyproject() -> None:
    with PYPROJECT.open("rb") as file:
        assert sdk.VERSION == tomllib.load(file)["project"]["version"]
