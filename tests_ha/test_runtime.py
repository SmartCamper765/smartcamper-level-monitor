from homeassistant.config_entries import ConfigEntryState
from homeassistant.helpers import entity_registry as er
from pytest_homeassistant.common import MockConfigEntry

async def test_load_unload(hass):
    entry = MockConfigEntry(domain="smartcamper_level_monitor", title="Test level", unique_id="AA:BB:CC:DD:EE:FF", data={"address":"AA:BB:CC:DD:EE:FF","wheelbase_cm":400,"front_track_cm":200,"rear_track_cm":190})
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    assert entry.state is ConfigEntryState.LOADED
    entities = er.async_entries_for_config_entry(er.async_get(hass), entry.entry_id)
    assert sum(e.domain == "sensor" for e in entities) == 7
    assert sum(e.domain == "switch" for e in entities) == 1
    assert sum(e.domain == "button" for e in entities) == 1
    assert not entry.runtime_data.active
    assert await hass.config_entries.async_unload(entry.entry_id)
    assert entry.state is ConfigEntryState.NOT_LOADED
