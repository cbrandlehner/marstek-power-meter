# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.

"""Shared entity helpers for the Marstek Power Meter integration."""
from __future__ import annotations


def ct_mac_from_entry(entry_data: dict) -> str:
    """Return the stored CT MAC in the form used by unique IDs."""
    return str(entry_data.get("ct_mac") or "unknown").upper()


def meter_device_info(domain: str, ct_mac: str, coordinator_data: object) -> dict:
    """Return the device registry entry shared by every platform."""
    model = "Marstek CT"
    if isinstance(coordinator_data, dict) and coordinator_data.get("meter_dev_type"):
        model = str(coordinator_data["meter_dev_type"])
    return {
        "identifiers": {(domain, ct_mac)},
        "name": f"Marstek Power Meter {ct_mac[-4:]}",
        "manufacturer": "Marstek",
        "model": model,
    }


def meter_is_connected(last_update_success: bool) -> bool:
    """True when the last UDP poll received a meter reply."""
    return bool(last_update_success)


def connectivity_available() -> bool:
    """The connectivity entity stays available so automations can see offline."""
    return True


def sensor_available(last_update_success: bool, data: object) -> bool:
    """Power sensors stay unavailable until a poll succeeds."""
    return bool(last_update_success) and isinstance(data, dict)
