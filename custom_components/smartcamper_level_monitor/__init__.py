"""SmartCamper Level Monitor."""
from homeassistant.const import Platform
from .coordinator import LevelCoordinator

async def async_setup_entry(hass, entry):
    entry.runtime_data = LevelCoordinator(hass, entry.data["address"])
    await hass.config_entries.async_forward_entry_setups(entry, [Platform.SENSOR, Platform.SWITCH, Platform.BUTTON])
    return True

async def async_unload_entry(hass, entry):
    if not await hass.config_entries.async_unload_platforms(entry, [Platform.SENSOR, Platform.SWITCH, Platform.BUTTON]):
        return False
    await entry.runtime_data.stop()
    return True
