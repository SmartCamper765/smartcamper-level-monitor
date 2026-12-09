"""Isolated coordinator tests; not a full Home Assistant runtime."""
import asyncio
import importlib.util
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock, patch

ROOT = Path(__file__).resolve().parents[1] / "custom_components" / "smartcamper_level_monitor"

class CoordinatorTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        package = types.ModuleType("level_test")
        package.__path__ = [str(ROOT)]
        bluetooth = types.ModuleType("homeassistant.components.bluetooth")
        bluetooth.async_ble_device_from_address = MagicMock(return_value=types.SimpleNamespace(name="RVLevel-test"))
        components = types.ModuleType("homeassistant.components")
        components.bluetooth = bluetooth
        dispatcher = types.ModuleType("homeassistant.helpers.dispatcher")
        dispatcher.async_dispatcher_send = MagicMock()
        bleak = types.ModuleType("bleak")
        bleak.BleakClient = MagicMock()
        retry = types.ModuleType("bleak_retry_connector")
        self.client = MagicMock()
        self.client.is_connected = True
        self.client.read_gatt_char = AsyncMock(return_value=bytes([1,0,100,1,0,50,90]))
        self.client.disconnect = AsyncMock()
        retry.establish_connection = AsyncMock(return_value=self.client)
        modules = {"level_test":package,"homeassistant":types.ModuleType("homeassistant"),
                   "homeassistant.components":components,"homeassistant.components.bluetooth":bluetooth,
                   "homeassistant.helpers":types.ModuleType("homeassistant.helpers"),
                   "homeassistant.helpers.dispatcher":dispatcher,"bleak":bleak,"bleak_retry_connector":retry}
        self.patcher = patch.dict(sys.modules, modules)
        self.patcher.start()
        self.addCleanup(self.patcher.stop)
        self.spec = importlib.util.spec_from_file_location("level_test.coordinator", ROOT / "coordinator.py")
        module = importlib.util.module_from_spec(self.spec)
        self.spec.loader.exec_module(module)
        hass = MagicMock()
        hass.async_create_background_task.side_effect = lambda coro, name: asyncio.create_task(coro)
        self.coordinator = module.LevelCoordinator(hass,"test")
        self.addAsyncCleanup(self.coordinator.stop)

    async def wait_read(self):
        for _ in range(100):
            if self.client.read_gatt_char.await_count:
                return
            await asyncio.sleep(.01)
        self.fail("BLE read did not occur")

    async def test_start_read_stop(self):
        self.coordinator.start()
        await self.wait_read()
        self.assertTrue(self.coordinator.active)
        self.assertEqual(self.coordinator.reading.battery,90)
        await self.coordinator.stop()
        self.assertFalse(self.coordinator.active)
        self.assertIsNone(self.coordinator.reading)
        self.client.disconnect.assert_awaited_once()

    async def test_invalid_packet(self):
        self.client.read_gatt_char.return_value = b""
        self.coordinator.start()
        await self.wait_read()
        self.assertIsNone(self.coordinator.reading)

    async def test_duplicate_start(self):
        self.coordinator.start()
        task = self.coordinator.task
        self.coordinator.start()
        self.assertIs(self.coordinator.task,task)

    async def test_read_failure_clears_value(self):
        self.client.read_gatt_char.side_effect = RuntimeError("simulated failure")
        self.coordinator.start()
        await self.wait_read()
        self.assertIsNone(self.coordinator.reading)
        self.client.disconnect.assert_awaited_once()

    async def test_reconnect_after_read_failure(self):
        self.coordinator.RETRY_SECONDS = .01
        self.client.read_gatt_char.side_effect = [RuntimeError("disconnect"), bytes([1,0,100,1,0,50,90])]
        self.coordinator.start()
        for _ in range(100):
            if self.coordinator.reading is not None:
                break
            await asyncio.sleep(.01)
        self.assertIsNotNone(self.coordinator.reading)
        self.assertEqual(self.coordinator.reading.battery, 90)
        self.client.disconnect.assert_awaited_once()

    async def test_session_timeout(self):
        self.coordinator.SESSION_SECONDS = .05
        self.coordinator.start()
        task = self.coordinator.task
        await asyncio.wait_for(task, 1)
        self.assertFalse(self.coordinator.active)
        self.assertIsNone(self.coordinator.reading)
        self.client.disconnect.assert_awaited_once()
