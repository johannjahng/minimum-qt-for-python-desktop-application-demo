import logging

from .. import log

_logger: logging.Logger = log.get_logger()


class CounterLimitError(Exception):
    pass


class Counter:
    def __init__(self, limit: int = 10) -> None:
        if limit < 0:
            raise ValueError(f"limit must not be negative: {limit}")
        self._limit: int = limit
        self._value: int = 0

    @property
    def limit(self) -> int:
        return self._limit

    @property
    def value(self) -> int:
        return self._value

    @property
    def is_at_limit(self) -> bool:
        return self._value >= self._limit

    def increment(self) -> None:
        if self.is_at_limit:
            raise CounterLimitError(f"counter is already at its limit of {self._limit}")
        self._value += 1
        _logger.debug("incremented to %d", self._value)

    def reset(self) -> None:
        self._value = 0
        _logger.debug("reset")
