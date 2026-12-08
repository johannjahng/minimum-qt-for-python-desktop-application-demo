import logging

_LOGGER_NAME: str = __package__ or "minimum_qt_for_python_desktop_application_demo"
_inited: bool = False


def init_logger(level: int = logging.DEBUG) -> None:
    global _inited
    if _inited:
        return

    handler: logging.Handler = logging.StreamHandler()
    handler.setFormatter(
        logging.Formatter("[%(asctime)s] %(levelname)s [%(module)s.%(funcName)s:%(lineno)d] %(message)s")
    )

    logger: logging.Logger = get_logger()
    logger.addHandler(handler)
    logger.setLevel(level)
    _inited = True


def get_logger() -> logging.Logger:
    return logging.getLogger(_LOGGER_NAME)
