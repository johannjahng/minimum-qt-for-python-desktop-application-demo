# Design Rules

1. **Layers depend downward only.** The View depends on the ViewModel, and the
   ViewModel depends on the Model. Never the other way around.
2. **The Model has no Qt dependency.** Code under
   `minimum_qt_for_python_desktop_application_demo` must not import `PySide6`.
3. **The ViewModel never imports `QtWidgets` or `QtGui`.** It uses `QtCore`
   only for `QObject`, `Property`, `Signal`, and `Slot`, and it must be testable
   without a `QApplication`.
4. **The ViewModel exposes display-ready state.** Properties hold what the
   widget shows, such as formatted text and enabled flags, so the View never
   computes anything.
5. **Every changeable ViewModel property has a notify signal** that carries the
   new value and is emitted only when the value actually changes.
6. **The View holds no state and makes no decisions.** It loads its `.ui` file,
   binds widgets to the ViewModel in `bind()`, and forwards user actions to
   ViewModel slots.
7. **Layouts live in Qt Designer `.ui` files** next to the View that loads
   them, and the top-level widget's class is registered as a custom widget.
8. **Only `main.py` wires the layers together.** No layer creates the layer
   below it.
9. **Text shown to the user is translatable.** The ViewModel wraps its strings
   in `self.tr()` with named `{placeholders}` filled by `str.format()`, and
   `.ui` labels that are not real text, such as placeholders that the binding
   overwrites, are marked `notr="true"`.

[Back to the README](../README.md)
