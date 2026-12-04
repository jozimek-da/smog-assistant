from pathlib import Path

import pytest
from pydantic import ValidationError

from smog_assistant.sources import Source, load_sources, publishable

REGISTRY = Path(__file__).resolve().parents[1] / "data" / "sources.yaml"


def test_registry_loads_and_ids_are_unique():
    sources = load_sources(REGISTRY)
    assert sources
    assert len({s.id for s in sources}) == len(sources)


def test_unknown_licence_is_never_publishable():
    for s in publishable(load_sources(REGISTRY)):
        assert s.licence != "unknown"


def test_publishable_source_without_licence_is_rejected():
    with pytest.raises(ValidationError):
        Source(
            id="x",
            title="x",
            publisher="x",
            url="https://example.org",
            language="pl",
            licence="unknown",
            publishable=True,
        )


def test_duplicate_ids_are_rejected(tmp_path):
    entry = "  - {id: a, title: t, publisher: p, language: pl, licence: unknown}\n"
    path = tmp_path / "sources.yaml"
    path.write_text("sources:\n" + entry + entry, encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate"):
        load_sources(path)
