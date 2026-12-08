# Usage

## Install

Install with [pipx](https://pipx.pypa.io/stable/installation/):

```sh
pipx install git+https://github.com/johannjahng/minimum-qt-for-python-desktop-application-demo.git
```

Then run:

```sh
desktop-app
```

## Run From a Checkout

```sh
pdm install
pdm run desktop-app
```

## What the Application Does

The window shows a counter with a limit of 10.

- **Increment** adds one. It is disabled once the limit is reached, and the
  status bar says so.
- **Reset** sets the counter back to zero. It is disabled while the counter is
  already zero.

The behavior is deliberately small so that the code can focus on the
structure; see [MVVM](mvvm.md).

[Back to the README](../README.md)
