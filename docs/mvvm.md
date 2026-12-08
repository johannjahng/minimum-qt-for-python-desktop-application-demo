# MVVM

This demo splits the application into three layers. Each layer only knows
about the one below it.

```text
 View  ──binds to──▶  ViewModel  ──calls──▶  Model
  ▲                       │
  └──── notify signals ───┘
```

| Layer     | Location                                                          | Knows about Qt?          |
| --------- | ----------------------------------------------------------------- | ------------------------ |
| Model     | `src/minimum_qt_for_python_desktop_application_demo/models/`      | No                       |
| ViewModel | `src/minimum_qt_for_python_desktop_application_demo_desktop/view_models/` | `QtCore` only     |
| View      | `src/minimum_qt_for_python_desktop_application_demo_desktop/views/`       | Yes, widgets      |

## Model

`models/counter.py` holds the domain logic: a counter that can be incremented
up to a limit and reset. It is plain Python and raises `CounterLimitError`
when a rule is broken. It does not know that a GUI exists, so the same code
could back a command-line tool or a web service.

The Model lives in the `minimum_qt_for_python_desktop_application_demo`
package, which has no Qt dependency at all. The desktop application lives in
the separate `minimum_qt_for_python_desktop_application_demo_desktop` package.

## ViewModel

`view_models/main_window_view_model.py` turns the Model into exactly what the
window needs to show, in display-ready form:

- **State** is exposed as Qt properties (`title`, `count_text`,
  `can_increment`, `can_reset`, `status_message`). Each changeable property has
  a notify signal that carries the new value, such as `count_text_changed`.
- **Commands** are exposed as slots (`increment`, `reset`). A command calls the
  Model, then re-reads it and emits a notify signal for every property whose
  value changed.
- **Presentation logic** lives here, too: formatting `3 / 10`, deciding when a
  button is enabled, and turning `CounterLimitError` into a status message.
- **Translation** of the text it produces happens here, through `self.tr()`,
  so the View receives strings that are ready to show. The `.ui` file's own
  labels are translated by `QUiLoader`.

The ViewModel imports only `QtCore`, never `QtWidgets`, so it can be unit
tested without a window; see `tests/test_main_window_view_model.py`.

## View

`views/main_window.ui` is the layout, edited with Qt Designer.
`views/main_window_view.py` loads it and binds it to the ViewModel in `bind()`:

- It copies each property's initial value into its widget.
- It connects each notify signal to the matching widget setter, such as
  `count_text_changed` to `count_label.setText`.
- It connects each widget's user action to the matching command, such as
  `increment_button.clicked` to `increment`.

That is all the View does. It holds no state and makes no decisions, so there
is nothing in it that needs testing beyond the wiring;
`tests/test_main_window_view.py` checks that wiring once.

## Composition Root

`main.py` is the only place that knows all three layers. It installs the
translator, creates the Model, hands it to the ViewModel, hands the ViewModel to
the View, and starts the event loop. Swapping the Model for a fake, or reusing
the ViewModel behind a QML view, only changes this file.

## Adding a Feature

1. Add the rule to the Model and test it.
2. Add the state the window needs as a ViewModel property with a notify
   signal, or the action as a slot, and test it.
3. Add the widget in Qt Designer and bind it in `MainWindowView.bind()`.
4. Collect and translate any new text; see
   [Development](development.md#build-and-test-commands).

[Back to the README](../README.md)
