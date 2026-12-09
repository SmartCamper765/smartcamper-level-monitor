# SmartCamper Level Monitor

![SmartCamper Level Monitor logo](assets/logo.svg)

Bluetooth motorhome leveling integration for Home Assistant.

**Development preview — hardware validation pending. No production installation recommended.**

Target: Berger SmartLevel RVS01 (firmware 1.00). Bluetooth advertisement discovery observed through an ESPHome proxy. Live GATT protocol is based on the compatible candidate Xparkle protocol documented by [Libell](https://github.com/moggleif/libell); actual Berger live readings remain unverified.

## Features

- On-demand Bluetooth measurement session with ten-minute timeout.
- Pitch, roll and battery sensors.
- Configurable zero calibration, wheelbase and front/rear track widths.
- Four optional estimated wheel lift sensors, disabled by default.
- Bundled dark dashboard card with gold accents.
- Reconnection and unavailable-state handling.

## Documentation

- [Installation preview (Deutsch)](docs/installation-de.md)
- [Installation preview (English)](docs/installation-en.md)
- [Dashboard configuration](docs/dashboard.md)
- [Hardware acceptance (Deutsch)](docs/hardware-test-de.md)
- [Protocol](docs/protocol.md)
- [Beta release gates](docs/beta-checklist.md)

Automated Python, Home Assistant lifecycle, HACS and Chromium checks are available under Actions. Passing CI does not establish hardware compatibility. Wheel lift values are estimates, not safety instructions.

MIT licensed; upstream attribution in LICENSES.
