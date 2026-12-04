"""The source registry (data/sources.yaml): which documents exist and which may be published."""

from __future__ import annotations

from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, model_validator

Licence = Literal[
    "official-act-no-copyright",
    "CC-BY-NC-SA-3.0-IGO",
    "CC-BY-4.0",
    "unknown",
]


class Source(BaseModel):
    id: str
    title: str
    publisher: str
    published_in: str | None = None
    url: str | None = None
    language: Literal["pl", "en"]
    licence: Licence
    publishable: bool = False
    status: Literal["todo", "downloaded", "parsed"] = "todo"
    notes: str | None = None

    @model_validator(mode="after")
    def _publishable_needs_known_licence(self) -> Source:
        if self.publishable and (self.licence == "unknown" or not self.url):
            raise ValueError(
                f"{self.id}: publishable sources need a known licence and an official url"
            )
        return self


def load_sources(path: Path) -> list[Source]:
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    sources = [Source(**item) for item in raw["sources"]]
    ids = [s.id for s in sources]
    duplicates = {i for i in ids if ids.count(i) > 1}
    if duplicates:
        raise ValueError(f"duplicate source ids: {sorted(duplicates)}")
    return sources


def publishable(sources: list[Source]) -> list[Source]:
    """Sources whose text may go into the public dataset."""
    return [s for s in sources if s.publishable]
