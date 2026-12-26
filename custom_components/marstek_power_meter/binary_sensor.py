# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.

"""Binary sensor platform for the Marstek Power Meter integration."""
from __future__ import annotations

from homeassistant.components.binary_sensor import (
    BinarySensorDeviceClass,
    BinarySensorEntity,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .entity import (
    connectivity_available,
    ct_mac_from_entry,
    meter_device_info,
    meter_is_connected,
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the connectivity sensor."""
    coordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([MarstekCtConnectivity(coordinator, entry)])


class MarstekCtConnectivity(CoordinatorEntity, BinarySensorEntity):
    """Report whether the last poll reached the meter."""

    _attr_has_entity_name = True
    _attr_translation_key = "connectivity"
    _attr_device_class = BinarySensorDeviceClass.CONNECTIVITY

    def __init__(self, coordinator, entry: ConfigEntry) -> None:
        super().__init__(coordinator)
        self._ct_mac = ct_mac_from_entry(entry.data)
        self._attr_unique_id = f"{self._ct_mac}_connectivity"

    @property
    def device_info(self) -> dict:
        """Keep the device model in sync after a later successful poll."""
        return meter_device_info(DOMAIN, self._ct_mac, self.coordinator.data)

    @property
    def available(self) -> bool:
        """Stay available when the meter does not answer."""
        return connectivity_available()

    @property
    def is_on(self) -> bool:
        """On means the last poll succeeded."""
        return meter_is_connected(self.coordinator.last_update_success)
