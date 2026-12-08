# Development

## Tooling

- [Python](https://www.python.org/) 3.11 or 3.12
- [PDM](https://pdm-project.org/) to manage dependencies and run scripts
- [Qt for Python](https://doc.qt.io/qtforpython) (PySide6), installed by PDM
- [uv](https://docs.astral.sh/uv/) for `uvx rumdl`
- [Git](https://git-scm.com/)

## Build and Test Commands

```sh
pdm install            # create the virtual environment with the dev group
pdm run desktop-app    # run the application
pdm run test           # run the tests
pdm run lint           # lint the Python code
pdm run ruff format src tests
pdm run pyside6-designer  # edit the .ui files
```

## Testing Instructions

Tests live in `tests/` and run with pytest.

- Test every Model rule in plain Python, without Qt.
- Test every ViewModel property and command without a window, by calling the
  slots and recording the notify signals.
- Test each View's bindings once, with `QT_QPA_PLATFORM=offscreen`.

Add or update tests in the same commit as the change they cover.

## Security Considerations

The application handles no user data and makes no network requests. Keep it
that way unless a change truly needs it.

## Code Style

- Do not add unnecessary comments; follow the Linux kernel's practice. Explain
  what a change does and why in the commit message, not in comments. Comment
  only where the code truly needs it, such as an odd-looking workaround that
  someone could break while refactoring without knowing why it is there.
- Follow the MVVM rules in [`design-rules.md`](design-rules.md).
- Format with `ruff format` and keep `ruff check` clean; both are configured in
  `pyproject.toml`.
- Add type hints to every function signature.

### Logging

Keep each log message short: a label, not a sentence.

- Start every message with a lowercase letter and do not end it with a period.
  Write `device not responding`, not `The device was not responding.`
- Exception: keep the original casing of a first word that is an acronym
  (`GPIO`, `UART`, `I2C`, `SPI`), an identifier, or a proper noun such as a
  brand name (`Linux`).
- Get a logger per module with `sdk.get_logger(__name__)`; only `main()`
  calls `sdk.init_logger()`.
- Pass values as arguments, as in `_logger.debug("incremented to %d", value)`,
  instead of formatting them into the message.

## Workflow

- Make changes only in a git worktree of your own, never in the main checkout.
  Several AI sessions may work in the same file system at once, and their edits
  to a shared checkout would collide. Create a worktree with
  `git worktree add .agents/worktrees/<branch> -b <branch> origin/main`, work
  and commit there, and remove it with `git worktree remove` once the branch is
  merged. The repository's `.gitignore` excludes `/.agents/worktrees/`, so
  worktrees never show up as untracked files; keep that entry.
- Never commit directly to the default branch; create a feature branch instead
  (see [Branches](#branches)).
- Run the formatters before committing: `uvx rumdl fmt .` for Markdown. rumdl
  uses its default rules unless the repository root contains a configuration
  file (`.rumdl.toml`, `rumdl.toml`, or a `[tool.rumdl]` section in
  `pyproject.toml`); add one to customize the rules.
- Run formatters only over the files this repository owns, never over vendored
  code such as Git submodules or third-party directories. Exclude those paths
  in the formatter's configuration, such as `exclude` in `.rumdl.toml`, so
  that a plain run leaves them alone.

### Commits

- Write commit messages in the Conventional Commits format, using types such
  as `feat`, `fix`, `docs`, `chore`, and `refactor`. Other types are allowed
  when none of these fits. For guidance on writing good messages, see
  [Git commit message](https://github.com/joelparkerhenderson/git-commit-message)
  and [How to Write a Git Commit Message](https://cbea.ms/git-commit/).

### Branches

- Do not use a forward slash in a branch name; the slash already separates the
  remote name from the branch name, as in `origin/main`.
- Name feature branches `<type>-<description>`, where `<type>` is a
  Conventional Commits type, for example `docs-readme`.
- Prefix branches that are meant for pull requests with `pr-`, for example
  `pr-feat-flash-skip` or `pr-fix-crash-on-boot`. The prefix makes it easy to
  find and delete pull request branches that were left behind after merging.

### Pull Requests

- If the pull request belongs to a ticket in an issue tracker such as Jira,
  start the title with the ticket ID followed by a short summary, for example
  `FW-1000 Add WROVER support`, so that the tracker can link the pull request
  to the ticket. Separate multiple IDs with spaces, as in
  `FW-1000 FW-1001 Add WROVER support`, but a pull request that spans several
  tickets is usually a sign that it should be split; prefer one ticket per pull
  request.
- Pull request titles do not use the Conventional Commits format; the commit
  messages inside the pull request still do.
- Request reviews from the code owners listed in `CODEOWNERS`, excluding
  yourself if you are the author.

[Back to the README](../README.md)
