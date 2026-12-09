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

async def test_calibration_reload(hass):
    from custom_components.smartcamper_level_monitor.protocol import Reading
    entry = MockConfigEntry(domain="smartcamper_level_monitor", title="Test level", unique_id="AA:BB:CC:DD:EE:FF", data={"address":"AA:BB:CC:DD:EE:FF","wheelbase_cm":400,"front_track_cm":200,"rear_track_cm":190}, options={"pitch_offset":1.25,"roll_offset":-0.5})
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    for iteration in range(2):
        coordinator = entry.runtime_data
        coordinator.reading = Reading(1.25,-0.5,90)
        coordinator.publish()
        await hass.async_block_till_done()
        entities = er.async_entries_for_config_entry(er.async_get(hass), entry.entry_id)
        angles = [hass.states.get(e.entity_id) for e in entities if e.domain == "sensor" and e.unique_id.endswith(("_pitch","_roll"))]
        assert len(angles) == 2
        assert all(float(s.state) == 0 for s in angles)
        assert entry.options["pitch_offset"] == 1.25
        assert entry.options["roll_offset"] == -0.5
        if iteration == 0:
            assert await hass.config_entries.async_reload(entry.entry_id)
            await hass.async_block_till_done()
    assert await hass.config_entries.async_unload(entry.entry_id)

async def test_calibration_storage(hass, hass_storage):
    entry = MockConfigEntry(domain="smartcamper_level_monitor", title="Storage test", unique_id="AA:BB:CC:DD:EE:FF", data={"address":"AA:BB:CC:DD:EE:FF","wheelbase_cm":400,"front_track_cm":200,"rear_track_cm":190})
    entry.add_to_hass(hass)
    hass.config_entries.async_update_entry(entry, options={"pitch_offset":1.25,"roll_offset":-0.5})
    await hass.async_block_till_done()
    await hass.async_stop()
    stored = hass_storage["core.config_entries"]["data"]["entries"]
    saved = next(item for item in stored if item["entry_id"] == entry.entry_id)
    assert saved["options"]["pitch_offset"] == 1.25
    assert saved["options"]["roll_offset"] == -0.5
    assert saved["data"]["wheelbase_cm"] == 400
