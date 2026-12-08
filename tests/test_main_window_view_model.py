from minimum_qt_for_python_desktop_application_demo.models import Counter
from minimum_qt_for_python_desktop_application_demo_desktop.view_models import MainWindowViewModel


def test_initial_state() -> None:
    view_model = MainWindowViewModel(Counter(limit=2))
    assert view_model.count_text == "0 / 2"
    assert view_model.can_increment
    assert not view_model.can_reset
    assert view_model.status_message == ""


def test_increment_notifies_view() -> None:
    view_model = MainWindowViewModel(Counter(limit=2))
    texts: list[str] = []
    resets: list[bool] = []
    view_model.count_text_changed.connect(texts.append)
    view_model.can_reset_changed.connect(resets.append)

    view_model.increment()

    assert texts == ["1 / 2"]
    assert resets == [True]


def test_limit_disables_increment_and_shows_message() -> None:
    view_model = MainWindowViewModel(Counter(limit=1))
    view_model.increment()
    assert not view_model.can_increment
    assert view_model.status_message == "The limit of 1 is reached"

    view_model.increment()
    assert view_model.count_text == "1 / 1"


def test_reset_restores_initial_state() -> None:
    view_model = MainWindowViewModel(Counter(limit=1))
    view_model.increment()
    view_model.reset()
    assert view_model.count_text == "0 / 1"
    assert view_model.can_increment
    assert not view_model.can_reset
    assert view_model.status_message == ""
