# Installation preview

No beta release is available yet. These instructions describe a future approved test installation, not production deployment.

1. Add `SmartCamper765/smartcamper-level-monitor` to HACS as a custom integration repository.
2. Install the approved test release and restart Home Assistant.
3. Enable Bluetooth and provide a connectable adapter or ESPHome proxy.
4. Configure the discovered RVLevel device with measured wheelbase and front/rear track widths in centimetres.
5. Close the vendor app and start the measurement session.
6. Verify angle directions against an independent level before calibrating.
7. Register the bundled [dashboard resource](dashboard.md).

Sessions expire after ten minutes. Keep optional wheel lift sensors disabled until hardware and geometry validation. Never use unavailable or stale readings for vehicle positioning. Remove the manually registered dashboard resource when uninstalling.
