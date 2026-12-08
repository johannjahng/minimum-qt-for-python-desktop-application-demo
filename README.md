# Minimum Qt for Python Desktop Application Demo

![screenshot](docs/screenshot.png)

A minimal desktop application built with
[Qt for Python](https://doc.qt.io/qtforpython) that shows how to structure a
GUI application with the
[Model–View–ViewModel (MVVM)](https://en.wikipedia.org/wiki/Model%E2%80%93view%E2%80%93viewmodel)
pattern. **It is meant for demonstration and reference only.**

```sh
uv sync
uv run desktop-app
```

## Documents

| Document                                         | What it covers                                                    |
| ------------------------------------------------ | ----------------------------------------------------------------- |
| [Usage](docs/usage.md)                           | How to install and run the application                            |
| [MVVM](docs/mvvm.md)                             | How this demo implements MVVM, layer by layer                     |
| [Design rules](docs/design-rules.md)             | The rules that keep the layers apart                              |
| [Development](docs/development.md)               | Tooling, build and test commands, and conventions                 |
| [Python Development](docs/development-python.md) | The rules that Python projects add to the development conventions |
| [Step by step](docs/step-by-step.md)             | How the project was built from an empty repository                |
| [`AGENTS.md`](AGENTS.md)                         | Instructions for coding agents                                    |

## License

[Mozilla Public License Version 2.0](https://www.mozilla.org/en-US/MPL/2.0/)
