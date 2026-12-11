"""Logging helpers."""

from __future__ import annotations

import logging


def configure_logging(level: str) -> None:
    """Configure logging based on the provided level name."""
    numeric_level: int | None = getattr(logging, level.upper(), None)
    if numeric_level is None:
        raise ValueError(f"Invalid log level: {level}")
    logging.basicConfig(
        level=numeric_level,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )

