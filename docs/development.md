# Development

For Python code, also follow [Python Development](development-python.md), which
adds the rules for Python projects to the ones here.

## Supported Systems

The oldest system each release runs on follows from PySide6 6.12, as the Qt 6.12
supported platforms and the PySide6 wheels list them:

| System  | Oldest version             | Processor       |
| ------- | -------------------------- | --------------- |
| Windows | Windows 10 1809            | x86-64, ARM64   |
| macOS   | macOS 14                   | The build Mac's |
| Linux   | glibc 2.34                 | x86-64          |
| Linux   | glibc 2.39                 | ARM64           |

No dependency pin is held back.

## Tooling

- [uv](https://docs.astral.sh/uv/), which installs Python 3.14 and every
  dependency pinned in `pyproject.toml` and `uv.lock`
- [rumdl](https://github.com/rvben/rumdl) 0.4.0, run through `uvx`
- [Qt Designer](https://doc.qt.io/qt-6/qtdesigner-manual.html), which comes
  with PySide6, to edit the `.ui` files
- [Git](https://git-scm.com/)

See [Python Development](development-python.md#tooling) for how they are
used.

## Build and Test Commands

| Task                         | Command                                                        |
| ---------------------------- | -------------------------------------------------------------- |
| Set up the environment       | `uv sync`                                                      |
| Run the application          | `uv run desktop-app`                                           |
| Run the tests                | `uv run pytest`                                                |
| Format Python                | `uv format --preview-features format-command`                  |
| Format Markdown              | `uvx rumdl@0.4.0 fmt .`                                        |
| Lint Markdown                | `uvx rumdl@0.4.0 check .`                                      |
| Edit a `.ui` file            | `uv run pyside6-designer`                                      |
| Collect strings to translate | `uv run python tools/translations.py update`                   |
| Start a new language         | `uv run python tools/translations.py update --add <locale>`    |
| Compile the translations     | `uv run python tools/translations.py release`                  |
| Build the standalone program | `uv run --isolated --no-editable --group build tools/build.py` |

The standalone program lands in `dist/`: `desktop-app.app` on macOS, and
`desktop-app` or `desktop-app.exe` on Linux and Windows.

## Testing Instructions

Tests live in `tests/`, follow
[Python Development](development-python.md#testing-instructions), and cover
each MVVM layer on its own:

- `test_counter.py` tests the Model in plain Python, without Qt.
- `test_main_window_view_model.py` tests the ViewModel's properties and
  commands without a window, by calling its slots and recording its notify
  signals.
- `test_main_window_view.py` checks the View's bindings once.
- `test_translations.py` fails when a string is left untranslated, loses a
  placeholder, or has a `.qm` file older than its `.ts` file.
- `test_version.py` compares `VERSION` with `pyproject.toml`.

`tests/conftest.py` puts Qt on the `offscreen` platform before anything imports
it.

## Security Considerations

The application handles no user data and makes no network requests. Keep it
that way unless a change truly needs it.

## Code Style

- Do not add unnecessary comments; follow the Linux kernel's practice. Explain
  what a change does and why in the commit message, not in comments. Comment
  only where the code truly needs it, such as an odd-looking workaround that
  someone could break while refactoring without knowing why it is there.

- Follow the MVVM rules in [Design Rules](design-rules.md).

### Logging

Keep each log message short: a label, not a sentence.

- Start every message with a lowercase letter and do not end it with a period.
  Write `device not responding`, not `The device was not responding.`
- Exception: keep the original casing of a first word that is an acronym
  (`GPIO`, `UART`, `I2C`, `SPI`), an identifier, or a proper noun such as a
  brand name (`Linux`).
- Log through `sdk.get_logger()`, which returns the program's one logger.
  Only `main()` calls `sdk.init_logger()`.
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
- Run the formatters before committing: `uvx rumdl@0.4.0 fmt .` for
  Markdown, then `uvx rumdl@0.4.0 check .` for what it cannot fix itself.
  rumdl uses its default rules unless the repository root contains a
  configuration file (`.rumdl.toml`, `rumdl.toml`, or a `[tool.rumdl]` section
  in `pyproject.toml`); add one to customize the rules.
- Pin rumdl to one version when the project starts: take its latest release at
  that time and write it in place of `<version>` in every rumdl command of this
  document, such as `uvx rumdl@0.3.10 fmt .`. A new version can format the same
  files differently, so that an unpinned run would reformat files nobody
  changed. Bump the version only on purpose, in a commit of its own that also
  holds the reformatted files.
- Run formatters only over the files this repository owns, never over vendored
  code such as Git submodules or third-party directories. Exclude those paths
  in the formatter's configuration, such as `exclude` in `.rumdl.toml`, so
  that a plain run leaves them alone.
- `uv run --isolated --no-editable` builds the project's wheel and caches it.
  `[tool.uv] cache-keys` in `pyproject.toml` lists `src/` so that a change to
  the source makes uv build it again; without it uv would rebuild only when
  `pyproject.toml` changed, and a release build would carry stale code. Keep
  that entry.
- Nuitka compiles with Zig on every system, but on macOS it does so without
  link-time optimization (`--lto=no`): Zig links Mach-O files with its own
  linker, and its link-time optimization works only with LLD.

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

### Releases

- Put the changelog in the release itself, such as a GitHub release, so that
  whoever downloads a version reads what changed in it on the same page.
- List the changes since the previous release, grouped by kind, such as
  Fixed, Added, Changed, and Documentation. Describe each change by what it
  means for the people who use the project, not by its commits, and link the
  pull request it came in.
- End the notes with a link that compares the previous release with this one,
  such as `https://github.com/<owner>/<repo>/compare/v1.0.1...v1.0.2`.
- Attach what the release ships, such as built programs, and say which
  systems each file is for.

[Back to the README](../README.md)
