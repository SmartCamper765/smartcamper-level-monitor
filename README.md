# SmartCamper Level Monitor

Bluetooth motorhome leveling integration for Home Assistant.

**Pre-alpha: not installable yet.**

Initial target: Berger SmartLevel RVS01, firmware 1.00. Discovery confirmed through ESPHome Bluetooth proxy. Advertised name pattern `RVLevel-*`, service UUID `0000fff0-0000-1000-8000-00805f9b34fb`. No measurement payload observed in advertisements.

## Roadmap

- Verify GATT characteristics and protocol on hardware.
- Review [Libell](https://github.com/moggleif/libell) protocol implementation and license before reuse.
- Implement Bluetooth discovery and proxy-compatible connections.
- Decode pitch, roll and battery where supported; expire stale measurements.
- Add calibration and configurable wheelbase and track width for estimated wheel lift.
- Add dashboard visualization, tests and HACS packaging.

No production installation before hardware and protocol tests pass. Individual device addresses are not published.
