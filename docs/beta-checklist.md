# Beta release gates

Evidence: commit `f5974b4cbe855e51bab8805eb35e611a11814a55`, all four workflows passed.

- [x] Python codec, geometry and compilation checks.
- [x] Home Assistant entry load/unload and simulated Bluetooth configuration flow.
- [x] Mock BLE read, disconnect, invalid data, cancellation and session timeout.
- [x] Options and calibration across integration reload.
- [x] Chromium rendering and unavailable-state checks with simulated entities.
- [x] HACS validation.
- [ ] Verify full restart and persisted calibration from disk.
- [ ] Verify physical RVS01 pitch and roll direction, battery and proxy connection.
- [ ] Verify measured axle geometry; keep lift entities disabled until validated.
- [ ] Verify dashboard resource in actual Lovelace and installation via HACS.
- [ ] Publish prerelease only after review.

No production installation is authorized by this checklist.
