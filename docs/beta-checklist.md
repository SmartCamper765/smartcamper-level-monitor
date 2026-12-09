# Release candidate and stable gates

## Verified on Alpha 2 / Alpha 3
- [x] Live BLE readings on Berger RVS01 through Home Assistant Bluetooth proxy.
- [x] Battery, pitch, roll and four wheel lift estimates displayed in Lovelace.
- [x] Measured geometry configured: 400 cm wheelbase, 190 cm front and rear track.
- [x] Calibration button and calibration retention across Alpha 2 to Alpha 3 update.
- [x] Automatic ten-minute session stop, unavailable display and manual session restart.
- [x] HACS installation and manual dashboard resource registration.
- [x] Automated protocol, geometry, mocked reconnect, storage, lifecycle and browser tests passed on Alpha 3.

## Release candidate
- [x] Native brand PNG files bundled in integration.
- [ ] All four CI workflows pass on the exact candidate commit.
- [ ] Verify native logo and automatic resource version update in actual Home Assistant.
- [ ] Verify unexpected BLE loss and automatic reconnection during an active session.
- [ ] Independently verify physical pitch and roll directions and lift estimates on a stationary vehicle.
- [ ] Verify actual HAOS restart and retained calibration.
- [ ] Review remaining limitations before stable publication.

Wheel lift estimates are informational, not a safety clearance for driving onto ramps. Only Berger RVS01 has been field tested. See hardware-test-de.md and first-hardware-result.md.
