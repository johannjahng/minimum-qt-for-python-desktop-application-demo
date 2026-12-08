import logging

_inited: bool = False


def init_logger(level: int = logging.DEBUG) -> None:
    global _inited
    if _inited:
        return

    handler: logging.Handler = logging.StreamHandler()
    handler.setFormatter(
        logging.Formatter("[%(asctime)s] %(levelname)s [%(name)s.%(funcName)s:%(lineno)d] %(message)s")
    )

    root: logging.Logger = logging.getLogger()
    root.addHandler(handler)
    root.setLevel(level)
    _inited = True


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)
