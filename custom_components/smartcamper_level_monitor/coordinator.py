"""On-demand read-only BLE session."""
import asyncio
import logging
from datetime import datetime, timezone, timedelta
from bleak import BleakClient
from bleak_retry_connector import establish_connection
from homeassistant.components import bluetooth
from homeassistant.helpers.dispatcher import async_dispatcher_send
from .protocol import LIVE_UUID, parse_live

_LOGGER = logging.getLogger(__name__)

class LevelCoordinator:
    SESSION_SECONDS = 600
    POLL_SECONDS = 1
    RETRY_SECONDS = 5

    def __init__(self, hass, address):
        self.hass = hass
        self.address = address
        self.signal = f"smartcamper_level_{address}"
        self.reading = None
        self.task = None
        self.stopping = False
        self.last_measurement = None
        self.session_end = None

    @property
    def active(self):
        return self.task is not None and not self.task.done()

    def publish(self):
        async_dispatcher_send(self.hass, self.signal)

    def start(self):
        if not self.active and not self.stopping:
            self.session_end = datetime.now(timezone.utc) + timedelta(seconds=self.SESSION_SECONDS)
            self.task = self.hass.async_create_background_task(self.run(), self.signal)
            self.publish()

    async def stop(self):
        self.stopping = True
        try:
            if self.task:
                self.task.cancel()
                await asyncio.gather(self.task, return_exceptions=True)
                self.task = None
            self.reading = None
            self.publish()
        finally:
            self.stopping = False

    async def run(self):
        try:
            async with asyncio.timeout(self.SESSION_SECONDS):
                while True:
                    try:
                        device = bluetooth.async_ble_device_from_address(self.hass, self.address, connectable=True)
                        if device is None:
                            raise RuntimeError("No connectable Bluetooth path")
                        async with asyncio.timeout(20):
                            client = await establish_connection(BleakClient, device, device.name or self.address, max_attempts=2)
                        try:
                            while client.is_connected:
                                async with asyncio.timeout(4):
                                    self.reading = parse_live(bytes(await client.read_gatt_char(LIVE_UUID)))
                                if self.reading is not None:
                                    self.last_measurement = datetime.now(timezone.utc)
                                self.publish()
                                await asyncio.sleep(self.POLL_SECONDS)
                        finally:
                            self.reading = None
                            self.publish()
                            async with asyncio.timeout(5):
                                await client.disconnect()
                    except Exception as err:
                        _LOGGER.debug("Level read failed: %s", type(err).__name__)
                    self.reading = None
                    self.publish()
                    await asyncio.sleep(self.RETRY_SECONDS)
        except TimeoutError:
            pass
        finally:
            self.reading = None
            self.task = None
            self.session_end = None
            self.publish()
