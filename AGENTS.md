# Agent Instructions

Read [`docs/development.md`](docs/development.md) before you change anything.
It describes the tooling, how to build and test, and the conventions for code,
commits, branches, and pull requests.

## Project Overview

A minimal Qt for Python (PySide6) desktop application that demonstrates how to
structure a GUI application with the Model–View–ViewModel (MVVM) pattern. It is
a reference for developers, so clarity of structure matters more than
features. See [`docs/mvvm.md`](docs/mvvm.md).

## File Structure

- `src/minimum_qt_for_python_desktop_application_demo/`: the Qt-free core,
  with the Models under `models/` and logging in `log.py`.
- `src/minimum_qt_for_python_desktop_application_demo_desktop/`: the desktop
  application.
  - `main.py`: the composition root that wires the layers together, and
    `__main__.py`, which runs it with `python -m`.
  - `i18n/`: the translations, one `app_<locale>.ts` and its compiled
    `app_<locale>.qm` per language.
  - `view_models/`: one ViewModel per window.
  - `views/`: one View class and its Qt Designer `.ui` file per window.
- `tests/`: pytest tests for the Models, ViewModels, View bindings,
  translations, and version.
- `tools/`: scripts that are not part of the program: `build.py` builds the
  standalone program, and `translations.py` updates and compiles the
  translations.
- `docs/`: documentation; see [Documentation](#documentation).

### What Not to Touch

- Do not edit vendored code, such as Git submodules and third-party
  directories. Change it upstream and update the pinned version instead.
- Do not edit `uv.lock` by hand; change `pyproject.toml` and run `uv lock`.
- Do not edit the `.qm` files; make them with
  `uv run python tools/translations.py release`.

## Design Rules

The agreed design rules live in `docs/design-rules.md`. Follow them, and do not
change them without asking.

## Documentation

`README.md` is the entry point. Keep it brief so that readers see at a glance
what the project is for. Besides a short description, include only what helps
with that: the project's logo, badges such as the build status, and a
screenshot if the program has a graphical interface.

Put everything else in documents under `docs/`:

- `docs/development.md`: the development environment, how to build and test,
  and the conventions to follow.
- `docs/usage.md`: how to use the project.
- `docs/design-rules.md`: the agreed design rules.
- Any other subject gets a document of its own, such as `docs/wiring.md` or
  `docs/configuration.md`.

`README.md` is also the index of these documents. It holds a table with one row
per document, which links to the document and says in one line what it covers.
Update the table whenever a document is added, renamed, or removed.

End every document under `docs/` with a link back to the README:

```markdown
[Back to the README](../README.md)
```
