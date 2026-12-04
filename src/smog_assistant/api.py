"""REST API. Run: uvicorn smog_assistant.api:app --port 8001

Port 8001, because the forecast API from smog_forecast_projects runs on 8000.
"""

from __future__ import annotations

from fastapi import FastAPI

app = FastAPI(title="Smog assistant")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
