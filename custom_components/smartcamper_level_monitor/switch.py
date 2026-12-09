"""Manual leveling session."""
from homeassistant.components.switch import SwitchEntity
from homeassistant.components import bluetooth
import time
from datetime import datetime, timezone, timedelta
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.helpers.device_registry import DeviceInfo

async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([LevelSwitch(entry.runtime_data)])

class LevelSwitch(SwitchEntity):
    _attr_has_entity_name = True
    _attr_translation_key = "session"
    _attr_icon = "mdi:spirit-level"
    _attr_should_poll = False

    def __init__(self, coordinator):
        self.coordinator = coordinator
        self._attr_unique_id = f"{coordinator.address}_session"
        self._attr_device_info = DeviceInfo(identifiers={("smartcamper_level_monitor", coordinator.address)}, name="SmartCamper Level Monitor", model="RVS01")

    async def async_added_to_hass(self):
        self.async_on_remove(async_dispatcher_connect(self.hass, self.coordinator.signal, self.async_write_ha_state))

    @property
    def is_on(self):
        return self.coordinator.active

    @property
    def extra_state_attributes(self):
        info = bluetooth.async_last_service_info(self.hass, self.coordinator.address, connectable=True)
        age = max(0, time.monotonic() - info.time) if info is not None else None
        return {
            "advertisement_rssi": info.rssi if info is not None and age <= 60 else None,
            "last_advertisement_rssi": info.rssi if info is not None else None,
            "advertisement_last_seen": (datetime.now(timezone.utc) - timedelta(seconds=age)).isoformat() if age is not None else None,
            "advertisement_age_seconds": round(age) if age is not None else None,
            "connection_status": "live" if self.coordinator.reading is not None else "waiting" if self.coordinator.active else "idle",
            "last_measurement": self.coordinator.last_measurement.isoformat() if self.coordinator.last_measurement else None,
            "session_end": self.coordinator.session_end.isoformat() if self.coordinator.active and self.coordinator.session_end else None,
        }

    async def async_turn_on(self, **kwargs):
        self.coordinator.start()

    async def async_turn_off(self, **kwargs):
        await self.coordinator.stop()
