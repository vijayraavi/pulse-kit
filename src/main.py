"""Pulse Kit API entry point.

Run locally:  uvicorn main:app --app-dir src --reload
"""

import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from items import router as items_router
from telemetry import setup_telemetry

STATIC_DIR = Path(__file__).parent / "static"

app = FastAPI(title="Pulse Kit", version="0.1.0")
setup_telemetry(app)

app.include_router(items_router)


class HealthResponse(BaseModel):
    status: str
    sha: str


@app.get("/healthz", response_model=HealthResponse)
def healthz() -> HealthResponse:
    """Liveness probe. Returns the git SHA the image was built from."""
    return HealthResponse(status="ok", sha=os.environ.get("GIT_SHA", "dev"))


@app.get("/", include_in_schema=False)
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

from stats import router as stats_router  # noqa: E402

app.include_router(stats_router)

from stats import router as stats_router  # noqa: E402

app.include_router(stats_router)
