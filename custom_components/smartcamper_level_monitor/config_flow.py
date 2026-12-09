"""Discover RVS01 devices."""
import voluptuous as vol
from homeassistant import config_entries
from homeassistant.components.bluetooth import BluetoothServiceInfoBleak

DOMAIN = "smartcamper_level_monitor"

class LevelConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_bluetooth(self, discovery_info: BluetoothServiceInfoBleak):
        await self.async_set_unique_id(discovery_info.address)
        self._abort_if_unique_id_configured()
        self._address = discovery_info.address
        self._name = discovery_info.name
        return await self.async_step_confirm()

    async def async_step_confirm(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(title=self._name, data={"address": self._address, **user_input})
        return self.async_show_form(step_id="confirm", data_schema=vol.Schema({
            vol.Required("wheelbase_cm"): vol.All(vol.Coerce(float), vol.Range(min=100, max=1200)),
            vol.Required("front_track_cm"): vol.All(vol.Coerce(float), vol.Range(min=50, max=350)),
            vol.Required("rear_track_cm"): vol.All(vol.Coerce(float), vol.Range(min=50, max=350)),
        }))


    @staticmethod
    def async_get_options_flow(config_entry):
        return LevelOptionsFlow()

class LevelOptionsFlow(config_entries.OptionsFlow):
    async def async_step_init(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)
        values = {**self.config_entry.data, **self.config_entry.options}
        return self.async_show_form(step_id="init", data_schema=vol.Schema({
            vol.Required("wheelbase_cm", default=values["wheelbase_cm"]): vol.All(vol.Coerce(float), vol.Range(min=100, max=1200)),
            vol.Required("front_track_cm", default=values["front_track_cm"]): vol.All(vol.Coerce(float), vol.Range(min=50, max=350)),
            vol.Required("rear_track_cm", default=values["rear_track_cm"]): vol.All(vol.Coerce(float), vol.Range(min=50, max=350)),
            vol.Required("pitch_offset", default=values.get("pitch_offset", 0.0)): vol.All(vol.Coerce(float), vol.Range(min=-15, max=15)),
            vol.Required("roll_offset", default=values.get("roll_offset", 0.0)): vol.All(vol.Coerce(float), vol.Range(min=-15, max=15)),
        }))
