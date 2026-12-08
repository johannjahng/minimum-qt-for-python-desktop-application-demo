import pathlib
import re
import shutil
import subprocess
import xml.etree.ElementTree as ElementTree

import pytest
from PySide6.QtCore import QLocale, QTranslator
from PySide6.QtWidgets import QApplication

from minimum_qt_for_python_desktop_application_demo.models import Counter
from minimum_qt_for_python_desktop_application_demo_desktop import i18n
from minimum_qt_for_python_desktop_application_demo_desktop.main import install_translator
from minimum_qt_for_python_desktop_application_demo_desktop.view_models import MainWindowViewModel

I18N: pathlib.Path = pathlib.Path(i18n.__file__).parent
TS_FILES: list[pathlib.Path] = sorted(I18N.glob("app_*.ts"))
PLACEHOLDER: re.Pattern[str] = re.compile(r"\{[^{}]*\}|%n|%L?\d+")


def messages(ts: pathlib.Path) -> list[tuple[str, str, str | None]]:
    result: list[tuple[str, str, str | None]] = []
    for message in ElementTree.parse(ts).getroot().iter("message"):
        translation = message.find("translation")
        assert translation is not None
        finished: bool = translation.get("type") not in ("unfinished", "vanished", "obsolete")
        result.append(
            (message.findtext("source", ""), translation.text or "", None if finished else translation.get("type"))
        )
    return result


def test_there_are_translations() -> None:
    assert TS_FILES


@pytest.mark.parametrize("ts", TS_FILES, ids=lambda path: path.stem)
def test_every_string_is_translated(ts: pathlib.Path) -> None:
    for source, translation, unfinished in messages(ts):
        assert unfinished is None and translation, f"{ts.name}: {source!r} is not translated"


@pytest.mark.parametrize("ts", TS_FILES, ids=lambda path: path.stem)
def test_translations_keep_placeholders(ts: pathlib.Path) -> None:
    for source, translation, _ in messages(ts):
        assert sorted(PLACEHOLDER.findall(source)) == sorted(PLACEHOLDER.findall(translation)), (
            f"{ts.name}: {translation!r} does not keep the placeholders of {source!r}"
        )


@pytest.mark.parametrize("ts", TS_FILES, ids=lambda path: path.stem)
def test_qm_file_is_current(ts: pathlib.Path, tmp_path: pathlib.Path) -> None:
    lrelease: str | None = shutil.which("pyside6-lrelease")
    assert lrelease is not None
    expected: pathlib.Path = tmp_path / ts.with_suffix(".qm").name
    subprocess.run([lrelease, "-silent", str(ts), "-qm", str(expected)], check=True)
    assert ts.with_suffix(".qm").read_bytes() == expected.read_bytes(), (
        f"run tools/translations.py release for {ts.name}"
    )


def test_translator_is_used(app: QApplication) -> None:
    install_translator(app, QLocale("zh_TW"))
    try:
        assert MainWindowViewModel(Counter(limit=0)).status_message == "已達上限 0"
    finally:
        for translator in app.findChildren(QTranslator):
            app.removeTranslator(translator)
            translator.deleteLater()
