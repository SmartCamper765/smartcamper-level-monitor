"""Level measurements."""
from homeassistant.components.sensor import SensorEntity, SensorDeviceClass, SensorStateClass
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.helpers.device_registry import DeviceInfo

async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([LevelSensor(entry.runtime_data, key, name, unit) for key, name, unit in (
        ("pitch", "Pitch", "°"), ("roll", "Roll", "°"), ("battery", "Battery", "%"))])

class LevelSensor(SensorEntity):
    _attr_has_entity_name = True
    _attr_should_poll = False
    _attr_state_class = SensorStateClass.MEASUREMENT

    def __init__(self, coordinator, key, name, unit):
        self.coordinator = coordinator
        self.key = key
        self._attr_name = name
        self._attr_unique_id = f"{coordinator.address}_{key}"
        self._attr_native_unit_of_measurement = unit
        self._attr_device_info = DeviceInfo(identifiers={("smartcamper_level_monitor", coordinator.address)}, name="SmartCamper Level Monitor", model="RVS01")
        if key == "battery":
            self._attr_device_class = SensorDeviceClass.BATTERY

    async def async_added_to_hass(self):
        self.async_on_remove(async_dispatcher_connect(self.hass, self.coordinator.signal, self.async_write_ha_state))

    @property
    def available(self):
        return self.coordinator.reading is not None

    @property
    def native_value(self):
        reading = self.coordinator.reading
        return getattr(reading, self.key) if reading else None
