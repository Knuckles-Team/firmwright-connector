"""The place the Firmwright client is declared."""

from .api_client import Api


def get_client() -> Api:
    """Return the CLI client; the command and the bound are settings read per call."""
    return Api()
