import importlib.metadata
import importlib.util
import json
import os
import pathlib
import shutil
import subprocess
import sys

DISTRIBUTION: str = "minimum-qt-for-python-desktop-application-demo"
CORE_PACKAGE: str = "minimum_qt_for_python_desktop_application_demo"
DESKTOP_PACKAGE: str = "minimum_qt_for_python_desktop_application_demo_desktop"
PROGRAM_NAME: str = "desktop-app"
ROOT: pathlib.Path = pathlib.Path(__file__).resolve().parent.parent
OUTPUT: pathlib.Path = ROOT / "dist"


def is_editable() -> bool:
    direct_url: str | None = importlib.metadata.distribution(DISTRIBUTION).read_text("direct_url.json")
    return bool(direct_url and json.loads(direct_url).get("dir_info", {}).get("editable"))


def package_directory(name: str) -> pathlib.Path:
    spec = importlib.util.find_spec(name)
    if spec is None or not spec.submodule_search_locations:
        raise SystemExit(f"{name} is not installed")
    return pathlib.Path(next(iter(spec.submodule_search_locations)))


def main() -> int:
    if is_editable():
        print(
            f"{DISTRIBUTION} is installed editable, so its metadata would be missing from the program.\n"
            "Run: uv run --isolated --no-editable --group build tools/build.py",
            file=sys.stderr,
        )
        return 1

    version: str = importlib.metadata.version(DISTRIBUTION)
    command: list[str] = [
        sys.executable,
        "-m",
        "nuitka",
        "--mode=app" if sys.platform == "darwin" else "--mode=onefile",
        "--zig",
        "--assume-yes-for-downloads",
        "--enable-plugin=pyside6",
        "--windows-console-mode=disable",
        "--python-flag=-m",
        f"--include-package={CORE_PACKAGE}",
        f"--include-package={DESKTOP_PACKAGE}",
        f"--include-package-data={CORE_PACKAGE}",
        f"--include-package-data={DESKTOP_PACKAGE}",
        "--noinclude-data-files=*.ts",
        f"--include-distribution-metadata={DISTRIBUTION}",
        f"--product-version={version}",
        f"--file-version={version}",
        f"--macos-app-version={version}",
        f"--macos-app-name={PROGRAM_NAME}",
        f"--output-filename={PROGRAM_NAME}",
        f"--output-dir={OUTPUT}",
        "--remove-output",
        str(package_directory(DESKTOP_PACKAGE)),
    ]

    if sys.platform == "darwin":
        command.insert(-1, "--lto=no")

    env: dict[str, str] = dict(os.environ)
    if sys.platform != "darwin":
        env["LDFLAGS"] = f"{env.get('LDFLAGS', '')} -mcpu=baseline".strip()

    print(f"building {PROGRAM_NAME} {version}", flush=True)
    result: int = subprocess.run(command, env=env).returncode
    if result == 0 and sys.platform == "darwin":
        app: pathlib.Path = OUTPUT / f"{PROGRAM_NAME}.app"
        shutil.rmtree(app, ignore_errors=True)
        (OUTPUT / f"{DESKTOP_PACKAGE}.app").rename(app)
        shutil.rmtree(OUTPUT / f"{DESKTOP_PACKAGE}.dist", ignore_errors=True)
    return result


if __name__ == "__main__":
    sys.exit(main())
