"""Typed ESPNcricinfo client for the Crawlora hosted API."""

from .platform import CricinfoClient, AsyncCricinfoClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = CricinfoClient
AsyncClient = AsyncCricinfoClient
__version__ = '0.1.0'
DISPLAY_NAME = 'ESPNcricinfo'
PLATFORM = 'cricinfo'
CONTRACT_REVISION = 'sha256:48bff2c2701b05378d4065929e1394c420ad0a347b9ef78f68131e37abe98be2'

__all__ = [
    "CricinfoClient", "AsyncCricinfoClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
