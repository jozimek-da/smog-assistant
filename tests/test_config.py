from pathlib import Path

from smog_assistant.config import Settings


def test_sources_file_follows_data_dir(monkeypatch, tmp_path):
    monkeypatch.setenv("SMOG_ASSISTANT_DATA_DIR", str(tmp_path))
    monkeypatch.delenv("SMOG_ASSISTANT_SOURCES_FILE", raising=False)
    settings = Settings(_env_file=None)
    assert settings.sources_file == tmp_path / "sources.yaml"
    assert settings.raw_dir == tmp_path / "raw"


def test_explicit_sources_file_is_kept(monkeypatch, tmp_path):
    other = tmp_path / "other.yaml"
    monkeypatch.setenv("SMOG_ASSISTANT_SOURCES_FILE", str(other))
    assert Settings(_env_file=None).sources_file == other


def test_default_registry_exists_in_repo(monkeypatch):
    monkeypatch.delenv("SMOG_ASSISTANT_DATA_DIR", raising=False)
    monkeypatch.delenv("SMOG_ASSISTANT_SOURCES_FILE", raising=False)
    assert Path(Settings(_env_file=None).sources_file).is_file()
