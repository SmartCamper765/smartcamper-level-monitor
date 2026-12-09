"""Local calibration, never writes to the BLE device."""
from homeassistant.components.button import ButtonEntity
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.dispatcher import async_dispatcher_connect

async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([ZeroButton(entry)])

class ZeroButton(ButtonEntity):
    _attr_has_entity_name = True
    _attr_translation_key = "zero"
    _attr_icon = "mdi:target"
    _attr_should_poll = False

    def __init__(self, entry):
        self.entry = entry
        self.coordinator = entry.runtime_data
        self._attr_unique_id = f"{self.coordinator.address}_zero"
        self._attr_device_info = DeviceInfo(identifiers={("smartcamper_level_monitor", self.coordinator.address)}, name="SmartCamper Level Monitor", model="RVS01")

    async def async_added_to_hass(self):
        self.async_on_remove(async_dispatcher_connect(self.hass, self.coordinator.signal, self.async_write_ha_state))

    @property
    def available(self):
        reading = self.coordinator.reading
        return self.coordinator.active and reading is not None and abs(reading.pitch) <= 15 and abs(reading.roll) <= 15

    async def async_press(self):
        if not self.available:
            raise HomeAssistantError("A valid live measurement within calibration range is required")
        reading = self.coordinator.reading
        self.hass.config_entries.async_update_entry(self.entry, options={
            **self.entry.options, "pitch_offset": reading.pitch, "roll_offset": reading.roll})
        self.coordinator.publish()
