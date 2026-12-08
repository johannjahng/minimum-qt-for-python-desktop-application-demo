import importlib.metadata

from .log import get_logger, init_logger

DISTRIBUTION: str = "minimum-qt-for-python-desktop-application-demo"

VERSION: str
try:
    VERSION = importlib.metadata.version(DISTRIBUTION)
except importlib.metadata.PackageNotFoundError:
    VERSION = "0.0.0"

__all__ = ["DISTRIBUTION", "VERSION", "get_logger", "init_logger"]
