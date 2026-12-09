# Installation

Alpha 3 has been field tested with Berger SmartLevel RVS01. The stable release is being prepared. Install only approved releases.

1. Add `SmartCamper765/smartcamper-level-monitor` to HACS as a custom integration repository.
2. Install the approved release and restart Home Assistant.
3. Enable Bluetooth and provide a connectable adapter or ESPHome proxy.
4. Configure the discovered RVLevel device with measured wheelbase and front/rear track widths in centimetres.
5. Close the vendor app and start the measurement session.
6. Verify angle directions against an independent level before calibrating.
7. Check the bundled [dashboard resource](dashboard.md) and register manually if needed. The stable candidate attempts automatic registration in storage mode.

Set the ramp comparison height in the card editor. This is not a safety clearance. Measure only while stationary and independently verify physical angle directions.

Sessions expire after ten minutes. Keep optional wheel lift sensors disabled until hardware and geometry validation. Never use unavailable or stale readings for vehicle positioning. Remove the manually registered dashboard resource when uninstalling.
