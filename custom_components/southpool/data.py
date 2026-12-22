"""Custom types for Southpool."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from homeassistant.util.hass_dict import HassKey

from .const import DOMAIN

if TYPE_CHECKING:
    from datetime import datetime

    from homeassistant.config_entries import ConfigEntry

    from .api import SouthpoolApiClientError
    from .coordinator import SouthpoolDataUpdateCoordinator


type SouthpoolConfigEntry = ConfigEntry[SouthpoolData]


@dataclass
class SouthpoolData:
    """Data for the Southpool integration."""

    coordinator: SouthpoolDataUpdateCoordinator


@dataclass
class FetchBackoff:
    """State that paces API requests after failures."""

    failures: int = 0
    next_allowed: datetime | None = None
    error: SouthpoolApiClientError | None = None


# Backoff per config entry ID. Home Assistant creates a new coordinator for every
# setup retry, so the state has to outlive it to keep retries from reaching the API.
DATA_BACKOFF: HassKey[dict[str, FetchBackoff]] = HassKey(f"{DOMAIN}_backoff")
