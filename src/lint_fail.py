"""Tiny utility module (kept intentionally minimal)."""

from __future__ import annotations

import os


def get_env(name: str, default: str = "") -> str:
    """Return an environment variable or a default."""
    return os.getenv(name, default)
