"""SmartCamper Level Monitor."""
from pathlib import Path
import logging
import json
from homeassistant.components.lovelace import DOMAIN as LOVELACE_DOMAIN

_LOGGER = logging.getLogger(__name__)
CARD_URL = '/smartcamper_level_monitor/card.js'

async def _register_resource(hass):
    # Storage-mode resources only; never modify YAML resources.
    data = hass.data.get(LOVELACE_DOMAIN)
    resources = getattr(data, 'resources', None)
    if resources is None or not hasattr(resources, 'async_create_item'):
        return
    try:
        await resources.async_load()
        version = await hass.async_add_executor_job(lambda: json.loads((Path(__file__).parent / "manifest.json").read_text())["version"])
        url = CARD_URL + "?v=" + version
        for item in resources.async_items():
            if item.get("url", "").split("?")[0] == CARD_URL:
                if item["url"] != url and item.get("id") and hasattr(resources, "async_update_item"):
                    await resources.async_update_item(item["id"], {"url": url, "res_type": "module"})
                return
        await resources.async_create_item({"url": url, "res_type": "module"})
    except Exception:
        _LOGGER.warning('Automatic card resource registration unavailable; register %s manually', CARD_URL, exc_info=True)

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
    await _register_resource(hass)
    entry.runtime_data = LevelCoordinator(hass, entry.data["address"])
    await hass.config_entries.async_forward_entry_setups(entry, [Platform.SENSOR, Platform.SWITCH, Platform.BUTTON])
    return True

async def async_unload_entry(hass, entry):
    if not await hass.config_entries.async_unload_platforms(entry, [Platform.SENSOR, Platform.SWITCH, Platform.BUTTON]):
        return False
    await entry.runtime_data.stop()
    return True
