 # Dashboard development preview

The integration bundles and serves the card at `/smartcamper_level_monitor/card.js`. After setting up the integration, manually register that URL as a JavaScript module resource in Lovelace and configure actual entity IDs. Automatic resource registration is not implemented.

```yaml
type: custom:smartcamper-level-card
pitch: sensor.example_pitch
roll: sensor.example_roll
battery: sensor.example_battery
session: switch.example_leveling_session
zero: button.example_calibrate_zero
# Optional, only after hardware direction validation:
# fl: sensor.example_estimated_lift_fl
# fr: sensor.example_estimated_lift_fr
# rl: sensor.example_estimated_lift_rl
# rr: sensor.example_estimated_lift_rr
```

Do not install in production yet. Missing values are shown as dashes. Browser and hardware testing pending.

## Alpha 3 card configuration

For one configured device, use:

```yaml
type: custom:smartcamper-level-card
max_lift_cm: 10
````

The visual editor supports device selection and comparison height. Set the comparison height according to the actual usable ramp height; this is not a safety limit or approval to drive onto ramps. Enable wheel sensors only after measuring geometry and verifying physical sensor orientation.

After upgrading, edit the existing JavaScript module resource URL to `/smartcamper_level_monitor/card.js?v=0.1.0-alpha.3` and reload the frontend. Do not add a duplicate resource. Automatic resource registration is not yet supported.
