# Step by Step

How this project was built from an empty repository. Each step matches a commit
in the history.

1. Create an empty project with [Git](https://git-scm.com/).

    ```sh
    git init
    ```

2. Initialize the Python project. It began with
   [PDM](https://pdm-project.org/) and later moved to
   [uv](https://docs.astral.sh/uv/).

    ```sh
    uv init --package
    ```

3. Add [Qt for Python](https://doc.qt.io/qtforpython) as a dependency.

    ```sh
    uv add PySide6-Essentials==6.12.1
    ```

4. Create a main window
   [Qt Designer UI file](https://doc.qt.io/qt-6/designer-ui-file-format.html)
   with [Qt Designer](https://doc.qt.io/qt-6/qtdesigner-manual.html).

    ```sh
    uv run pyside6-designer
    ```

5. Create the desktop application entry point under `[project.scripts]` in
   `pyproject.toml`, install it with `uv sync`, and run it with
   `uv run desktop-app`.

6. Add the logging function to the Qt-free core package.

7. Use a custom `QMainWindow` class, registered with `QUiLoader`, to add the
   window close hook.

8. Hook the UI building.

9. Get the widgets defined in the Qt Designer UI file.

10. Split the code into Model, ViewModel, and View layers; see [MVVM](mvvm.md).

11. Translate the user interface with Qt Linguist, and build a standalone
    program with Nuitka; see [Development](development.md).

[Back to the README](../README.md)
