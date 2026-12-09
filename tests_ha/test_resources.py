from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock
from custom_components.smartcamper_level_monitor import _register_resource, CARD_URL

async def test_register_resource(hass):
    resources = SimpleNamespace(async_load=AsyncMock(), async_items=Mock(return_value=[]), async_create_item=AsyncMock())
    hass.data["lovelace"] = SimpleNamespace(resources=resources)
    await _register_resource(hass)
    resources.async_create_item.assert_awaited_once_with({"url": CARD_URL + "?v=0.1.0-alpha.3", "res_type": "module"})

async def test_existing_resource(hass):
    resources = SimpleNamespace(async_load=AsyncMock(), async_items=Mock(return_value=[{"url": CARD_URL + "?v=0.1.0-alpha.2"}]), async_create_item=AsyncMock())
    hass.data["lovelace"] = SimpleNamespace(resources=resources)
    await _register_resource(hass)
    resources.async_create_item.assert_not_called()

async def test_no_storage_resources(hass):
    hass.data["lovelace"] = SimpleNamespace(resources=object())
    await _register_resource(hass)

async def test_upgrade_resource(hass):
    resources = SimpleNamespace(async_load=AsyncMock(), async_items=Mock(return_value=[{"id":"test","url":CARD_URL+"?v=0.1.0-alpha.2"}]), async_create_item=AsyncMock(), async_update_item=AsyncMock())
    hass.data["lovelace"] = SimpleNamespace(resources=resources)
    await _register_resource(hass)
    resources.async_update_item.assert_awaited_once_with("test", {"url":CARD_URL+"?v=0.1.0-alpha.3","res_type":"module"})
    resources.async_create_item.assert_not_called()
