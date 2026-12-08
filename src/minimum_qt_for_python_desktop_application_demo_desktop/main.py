import importlib.resources
import sys

from PySide6.QtCore import QLocale, QTranslator
from PySide6.QtWidgets import QApplication

import minimum_qt_for_python_desktop_application_demo as sdk
from minimum_qt_for_python_desktop_application_demo.models import Counter

from . import i18n
from .view_models import MainWindowViewModel
from .views import MainWindowView


def install_translator(app: QApplication, locale: QLocale) -> None:
    translator: QTranslator = QTranslator(app)
    with importlib.resources.as_file(importlib.resources.files(i18n)) as directory:
        if not translator.load(locale, "app", "_", str(directory)):
            sdk.get_logger().info("no translation for %s", locale.name())
            return
    app.installTranslator(translator)


def main() -> int:
    sdk.init_logger()
    sdk.get_logger().info("starting %s %s", sdk.DISTRIBUTION, sdk.VERSION)

    app: QApplication = QApplication(sys.argv)
    install_translator(app, QLocale.system())

    counter: Counter = Counter(limit=10)
    view_model: MainWindowViewModel = MainWindowViewModel(counter)
    view: MainWindowView = MainWindowView.create(view_model)
    view.show()

    return app.exec()
