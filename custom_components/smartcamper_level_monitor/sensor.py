"""Level measurements."""
from homeassistant.components.sensor import SensorEntity, SensorDeviceClass, SensorStateClass
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.helpers.device_registry import DeviceInfo
from .leveling import wheel_lifts

async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([LevelSensor(entry.runtime_data, key, name, unit, entry) for key, name, unit in (
        ("pitch", "Pitch", "°"), ("roll", "Roll", "°"), ("battery", "Battery", "%"))] + [WheelSensor(entry.runtime_data, wheel, entry) for wheel in ("FL", "FR", "RL", "RR")])

class LevelSensor(SensorEntity):
    _attr_has_entity_name = True
    _attr_should_poll = False
    _attr_state_class = SensorStateClass.MEASUREMENT

    def __init__(self, coordinator, key, name, unit, entry):
        self.coordinator = coordinator
        self.key = key
        self.entry = entry
        self._attr_translation_key = key.lower()
        self._attr_icon = {"pitch": "mdi:angle-acute", "roll": "mdi:angle-acute", "FL": "mdi:car-tire-alert", "FR": "mdi:car-tire-alert", "RL": "mdi:car-tire-alert", "RR": "mdi:car-tire-alert"}.get(key)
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
        if reading is None:
            return None
        value = getattr(reading, self.key)
        if self.key in ("pitch", "roll"):
            value -= self.entry.options.get(f"{self.key}_offset", 0.0)
        return value


class WheelSensor(LevelSensor):
    _attr_entity_registry_enabled_default = False

    def __init__(self, coordinator, wheel, entry):
        super().__init__(coordinator, wheel, f"Estimated lift {wheel}", "cm", entry)


    @property
    def native_value(self):
        reading = self.coordinator.reading
        if reading is None:
            return None
        geometry = {**self.entry.data, **self.entry.options}
        try:
            return round(wheel_lifts(reading.pitch - geometry.get("pitch_offset", 0.0),
                reading.roll - geometry.get("roll_offset", 0.0),
                geometry["wheelbase_cm"], geometry["front_track_cm"],
                geometry["rear_track_cm"])[self.key], 1)
        except (ValueError, KeyError):
            return None

    @property
    def available(self):
        return self.native_value is not None
