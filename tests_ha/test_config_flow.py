from types import SimpleNamespace
from homeassistant import config_entries
from homeassistant.data_entry_flow import FlowResultType
from pytest_homeassistant.common import MockConfigEntry
from unittest.mock import patch

DOMAIN = "smartcamper_level_monitor"
ADDRESS = "AA:BB:CC:DD:EE:FF"
GEOMETRY = {"wheelbase_cm":400,"front_track_cm":200,"rear_track_cm":190}

async def test_bluetooth_flow(hass):
    with patch("custom_components.smartcamper_level_monitor.async_setup_entry", return_value=True):
        result = await hass.config_entries.flow.async_init(
            DOMAIN, context={"source":config_entries.SOURCE_BLUETOOTH},
            data=SimpleNamespace(address=ADDRESS,name="RVLevel-Test"))
        assert result["type"] == FlowResultType.FORM
        assert result["step_id"] == "confirm"
        result = await hass.config_entries.flow.async_configure(result["flow_id"], GEOMETRY)
        assert result["type"] == FlowResultType.CREATE_ENTRY
        assert result["data"] == {"address":ADDRESS, **GEOMETRY}
        await hass.async_block_till_done()

async def test_options_flow(hass):
    entry = MockConfigEntry(domain=DOMAIN,title="Test",unique_id=ADDRESS,data={"address":ADDRESS,**GEOMETRY})
    entry.add_to_hass(hass)
    result = await hass.config_entries.options.async_init(entry.entry_id)
    assert result["type"] == FlowResultType.FORM
    options = {**GEOMETRY,"pitch_offset":0.5,"roll_offset":-0.25}
    result = await hass.config_entries.options.async_configure(result["flow_id"],options)
    assert result["type"] == FlowResultType.CREATE_ENTRY
    assert dict(entry.options) == options
    assert entry.data["address"] == ADDRESS
    await hass.async_block_till_done()
