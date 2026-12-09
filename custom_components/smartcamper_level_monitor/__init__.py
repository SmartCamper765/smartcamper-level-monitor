"""SmartCamper Level Monitor."""
from pathlib import Path
from homeassistant.const import Platform
from homeassistant.components.http import StaticPathConfig
from .coordinator import LevelCoordinator

async def async_setup_entry(hass, entry):
    if not hass.data.get("smartcamper_level_card_registered"):
        await hass.http.async_register_static_paths([StaticPathConfig(
            "/smartcamper_level_monitor/card.js",
            str(Path(__file__).parent / "frontend" / "smartcamper-level-card.js"),
            False,
        )])
        hass.data["smartcamper_level_card_registered"] = True
    entry.runtime_data = LevelCoordinator(hass, entry.data["address"])
    await hass.config_entries.async_forward_entry_setups(entry, [Platform.SENSOR, Platform.SWITCH, Platform.BUTTON])
    return True

async def async_unload_entry(hass, entry):
    if not await hass.config_entries.async_unload_platforms(entry, [Platform.SENSOR, Platform.SWITCH, Platform.BUTTON]):
        return False
    await entry.runtime_data.stop()
    return True
