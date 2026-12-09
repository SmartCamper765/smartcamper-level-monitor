# First hardware result — 2026-12-09

User-provided Home Assistant screenshots confirm device setup, nine registered entities (four optional lift sensors disabled), and an active measurement session with battery 100%, pitch -1.58 degrees and roll -5.39 degrees. Before starting the session, measurement entities were unavailable as designed.

This confirms successful live measurement acquisition on a physical Berger SmartLevel RVS01. Exact installed commit, physical angle accuracy, sign conventions, battery comparison, Bluetooth connection path, reconnection, timeout and calibration remain to be verified. No device addresses or private screenshots are published. No stable release approval.

## Alpha 2 follow-up — 2026-12-09

User screenshots confirm automatic card entity resolution, live angles, battery, countdown, last measurement, advertisement RSSI (-65 dBm), and all four enabled wheel sensors. Measured vehicle geometry: wheelbase 400 cm, front and rear track 190 cm. At pitch -1.62° and roll -5.31°, displayed lifts FL 11.3, FR 29.0, RL 0.0, RR 17.7 cm agree with the mathematical model. Calibration action produced zero displayed angles and zero lifts. Physical level at calibration, physical sign orientation, restart persistence on actual hardware, reconnect and automatic timeout remain unverified. These results are not a safety validation of ramp use.
