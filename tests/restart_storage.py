"""Run in separate HA container processes against the same configuration directory."""
import asyncio
import sys
from homeassistant.core import HomeAssistant
from homeassistant.config_entries import ConfigEntries, ConfigEntry

async def main():
    hass = HomeAssistant("/config")
    hass.config_entries = ConfigEntries(hass, {})
    await hass.config_entries.async_initialize()
    domain = "smartcamper_level_monitor"
    if sys.argv[1] == "write":
        entry = ConfigEntry(version=1, minor_version=1, domain=domain, title="Restart probe", data={"address":"AA:BB:CC:DD:EE:FF","wheelbase_cm":400,"front_track_cm":200,"rear_track_cm":190}, source="bluetooth", unique_id="AA:BB:CC:DD:EE:FF", options={}, discovery_keys={}, subentries_data=[])
        hass.config_entries._entries[entry.entry_id] = entry
        hass.config_entries.async_update_entry(entry, options={"pitch_offset":1.25,"roll_offset":-0.5})
        await hass.async_start()
        await hass.async_stop()
    else:
        entries = hass.config_entries.async_entries(domain)
        assert len(entries) == 1
        assert entries[0].options == {"pitch_offset":1.25,"roll_offset":-0.5}
        assert entries[0].data["wheelbase_cm"] == 400
        print("Calibration restored from disk in independent process")

asyncio.run(main())
