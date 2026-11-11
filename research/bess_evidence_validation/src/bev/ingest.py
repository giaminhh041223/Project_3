"""Bundle ingestion entry point."""
from __future__ import annotations

from pathlib import Path

from .model import Bundle


def load_bundle(path: str | Path) -> Bundle:
    return Bundle.load(path)
