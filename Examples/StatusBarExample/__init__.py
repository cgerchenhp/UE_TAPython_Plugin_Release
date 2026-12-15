"""Minimal StatusBar background-service example."""

from . import MinimalStatusBar


def get_service():
    """Return the current MinimalStatusBar service instance."""
    return MinimalStatusBar.get_service()
