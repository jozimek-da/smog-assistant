"""Settings read from environment variables (prefix SMOG_ASSISTANT_) or a .env file."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# Repo root for an editable install (`pip install -e .`). After a regular install (Docker) this
# points into site-packages, so the container sets SMOG_ASSISTANT_DATA_DIR instead.
ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="SMOG_ASSISTANT_", env_file=ROOT / ".env", extra="ignore"
    )

    data_dir: Path = ROOT / "data"
    # Defaults to data_dir / "sources.yaml"; set it only to use a different registry.
    sources_file: Path | None = None
    # The smog_forecast_projects API (`uvicorn smog.api:app`), used as the agent's forecast tool.
    forecast_api_url: str = "http://localhost:8000"
    database_url: str = "postgresql://smog:smog@localhost:5432/smog"

    @model_validator(mode="after")
    def _default_sources_file(self) -> Settings:
        if self.sources_file is None:
            self.sources_file = self.data_dir / "sources.yaml"
        return self

    @property
    def raw_dir(self) -> Path:
        return self.data_dir / "raw"


@lru_cache
def get_settings() -> Settings:
    return Settings()
