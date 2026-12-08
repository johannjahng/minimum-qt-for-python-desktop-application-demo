import importlib.resources
import logging

from PySide6.QtCore import QFile, QIODevice
from PySide6.QtGui import QCloseEvent
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QLabel, QMainWindow, QPushButton

import minimum_qt_for_python_desktop_application_demo as sdk

from ..view_models import MainWindowViewModel

_logger: logging.Logger = sdk.get_logger()


class MainWindowView(QMainWindow):
    count_label: QLabel
    increment_button: QPushButton
    reset_button: QPushButton

    @classmethod
    def create(cls, view_model: MainWindowViewModel) -> "MainWindowView":
        loader: QUiLoader = QUiLoader()
        loader.registerCustomWidget(cls)

        resource = importlib.resources.files(__package__) / "main_window.ui"
        with importlib.resources.as_file(resource) as ui_path:
            ui_file: QFile = QFile(str(ui_path))
            if not ui_file.open(QIODevice.OpenModeFlag.ReadOnly):
                raise RuntimeError(f"cannot open {ui_path}: {ui_file.errorString()}")
            try:
                view = loader.load(ui_file)
            finally:
                ui_file.close()

        if not isinstance(view, cls):
            raise RuntimeError(f"{ui_path} does not describe a {cls.__name__}")
        view.bind(view_model)
        return view

    def bind(self, view_model: MainWindowViewModel) -> None:
        self._view_model: MainWindowViewModel = view_model

        self.setWindowTitle(view_model.title)
        self.count_label.setText(view_model.count_text)
        self.increment_button.setEnabled(view_model.can_increment)
        self.reset_button.setEnabled(view_model.can_reset)
        self.statusBar().showMessage(view_model.status_message)

        view_model.count_text_changed.connect(self.count_label.setText)
        view_model.can_increment_changed.connect(self.increment_button.setEnabled)
        view_model.can_reset_changed.connect(self.reset_button.setEnabled)
        view_model.status_message_changed.connect(self.statusBar().showMessage)

        self.increment_button.clicked.connect(view_model.increment)
        self.reset_button.clicked.connect(view_model.reset)

    def closeEvent(self, event: QCloseEvent) -> None:
        _logger.info("closing")
        super().closeEvent(event)
