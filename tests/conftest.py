import pytest
import storage


@pytest.fixture(autouse=True)
def ficheiro_temporario(tmp_path, monkeypatch):
    """Faz cada teste usar um ficheiro JSON temporário."""
    monkeypatch.setattr(storage, "FICHEIRO", tmp_path / "animais.json")