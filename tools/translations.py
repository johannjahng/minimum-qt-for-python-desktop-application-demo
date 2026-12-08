import argparse
import pathlib
import subprocess
import sys

ROOT: pathlib.Path = pathlib.Path(__file__).resolve().parent.parent
PACKAGE: pathlib.Path = ROOT / "src" / "minimum_qt_for_python_desktop_application_demo_desktop"
I18N: pathlib.Path = PACKAGE / "i18n"


def sources() -> list[pathlib.Path]:
    return sorted(path for pattern in ("*.py", "*.ui") for path in PACKAGE.rglob(pattern) if I18N not in path.parents)


def ts_files() -> list[pathlib.Path]:
    return sorted(I18N.glob("app_*.ts"))


def update(locales: list[str]) -> None:
    targets: list[pathlib.Path] = ts_files() + [I18N / f"app_{locale}.ts" for locale in locales]
    for ts in dict.fromkeys(targets):
        locale: str = ts.stem.removeprefix("app_")
        subprocess.run(
            ["pyside6-lupdate", *map(str, sources()), "-ts", str(ts), "-target-language", locale, "-no-obsolete"],
            check=True,
        )


def release() -> None:
    for ts in ts_files():
        subprocess.run(["pyside6-lrelease", str(ts), "-qm", str(ts.with_suffix(".qm"))], check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Update the .ts files from the source, or compile them into .qm files")
    commands = parser.add_subparsers(dest="command", required=True)
    update_parser = commands.add_parser("update", help="collect the source strings into every app_<locale>.ts")
    update_parser.add_argument("--add", metavar="LOCALE", action="append", default=[], help="start a new language")
    commands.add_parser("release", help="compile every app_<locale>.ts into app_<locale>.qm")
    args = parser.parse_args()

    if args.command == "update":
        update(args.add)
    else:
        release()
    return 0


if __name__ == "__main__":
    sys.exit(main())
