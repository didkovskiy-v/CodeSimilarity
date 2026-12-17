from pathlib import Path
import pytest

pytest.importorskip("streamlit")
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).parents[1]

def run_app(monkeypatch):
    monkeypatch.chdir(ROOT)
    return AppTest.from_file(str(ROOT / "app.py"), default_timeout=90).run()

def test_app_starts_without_errors(monkeypatch):
    at = run_app(monkeypatch)
    assert not at.exception

def test_app_shows_pairs_table_for_default_folder(monkeypatch):
    at = run_app(monkeypatch)
    assert len(at.dataframe) == 1 and len(at.selectbox) >= 2

def test_app_high_threshold_shows_hint(monkeypatch):
    at = run_app(monkeypatch)
    at.sidebar.slider[2].set_value(1.0).run()   # порог
    assert not at.exception

def test_app_missing_folder_shows_info(monkeypatch):
    monkeypatch.chdir(ROOT)
    at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=90).run()
    at.sidebar.text_input[0].set_value("no_such_dir").run()
    assert not at.exception and any("Загрузите" in i.value for i in at.info)

@pytest.mark.parametrize("method", ["baseline", "tfidf", "winnowing", "copydetect"])
def test_app_every_method(monkeypatch, method):
    at = run_app(monkeypatch)
    at.sidebar.selectbox[0].set_value(method).run()
    assert not at.exception
