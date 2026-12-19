"""Device descriptor — one device per registered child.

The device describes the integration plainly: the project's name as
manufacturer, "Child" as model and the integration's version as sw_version.
The identifier never changes, so a device made by an older release keeps its
id and only picks up these details at the next start.
"""
from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers.device_registry import DeviceInfo

from .const import (
    CONF_CHILD_ID,
    CONF_CHILD_NAME,
    DEVICE_MANUFACTURER,
    DEVICE_MODEL,
    DOMAIN,
)

# The integration's version (manifest.json). async_setup_entry sets it before
# the platforms create any entity; until then devices carry no sw_version.
_sw_version: str | None = None


def set_sw_version(version: str) -> None:
    """Remember the integration's version for the devices made after this."""
    global _sw_version
    _sw_version = version


def child_device(entry: ConfigEntry) -> DeviceInfo:
    cid = entry.data.get(CONF_CHILD_ID, entry.entry_id)
    return DeviceInfo(
        identifiers={(DOMAIN, f"child_{cid}")},
        name=entry.data.get(CONF_CHILD_NAME, "Child"),
        manufacturer=DEVICE_MANUFACTURER,
        model=DEVICE_MODEL,
        sw_version=_sw_version,
        entry_type=dr.DeviceEntryType.SERVICE,
    )
