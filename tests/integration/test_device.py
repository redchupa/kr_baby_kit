"""The child's device registry entry carries plain details.

HACS review: no sponsor details in the device registry. The manufacturer is
the project's name, the model says what the device stands for and sw_version
is the integration's version. The identifier stays as it was, so a device an
older release made is updated in place at the next start.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

pytestmark = [
    pytest.mark.skipif(
        sys.platform == "win32",
        reason="pytest-homeassistant-custom-component requires POSIX (fcntl).",
    ),
]

from homeassistant.core import HomeAssistant  # noqa: E402
from homeassistant.helpers import device_registry as dr  # noqa: E402
from pytest_homeassistant_custom_component.common import MockConfigEntry  # noqa: E402

from custom_components.kr_baby_kit.const import (  # noqa: E402
    CONF_CHILD_BIRTHDATE,
    CONF_CHILD_ID,
    CONF_CHILD_NAME,
    CONF_CHILD_SEX,
    DOMAIN,
)

MANIFEST = Path(__file__).parents[2] / "custom_components" / DOMAIN / "manifest.json"
VERSION = json.loads(MANIFEST.read_text(encoding="utf-8"))["version"]

CHILD_ID = "synthetic_baby_device"


def _entry() -> MockConfigEntry:
    return MockConfigEntry(
        domain=DOMAIN,
        title="Baby D",
        data={
            CONF_CHILD_ID: CHILD_ID,
            CONF_CHILD_NAME: "Baby D",
            CONF_CHILD_BIRTHDATE: "2020-03-15",
            CONF_CHILD_SEX: "female",
        },
        unique_id=CHILD_ID,
    )


def _child_device(hass: HomeAssistant) -> dr.DeviceEntry:
    device = dr.async_get(hass).async_get_device(
        identifiers={(DOMAIN, f"child_{CHILD_ID}")}
    )
    assert device is not None
    return device


async def test_child_device_details_are_plain(hass: HomeAssistant) -> None:
    entry = _entry()
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    device = _child_device(hass)
    assert device.name == "Baby D"
    assert (device.manufacturer, device.model, device.sw_version) == (
        "Baby Kit",
        "Child",
        VERSION,
    )
    assert device.entry_type is dr.DeviceEntryType.SERVICE


async def test_device_loses_old_details_after_an_update(hass: HomeAssistant) -> None:
    """A device made by an older release gets the new details at the next start."""
    entry = _entry()
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    old = _child_device(hass)
    dr.async_get(hass).async_update_device(
        old.id, manufacturer="old", model="old", sw_version="old"
    )

    assert await hass.config_entries.async_reload(entry.entry_id)
    await hass.async_block_till_done()
    device = _child_device(hass)
    assert device.id == old.id
    assert (device.manufacturer, device.model, device.sw_version) == (
        "Baby Kit",
        "Child",
        VERSION,
    )
