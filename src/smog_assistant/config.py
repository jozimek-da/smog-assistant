"""Settings read from environment variables (prefix SMOG_ASSISTANT_) or a .env file."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SMOG_ASSISTANT_", env_file=".env", extra="ignore")

    data_dir: Path = ROOT / "data"
    sources_file: Path = ROOT / "data" / "sources.yaml"
    # The smog_forecast_projects API (`uvicorn smog.api:app`), used as the agent's forecast tool.
    forecast_api_url: str = "http://localhost:8000"
    database_url: str = "postgresql://smog:smog@localhost:5432/smog"

    @property
    def raw_dir(self) -> Path:
        return self.data_dir / "raw"


@lru_cache
def get_settings() -> Settings:
    return Settings()
