# Beta release gates

Evidence: commit `42081b0faf9b47735f16c467cd80dafedb764de7`, all four workflows passed.

- [x] Python codec, geometry and compilation checks.
- [x] Home Assistant entry load/unload and simulated Bluetooth configuration flow.
- [x] Mock BLE read, disconnect, invalid data, cancellation and session timeout.
- [x] Options and calibration across integration reload.
- [x] Chromium rendering and unavailable-state checks with simulated entities.
- [x] HACS validation.
- [x] Verify calibration options serialized by Home Assistant storage on shutdown (mock storage).
- [x] Verify config entry storage restoration from disk in two independent HA container processes.
- [ ] Verify actual HAOS restart with integration and hardware connected.
- [ ] Verify physical RVS01 pitch and roll direction, battery and proxy connection.
- [ ] Verify measured axle geometry; keep lift entities disabled until validated.
- [ ] Verify dashboard resource in actual Lovelace and installation via HACS.
- [ ] Publish prerelease only after review.

No production installation is authorized by this checklist.
