# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.

"""Entity helper tests. They do not import Home Assistant."""
import sys
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "custom_components" / "marstek_power_meter"),
)

from entity import (  # noqa: E402
    connectivity_available,
    ct_mac_from_entry,
    meter_device_info,
    meter_is_connected,
    sensor_available,
)


class EntityHelperTests(unittest.TestCase):
    def test_connectivity_stays_available_when_the_poll_fails(self):
        self.assertTrue(connectivity_available())
        self.assertTrue(meter_is_connected(True))
        self.assertFalse(meter_is_connected(False))

    def test_power_sensors_need_a_successful_poll(self):
        self.assertTrue(sensor_available(True, {"total_power": 0}))
        self.assertFalse(sensor_available(False, {"total_power": 0}))
        self.assertFalse(sensor_available(True, None))

    def test_device_info_uses_the_reply_model(self):
        ct_mac = ct_mac_from_entry({"ct_mac": "aabbccddeeff"})
        self.assertEqual(ct_mac, "AABBCCDDEEFF")
        info = meter_device_info("marstek_power_meter", ct_mac, {"meter_dev_type": "HME-3"})
        self.assertEqual(info["identifiers"], {("marstek_power_meter", "AABBCCDDEEFF")})
        self.assertEqual(info["name"], "Marstek Power Meter EEFF")
        self.assertEqual(info["manufacturer"], "Marstek")
        self.assertEqual(info["model"], "HME-3")

    def test_missing_mac_keeps_the_fallback_device(self):
        ct_mac = ct_mac_from_entry({})
        info = meter_device_info("marstek_power_meter", ct_mac, None)
        self.assertEqual(ct_mac, "UNKNOWN")
        self.assertEqual(info["model"], "Marstek CT")
        self.assertEqual(info["name"], "Marstek Power Meter NOWN")


if __name__ == "__main__":
    unittest.main()
