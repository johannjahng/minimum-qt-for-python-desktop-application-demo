import os

import pytest
from PySide6.QtWidgets import QApplication

from minimum_qt_for_python_desktop_application_demo.models import Counter
from minimum_qt_for_python_desktop_application_demo_desktop.view_models import MainWindowViewModel
from minimum_qt_for_python_desktop_application_demo_desktop.views import MainWindowView


@pytest.fixture(scope="module")
def app() -> QApplication:
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    return QApplication.instance() or QApplication([])


def test_view_follows_view_model(app: QApplication) -> None:
    view_model = MainWindowViewModel(Counter(limit=1))
    view = MainWindowView.create(view_model)

    assert view.count_label.text() == "0 / 1"
    assert not view.reset_button.isEnabled()

    view.increment_button.click()

    assert view.count_label.text() == "1 / 1"
    assert not view.increment_button.isEnabled()
    assert view.reset_button.isEnabled()
    assert view.statusBar().currentMessage() == "The limit of 1 is reached"
