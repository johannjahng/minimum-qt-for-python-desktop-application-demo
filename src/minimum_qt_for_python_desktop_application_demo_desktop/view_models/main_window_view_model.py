import logging

from PySide6.QtCore import Property, QObject, Signal, Slot

import minimum_qt_for_python_desktop_application_demo as sdk
from minimum_qt_for_python_desktop_application_demo.models import Counter, CounterLimitError

_logger: logging.Logger = sdk.get_logger()


class MainWindowViewModel(QObject):
    count_text_changed = Signal(str)
    can_increment_changed = Signal(bool)
    can_reset_changed = Signal(bool)
    status_message_changed = Signal(str)

    def __init__(self, counter: Counter, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self._counter: Counter = counter
        self._count_text: str = ""
        self._can_increment: bool = False
        self._can_reset: bool = False
        self._status_message: str = ""
        self._sync_from_model()

    def _get_title(self) -> str:
        return self.tr("Minimum Qt for Python Desktop Application v{version}").format(version=sdk.VERSION)

    def _get_count_text(self) -> str:
        return self._count_text

    def _get_can_increment(self) -> bool:
        return self._can_increment

    def _get_can_reset(self) -> bool:
        return self._can_reset

    def _get_status_message(self) -> str:
        return self._status_message

    title = Property(str, _get_title, constant=True)
    count_text = Property(str, _get_count_text, notify=count_text_changed)
    can_increment = Property(bool, _get_can_increment, notify=can_increment_changed)
    can_reset = Property(bool, _get_can_reset, notify=can_reset_changed)
    status_message = Property(str, _get_status_message, notify=status_message_changed)

    @Slot()
    def increment(self) -> None:
        try:
            self._counter.increment()
        except CounterLimitError:
            _logger.warning("increment rejected at limit %d", self._counter.limit)
            self._set_status_message(self._limit_message())
            return
        self._sync_from_model()

    @Slot()
    def reset(self) -> None:
        self._counter.reset()
        self._sync_from_model()

    def _sync_from_model(self) -> None:
        self._set_count_text(f"{self._counter.value} / {self._counter.limit}")
        self._set_can_increment(not self._counter.is_at_limit)
        self._set_can_reset(self._counter.value > 0)
        if self._counter.is_at_limit:
            self._set_status_message(self._limit_message())
        else:
            self._set_status_message("")

    def _limit_message(self) -> str:
        return self.tr("The limit of {limit} is reached").format(limit=self._counter.limit)

    def _set_count_text(self, value: str) -> None:
        if self._count_text != value:
            self._count_text = value
            self.count_text_changed.emit(value)

    def _set_can_increment(self, value: bool) -> None:
        if self._can_increment != value:
            self._can_increment = value
            self.can_increment_changed.emit(value)

    def _set_can_reset(self, value: bool) -> None:
        if self._can_reset != value:
            self._can_reset = value
            self.can_reset_changed.emit(value)

    def _set_status_message(self, value: str) -> None:
        if self._status_message != value:
            self._status_message = value
            self.status_message_changed.emit(value)
