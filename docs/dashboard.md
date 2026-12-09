# Dashboard installation

The integration serves its bundled card at `/smartcamper_level_monitor/card.js`. Register this URL as a JavaScript module in Lovelace resources. The stable candidate attempts automatic registration and version refresh for storage-mode resources. If this fails, register the URL manually. YAML resources must be managed manually.

For one configured device:

```yaml
type: custom:smartcamper-level-card
max_lift_cm: 10
```

The visual editor supports device selection and comparison height. Explicit entity IDs remain supported. Enable wheel sensors only after measuring geometry and verifying physical sensor orientation. Set the comparison height according to actual usable ramp height; it is not a safety limit or approval to drive onto ramps.

After upgrading to alpha.3, edit the existing resource URL to `/smartcamper_level_monitor/card.js?v=0.1.0-alpha.3` and reload the frontend. Do not add a duplicate resource.

Alpha 2 live measurements, automatic entity resolution, wheel display and calibration action were verified on real hardware. Physical orientation and actual leveling accuracy remain unverified. Missing values are shown as dashes. Alpha 3 field tests confirmed live display, session timeout, manual restart and calibration retention across update. Automatic registration and upgrade refresh still require real installation verification.
