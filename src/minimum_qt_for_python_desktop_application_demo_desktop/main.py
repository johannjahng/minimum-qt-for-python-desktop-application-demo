import sys

from PySide6.QtWidgets import QApplication

import minimum_qt_for_python_desktop_application_demo as sdk
from minimum_qt_for_python_desktop_application_demo.models import Counter

from .view_models import MainWindowViewModel
from .views import MainWindowView


def main() -> int:
    sdk.init_logger()

    app: QApplication = QApplication(sys.argv)

    counter: Counter = Counter(limit=10)
    view_model: MainWindowViewModel = MainWindowViewModel(counter)
    view: MainWindowView = MainWindowView.create(view_model)
    view.show()

    return app.exec()
