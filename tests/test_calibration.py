import importlib.util
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

class CalibrationTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        class ButtonEntity:
            pass
        class HomeAssistantError(Exception):
            pass
        self.error = HomeAssistantError
        modules = {}
        for name, attrs in {
            "homeassistant.components.button":{"ButtonEntity":ButtonEntity},
            "homeassistant.exceptions":{"HomeAssistantError":HomeAssistantError},
            "homeassistant.helpers.device_registry":{"DeviceInfo":dict},
            "homeassistant.helpers.dispatcher":{"async_dispatcher_connect":MagicMock()},
        }.items():
            module = types.ModuleType(name)
            module.__dict__.update(attrs)
            modules[name] = module
        patcher = patch.dict(sys.modules, modules)
        patcher.start()
        self.addCleanup(patcher.stop)
        path = Path(__file__).resolve().parents[1] / "custom_components" / "smartcamper_level_monitor" / "button.py"
        spec = importlib.util.spec_from_file_location("test_zero_button",path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.coordinator = MagicMock(address="test",active=True,reading=types.SimpleNamespace(pitch=0.7,roll=-0.4))
        self.entry = types.SimpleNamespace(runtime_data=self.coordinator,options={"wheelbase_cm":400,"front_track_cm":200,"rear_track_cm":190,"pitch_offset":1.0})
        self.button = module.ZeroButton(self.entry)
        self.button.hass = MagicMock()

    async def test_preserve_geometry(self):
        await self.button.async_press()
        self.button.hass.config_entries.async_update_entry.assert_called_once_with(self.entry,options={"wheelbase_cm":400,"front_track_cm":200,"rear_track_cm":190,"pitch_offset":0.7,"roll_offset":-0.4})
        self.coordinator.publish.assert_called_once()

    async def test_no_reading(self):
        self.coordinator.reading = None
        with self.assertRaises(self.error):
            await self.button.async_press()
        self.button.hass.config_entries.async_update_entry.assert_not_called()

    async def test_inactive(self):
        self.coordinator.active = False
        with self.assertRaises(self.error):
            await self.button.async_press()

    async def test_excessive_angle(self):
        self.coordinator.reading.pitch = 16
        with self.assertRaises(self.error):
            await self.button.async_press()
