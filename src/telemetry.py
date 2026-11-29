"""Telemetry hook. A no-op until Day 12 replaces it with Azure Monitor OpenTelemetry."""

from fastapi import FastAPI


def setup_telemetry(app: FastAPI) -> None:  # noqa: ARG001 - kept for the Day 12 signature
    return None
