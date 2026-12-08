# Usage

## Install

Install with [uv](https://docs.astral.sh/uv/):

```sh
uv tool install git+https://github.com/johannjahng/minimum-qt-for-python-desktop-application-demo.git
```

Then run:

```sh
desktop-app
```

## Run From a Checkout

```sh
uv sync
uv run desktop-app
```

## Standalone Program

`uv run --isolated --no-editable --group build tools/build.py` builds a program
that runs with nothing else installed, not even Python; see
[Python Development](development-python.md#release-build).

## Language

The window follows the system's language. It ships in English and Traditional
Chinese (`zh_TW`), and falls back to English for any other language.

## What the Application Does

The window shows a counter with a limit of 10.

- **Increment** adds one. It is disabled once the limit is reached, and the
  status bar says so.
- **Reset** sets the counter back to zero. It is disabled while the counter is
  already zero.

The behavior is deliberately small so that the code can focus on the
structure; see [MVVM](mvvm.md).

[Back to the README](../README.md)
