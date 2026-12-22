"""Custom types for Southpool."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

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
class FetchState:
    """Downloaded prices and the state that paces API requests after failures."""

    failures: int = 0
    next_allowed: datetime | None = None
    error: SouthpoolApiClientError | None = None
    data: dict[str, Any] | None = None
    last_fetch: datetime | None = None
    # Settings used to compute the timestamps in ``data``
    time_settings: tuple[bool, int] | None = None


# Fetch state per config entry ID. Home Assistant creates a new coordinator for
# every setup retry and reload, so the state has to outlive it. Otherwise retries
# would reach the API and a reload during an outage would lose valid prices.
DATA_FETCH_STATE: HassKey[dict[str, FetchState]] = HassKey(f"{DOMAIN}_fetch_state")
